# Repository Guidelines

## Project Structure & Module Organization

This repository is an Obsidian vault for CU Boulder embedded-systems coursework. Content lives under `Specializations/`, grouped first by specialization and then by numbered course. Within a course, keep overview notes at the course root, focused topic notes in `concepts/`, images in `assets/`, supplied PDFs and archives in `resources/`, and coursework artifacts in `submissions/<assignment>/`. Obsidian configuration is stored in `.obsidian/`; avoid committing incidental workspace-layout changes unless they are intentional.

## Build, Test, and Development Commands

There is no repository-wide build system or dependency installation step. Open the repository root as an Obsidian vault to edit and preview notes. Useful checks from the root include:

- `rg --files -g '*.md'` lists all Markdown notes.
- `rg '\[\[[^]]+\]\]' Specializations` reviews Obsidian wikilinks.
- `gcc -Wall -Wextra -pthread 'Specializations/Real-Time Embedded Systems Specialization/1. Real-Time Embedded Systems Concepts and Practices/submissions/1/pthread.c' -o /tmp/pthread-demo` compiles the current C submission without adding build output to the vault.

## Coding Style & Naming Conventions

Use concise Markdown, ATX headings (`#`, `##`), fenced code blocks with a language tag, and blank lines around headings and lists. Name concept notes descriptively in Title Case, such as `Context Switch.md`; retain numeric prefixes for ordered overview and course files. Prefer Obsidian wikilinks for concepts (`[[Kernel Task]]`) and relative Markdown links for files or resources. No formatter is configured. For C, match the surrounding style, use meaningful identifiers, and do not introduce new compiler warnings with the flags above.

## Testing Guidelines

No automated test suite or coverage target exists. Preview changed notes in Obsidian and confirm headings, wikilinks, relative links, images, and code fences render correctly. Compile any modified C file and run it on a compatible Linux system when its behavior changes; note hardware-specific validation in the pull request.

## Commit & Pull Request Guidelines

Recent commits use short, imperative summaries, for example `Add beginner-friendly explanations to RTES concept notes`. Keep each commit focused on one course or concern. Pull requests should summarize the learning content changed, identify affected paths, cite newly added external resources, and link relevant issues. Include screenshots only when graph, image, or rendered-note presentation changes. Do not commit credentials, private device details, generated binaries, or unreviewed system logs.
