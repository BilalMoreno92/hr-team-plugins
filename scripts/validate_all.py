#!/usr/bin/env python3
"""Validate the whole hr-team marketplace.

Runs project-specific checks (naming, portable SKILL.md frontmatter, marketplace
consistency, plugin icons, description overlap, cross-skill references, eval suites)
and then `claude plugin validate` on the marketplace root and on every plugin, if
the Claude Code CLI is installed.

Usage:
    python scripts/validate_all.py            # all checks
    python scripts/validate_all.py --strict   # warnings count as errors
    python scripts/validate_all.py --no-cli   # skip `claude plugin validate`

Standard library only. Exit code 0 = pass, 1 = errors found.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"

KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FORBIDDEN_WORDS = ("claude", "anthropic")
# Keys accepted in SKILL.md frontmatter outside Claude Code (claude.ai, Cowork, API).
PORTABLE_SKILL_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
IGNORED_PLUGIN_AGENT_KEYS = {"hooks", "mcpServers", "permissionMode", "initialPrompt"}
MAX_SKILL_NAME = 64
MAX_DESCRIPTION = 1024
MAX_BODY_LINES = 500
# First line under "## Output format" in every SKILL.md (skills answer in the user's language).
LANGUAGE_LINE = "Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels."
SOFT_BODY_LINES = 150
# Plugin icon: .claude-plugin/icon.png, as the plugin directory checks expect.
ALLOWED_MANIFEST_DIR = {"plugin.json", "icon.png"}
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
ICON_MIN_PX = 512
ICON_MAX_PX = 2048
ICON_MAX_BYTES = 2 * 1024 * 1024
# Eval suites: evals/<department>/<case>/prompt.md + graders/*.md (see scripts/run_evals.py).
EVALS = ROOT / "evals"
EVAL_PASSES = {"trigger", "rules"}
GRADER_TYPES = {"llm", "regex", "tool_used", "tool_order", "file_exists", "baseline"}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, msg: str) -> None:
        self.errors.append(f"{where}: {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"{where}: {msg}")


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    """Minimal YAML frontmatter parser: top-level keys with scalar values.

    Returns (fields, body). Nested blocks (e.g. metadata, lists) are kept as raw
    text; block scalars (| or >) are joined. Returns (None, text) when there is
    no frontmatter starting on line 1.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None, text

    fields: dict[str, str] = {}
    key: str | None = None
    buf: list[str] = []
    block = False

    def flush() -> None:
        if key is not None:
            value = (" " if block else "\n").join(s.strip() for s in buf).strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            fields[key] = value

    for line in lines[1:end]:
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m and not line.startswith((" ", "\t")):
            flush()
            key, rest = m.group(1), m.group(2)
            block = rest in ("|", ">", "|-", ">-")
            buf = [] if block or rest == "" else [rest]
        elif key is not None:
            buf.append(line)
    flush()
    body = "\n".join(lines[end + 1:])
    return fields, body


def check_name(report: Report, where: str, kind: str, name: str) -> None:
    if not KEBAB.match(name):
        report.error(where, f"{kind} name '{name}' is not kebab-case")
    for word in FORBIDDEN_WORDS:
        if word in name.lower():
            report.error(where, f"{kind} name '{name}' contains the reserved word '{word}'")


