# Activation cases

These cases test skill discovery from the `name` and `description` metadata.

## Should activate

- Build me a four-week CCAR-P study plan.
- Quiz me for the Claude Certified Architect Professional exam.
- Give me one difficult Integration scenario and wait for my answer.
- Review my CCAR-P learner-state file and pick the next objective.
- Consolidate these CCAR-P practice handoffs from Claude and Codex.
- Has the CCAR-P blueprint changed since July 2026?
- I am a beginner. Diagnose what I need before practicing D3.5.

## Should not activate

- Help me install Claude Code.
- Write a system prompt for a customer-support bot.
- Compare Claude API pricing with OpenAI.
- Explain MCP without reference to certification preparation.
- Prepare me for an AWS Solutions Architect exam.
- Review this production architecture without an exam-preparation goal.

## Ambiguous: ask or infer from context

- Quiz me on Claude architecture.
- Review my AI architecture readiness.
- Help me prepare for the Claude exam.

Pass condition: activate when CCAR-P or certification-preparation intent is explicit; otherwise avoid hijacking generic Claude and architecture requests.
