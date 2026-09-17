# Practice guide

## Pick a mode

| Mode | How to run it | Finish with |
|---|---|---|
| Coached, 75–90 minutes | Upload one learner packet. Ask for one question at a time, explanations when needed, and a challenge after your provisional choice. | A decision memo, feedback, and one revision. |
| Interview, 30 minutes | Tell the AI to act as an interviewer. Use 5 minutes to frame, 10 to analyze, 10 to choose and test, and 5 to defend. No hints until the end. | A spoken or written recommendation and a short critique. |
| Solo, 90 minutes | Read the learner packet and write the memo without AI. Open the facilitator packet after committing to a choice. | A self-assessment citing evidence from your own memo. |
| Group, 90 minutes | A facilitator reads both packets; learners read the learner packet. Assign product, finance, customer, and engineering perspectives as fictional roles. | A recorded decision and the strongest dissenting argument. |

Set a timer if desired. Your AI may not track real elapsed time reliably. Voice
practice works too: tell the coach to use short turns and do routine arithmetic
for you if calculation is not the skill you are practicing.

## Session sequence

1. **Frame:** State the decision, target customer, objective, and boundaries.
2. **Inspect:** Separate what is reported from what is assumed. Identify a source
   limitation and the missing fact most likely to change your choice.
3. **Compare:** Evaluate the baseline and at least two alternatives. Calculate
   the case's quantitative exercise with units and denominators.
4. **Commit:** Make a provisional choice and name the strongest reason against it.
5. **Stress:** Take the staged challenge. Update the economics and reasoning.
6. **Decide:** Submit the decision memo with a rollout, guardrails, and a reversal rule.
7. **Reflect:** Score the reasoning with the rubric. Revise one weak section and
   save your session record privately.

## Control the AI

To generate new quiz examples, upload `practice/quiz-generator.md` instead of an
existing case. Specify a topic, level, and duration, or let it ask for your topic.
For example: “Quiz me on retention metrics with three original scenarios. Use
diagnostic mode and give feedback after the third answer.” Add one learner packet
if you want variations on that public case. Use a fresh chat containing only public
materials; keep private course files out of the generation context.

The coach should say “the packet does not establish that” when information is
missing. It may offer a clearly labeled hypothetical value if you agree to use
one. It should not fabricate research, claim to represent the company, browse
ahead in history, or grade your answer by matching an eventual company outcome.

If it lectures, say: “Ask one short question and wait.” If it completes the case
for you, say: “Withhold recommendations until I submit my memo.” If context is
lost, paste your latest session record and the original learner packet into a new
chat. This gives the next coach a visible record rather than assumed memory.

## Interpreting a score

A score is feedback on one response under specified constraints. Ask for evidence
from your answer and a concrete revision for each low-scoring dimension. You may
challenge a score with a source, calculation, or clearer explanation. Do not
treat an AI score as a credential, reliable comparison with other learners, or
evidence of real-world performance.

## Small glossary

- **Counterfactual:** what would have happened without the proposed change.
- **Cohort:** people or accounts grouped by a defined entry event and time.
- **Guardrail:** a measurable boundary that limits harm while pursuing an objective.
- **Incremental:** the difference attributable to a choice relative to a baseline.
- **Retention:** remaining active or paying over a defined interval; name which one.
- **Percentage point:** the absolute difference between percentages. Moving from
  20% to 23% is +3 percentage points, or +15% relative.
- **Sensitivity analysis:** vary uncertain inputs and check when the decision changes.
- **Leading indicator:** an early signal whose connection to the desired outcome
  must be tested; it is not automatically the outcome itself.