def check_skill(report: Report, skill_dir: Path, plugin_name: str, phrases: dict[str, str],
                descriptions: dict[str, str]) -> None:
    where = rel(skill_dir / "SKILL.md")
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        report.error(rel(skill_dir), "missing SKILL.md")
        return
    fields, body = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
    if fields is None:
        report.error(where, "frontmatter must start on line 1 with '---' and be closed with '---'")
        return

    extra = set(fields) - PORTABLE_SKILL_KEYS
    if extra:
        report.error(where, f"non-portable frontmatter keys {sorted(extra)} (allowed: {sorted(PORTABLE_SKILL_KEYS)})")

    name = fields.get("name", "")
    if not name:
        report.error(where, "missing 'name'")
    else:
        check_name(report, where, "skill", name)
        if len(name) > MAX_SKILL_NAME:
            report.error(where, f"name longer than {MAX_SKILL_NAME} characters")
        if name != skill_dir.name:
            report.error(where, f"name '{name}' does not match folder '{skill_dir.name}'")

    desc = fields.get("description", "")
    if not desc:
        report.error(where, "missing 'description'")
    else:
        if len(desc) > MAX_DESCRIPTION:
            report.error(where, f"description is {len(desc)} chars (max {MAX_DESCRIPTION})")
        if "<" in desc or ">" in desc:
            report.error(where, "description must not contain '<' or '>' (XML tags are rejected)")
        if "Use when" not in desc:
            report.warn(where, "description should say when to use the skill ('Use when ...')")
        key = desc.strip().lower()
        if key in descriptions:
            report.error(where, f"description duplicates {descriptions[key]}")
        descriptions[key] = where
        for phrase in re.findall(r'"([^"]+)"', desc):
            p = phrase.strip().lower()
            if p in phrases and phrases[p] != where:
                report.error(where, f"trigger phrase \"{phrase}\" is also used in {phrases[p]}")
            phrases[p] = where

    if "metadata" in fields and f"department: {plugin_name}" not in fields["metadata"]:
        report.warn(where, f"metadata.department should be '{plugin_name}'")

    n = len(body.splitlines())
    if n > MAX_BODY_LINES:
        report.error(where, f"body has {n} lines (max {MAX_BODY_LINES})")
    elif n > SOFT_BODY_LINES:
        report.warn(where, f"body has {n} lines (target {SOFT_BODY_LINES} or fewer)")
    if "HOW TO USE THIS TEMPLATE" in body:
        report.error(where, "template instructions were left in the skill")
    after = body.split("\n## Output format\n", 1)
    if len(after) != 2:
        report.error(where, "missing '## Output format' section")
    elif after[1].strip().splitlines()[0].strip() != LANGUAGE_LINE:
        report.error(where, f"'## Output format' must start with the language line: {LANGUAGE_LINE}")


def check_agent(report: Report, agent_file: Path) -> None:
    where = rel(agent_file)
    fields, body = parse_frontmatter(agent_file.read_text(encoding="utf-8"))
    if fields is None:
        report.error(where, "frontmatter must start on line 1 with '---'")
        return
    name = fields.get("name", "")
    if not name:
        report.error(where, "missing 'name'")
    else:
        check_name(report, where, "agent", name)
        if ":" in name:
            report.error(where, "agent name must not contain ':'")
    if not fields.get("description"):
        report.error(where, "missing 'description'")
    if "tools" not in fields:
        report.warn(where, "no 'tools' list: the agent inherits every tool (keep tools minimal)")
    ignored = IGNORED_PLUGIN_AGENT_KEYS & set(fields)
    if ignored:
        report.warn(where, f"keys {sorted(ignored)} are ignored for plugin agents")
    if "HOW TO USE THIS TEMPLATE" in body:
        report.error(where, "template instructions were left in the agent")


def check_icon(report: Report, plugin_dir: Path, plugin_name: str) -> None:
    """Each plugin needs .claude-plugin/icon.png (square PNG, 512-2048 px, < 2 MB) and its SVG source."""
    icon = plugin_dir / ".claude-plugin" / "icon.png"
    where = rel(icon)
    if not icon.is_file():
        report.error(where, f"missing icon (render it from icons/{plugin_name}.svg)")
    else:
        head = icon.read_bytes()[:24]
        if len(head) < 24 or head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
            report.error(where, "not a valid PNG file")
        else:
            width, height = struct.unpack(">II", head[16:24])
            if width != height or not ICON_MIN_PX <= width <= ICON_MAX_PX:
                report.error(where, f"must be square, {ICON_MIN_PX}-{ICON_MAX_PX} px; found {width}x{height}")
        if icon.stat().st_size >= ICON_MAX_BYTES:
            report.error(where, f"must be under 2 MB; found {icon.stat().st_size} bytes")
    source = ROOT / "icons" / f"{plugin_name}.svg"
    if not source.is_file():
        report.error(rel(plugin_dir), f"missing icon source icons/{plugin_name}.svg")


