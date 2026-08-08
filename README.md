# Claude Certified Architect Prep

A portable Agent Skill for adaptive preparation for the Claude Certified Architect – Professional exam (CCAR-P).

The skill diagnoses objective-level weaknesses, asks one original scenario at a time, grades reasoning, remediates only the revealed gap, and maintains compact exam-readiness evidence. It also consolidates compact practice handoffs from different AI assistants without loading full conversation history during normal practice.

## Status and disclaimer

Version 0.1.10 — experimental. Blueprint: CCAR-P v1.0; effective July 2026; last verified 2026-08-07.

Runtime evidence is derived from the [cross-agent matrix](tests/behavior-cases.md):

| Runtime coverage | Passed | Blocked | Not run | Total |
|---|---:|---:|---:|---:|
| Cross-agent matrix | 3 | 1 | 44 | 48 |

> **Unofficial and independent.** This community project is not affiliated with, endorsed by, sponsored by, authorized by, or approved by Anthropic PBC. It is not part of the Claude Certification Program or Anthropic Academy. Certification and product names are used only to identify the subject of independent study assistance. No Anthropic logos, badges, certification artwork, or trade dress are used or licensed.
>
> The project contains no live, recalled, leaked, or copied exam items and makes no pass guarantee. See [`NOTICE.md`](NOTICE.md) for third-party rights, license boundaries, exam-integrity terms, and removal requests.

## Why it stays small

- `SKILL.md` contains the workflow, not a course or question bank.
- Detailed references load only when required.
- Practice uses one question at a time.
- Active learner state stores compact evidence, not transcripts.
- Raw AI exports load only during explicit consolidation.
- Default response limits are 250 words for questions and 400 words for grading.

## Package

```text
SKILL.md                         Portable core
references/ccar-p-objectives.md Concise dated blueprint map
references/question-rubric.md   Scenario and grading quality
references/source-and-integrity-policy.md

templates/learner-state.md      Canonical compact progress state
templates/ai-handoff.md         Cross-AI exchange format

tests/activation-cases.md
tests/behavior-cases.md
```

## Install

The canonical package is the complete repository directory.

- Claude Code project scope: copy or link it under `.claude/skills/claude-certified-architect-prep/`.
- Codex project scope: copy or link it under `.agents/skills/claude-certified-architect-prep/`.
- Hermes user scope: copy it under `~/.hermes/skills/productivity/claude-certified-architect-prep/`, or install the published repository with the Hermes skills installer.
- Other clients: use any Agent Skills-compatible location, or provide `SKILL.md` explicitly and make its relative references available.

Client discovery paths can change; consult the current client documentation when packaging a release.

## How to use

Optionally copy the learner-state template into your study workspace so progress survives across sessions:

```bash
cp templates/learner-state.md learner-state.md
```

Use the skill name in natural language; clients that support explicit skill commands may use their native invocation syntax instead.

### Start with a diagnostic

```text
Use claude-certified-architect-prep. Start my diagnostic and ask one question at a time.
```

### Run a quiz

```text
Use claude-certified-architect-prep. Run a 10-item quiz using the default format mix. Ask one question at a time and wait for my answer before grading.
```

### Learn a topic before practicing

```text
Use claude-certified-architect-prep. Help me learn the topic RAG for CCAR-P. Give me a compact explanation, then test me with one original scenario at a time.
```

Replace `RAG` with another topic or public objective, such as tool design, context engineering, evaluation, security, cost, or stakeholder discovery.

### Focus on a weak area

```text
Use claude-certified-architect-prep. Focus today on my weakest context-engineering objectives. Teach only the gaps revealed by my answers.
```

### Try a correct/incorrect matrix

```text
Use claude-certified-architect-prep. Give me a RAG question with three proposed approaches. I will mark each one Correct or Incorrect.
```

### Review readiness

```text
Use claude-certified-architect-prep. Review my readiness by domain, identify unstable or weak objectives, and recommend the next three objectives. Do not give me a pass probability.
```

### Consolidate notes from another AI

```text
Use claude-certified-architect-prep. Consolidate the attached study notes as non-evidence unless they contain a complete gradable learner attempt. Flag unsupported or volatile claims.
```

### Move practice between assistants with a handoff

At the end of a session, ask:

```text
Export this session using templates/ai-handoff.md.
```

Place or paste that handoff into the next workspace and ask:

```text
Use claude-certified-architect-prep. Consolidate this handoff, preserve its provenance, and continue with the next question.
```

### Stop cleanly

```text
Stop. Give me only the next objective and a compact status summary.
```

## Integrity

Use only official public sources, independently written practice scenarios, and clearly attributed third-party material. Do not submit recalled or purported live exam questions. See `references/source-and-integrity-policy.md`.

## Testing

Run the activation and behavioral cases against every target agent. Do not claim compatibility from file-format validation alone; the interaction contract must also pass.

## Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening an issue or pull request.

Useful contributions include:

- corrections tied to current official sources
- better activation tests
- stronger original-scenario rubrics
- cross-agent behavior results
- token-footprint reductions that preserve behavior

Do not contribute exam dumps, recalled questions, unsupported scoring claims, or copied proprietary course material.

## License

MIT applies only to original project material. It does not license Anthropic names, marks, certification materials, linked content, or other third-party rights. See [`NOTICE.md`](NOTICE.md).
