# Embedded Linux Helper Scripts

These scripts use only the Python standard library and operate from the specialization root derived from their own location. Run them with Python 3; they do not require installation.

## Create a Note

Preview a new concept note:

```bash
python3 _scripts/new_note.py concept "File Descriptor" --dry-run
```

Create it after reviewing the destination:

```bash
python3 _scripts/new_note.py concept "File Descriptor"
```

Use `--course` and `--module` only with real course information. Use `--area` for domain-specific concepts, procedures, or tools. The creator rejects unsafe path components and existing targets.

## Validate the Learning Area

```bash
python3 _scripts/validate_vault.py
```

Validation is read-only. It checks the flat frontmatter schema used by these templates, required properties, local wikilinks, duplicate Markdown basenames, empty notes, symlinks, and unexpected top-level entries. It reports problems but never repairs them.

## Review Flashcards

```bash
python3 _scripts/review_flashcards.py --status due --questions
```

The helper is read-only and does not implement spaced repetition. Update review properties manually in Obsidian.

## Report Progress

```bash
python3 _scripts/progress_report.py
```

The report groups notes by type, status, confidence, course, and module without changing any note.

Use `python3 <script> --help` for all options.