def check_plugin(report: Report, entry: dict, phrases: dict[str, str], descriptions: dict[str, str]) -> None:
    entry_name = entry.get("name", "")
    where = f"marketplace entry '{entry_name}'"
    check_name(report, where, "plugin", entry_name)
    if "version" in entry:
        report.error(where, "do not set 'version' in the marketplace entry; keep it only in plugin.json")

    source = entry.get("source")
    if not isinstance(source, str):
        report.error(where, "source must be a relative path string like './plugins/<name>'")
        return
    if not source.startswith("./") or ".." in source or "\\" in source:
        report.error(where, f"source '{source}' must start with './', use '/' and contain no '..'")
        return
    plugin_dir = (ROOT / source).resolve()
    if not plugin_dir.is_dir():
        report.error(where, f"source path '{source}' does not exist")
        return

    manifest = plugin_dir / ".claude-plugin" / "plugin.json"
    if not manifest.is_file():
        report.error(rel(plugin_dir), "missing .claude-plugin/plugin.json")
        return
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        report.error(rel(manifest), f"invalid JSON: {exc}")
        return
    if data.get("name") != entry_name:
        report.error(rel(manifest), f"name '{data.get('name')}' must equal marketplace entry name '{entry_name}'")
    for field in ("version", "description", "license"):
        if not data.get(field):
            report.warn(rel(manifest), f"missing '{field}'")

    extra = [p.name for p in (plugin_dir / ".claude-plugin").iterdir() if p.name not in ALLOWED_MANIFEST_DIR]
    if extra:
        report.error(rel(plugin_dir / ".claude-plugin"), f"only plugin.json and icon.png belong here, found {extra}")
    check_icon(report, plugin_dir, entry_name)
    if (plugin_dir / "bin").exists():
        report.error(rel(plugin_dir), "top-level bin/ is not allowed (breaks Claude chat and Cowork install)")
    if (plugin_dir / "hooks").exists():
        report.warn(rel(plugin_dir), "hooks/ found: hooks need explicit project approval")
    if (plugin_dir / "CLAUDE.md").exists():
        report.warn(rel(plugin_dir), "CLAUDE.md inside a plugin is not loaded as context")

    skills_dir = plugin_dir / "skills"
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir()) if skills_dir.is_dir() else []
    if not skill_dirs:
        report.error(rel(plugin_dir), "plugin has no skills in skills/<name>/SKILL.md")
    for skill_dir in skill_dirs:
        check_skill(report, skill_dir, entry_name, phrases, descriptions)

    agents_dir = plugin_dir / "agents"
    if agents_dir.is_dir():
        agents = sorted(agents_dir.rglob("*.md"))
        if len(agents) > 1:
            report.warn(rel(agents_dir), f"{len(agents)} agents found; the convention is one per department")
        for agent in agents:
            check_agent(report, agent)


