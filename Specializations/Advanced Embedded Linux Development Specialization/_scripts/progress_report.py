#!/usr/bin/env python3
"""Produce a read-only summary of Embedded Linux learning-note metadata."""

from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent.resolve()
FRAMEWORK_FILES = {
    "0. Specialization Overview.md",
    "Learning Workflow.md",
    "12 Assessments & Recall/Manual Review Queue.md",
}


def iter_notes() -> list[Path]:
    notes: list[Path] = []
    for directory, directory_names, file_names in os.walk(ROOT, followlinks=False):
        directory_path = Path(directory)
        directory_names[:] = [
            name
            for name in directory_names
            if name not in {"Templates", "_scripts"}
            and not (directory_path / name).is_symlink()
        ]
        for name in file_names:
            path = directory_path / name
            if name.lower().endswith(".md") and not path.is_symlink():
                notes.append(path)
    return sorted(notes)


def parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    metadata: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" not in line or line[:1].isspace():
            continue
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip().strip('"').strip("'")
    return metadata


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Summarize Embedded Linux note metadata without modifying files."
    )
    parser.add_argument(
        "--include-framework",
        action="store_true",
        help="Include MOCs, the workflow, and the manual review queue",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON",
    )
    return parser


def counter_dict(counter: Counter[str]) -> dict[str, int]:
    return dict(sorted(counter.items()))


def main() -> int:
    args = build_parser().parse_args()
    records: list[dict[str, str]] = []

    for path in iter_notes():
        relative_path = path.relative_to(ROOT).as_posix()
        try:
            metadata = parse_frontmatter(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as error:
            print(f"WARNING: cannot read {relative_path}: {error}")
            continue

        is_framework = relative_path in FRAMEWORK_FILES or metadata.get("type") == "moc"
        if is_framework and not args.include_framework:
            continue
        metadata["_path"] = relative_path
        records.append(metadata)

    note_types = Counter(record.get("type") or "(missing)" for record in records)
    statuses = Counter(record.get("status") or "(missing)" for record in records)
    confidence = Counter(
        record["confidence"] for record in records if record.get("confidence")
    )
    courses = Counter(record["course"] for record in records if record.get("course"))
    modules = Counter(record["module"] for record in records if record.get("module"))

    report = {
        "notes": len(records),
        "by_type": counter_dict(note_types),
        "by_status": counter_dict(statuses),
        "by_confidence": counter_dict(confidence),
        "by_course": counter_dict(courses),
        "by_module": counter_dict(modules),
    }

    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0

    print(f"Learning notes: {report['notes']}")
    for heading, key in (
        ("By type", "by_type"),
        ("By status", "by_status"),
        ("By confidence", "by_confidence"),
        ("By course", "by_course"),
        ("By module", "by_module"),
    ):
        print(f"\n{heading}:")
        values = report[key]
        if not values:
            print("  (none)")
        else:
            for name, count in values.items():
                print(f"  {name}: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
