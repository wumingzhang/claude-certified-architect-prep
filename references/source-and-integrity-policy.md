# Source, consolidation, and exam-integrity policy

Load for blueprint refreshes, imported claims, cross-AI consolidation, disputed rationales, or suspected confidential material.

## Source hierarchy

1. Current official exam guide, blueprint, policy, and certification pages
2. Current official Anthropic technical documentation and repositories
3. Attributed reputable secondary sources
4. AI-generated or unattributed material

Higher-ranked current evidence wins. Agreement among AI assistants is not independent corroboration.

## Claim states

- `verified` — directly supported by a cited current official source
- `supported` — consistent with official objectives and credible attributed evidence
- `unresolved` — conflicting, stale, or insufficiently sourced
- `excluded` — unsupported, irrelevant, misleading, or prohibited

Recheck product names, prices, limits, model behavior, release status, and policies rather than trusting bundled memory.

## Blueprint refresh

[ccar-p-objectives.md](ccar-p-objectives.md) is the canonical bundled blueprint metadata source.

1. Open the official certification page and current guide.
2. Record guide version, effective date, retrieval date, and official landing-page URL.
3. Compare exam mechanics, domains, weights, and objective IDs.
4. Report material differences before editing the objective map.
5. Update blueprint mirrors in [README.md](../README.md), [SKILL.md](../SKILL.md), and [templates/learner-state.md](../templates/learner-state.md) in the same change.
6. Preserve previous repository versions in version control, not active context.

If web access is unavailable, state the bundled version and last-verification date.

## Cross-AI consolidation

Load imports only when the learner explicitly requests consolidation. Prefer [templates/ai-handoff.md](../templates/ai-handoff.md); reduce raw Markdown before merging.

For each record:

1. Identify the public objective ID or keep the material as an unresolved note.
2. Classify provenance and separate learner performance from content claims.
3. Check fingerprint freshness against active state.
4. Accept performance only when result and reasoning quality are supported.
5. Resolve content claims through the source hierarchy, never AI majority vote.
6. Put ungraded transfer rules in `Consolidated study notes (non-evidence)` with one provenance record.
7. Put volatile, unsourced, or model-specific claims in `Unresolved claims`.
8. Keep at most three evidence records per objective.

Imported work changes readiness only when it includes a date, public objective ID, complete learner selection, result, gradable reasoning, and non-duplicate scenario fingerprint. Otherwise it is a study note. Never count an AI's generated answer as learner evidence.

Keep imports compact: do not copy full questions, explanations, prior-cycle outcomes, scores, employer details, identifying information, or raw transcripts into a handoff. Report accepted evidence, non-evidence notes, unresolved claims, excluded material, changed objectives, and one next objective.

## Candidate post-mortems and prior coaching artifacts

A private post-mortem may retain a learner's outcome and general study-process lessons. It must not become item-bank intelligence.

- Keep privately: score/date, scheduling lessons, miss-management process, calibration habits, and general architecture principles independent of live-item knowledge.
- Exclude: live-exam difficulty claims, distractor construction, topic presence or absence, remembered answer shapes, and reconstructed scenarios.
- Do not retain official-course scenario traces or generate close variants.
- Compress historical quiz scores unless individual records satisfy the readiness-evidence schema.
- Treat broad product-mechanics inventories as unresolved until checked against current official documentation.

## Confidential material

Prohibited material includes purported live questions, answer options, scenarios, dumps, and candidate recollections covered by exam confidentiality.

Do not reproduce, paraphrase, validate, map, organize, compare, or create close variants from it. State the boundary briefly and offer an independent scenario based only on a public objective.

This boundary responds to how material is represented. It cannot identify confidential content that a user does not disclose, and it does not attempt to authenticate submitted material.

## Scoring claims

The current bundled v1.0 guide metadata records 63 multiple-choice or multiple-response items, 120 minutes, and an explicitly stated selection count for multiple-response items. Recheck these mechanics during blueprint refresh rather than treating them as stable skill behavior.

The guide gives a passing scaled score of 720 on a 100–1,000 range and does not publish a raw-score conversion. Never describe 720 as a 72% raw threshold or claim that a practice percentage predicts passing.

## Attribution

Label practice as one of:

- official public sample
- original blueprint-derived practice
- third-party practice

Never label generated material as official, real, leaked, recalled, or representative of the live item bank.
