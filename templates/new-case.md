# New case authoring worksheet

Use `docs/CASE-STANDARD.md` as the acceptance checklist. This file is a worksheet,
not a published case. Build the five required files in a new `cases/<slug>/` directory.

## Metadata

id / title / version / difficulty / estimated_minutes / decision_date /
evidence_cutoff / learning_objectives / tags

## Learner brief

1. Public context, explicitly fictional role, decision rights, and decision.
2. Objective, customer segments, constraints, and alternatives including a baseline.
3. Exhibit 1: source-backed facts, cited at point of use.
4. Exhibit 2: a quantitative model with denominators and labeled exercise inputs.
5. Exhibit 3: a staged challenge after the provisional choice.
6. Missing evidence, prompts, final deliverable, and extension questions.

## Facilitator notes

Learning goals; timed plan; calculations; at least two defensible recommendations;
common mistakes; challenge branches; rubric anchors; optional later history kept
separate from the decision-time exercise.

## Source record for every source

```json
{
  "id": "XX-01",
  "title": "Exact source title",
  "publisher": "Publisher",
  "url": "https://example.com/source",
  "published": "2020-01-01",
  "accessed": "2026-09-17",
  "locator": "Section, table, page, or heading",
  "supports": ["Precisely bounded fact supported here"],
  "limitations": "Bias, scope, missing denominator, later edits, or uncertainty",
  "phase": "decision"
}
```

For outcome sources, set `phase` to `outcome`; the build excludes them from learner
source notes. Decision-phase source publication dates must be known and no later
than the evidence cutoff. Mirror source records in readable `sources.md`.