def check_references(report: Report, plugin_dirs: list[Path]) -> None:
    """Every `<plugin>:<name>` mention must point to an existing skill or agent.

    Scans SKILL.md, agent files and plugin READMEs, plus the root README and
    PLAN.md. Also checks that each agent preloads exactly its department's skills.
    """
    known: dict[str, set[str]] = {}
    for plugin_dir in plugin_dirs:
        names = {p.name for p in (plugin_dir / "skills").iterdir() if p.is_dir()} if (plugin_dir / "skills").is_dir() else set()
        names |= {a.stem for a in (plugin_dir / "agents").glob("*.md")} if (plugin_dir / "agents").is_dir() else set()
        known[plugin_dir.name] = names
    if not known:
        return
    ref = re.compile(r"(?<![\w.-])(" + "|".join(map(re.escape, sorted(known, key=len, reverse=True))) + r"):([a-z0-9][a-z0-9-]*)")
    files = [ROOT / "README.md", ROOT / "PLAN.md"]
    for plugin_dir in plugin_dirs:
        files += sorted(plugin_dir.rglob("*.md"))
    for path in files:
        if not path.is_file():
            continue
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for plugin, name in ref.findall(line):
                if name not in known[plugin]:
                    report.error(f"{rel(path)}:{lineno}", f"'{plugin}:{name}' is not a skill or agent of plugin '{plugin}'")

    for plugin_dir in plugin_dirs:
        skills = {p.name for p in (plugin_dir / "skills").iterdir() if p.is_dir()} if (plugin_dir / "skills").is_dir() else set()
        for agent in sorted((plugin_dir / "agents").glob("*.md")) if (plugin_dir / "agents").is_dir() else []:
            fields, _ = parse_frontmatter(agent.read_text(encoding="utf-8"))
            listed = re.findall(r"^\s*-\s*(\S+)\s*$", (fields or {}).get("skills", ""), re.M)
            expected = {f"{plugin_dir.name}:{s}" for s in skills}
            if set(listed) != expected:
                missing, extra = sorted(expected - set(listed)), sorted(set(listed) - expected)
                report.error(rel(agent), f"skills preload must list the department's skills as <plugin>:<skill>; missing {missing}, unexpected {extra}")


def check_evals(report: Report, plugin_dirs: list[Path]) -> int:
    """Check every eval suite in evals/<department>/; returns the number of suites.

    Each case needs a prompt.md tagged `trigger` or `rules` and at least one grader.
    Skill graders are named fires-<skill>.md or not-<skill>.md and must name a
    skill of the department. Every skill needs a fires-<skill> grader in a trigger
    case, and each suite needs one case tagged `spanish`.
    """
    if not EVALS.is_dir():
        return 0
    skills_by_plugin = {d.name: {p.name for p in (d / "skills").iterdir() if p.is_dir()}
                        for d in plugin_dirs if (d / "skills").is_dir()}
    suites = sorted(p for p in EVALS.iterdir() if p.is_dir() and p.name != "results")
    for suite in suites:
        where = rel(suite)
        if suite.name not in skills_by_plugin:
            report.error(where, f"no plugin named '{suite.name}' in the marketplace")
            continue
        skills = skills_by_plugin[suite.name]
        fired: set[str] = set()
        spanish = False
        cases = sorted(p for p in suite.iterdir() if p.is_dir())
        if not cases:
            report.error(where, "eval suite has no cases")
        for case in cases:
            cwhere = rel(case)
            if not KEBAB.match(case.name):
                report.error(cwhere, "case folder name is not kebab-case")
            prompt = case / "prompt.md"
            if not prompt.is_file():
                report.error(cwhere, "missing prompt.md")
                continue
            fields, body = parse_frontmatter(prompt.read_text(encoding="utf-8"))
            tags = set(re.findall(r"[a-z][a-z0-9-]*", (fields or {}).get("tags", "")))
            passes = tags & EVAL_PASSES
            if len(passes) != 1:
                report.error(rel(prompt), "tags must include exactly one of 'trigger' or 'rules'")
            spanish |= "spanish" in tags
            if not body.strip():
                report.error(rel(prompt), "empty prompt")
            graders = sorted((case / "graders").glob("*.md")) if (case / "graders").is_dir() else []
            if not graders:
                report.error(cwhere, "no graders in graders/*.md")
            for grader in graders:
                gfields, _ = parse_frontmatter(grader.read_text(encoding="utf-8"))
                gtype = (gfields or {}).get("type", "")
                if gtype not in GRADER_TYPES:
                    report.error(rel(grader), f"unknown grader type '{gtype}'")
                m = re.match(r"^(fires|not)-(.+)$", grader.stem)
                if not m:
                    continue
                kind, skill = m.groups()
                if skill not in skills:
                    report.error(rel(grader), f"'{skill}' is not a skill of '{suite.name}'")
                    continue
                if gtype != "tool_used" or skill not in (gfields or {}).get("input_match", ""):
                    report.error(rel(grader), f"must be a tool_used grader whose input_match names '{skill}'")
                if kind == "not" and not ((gfields or {}).get("min") == "0" and (gfields or {}).get("max") == "0"):
                    report.error(rel(grader), "a not-<skill> grader needs min: 0 and max: 0")
                if kind == "fires" and "trigger" in passes:
                    fired.add(skill)
        for skill in sorted(skills - fired):
            report.error(where, f"no trigger case with a fires-{skill} grader")
        if not spanish:
            report.error(where, "no case tagged 'spanish'")
    return len(suites)


