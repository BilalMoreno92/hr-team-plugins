#!/usr/bin/env python3
"""Run a department's eval suite with `claude plugin eval`.

The cases live in evals/<department>/<case>/ (prompt.md + graders/*.md), outside
the shipped plugin. `claude plugin eval` only reads cases from inside the plugin
folder, so this script copies plugins/<department> and evals/<department> to a
temporary folder and runs the eval there, in two passes:

  trigger  cases tagged `trigger`: does the right skill fire, and not its
           sibling? Run with --ablation none (with a baseline arm, Skill graders
           are unscored indicators).
  rules    cases tagged `rules`: does the answer follow the domain rules? Run
           with --ablation with-without, so the report shows what the plugin
           adds over Claude without it.

Results (JSON, HTML report and summary.md) go to evals/results/<department>/<time>/,
which git ignores. Reports stay local (--no-publish).

The runs use your own Claude Code sign-in and count against your plan or API
budget. Run this from a terminal where `claude auth status` shows you signed in.

Usage:
    python scripts/run_evals.py recruiting
    python scripts/run_evals.py recruiting --pass trigger --case job-ad*
    python scripts/run_evals.py --all --max-cost-usd 10

Standard library only. Exit code 0 = every case passed, 1 = a case failed or a
run could not start, 2 = partial results (cost ceiling hit or sign-in failed).
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = ROOT / "plugins"
EVALS = ROOT / "evals"
RESULTS = EVALS / "results"
PASSES = {"trigger": "none", "rules": "with-without"}

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_all import parse_frontmatter  # noqa: E402


def case_tags(case_dir: Path) -> list[str]:
    fields, _ = parse_frontmatter((case_dir / "prompt.md").read_text(encoding="utf-8"))
    raw = (fields or {}).get("tags", "")
    tags = []
    for part in raw.strip().strip("[]").replace("\n", ",").split(","):
        tag = part.strip()
        tag = tag[2:] if tag.startswith("- ") else tag
        if tag.strip().strip("'\""):
            tags.append(tag.strip().strip("'\""))
    return tags


def cases_by_pass(suite: Path, case_glob: str | None) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {p: [] for p in PASSES}
    for case_dir in sorted(p for p in suite.iterdir() if (p / "prompt.md").is_file()):
        if case_glob and not fnmatch.fnmatch(case_dir.name, case_glob):
            continue
        for tag in case_tags(case_dir):
            if tag in found:
                found[tag].append(case_dir.name)
    return found


def run_pass(claude: str, plugin_copy: Path, out: Path, name: str, args: argparse.Namespace,
             budget: float) -> dict | None:
    json_path = out / f"{name}.json"
    cmd = [
        claude, "plugin", "eval", str(plugin_copy),
        "--tag", name,
        "--ablation", PASSES[name],
        "--runs", str(args.runs),
        "--model", args.model,
        "--judge-model", args.judge_model,
        "--concurrency", str(args.concurrency),
        "--max-cost-usd", f"{budget:.2f}",
        "--no-publish", "--trust-plugin",
        "--json", str(json_path),
        "--report", str(out / f"{name}.html"),
        "--output-dir", str(out / name),
    ]
    if args.case:
        cmd += ["--case", args.case]
    print(f"\n$ claude plugin eval {plugin_copy.name} --tag {name} --ablation {PASSES[name]} --runs {args.runs} "
          f"--model {args.model} --max-cost-usd {budget:.2f}", flush=True)
    subprocess.run(cmd, encoding="utf-8", errors="replace")
    if not json_path.is_file():
        print(f"ERROR: no result written for the {name} pass")
        return None
    return json.loads(json_path.read_text(encoding="utf-8"))


def summarise(dept: str, results: dict[str, dict | None]) -> tuple[str, int]:
    notes: list[str] = []
    rows: list[str] = []
    status = 0
    total_cost = 0.0
    for name, data in results.items():
        if data is None:
            status = 1
            notes.append(f"> **{name} pass:** no result (the run could not start).")
            continue
        total_cost += data.get("costUsd") or 0
        if data.get("partial"):
            status = max(status, 2)
            notes.append(f"> **{name} pass is partial ({data.get('partialReason')}):** scores below are not final.")
        for case in data.get("cases", []):
            agg = case.get("aggregates", {})
            failed = sorted({g["name"] for arm in case.get("arms", {}).get("with", [])
                             for g in arm.get("graders", []) if g.get("scored", True) and not g.get("passed")})
            if failed and status == 0:
                status = 1
            rows.append(f"| {name} | {case['name']} | {agg.get('score', 0):.2f} | {agg.get('passRate', 0):.2f} "
                        f"| {', '.join(failed) or '-'} |")
    lines = [f"# Eval results: {dept}", "", f"Run {datetime.now():%Y-%m-%d %H:%M}", ""]
    lines += [n + "\n" for n in notes]
    lines += ["| Pass | Case | Score | Pass rate | Failed graders |", "|---|---|---|---|---|", *rows]
    lines += ["", f"Total cost: ${total_cost:.2f}", ""]
    return "\n".join(lines), status


def run_department(claude: str, dept: str, args: argparse.Namespace) -> int:
    plugin_dir, suite = PLUGINS / dept, EVALS / dept
    if not plugin_dir.is_dir() or not suite.is_dir():
        print(f"ERROR: {dept}: need both plugins/{dept}/ and evals/{dept}/")
        return 1
    wanted = [args.pass_] if args.pass_ else list(PASSES)
    found = cases_by_pass(suite, args.case)
    out = RESULTS / dept / datetime.now().strftime("%Y-%m-%dT%H-%M-%S")
    out.mkdir(parents=True, exist_ok=True)

    work = Path(tempfile.mkdtemp(prefix=f"hr-team-eval-{dept}-"))
    plugin_copy = work / dept
    try:
        shutil.copytree(plugin_dir, plugin_copy)
        shutil.copytree(suite, plugin_copy / "evals", ignore=shutil.ignore_patterns("results"))
        budget = args.max_cost_usd
        results: dict[str, dict | None] = {}
        for name in wanted:
            if not found[name]:
                print(f"{dept}: no {name} cases", flush=True)
                continue
            if budget <= 0:
                print(f"{dept}: cost ceiling reached; skipped the {name} pass", flush=True)
                results[name] = {"partial": True, "partialReason": "cost_ceiling", "cases": []}
                continue
            results[name] = run_pass(claude, plugin_copy, out, name, args, budget)
            budget -= (results[name] or {}).get("costUsd") or 0
    finally:
        if not args.keep:
            shutil.rmtree(work, ignore_errors=True)

    summary, status = summarise(dept, results)
    (out / "summary.md").write_text(summary, encoding="utf-8", newline="\n")
    print("\n" + summary)
    print(f"Results: {out.relative_to(ROOT).as_posix()}/")
    return status


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("departments", nargs="*", help="departments to evaluate (folders under evals/)")
    parser.add_argument("--all", action="store_true", help="every department that has an eval suite")
    parser.add_argument("--pass", dest="pass_", choices=list(PASSES), help="run only one pass")
    parser.add_argument("--case", help="only cases whose folder name matches this glob")
    parser.add_argument("--runs", type=int, default=3, help="runs per case (default 3)")
    parser.add_argument("--model", default="sonnet", help="model for the runs (default sonnet)")
    parser.add_argument("--judge-model", default="sonnet", help="model for llm graders (default sonnet)")
    parser.add_argument("--concurrency", type=int, default=1, help="parallel runs, 1-8 (default 1)")
    parser.add_argument("--max-cost-usd", type=float, default=10.0,
                        help="cost ceiling per department, shared by both passes (default 10)")
    parser.add_argument("--keep", action="store_true", help="keep the temporary plugin copy")
    args = parser.parse_args()

    claude = shutil.which("claude")
    if not claude:
        print("ERROR: Claude Code CLI not found on PATH")
        return 1
    depts = sorted(p.name for p in EVALS.iterdir() if p.is_dir() and p.name != "results") if args.all else args.departments
    if not depts:
        parser.error("name at least one department, or use --all")
    return max(run_department(claude, d, args) for d in depts)


if __name__ == "__main__":
    sys.exit(main())
