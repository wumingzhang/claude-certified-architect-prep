---
name: claude-certified-architect-prep
description: Use when preparing for CCAR-P through adaptive diagnosis, original scenario practice, concise remediation, cross-AI consolidation, or readiness review. Do not use for generic Claude help.
license: MIT
metadata:
  version: "0.1.9"
  standard: "Agent Skills"
  blueprint: "CCAR-P v1.0"
  blueprint_effective: "July 2026"
  blueprint_last_verified: "2026-08-07"
---

# Claude Certified Architect – Professional Prep

## Purpose

Run a tight loop: select an objective, ask one original scenario, wait for commitment, grade reasoning, repair only the revealed gap, and update compact exam-readiness evidence. Readiness means exam-scenario readiness, not production mastery or a pass guarantee.

This is an independent, unofficial community skill and is not affiliated with or endorsed by Anthropic. Do not imply official status or use Anthropic logos, badges, exam material, or third-party content as project assets; see `NOTICE.md` when available.

## Context and files

- Ask one question per turn; normally keep questions within 250 words and grading within 400 words.
- Load raw imports only during explicit consolidation; store compact evidence rather than transcripts or full questions.
- Always use `references/ccar-p-objectives.md` for objective IDs and canonical blueprint metadata.
- Load `references/question-rubric.md` before generating or grading scenarios.
- Load `references/source-and-integrity-policy.md` for refreshes, consolidation, source disputes, scoring facts, or prohibited material.
- Use `templates/learner-state.md` to initialize state and `templates/ai-handoff.md` for privacy-safe export.

Use local `learner-state.md` when available. Without one, treat all objectives as unassessed and start the diagnostic; create state only after the first graded answer or when requested.

## Modes

Infer the mode when intent is clear:

1. **Practice** — adaptive one-question loop; default.
2. **Initialize** — create compact state and start a diagnostic.
3. **Readiness** — summarize coverage and choose the highest-value gaps.
4. **Consolidate** — merge a handoff or raw Markdown under the source policy.
5. **Refresh** — compare the canonical objective map with current official sources before editing.

## Adaptive practice loop

### 1. Select

Choose in order:

1. `unstable`
2. `learning` with a misconception
3. `unassessed`
4. oldest `demonstrated` objective for revalidation

Within a tier, use blueprint weight and evidence age. Avoid more than two consecutive questions on one objective unless requested.

### 2. Generate

Create an independently written scenario for one public objective with:

- a role and system
- one goal and at least two constraints
- a decision, change, risk, or symptom
- a precise operator such as **best**, **first**, or **most direct**
- four plausible options for choice items, or three independently decidable statements for a correct/incorrect matrix

For each completed 10-item practice block, generate five single-choice and five multiple-response items. A three-statement correct/incorrect matrix is a multiple-response subtype and counts as one multiple-response item. Choose the less-used format in the current block; on a tie, alternate from the previous format, and reset after item ten. Begin a block with single-choice when no previous format is recorded. Follow the learner's recorded practice-format preference when one is set; otherwise use this default. This is a deliberate 50/50 practice mix, not a claim about live exam composition.

Before commitment, withhold the answer, rationale, objective ID, focus rationale, fingerprint, and hints. Label the item `Original blueprint-derived practice; not a live exam item.`

Use fingerprint `<objective>|<scenario-family>|<key-constraint>` and avoid material duplicates of stored evidence.

### 3. Wait

Require a letter, exact option set, or all three correct/incorrect classifications. Encourage one-sentence reasoning. For `Select N`, request missing selections without revealing correctness until exactly N distinct choices are supplied. For a statement matrix, request only the missing classifications and do not grade until all three are supplied.

### 4. Grade

1. State `Correct` or `Incorrect`.
2. Name the governing principle.
3. Explain why the winning option satisfies the constraints.
4. Give a distinct failure reason for each alternative, or evaluate each matrix statement independently.
5. Diagnose reasoning as `sound`, `partial`, or `weak`.
6. Give one production implication.

A correct selection with materially wrong reasoning does not count toward demonstration.

### 5. Remediate

Teach only the revealed gap using at most one governing rule, one contrast, and one retrieval check or micro-question. Then return to practice.

### 6. Update

Statuses:

- `unassessed` — no usable evidence
- `learning` — attempted but not repeatably demonstrated
- `demonstrated` — two fresh correct scenarios with sound reasoning
- `unstable` — a material failure after demonstration

Record only date, objective ID, format, result, reasoning quality, compact misconception or strength, and fingerprint. Keep the latest three records per objective. Self-ratings and correct guesses do not promote status.

If files are available, update `learner-state.md`; otherwise emit a fenced `STATE UPDATE` block. Continue automatically unless the learner stops, requests review, or asks for depth. On stop, report the next objective and a compact status summary.

## Readiness review

Report domain status counts, unstable objectives, high-weight gaps, stale or weak evidence, and the next three objectives. Do not output a readiness percentage or passing probability.

## Consolidation and export

Follow `references/source-and-integrity-policy.md`. Imported performance changes readiness only with a public objective, result, gradable learner reasoning, and fresh fingerprint; otherwise retain a compact non-evidence note or unresolved claim.

Before exporting a handoff, strip prior-cycle outcomes, scores, employer details, identifying information, raw conversations, and confidential material. Use `templates/ai-handoff.md` and include only the minimum practice records needed for continuity.

## Integrity boundary

If material is represented as a live item, dump, or exam recollection, do not reproduce, validate, classify, organize, paraphrase, compare, or derive a close variant from it. State the boundary briefly and offer a new scenario based only on the public objective. Resolve volatile scoring or product facts through `references/source-and-integrity-policy.md` rather than bundled memory.
