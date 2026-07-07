#!/usr/bin/env python3
"""Repository checks for markdown specs."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALID_LAYERS = {"interface", "practices", "quality"}


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def markdown_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts
    )


def parse_frontmatter(path: Path) -> dict[str, object] | None:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        return None

    try:
        end = lines[1:].index("---") + 1
    except ValueError:
        raise ValueError("frontmatter starts with --- but never closes")

    data: dict[str, object] = {}
    current_list_key: str | None = None

    for line in lines[1:end]:
        if not line.strip():
            continue

        list_item = re.match(r"^\s*-\s+(.+?)\s*$", line)
        if list_item and current_list_key:
            value = data.setdefault(current_list_key, [])
            if not isinstance(value, list):
                raise ValueError(f"{current_list_key} must be a list")
            value.append(list_item.group(1))
            continue

        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
        if not match:
            raise ValueError(f"unsupported frontmatter syntax: {line}")

        key, raw_value = match.groups()
        current_list_key = None
        if raw_value == "[]":
            data[key] = []
        elif raw_value == "":
            data[key] = []
            current_list_key = key
        else:
            data[key] = raw_value

    return data


def slugify(heading: str) -> str:
    slug = heading.strip().lower()
    slug = re.sub(r"`([^`]+)`", r"\1", slug)
    slug = re.sub(r"[^a-z0-9\s-]", "", slug)
    slug = re.sub(r"\s+", "-", slug)
    return slug.strip("-")


def anchors_for(path: Path) -> set[str]:
    anchors: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if match:
            anchors.add(slugify(match.group(2)))
    return anchors


def check_markdown(path: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    in_fence = False

    if not text:
        errors.append(f"{rel(path)}: file is empty")

    for number, line in enumerate(lines, start=1):
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and re.match(r"^#+[^#\s]", line):
            errors.append(f"{rel(path)}:{number}: heading marker must be followed by a space")

    if text.count("```") % 2 != 0:
        errors.append(f"{rel(path)}: unbalanced fenced code block")


def resolve_internal_target(source: Path, target: str) -> tuple[Path, str | None]:
    path_part, _, fragment = target.partition("#")
    if not path_part:
        return source, fragment or None
    return (source.parent / path_part).resolve(), fragment or None


def check_internal_target(source: Path, target: str, errors: list[str]) -> None:
    if re.match(r"^[a-z][a-z0-9+.-]*:", target):
        return

    resolved, fragment = resolve_internal_target(source, target)
    try:
        resolved.relative_to(ROOT)
    except ValueError:
        errors.append(f"{rel(source)}: link escapes repository: {target}")
        return

    if not resolved.exists():
        errors.append(f"{rel(source)}: broken link target: {target}")
        return

    if fragment and resolved.is_file():
        anchors = anchors_for(resolved)
        if fragment not in anchors:
            errors.append(f"{rel(source)}: missing anchor #{fragment} in {rel(resolved)}")


def check_links(path: Path, errors: list[str]) -> int:
    text = path.read_text(encoding="utf-8")
    external_count = 0

    for match in re.finditer(r"(?<!!)\[[^\]]+\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", text):
        target = match.group(1)
        if target.startswith(("http://", "https://")):
            external_count += 1
            continue
        check_internal_target(path, target, errors)

    for match in re.finditer(r"\*\*internal\*\*\s+`([^`]+)`", text):
        check_internal_target(path, match.group(1), errors)

    return external_count


def check_spec_frontmatter(path: Path, errors: list[str]) -> None:
    try:
        data = parse_frontmatter(path)
    except ValueError as exc:
        errors.append(f"{rel(path)}: invalid frontmatter: {exc}")
        return

    if data is None:
        errors.append(f"{rel(path)}: missing YAML frontmatter")
        return

    for required in ("id", "layer", "extends"):
        if required not in data:
            errors.append(f"{rel(path)}: missing frontmatter field: {required}")

    spec_id = data.get("id")
    if not isinstance(spec_id, str) or not re.match(r"^[a-z0-9-]+$", spec_id):
        errors.append(f"{rel(path)}: frontmatter id must be kebab-case")

    layer = data.get("layer")
    if layer not in VALID_LAYERS:
        errors.append(f"{rel(path)}: frontmatter layer must be one of {sorted(VALID_LAYERS)}")

    extends = data.get("extends")
    if not isinstance(extends, list):
        errors.append(f"{rel(path)}: frontmatter extends must be a list")
        return

    specs_root = ROOT / "specs"
    for target in extends:
        if not isinstance(target, str):
            errors.append(f"{rel(path)}: frontmatter extends entries must be strings")
            continue
        resolved = specs_root / target
        if not resolved.exists():
            errors.append(f"{rel(path)}: frontmatter extends missing spec: {target}")


def main() -> int:
    errors: list[str] = []
    external_links = 0
    files = markdown_files()

    for path in files:
        check_markdown(path, errors)
        external_links += check_links(path, errors)

    for path in sorted((ROOT / "specs").glob("*/*.md")):
        check_spec_frontmatter(path, errors)

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("PASS")
    print(f"Markdown files checked: {len(files)}")
    print("Internal links checked")
    print(f"External URLs found, not fetched: {external_links}")
    print("Spec frontmatter checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
