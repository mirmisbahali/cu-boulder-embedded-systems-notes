#!/usr/bin/env python3
"""List Embedded Linux flashcards for manual review without modifying notes."""

from __future__ import annotations

import argparse
import os
import re
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent.resolve()
REVIEW_STATUSES = ("new", "due", "reviewed", "paused", "all")
QUESTION_RE = re.compile(r"^### Q:\s*(.+?)\s*$")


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


def flashcard_questions(text: str) -> list[str]:
    """Return questions only from sections explicitly named 'Flashcards'."""
    questions: list[str] = []
    in_flashcard_section = False
    for line in text.splitlines():
        if line.startswith("## "):
            in_flashcard_section = line.strip() == "## Flashcards"
            continue
        if not in_flashcard_section:
            continue
        match = QUESTION_RE.fullmatch(line)
        if match:
            questions.append(match.group(1))
    return questions


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Read-only listing of native Markdown flashcards. This is not a "
            "spaced-repetition scheduler."
        )
    )
    parser.add_argument(
        "--status",
        choices=REVIEW_STATUSES,
        default="due",
        help="Review status to list (default: due)",
    )
    parser.add_argument(
        "--questions",
        action="store_true",
        help="Print question text without answers",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    matched_notes = 0
    matched_questions = 0

    for path in iter_notes():
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            print(f"WARNING: cannot read {path.relative_to(ROOT)}: {error}")
            continue

        questions = flashcard_questions(text)
        if not questions:
            continue
        metadata = parse_frontmatter(text)
        review_status = metadata.get("review_status", "")
        if args.status != "all" and review_status != args.status:
            continue

        matched_notes += 1
        matched_questions += len(questions)
        relative_path = path.relative_to(ROOT).as_posix()
        confidence = metadata.get("confidence", "") or "unset"
        last_reviewed = metadata.get("last_reviewed", "") or "never"
        print(
            f"{relative_path} | status={review_status or 'unset'} | "
            f"confidence={confidence} | last_reviewed={last_reviewed} | "
            f"cards={len(questions)}"
        )
        if args.questions:
            for index, question in enumerate(questions, start=1):
                print(f"  {index}. {question}")

    if matched_notes == 0:
        print(f"No flashcard notes found with review_status={args.status}.")
    else:
        print(f"Found {matched_questions} card(s) in {matched_notes} note(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
