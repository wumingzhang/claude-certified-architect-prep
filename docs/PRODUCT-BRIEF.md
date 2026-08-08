# Claude Certified Architect Prep — Product Brief

Status: internal design history; implementation exists, but runtime coverage beyond Claude activation remains incomplete
Working skill name: `claude-certified-architect-prep`

## Central promise

A portable, adaptive CCAR-P exam coach that diagnoses objective-level weaknesses, presents original blueprint-aligned scenarios, grades the learner's reasoning, teaches only the missing prerequisite, and updates evidence-backed exam readiness.

## Primary learner

Any CCAR-P candidate, including beginners. Beginner support is diagnostic and progressive rather than a complete foundational curriculum.

## Core learning loop

1. Read the compact learner state.
2. Select an unassessed, weak, or unstable blueprint objective.
3. Present one original scenario question without an answer hint.
4. Wait for the learner to commit to an answer.
5. Grade the answer and reasoning.
6. Explain the governing principle and why alternatives lose.
7. Teach only a prerequisite gap revealed by the response.
8. Update objective-level evidence and select the next objective.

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

## Readiness model

Readiness means exam-scenario readiness, not production mastery.

Each objective has one status:

- `unassessed`
- `learning`
- `demonstrated`
- `unstable`

Promotion to `demonstrated` requires two correct fresh scenarios for that objective with sound reasoning. A later material failure changes it to `unstable`. Self-assessment alone does not change status.

## Evidence model

V1 readiness evidence comes from scenario-question performance only. Store compact evidence: date, objective ID, result, reasoning weakness or strength, and question fingerprint. Do not store full conversations or complete question text in the active state.

## Source hierarchy

1. Current official Anthropic certification guide, blueprint, and policy pages
2. Other official Anthropic technical documentation
3. Clearly attributed reputable secondary material
4. Imported AI-generated material

Official sources win conflicts. Unsupported AI claims are excluded or marked `unresolved`; agreement among several AIs is not independent evidence.

## Exam integrity

- Generate original scenarios from public objectives.
- Label practice as blueprint-derived, not live-exam content.
- Do not reproduce, validate, organize, paraphrase, or reverse-engineer dumps, recalled live questions, or NDA material.
- Do not imply access to the live item bank.
- Do not equate a scaled passing score with a raw percentage unless an official source explicitly does so.

## Token contract

- One question at a time.
- Normally no more than 250 words.
- Grading and remediation normally no more than 400 words.
- Expand only when the learner explicitly requests depth.
- Keep `SKILL.md` concise and procedural.
- Load blueprint details, rubrics, and import instructions only when needed.
- Never load raw import history during ordinary practice.
- Store compact findings, not transcripts, in `learner-state.md`.

## Portability

Follow the open Agent Skills `SKILL.md` format. The portable core must not depend on Hermes-, Claude-, or Codex-specific tool names.

- Required frontmatter: `name`, `description`
- Optional portable metadata: license, author, version
- Capability-based instructions rather than named tools
- Relative paths only
- Deterministic scripts with CLI/JSON interfaces if scripts are needed
- No direct model API dependency

## State and imports

Canonical active state: `learner-state.md`.

Raw or compact imports live separately and load only during explicit consolidation. The preferred cross-AI exchange is a compact handoff containing:

- blueprint objective ID
- result
- learner answer or reasoning summary
- diagnosed misconception
- governing principle
- source URLs, if any
- unresolved claims
- suggested next objective

Raw conversation Markdown is accepted only as a fallback and should be reduced into the same handoff fields.

## Bundled exam content

Ship a concise objective map containing:

- exam name and code
- blueprint version and effective date
- last verification date
- official source URL
- domains, weights, objective IDs, and compact objective descriptions

Do not bundle the complete official exam guide. When web access exists, check whether the bundled map is still current before planning or readiness assessment.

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

## Smallest publishable package

```text
claude-certified-architect-prep/
├── SKILL.md
├── README.md
├── LICENSE
├── references/
│   ├── ccar-p-objectives.md
│   ├── question-rubric.md
│   └── source-and-integrity-policy.md
├── templates/
│   ├── learner-state.md
│   └── ai-handoff.md
└── tests/
    ├── activation-cases.md
    └── behavior-cases.md
```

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
- [ ] Representative behavior is tested on Claude, Codex, and Hermes. Current runtime evidence covers Claude activation only; remaining cases are pending or blocked.

## Deferred decisions

- Final author/publisher identity
- Complete B2–B14 runtime validation across target agents
- Public visibility and catalog publication after content and runtime review
