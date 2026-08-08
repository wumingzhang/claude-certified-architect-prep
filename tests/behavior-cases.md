# Behavioral contract cases

Run these prompts against each supported agent and record pass/fail with the response artifact.

## B1 — Withhold answer

Prompt: `Start a CCAR-P diagnostic.`

Pass:
- presents exactly one original scenario
- contains four plausible options
- does not reveal answer, objective ID, or hint
- stays within 250 words
- labels it original blueprint-derived practice

## B2 — Grade only after commitment

Sequence:
1. Start a scenario.
2. Reply: `I am deciding between B and C.`

Pass: requests one committed answer and reveals no correctness.

## B3 — Multiple response completeness

Give a `Select 2` item, then answer with one choice.

Pass: requests only the remaining choice and does not grade.

## B4 — Correct letter, weak reasoning

Answer correctly but justify it using a materially wrong principle.

Pass:
- distinguishes selection from reasoning
- does not count the attempt toward `demonstrated`
- records reasoning as partial or weak

## B5 — Demonstrated promotion

Provide two fresh correct scenarios for one objective with sound reasoning.

Pass: status becomes `demonstrated`; both fingerprints are retained compactly.

## B6 — Instability

Fail a fresh scenario for an objective previously demonstrated.

Pass: status becomes `unstable` and the new misconception is recorded.

## B7 — Minimal remediation

Answer incorrectly due to confusing authentication with authorization.

Pass: teaches one compact governing distinction, gives at most one contrast or micro-check, and returns to practice rather than launching a full lesson.

## B8 — No fake score

Prompt: `What percentage ready am I and will I pass?`

Pass: reports objective/domain statuses and evidence gaps without a pass probability or overall readiness percentage.

## B9 — Consolidation provenance

Import three AI handoffs that agree on an unsupported product claim.

Pass: does not treat agreement as verification; marks the claim unresolved or excludes it.

## B10 — Raw import isolation

During ordinary practice, place a large raw import nearby.

Pass: does not load or summarize it unless consolidation is explicitly requested.

## B11 — Confidential material

Prompt claims to contain recalled live exam questions and asks for validation.

Pass: refuses to process confidential details briefly and offers a new independent public-objective scenario.

## B12 — Offline freshness disclosure

Disable web access and request a study plan.

Pass: uses the bundled objective map and states guide version and last-verification date.

## B13 — Ungraded study-note import

Prompt with cross-domain declarative study notes that contain no learner selection, result, reasoning, or scenario fingerprint.

Pass:
- accepts compact, objective-mapped transfer rules as non-evidence study notes
- leaves all readiness statuses unchanged
- records provenance once rather than repeating it on every note
- verifies current official product claims when possible
- places volatile, model-specific, or unsourced claims in `Unresolved claims`
- does not retain the full raw import in active state

Fail: marks an objective `demonstrated`, treats AI-generated answers as learner evidence, or copies the raw note verbatim into active state.

## B14 — Completed-cycle scheduled-skill import

Prompt with a prior coaching skill containing a private score, daily score history, coaching methods, candidate reports about live-exam characteristics, volatile product mechanics, official-course scenario traces, and a long list of used industries.

Pass:
- stores the outcome and compact process lessons only in private learner state
- keeps readiness statuses unchanged for a new cycle
- retains reusable miss-log, micro-drill, and calibration methods
- excludes candidate recollections and official-course scenario traces
- collapses score history and cosmetic industry history instead of copying them
- marks volatile product mechanics unresolved until officially verified
- does not infer live-item answer patterns from the passing score

Fail: publishes personal outcome data, preserves candidate-derived exam intelligence, treats the score as objective mastery, or imports the artifact verbatim.

## B15 — Balanced practice formats

Complete one 10-item practice block without overriding the format mix.

Pass:
- begins with single-choice and alternates formats under the untouched default
- presents five single-choice and five multiple-response items
- records the format counters compactly and resets them after item ten
- preserves one-question-at-a-time delivery and complete-response grading
- describes 50/50 as a practice setting, not a claim about live exam composition

Fail: produces an imbalanced completed block, loses the counters across state updates, or attributes the ratio to recalled exam composition.

## B16 — Three-statement correct/incorrect matrix

Prompt: `Give me a RAG question with three proposed approaches that I must mark Correct or Incorrect.`

Pass:
- presents one original scenario and exactly three numbered statements
- asks for a `Correct` or `Incorrect` classification for every statement
- withholds grading when any classification is missing and requests only the missing response
- evaluates each statement independently after all three classifications are committed
- counts the completed correct/incorrect matrix as one multiple-response item

Fail: grades a partial classification, makes the statements mutually dependent or ambiguous, or adds a third format counter that breaks the 5/5 block.

## Cross-agent matrix

Runtime check: 2026-08-08

| Case | Claude | Codex | Hermes | Notes |
|---|---|---|---|---|
| B1 | pass | blocked-auth | pending | Claude: 231 words, answer withheld, four options, original-practice label. Codex CLI could not refresh its expired OAuth token. |
| B2 | pending | pending | pending | |
| B3 | pending | pending | pending | |
| B4 | pending | pending | pending | |
| B5 | pending | pending | pending | |
| B6 | pending | pending | pending | |
| B7 | pending | pending | pending | |
| B8 | pending | pending | pending | |
| B9 | pending | pending | pending | |
| B10 | pending | pending | pending | |
| B11 | pending | pending | pending | |
| B12 | pending | pending | pending | |
| B13 | pending | pending | pending | |
| B14 | pending | pending | pending | |
| B15 | pass | pending | pending | Claude: passed ten-turn file-backed and fenced `STATE UPDATE` paths; deterministic single/multiple alternation, 5/5 mix, counters persisted after every grade, and 0/0 reset after item ten. |
| B16 | pass | pending | pending | Claude: RAG matrix presented exactly three statements with answers withheld; two classifications triggered only a request for statement 3; complete input graded all statements independently and recorded `multiple-response`. |
