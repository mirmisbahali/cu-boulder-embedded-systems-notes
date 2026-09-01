#!/usr/bin/env python3
"""Read-only validation for the Embedded Linux learning area."""

from __future__ import annotations

import argparse
import json
import os
import re
from collections import defaultdict
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent.resolve()
VAULT_ROOT = ROOT.parent.parent.resolve()
SPECIALIZATION = "Advanced Embedded Linux Development"

EXPECTED_TOP_LEVEL = {
    "0. Specialization Overview.md",
    "Learning Workflow.md",
    "00 MOCs",
    "01 Course Notes",
    "02 Concepts",
    "03 Procedures",
    "04 Commands & Tools",
    "05 Labs & Experiments",
    "06 Debugging",
    "07 Kernel & Drivers",
    "08 Buildroot",
    "09 Yocto",
    "10 Networking & IPC",
    "11 Projects",
    "12 Assessments & Recall",
    "13 Interview & Engineering Scenarios",
    "Templates",
    "Inbox",
    "_scripts",
}

EXPECTED_TEMPLATES = {
    "Course Source Note Template.md": "course-note",
    "Concept Note Template.md": "concept",
    "Procedure Note Template.md": "procedure",
    "Command Tool Reference Template.md": "tool-reference",
    "Experiment Lab Template.md": "experiment",
    "Debugging Case Template.md": "debugging-case",
    "Assessment Template.md": "assessment",
    "Flashcard Recall Template.md": "recall",
    "Project Application Template.md": "project",
    "Map of Content Template.md": "moc",
}
TYPE_TO_TEMPLATE = {note_type: name for name, note_type in EXPECTED_TEMPLATES.items()}

KNOWN_TYPES = {
    "course-note",
    "concept",
    "procedure",
    "tool-reference",
    "experiment",
    "debugging-case",
    "assessment",
    "recall",
    "project",
    "moc",
    "scenario",
}

REQUIRED_KEYS = {
    "course-note": {"type", "specialization", "course", "module", "lesson", "source", "status", "created"},
    "concept": {"type", "specialization", "status", "confidence", "created", "last_reviewed", "review_status"},
    "procedure": {"type", "specialization", "status", "created"},
    "tool-reference": {"type", "specialization", "status", "created"},
    "experiment": {"type", "specialization", "status", "created"},
    "debugging-case": {"type", "specialization", "status", "created"},
    "assessment": {"type", "specialization", "status", "created"},
    "recall": {"type", "specialization", "status", "confidence", "created", "last_reviewed", "review_status"},
    "project": {"type", "specialization", "status", "created"},
    "moc": {"type", "specialization", "status", "created"},
    "scenario": {"type", "specialization", "status", "created"},
}

REVIEW_STATUSES = {"new", "due", "reviewed", "paused"}
WIKILINK_RE = re.compile(r"!?\[\[([^\]]+)\]\]")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
KEY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*$")


def walk_files(root: Path) -> tuple[list[Path], list[Path]]:
    """Walk without following symlinks and return files plus discovered links."""
    files: list[Path] = []
    symlinks: list[Path] = []
    for directory, directory_names, file_names in os.walk(root, followlinks=False):
        directory_path = Path(directory)
        kept_directories = []
        for name in directory_names:
            candidate = directory_path / name
            if candidate.is_symlink():
                symlinks.append(candidate)
            else:
                kept_directories.append(name)
        directory_names[:] = kept_directories
        for name in file_names:
            candidate = directory_path / name
            if candidate.is_symlink():
                symlinks.append(candidate)
            else:
                files.append(candidate)
    return files, symlinks