def run_cli(report: Report, targets: list[Path], strict: bool) -> None:
    claude = shutil.which("claude")
    if not claude:
        report.warn("cli", "Claude Code CLI not found on PATH; skipped `claude plugin validate`")
        return
    for target in targets:
        cmd = [claude, "plugin", "validate", str(target)] + (["--strict"] if strict else [])
        label = rel(target) if target != ROOT else "."
        print(f"\n$ claude plugin validate {label}{' --strict' if strict else ''}")
        result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        output = (result.stdout + result.stderr).strip()
        print(output)
        if result.returncode != 0:
            report.error(f"claude plugin validate {label}", f"exit code {result.returncode}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--strict", action="store_true", help="treat warnings as errors")
    parser.add_argument("--no-cli", action="store_true", help="skip `claude plugin validate`")
    args = parser.parse_args()

    report = Report()
    if not MARKETPLACE.is_file():
        print(f"ERROR: {rel(MARKETPLACE)} not found")
        return 1
    try:
        market = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: {rel(MARKETPLACE)}: invalid JSON: {exc}")
        return 1

    mname = market.get("name", "")
    check_name(report, "marketplace", "marketplace", mname)
    if not market.get("owner", {}).get("name"):
        report.error("marketplace", "owner.name is required")
    if not market.get("description"):
        report.warn("marketplace", "missing description")

    entries = market.get("plugins", [])
    names = [e.get("name") for e in entries]
    for dup in {n for n in names if names.count(n) > 1}:
        report.error("marketplace", f"duplicate plugin name '{dup}'")

    phrases: dict[str, str] = {}
    descriptions: dict[str, str] = {}
    plugin_dirs: list[Path] = []
    for entry in entries:
        check_plugin(report, entry, phrases, descriptions)
        src = entry.get("source")
        if isinstance(src, str) and (ROOT / src).is_dir():
            plugin_dirs.append((ROOT / src).resolve())

    listed = {p.name for p in plugin_dirs}
    plugins_root = ROOT / "plugins"
    if plugins_root.is_dir():
        for p in sorted(plugins_root.iterdir()):
            if p.is_dir() and p.name not in listed:
                report.warn(rel(p), "plugin folder is not listed in marketplace.json")

    check_references(report, plugin_dirs)
    suites = check_evals(report, plugin_dirs)

    print(f"Project checks: {len(entries)} plugin(s), {len(descriptions)} skill(s), {suites} eval suite(s)")
    if not args.no_cli:
        run_cli(report, [ROOT] + plugin_dirs, args.strict)

    print()
    for w in report.warnings:
        print(f"WARNING  {w}")
    for e in report.errors:
        print(f"ERROR    {e}")
    failed = bool(report.errors) or (args.strict and bool(report.warnings))
    print(f"\n{'FAILED' if failed else 'PASSED'}: {len(report.errors)} error(s), {len(report.warnings)} warning(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
