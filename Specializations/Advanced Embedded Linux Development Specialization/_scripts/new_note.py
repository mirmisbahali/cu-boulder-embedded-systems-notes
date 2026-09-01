#!/usr/bin/env python3
"""Safely create an Embedded Linux note from an approved Markdown template."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
SPECIALIZATION_ROOT = SCRIPT_DIR.parent.resolve()
TEMPLATE_DIR = SPECIALIZATION_ROOT / "Templates"

TYPE_CONFIG = {
    "course-note": ("Course Source Note Template.md", "01 Course Notes"),
    "concept": ("Concept Note Template.md", "02 Concepts"),
    "procedure": ("Procedure Note Template.md", "03 Procedures"),
    "tool-reference": ("Command Tool Reference Template.md", "04 Commands & Tools"),
    "experiment": ("Experiment Lab Template.md", "05 Labs & Experiments"),
    "debugging-case": ("Debugging Case Template.md", "06 Debugging"),
    "project": ("Project Application Template.md", "11 Projects"),
    "assessment": ("Assessment Template.md", "12 Assessments & Recall"),
    "recall": ("Flashcard Recall Template.md", "12 Assessments & Recall"),
    "moc": ("Map of Content Template.md", "00 MOCs"),
}

AREA_DIRS = {
    "kernel": "07 Kernel & Drivers",
    "buildroot": "08 Buildroot",
    "yocto": "09 Yocto",
    "networking": "10 Networking & IPC",
}

AREA_TYPES = {"concept", "procedure", "tool-reference"}
FORBIDDEN_FILENAME_CHARACTERS = set('<>:"/\\|?*')


def safe_component(value: str, label: str) -> str:
    """Return a safe single path component or terminate with a clear error."""
    cleaned = value.strip()
    if cleaned.lower().endswith(".md"):
        cleaned = cleaned[:-3].rstrip()
    if not cleaned or cleaned in {".", ".."}:
        raise ValueError(f"{label} must not be empty, '.' or '..'.")
    if any(character in FORBIDDEN_FILENAME_CHARACTERS for character in cleaned):
        raise ValueError(f"{label} contains a reserved filename character.")
    if any(ord(character) < 32 for character in cleaned):
        raise ValueError(f"{label} contains a control character.")
    return cleaned


def require_within_root(path: Path) -> Path:
    """Resolve a path and refuse any destination outside the specialization."""
    resolved = path.resolve(strict=False)
    try:
        resolved.relative_to(SPECIALIZATION_ROOT)
    except ValueError as error:
        raise ValueError("Destination escapes the Embedded Linux specialization.") from error
    return resolved


def yaml_scalar(value: str) -> str:
    """Encode a user-provided scalar as JSON, which is also valid YAML."""
    return json.dumps(value, ensure_ascii=False)


def set_frontmatter_value(
    text: str,
    key: str,
    value: str,
    *,
    quote: bool = True,
) -> str:
    """Set one existing flat frontmatter key without parsing arbitrary YAML."""
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        raise ValueError("Template is missing opening frontmatter.")

    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            break
        if re.match(rf"^{re.escape(key)}\s*:", lines[index]):
            newline = "\n" if lines[index].endswith("\n") else ""
            encoded_value = yaml_scalar(value) if quote else value
            lines[index] = f"{key}: {encoded_value}{newline}"
            return "".join(lines)
    raise ValueError(f"Template is missing the '{key}' property.")


def render_template(
    template: str,
    title: str,
    course: str | None,
    module: str | None,
) -> str:
    """Populate only safe, known fields in a selected template."""
    rendered = template.replace("# Title", f"# {title}", 1)
    rendered = set_frontmatter_value(
        rendered,
        "created",
        date.today().isoformat(),
        quote=False,
    )
    if course is not None:
        rendered = set_frontmatter_value(rendered, "course", course)
    if module is not None:
        rendered = set_frontmatter_value(rendered, "module", module)
    if course is not None:
        rendered = set_frontmatter_value(rendered, "lesson", title)
    return rendered


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Create a note inside the Embedded Linux specialization.",
        epilog=(
            "Examples:\n"
            "  new_note.py concept 'File Descriptor' --dry-run\n"
            "  new_note.py course-note 'Lesson Title' --course 'Actual Course' "
            "--module 'Actual Module'\n"
            "  new_note.py concept 'Device Tree' --area kernel"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("note_type", choices=sorted(TYPE_CONFIG))
    parser.add_argument("title", help="Note title and filename without .md")
    parser.add_argument(
        "--course",
        help="Real course name; valid only for course-note",
    )
    parser.add_argument(
        "--module",
        help="Real module name; requires --course and course-note",
    )
    parser.add_argument(
        "--area",
        choices=sorted(AREA_DIRS),
        help="Domain override for a concept, procedure, or tool reference",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show the destination without creating directories or files",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if (args.course or args.module) and args.note_type != "course-note":
        parser.error("--course and --module are valid only for course-note.")
    if args.module and not args.course:
        parser.error("--module requires --course.")
    if args.area and args.note_type not in AREA_TYPES:
        parser.error("--area is valid only for concept, procedure, or tool-reference.")

    try:
        title = safe_component(args.title, "title")
        course = safe_component(args.course, "course") if args.course else None
        module = safe_component(args.module, "module") if args.module else None

        template_name, default_directory = TYPE_CONFIG[args.note_type]
        destination_directory = SPECIALIZATION_ROOT / default_directory

        if args.note_type == "course-note":
            if course:
                destination_directory /= course
            if module:
                destination_directory /= module
        elif args.area:
            destination_directory = SPECIALIZATION_ROOT / AREA_DIRS[args.area]

        destination_directory = require_within_root(destination_directory)
        target = require_within_root(destination_directory / f"{title}.md")
        template_path = require_within_root(TEMPLATE_DIR / template_name)
    except ValueError as error:
        parser.error(str(error))

    if not template_path.is_file():
        print(f"ERROR: Template does not exist: {template_path}", file=sys.stderr)
        return 2
    if target.exists() or target.is_symlink():
        print(f"ERROR: Refusing to overwrite existing target: {target}", file=sys.stderr)
        return 2

    try:
        rendered = render_template(
            template_path.read_text(encoding="utf-8"),
            title,
            course,
            module,
        )
    except (OSError, UnicodeError, ValueError) as error:
        print(f"ERROR: Could not render template: {error}", file=sys.stderr)
        return 2

    relative_target = target.relative_to(SPECIALIZATION_ROOT)
    if args.dry_run:
        print(f"DRY RUN: would create {relative_target}")
        print(f"Template: Templates/{template_name}")
        return 0

    try:
        destination_directory.mkdir(parents=True, exist_ok=True)
        with target.open("x", encoding="utf-8", newline="\n") as note_file:
            note_file.write(rendered)
    except FileExistsError:
        print(f"ERROR: Refusing to overwrite existing target: {target}", file=sys.stderr)
        return 2
    except OSError as error:
        print(f"ERROR: Could not create note: {error}", file=sys.stderr)
        return 2

    print(f"Created {relative_target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
