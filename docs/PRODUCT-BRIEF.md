# Claude Certified Architect Prep — Product Brief

Status: internal design history, trimmed to non-duplicating intent. Implementation details live in `SKILL.md` and `references/`; runtime coverage beyond Claude activation remains incomplete.
Working skill name: `claude-certified-architect-prep`

## Central promise

A portable, adaptive CCAR-P exam coach that diagnoses objective-level weaknesses, presents original blueprint-aligned scenarios, grades the learner's reasoning, teaches only the missing prerequisite, and updates evidence-backed exam readiness.

## Where the implementation is specified

This brief records design intent only. The implementation is specified in:

- [SKILL.md](../SKILL.md) — practice loop, readiness statuses, evidence model, context budget
- [references/ccar-p-objectives.md](../references/ccar-p-objectives.md) — canonical blueprint metadata and objective map
- [references/question-rubric.md](../references/question-rubric.md) — scenario construction and grading
- [references/source-and-integrity-policy.md](../references/source-and-integrity-policy.md) — source hierarchy, consolidation, exam integrity
- [README.md](../README.md) — package layout, install, runtime coverage

Where this brief and those files disagree, those files are correct.

## Primary learner

Any CCAR-P candidate, including beginners. Beginner support is diagnostic and progressive rather than a complete foundational curriculum.

## V1 scope

- Initial diagnostic
- One-question-at-a-time adaptive practice
- Concise grading and remediation
- Objective-level readiness tracking
- Portable `learner-state.md`
- Compact cross-AI handoff Markdown template
- Explicit consolidation mode for imported handoffs
- Raw Markdown import as a fallback
- Concise, versioned CCAR-P objective map
- Live official-source verification when web access exists

## Portability

Follow the open Agent Skills `SKILL.md` format. The portable core must not depend on Hermes-, Claude-, or Codex-specific tool names.

- Required frontmatter: `name`, `description`
- Optional portable metadata: license, author, version
- Capability-based instructions rather than named tools
- Relative paths only
- Deterministic scripts with CLI/JSON interfaces if scripts are needed
- No direct model API dependency

## Explicit non-goals for V1

- Full beginner AI/cloud architecture curriculum
- Large static question bank
- Reproduction of official or recalled exam questions
- Guaranteed-pass claims
- Raw-to-scaled score simulation
- Learning-management system
- Hosted user accounts or analytics
- Production-skill certification
- Platform-specific automation in the portable core

## Acceptance criteria

- The skill activates for CCAR-P preparation and not generic Claude usage.
- It asks exactly one scenario question and withholds the answer until the learner commits.
- It grades the selected option and reasoning, then explains distinct distractor failures.
- It stays within the default response budgets.
- It updates only compact objective-level state.
- It never loads raw imports during ordinary practice.
- It resolves imported claims according to the source hierarchy.
- It works from the bundled objective map without web access and reports its date.
- It verifies blueprint freshness when web access exists.
- It refuses live-item, dump, and NDA material.
- [ ] Representative behavior is tested on Claude, Codex, and Hermes. See the cross-agent matrix in [tests/behavior-cases.md](../tests/behavior-cases.md) for current runtime coverage.

## Deferred decisions

- Final author/publisher identity
- Complete B2–B14 runtime validation across target agents
- Public visibility and catalog publication after content and runtime review
