#!/usr/bin/env python3
"""Package plugins as zip files ready for "Upload plugin" in the Claude app.

Each zip contains the plugin's contents at its root (.claude-plugin/plugin.json,
skills/, agents/ ...) and is written to dist/<plugin>-<version>.zip.

Usage:
    python scripts/package_plugin.py recruiting          # one plugin
    python scripts/package_plugin.py recruiting onboarding
    python scripts/package_plugin.py --all               # every plugin in plugins/
    python scripts/package_plugin.py --all --out build   # custom output folder

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = ROOT / "plugins"
EXCLUDED_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini", "__pycache__", ".git"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}
MAX_FILES = 5000                  # Claude app limit per plugin
MAX_BYTES = 200 * 1024 * 1024     # Claude app limit per plugin / upload


def files_to_pack(plugin_dir: Path) -> list[Path]:
    files = []
    for path in sorted(plugin_dir.rglob("*")):
        parts = set(path.relative_to(plugin_dir).parts)
        if parts & EXCLUDED_NAMES or path.suffix in EXCLUDED_SUFFIXES or not path.is_file():
            continue
        files.append(path)
    return files


def package(name: str, out_dir: Path) -> Path:
    plugin_dir = PLUGINS / name
    manifest = plugin_dir / ".claude-plugin" / "plugin.json"
    if not manifest.is_file():
        raise SystemExit(f"ERROR: {manifest.relative_to(ROOT).as_posix()} not found")
    data = json.loads(manifest.read_text(encoding="utf-8"))
    if data.get("name") != name:
        raise SystemExit(f"ERROR: plugin.json name '{data.get('name')}' does not match folder '{name}'")
    version = data.get("version", "0.0.0")

    files = files_to_pack(plugin_dir)
    total = sum(f.stat().st_size for f in files)
    manifests = [f for f in files if f.relative_to(plugin_dir).as_posix().endswith(".claude-plugin/plugin.json")]
    if len(manifests) != 1:
        raise SystemExit(f"ERROR: {name}: expected exactly one .claude-plugin/plugin.json, found {len(manifests)}")
    if len(files) > MAX_FILES or total > MAX_BYTES:
        raise SystemExit(f"ERROR: {name}: {len(files)} files / {total} bytes exceeds the app limits")
    if (plugin_dir / "bin").exists():
        raise SystemExit(f"ERROR: {name}: top-level bin/ cannot be installed in Claude chat or Cowork")

    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / f"{name}-{version}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            zf.write(f, f.relative_to(plugin_dir).as_posix())

    with zipfile.ZipFile(zip_path) as zf:
        bad = zf.testzip()
        if bad:
            raise SystemExit(f"ERROR: {zip_path.name}: corrupt entry {bad}")
    print(f"OK  {zip_path.relative_to(ROOT).as_posix() if zip_path.is_relative_to(ROOT) else zip_path}"
          f"  ({len(files)} files, {total} bytes)")
    return zip_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("plugins", nargs="*", help="plugin folder names under plugins/")
    parser.add_argument("--all", action="store_true", help="package every plugin in plugins/")
    parser.add_argument("--out", default=str(ROOT / "dist"), help="output folder (default: dist/)")
    args = parser.parse_args()

    names = sorted(p.name for p in PLUGINS.iterdir() if p.is_dir()) if args.all else args.plugins
    if not names:
        parser.error("name at least one plugin, or use --all")
    out_dir = Path(args.out).resolve()
    for name in names:
        package(name, out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
