#!/usr/bin/env python3
"""Repository health summary for the spec repo."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def visible_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*")
        if path.is_file()
        and ".git" not in path.parts
        and ".stack-base" not in path.parts
    )


def count_lines(path: Path) -> int:
    try:
        return len(path.read_text(encoding="utf-8").splitlines())
    except UnicodeDecodeError:
        return 0


def parse_layer(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        return "unknown"

    for line in lines[1:]:
        if line == "---":
            break
        if line.startswith("layer:"):
            return line.split(":", 1)[1].strip() or "unknown"

    return "unknown"


def main() -> int:
    files = visible_files()
    markdown = [path for path in files if path.suffix == ".md"]
    specs = sorted((ROOT / "specs").glob("*/*.md"))
    adrs = sorted((ROOT / "docs" / "adr").glob("*.md"))
    layers = Counter(parse_layer(path) for path in specs)
    lines_by_ext = Counter()

    for path in files:
        lines_by_ext[path.suffix or "[none]"] += count_lines(path)

    print("Repository health")
    print("=================")
    print(f"Files: {len(files)}")
    print(f"Markdown files: {len(markdown)}")
    print(f"Total lines: {sum(lines_by_ext.values())}")
    print(f"Spec files: {len(specs)}")
    print(f"ADR files: {len(adrs)}")
    print()
    print("Specs by layer:")
    for layer, count in sorted(layers.items()):
        print(f"  {layer}: {count}")
    print()
    print("Lines by file type:")
    for suffix, count in sorted(lines_by_ext.items()):
        print(f"  {suffix}: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