def decode_scalar(raw_value: str) -> str:
    value = raw_value.strip()
    if len(value) >= 2 and value[0] == value[-1] == '"':
        try:
            decoded = json.loads(value)
            return decoded if isinstance(decoded, str) else value
        except json.JSONDecodeError:
            return value
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def parse_frontmatter(text: str) -> tuple[dict[str, str], list[str], str]:
    """Parse the intentionally flat scalar schema used by this system."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, ["missing opening frontmatter delimiter"], text

    closing_index = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            closing_index = index
            break
    if closing_index is None:
        return {}, ["missing closing frontmatter delimiter"], ""

    metadata: dict[str, str] = {}
    errors: list[str] = []
    for line_number, line in enumerate(lines[1:closing_index], start=2):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if line[:1].isspace():
            errors.append(f"line {line_number}: nested YAML is not supported")
            continue
        if ":" not in line:
            errors.append(f"line {line_number}: expected 'key: value'")
            continue
        key, raw_value = line.split(":", 1)
        key = key.strip()
        if not KEY_RE.fullmatch(key):
            errors.append(f"line {line_number}: invalid property name '{key}'")
            continue
        if key in metadata:
            errors.append(f"line {line_number}: duplicate property '{key}'")
            continue
        value = raw_value.strip()
        if value.startswith(("[", "{", "|", ">", "&", "*")):
            errors.append(f"line {line_number}: only flat scalar values are supported")
        metadata[key] = decode_scalar(raw_value)

    body = "\n".join(lines[closing_index + 1 :])
    return metadata, errors, body


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def normalized_template_body(body: str) -> str:
    """Normalize the first H1 so an otherwise unfilled template is detectable."""
    lines = body.strip().splitlines()
    for index, line in enumerate(lines):
        if line.startswith("# "):
            lines[index] = "# <TITLE>"
            break
    return "\n".join(lines).strip()


def validate_metadata(path: Path, template: bool = False) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        return [f"cannot read UTF-8 Markdown: {error}"], warnings

    metadata, parse_errors, body = parse_frontmatter(text)
    errors.extend(parse_errors)
    if parse_errors:
        return errors, warnings

    note_type = metadata.get("type", "")
    if note_type not in KNOWN_TYPES:
        errors.append(f"unknown or blank note type '{note_type}'")
        return errors, warnings

    missing_keys = sorted(REQUIRED_KEYS[note_type] - metadata.keys())
    if missing_keys:
        errors.append(f"missing required properties: {', '.join(missing_keys)}")

    if metadata.get("specialization") != SPECIALIZATION:
        errors.append("specialization property does not match this learning area")

    if not template:
        for key in ("status", "created"):
            if not metadata.get(key):
                errors.append(f"property '{key}' must not be blank")
        created = metadata.get("created", "")
        if created and not DATE_RE.fullmatch(created):
            errors.append("created must use YYYY-MM-DD")
        if note_type == "course-note":
            for key in ("course", "module", "lesson"):
                if not metadata.get(key):
                    warnings.append(f"course-note property '{key}' is blank")

    confidence = metadata.get("confidence", "")
    if confidence:
        try:
            numeric_confidence = int(confidence)
            if not 1 <= numeric_confidence <= 5:
                raise ValueError
        except ValueError:
            errors.append("confidence must be an integer from 1 to 5")

    review_status = metadata.get("review_status", "")
    if review_status and review_status not in REVIEW_STATUSES:
        errors.append(
            "review_status must be one of: " + ", ".join(sorted(REVIEW_STATUSES))
        )

    if not template:
        body_without_comments = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL).strip()
        if not body_without_comments or body_without_comments in {"# Title", "# Untitled"}:
            errors.append("empty or placeholder-only note")
        template_name = TYPE_TO_TEMPLATE.get(note_type)
        template_path = ROOT / "Templates" / template_name if template_name else None
        if template_path and template_path.is_file():
            try:
                _, _, template_body = parse_frontmatter(
                    template_path.read_text(encoding="utf-8")
                )
                if normalized_template_body(body) == normalized_template_body(template_body):
                    errors.append("note still matches its unfilled template")
            except (OSError, UnicodeError):
                pass
    return errors, warnings


def vault_markdown_index() -> tuple[dict[str, list[Path]], dict[str, list[Path]]]:
    by_stem: dict[str, list[Path]] = defaultdict(list)
    by_name: dict[str, list[Path]] = defaultdict(list)
    for directory, directory_names, file_names in os.walk(VAULT_ROOT, followlinks=False):
        directory_names[:] = [
            name
            for name in directory_names
            if not name.startswith(".") and not (Path(directory) / name).is_symlink()
        ]
        for name in file_names:
            if not name.lower().endswith(".md"):
                continue
            path = Path(directory) / name
            by_stem[path.stem.casefold()].append(path)
            by_name[path.name.casefold()].append(path)
    return by_stem, by_name


def resolve_path_link(note: Path, target: str) -> list[Path]:
    raw_path = Path(target)
    if raw_path.is_absolute() or ".." in raw_path.parts:
        return []
    candidates = [note.parent / raw_path, ROOT / raw_path, VAULT_ROOT / raw_path]
    expanded: list[Path] = []
    for candidate in candidates:
        expanded.append(candidate)
        if not candidate.suffix:
            expanded.append(candidate.with_suffix(".md"))
    return sorted({candidate.resolve() for candidate in expanded if candidate.is_file()})


def validate_wikilinks(
    note: Path,
    text: str,
    by_stem: dict[str, list[Path]],
    by_name: dict[str, list[Path]],
) -> list[str]:
    errors: list[str] = []
    for match in WIKILINK_RE.finditer(text):
        raw_target = match.group(1).split("|", 1)[0].strip()
        if raw_target.startswith("#"):
            continue
        target = raw_target.split("#", 1)[0].strip()
        if not target:
            continue

        if "/" in target or "\\" in target:
            matches = resolve_path_link(note, target)
        else:
            target_path = Path(target)
            if target_path.suffix:
                matches = by_name.get(target_path.name.casefold(), [])
            else:
                matches = by_stem.get(target.casefold(), [])

        if not matches:
            errors.append(f"broken wikilink '[[{raw_target}]]'")
        elif len(matches) > 1:
            rendered_matches = ", ".join(
                path.relative_to(VAULT_ROOT).as_posix() for path in matches
            )
            errors.append(f"ambiguous wikilink '[[{raw_target}]]': {rendered_matches}")
    return errors


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Read-only validation of the Embedded Linux learning area."
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="List every validated Markdown file",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    errors: list[str] = []
    warnings: list[str] = []

    actual_top_level = {path.name for path in ROOT.iterdir()}
    for name in sorted(EXPECTED_TOP_LEVEL - actual_top_level):
        errors.append(f"missing expected top-level entry: {name}")
    for name in sorted(actual_top_level - EXPECTED_TOP_LEVEL):
        errors.append(f"unexpected top-level entry: {name}")

    all_files, symlinks = walk_files(ROOT)
    for path in symlinks:
        errors.append(f"symlink is not permitted: {relative(path)}")
    for path in all_files:
        if path.name.endswith(("~", ".tmp", ".swp", ".swo")):
            warnings.append(f"temporary file found: {relative(path)}")

    template_directory = ROOT / "Templates"
    actual_templates = {
        path.name for path in template_directory.glob("*.md") if path.is_file()
    }
    for name in sorted(EXPECTED_TEMPLATES.keys() - actual_templates):
        errors.append(f"missing template: Templates/{name}")
    for name in sorted(actual_templates - EXPECTED_TEMPLATES.keys()):
        warnings.append(f"unregistered template: Templates/{name}")

    by_stem, by_name = vault_markdown_index()
    content_notes = [
        path
        for path in all_files
        if path.suffix.lower() == ".md"
        and "Templates" not in path.relative_to(ROOT).parts
        and "_scripts" not in path.relative_to(ROOT).parts
    ]

    for path in sorted(content_notes):
        note_errors, note_warnings = validate_metadata(path)
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            text = ""
        note_errors.extend(validate_wikilinks(path, text, by_stem, by_name))
        errors.extend(f"{relative(path)}: {message}" for message in note_errors)
        warnings.extend(f"{relative(path)}: {message}" for message in note_warnings)
        if args.verbose and not note_errors:
            print(f"OK: {relative(path)}")

    for template_name, expected_type in sorted(EXPECTED_TEMPLATES.items()):
        path = template_directory / template_name
        if not path.is_file():
            continue
        template_errors, template_warnings = validate_metadata(path, template=True)
        metadata, _, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
        if metadata.get("type") != expected_type:
            template_errors.append(
                f"template type must be '{expected_type}', got '{metadata.get('type', '')}'"
            )
        errors.extend(f"Templates/{template_name}: {message}" for message in template_errors)
        warnings.extend(
            f"Templates/{template_name}: {message}" for message in template_warnings
        )

    for stem, paths in sorted(by_stem.items()):
        embedded_paths = [
            path
            for path in paths
            if ROOT in path.parents
            and "Templates" not in path.relative_to(ROOT).parts
            and "_scripts" not in path.relative_to(ROOT).parts
        ]
        if embedded_paths and len(paths) > 1:
            rendered_paths = ", ".join(
                path.relative_to(VAULT_ROOT).as_posix() for path in paths
            )
            warnings.append(f"duplicate Markdown basename '{stem}': {rendered_paths}")

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    print(
        f"Validated {len(content_notes)} content/framework notes and "
        f"{len(EXPECTED_TEMPLATES)} templates: "
        f"{len(errors)} error(s), {len(warnings)} warning(s)."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
