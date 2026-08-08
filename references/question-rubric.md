# Scenario and grading rubric

Load this reference only when generating or grading practice.

## Construction checklist

A valid original scenario has:

- exactly one public objective ID
- a role and system
- one primary goal
- at least two constraints
- a meaningful change, risk, symptom, or trade-off
- a precise operator: best, first, most direct, select N, or equivalent
- four plausible options, or exactly three independently decidable statements for a correct/incorrect matrix
- one defensible answer or explicitly complete answer set
- a distinct failure reason for every distractor
- no claim or imitation of live-item knowledge

Avoid trivia and product-detail recall unless the objective genuinely requires it. Prefer architecture judgment under constraints.

## Scenario families

Rotate among:

- best design under constraints
- first diagnostic boundary
- most direct risk reduction
- best evaluation evidence
- best cost–latency–quality trade-off
- best stakeholder discovery question
- best lifecycle or handoff artifact
- complete control set for a consequential action

## Distractor patterns

Strong distractors should fail because they:

- optimize the wrong constraint
- treat a symptom instead of the nearest changed layer
- use a detective control when prevention is required
- add capability or complexity without need
- violate least privilege
- discard required quality, policy, or safety context
- rely on an unjustified absolute
- jump to a model change before diagnosing the system

Do not use absurd, syntactically malformed, or obviously irrelevant options.

## Option-quality controls

- Keep options at comparable specificity and roughly comparable length.
- Do not make the correct option uniquely qualified, uniquely cautious, or the only option containing a rationale.
- Vary the causal pattern: source-side prevention, observability, human review, and incremental controls can each be correct when the stem asks for that layer.
- Treat root-cause analysis, least privilege, measurement, reversibility, and untrusted-input handling as reasoning lenses—not universal answer-shape shortcuts.
- A plausible distractor may address a symptom or adjacent layer, but the winning rationale must follow from the stated constraints rather than a memorized cue.

## Grading

Judge selection and reasoning separately.

- **sound** — identifies the governing principle and applies the scenario constraints
- **partial** — reaches the answer but omits or muddles a material constraint
- **weak** — guesses, uses an incorrect principle, or contradicts the winning rationale

A correct selection counts toward `demonstrated` only with sound reasoning.

## Compact grading shape

1. `Correct` or `Incorrect`
2. Governing principle
3. Why the winning option fits
4. Why A/B/C/D each wins or loses
5. Diagnosed reasoning strength or misconception
6. One production implication
7. Compact state change

Keep the complete grading response within 400 words unless depth is requested.

## Format mix

- Target five single-choice and five multiple-response items in each completed 10-item practice block.
- Choose the less-used format in the active block; when counts tie, alternate from the previous format.
- Begin a block with single-choice when no previous format is recorded.
- Reset both counters after the tenth graded item.
- Count a multiple-response scenario as one item regardless of `Select N`.
- Treat a three-statement correct/incorrect matrix as one multiple-response item.
- Treat this 50/50 mix as a deliberate practice setting, not evidence about live exam composition.

## Correct/incorrect matrix

- Present one scenario followed by exactly three concise statements, such as three proposed RAG approaches.
- Ask the learner to classify each numbered statement as `Correct` or `Incorrect` under the stated constraints.
- Make each statement independently decidable; avoid dependencies where one classification changes another.
- Ensure the scenario supplies enough context for an unambiguous classification and avoid trivia or unjustified absolutes.
- Require all three statements to be classified before grading; request only missing classifications without revealing correctness.
- Evaluate each statement independently, explain its governing principle, and grade the item as a complete response.
- Count the matrix as one multiple-response item in the active format block.

## Multiple response

- State `Select N` in the stem.
- Grade only after exactly N distinct choices.
- Evaluate each option independently.
- Ensure the winning set is complete, not merely individually plausible.
- If the stem contains separate requirements or layers, check each selected option against the relevant requirement; do not force selections onto different layers when the scenario does not support that split.

## Freshness

Create a fingerprint: `<objective>|<scenario-family>|<key-constraint>`.

A scenario is not fresh when its causal pattern, key constraints, and answer logic materially duplicate stored evidence, even if names or industries differ.
