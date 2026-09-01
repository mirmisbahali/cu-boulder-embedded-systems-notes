---
type: procedure
specialization: Advanced Embedded Linux Development
status: active
created: 2026-08-21
---

# Embedded Linux Learning Workflow

## Learning Cycle

```text
Capture → Understand → Experiment → Connect → Recall → Apply
```

Notes remain in a stable, content-oriented location while their status and confidence change.

## 1. Capture the Source

Create a course source note in `01 Course Notes/<actual course>/<actual module>/`. Record what the source says accurately, preserve useful commands and diagrams, and list questions or concepts to extract. Captured material is not automatically understood knowledge.

## 2. Build Understanding

After studying, create a separate atomic concept note. Explain why the concept exists, how it works, how user space and the kernel see it, its failure modes, and its embedded-system relevance. Do not copy the lecture note into the concept note.

## 3. Test the Model

Use a lab note to record a question, hypothesis, setup, procedure, observation, explanation, and lesson. Preserve unexpected results instead of rewriting the hypothesis after the fact.

## 4. Connect Deliberately

Link only to existing notes. Use a path-qualified wikilink when a filename may also exist elsewhere in the vault. Add the note to the relevant MOC after it contains useful knowledge.

## 5. Practise Recall

Write questions that require explanation, prediction, debugging, or comparison. Mark notes containing cards with `review_status: due`, review them from [[Specializations/Advanced Embedded Linux Development Specialization/12 Assessments & Recall/Manual Review Queue|Manual Review Queue]], then update `last_reviewed`, `confidence`, and `review_status` manually.

## 6. Apply the Knowledge

Use exercises and projects to capture constraints, engineering decisions, testing, failures, performance, reliability, and lessons. Application should provide evidence for confidence—not course completion alone.

## Confidence Scale

1. **Exposed** — encountered the concept.
2. **Understand** — roughly understand it.
3. **Explain** — can explain it without notes.
4. **Apply** — can use it in an unfamiliar problem.
5. **Engineering Mastery** — can debug, design, and reason about trade-offs.

## Placement Rule

Course source notes always go in `01 Course Notes/`. Use `02`–`06` for cross-cutting knowledge and workflows. If a concept, procedure, or tool belongs specifically to kernel/drivers, Buildroot, Yocto, or networking/IPC, place it in `07`–`10`. Projects and assessments always remain in `11` and `12`. Give each note one canonical home and use MOCs for alternate navigation.

## Weekly Maintenance

1. Empty `Inbox/` by classifying each item or deleting only content you intentionally created and no longer need.
2. Extract concepts from studied source notes.
3. Review notes marked `due`.
4. Update MOCs with links to existing, useful notes.
5. Run the validator and progress report.
