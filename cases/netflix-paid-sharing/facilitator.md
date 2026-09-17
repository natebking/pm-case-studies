# Netflix facilitator notes

**SPOILERS — open after a learner recommendation.** This is an original teaching
analysis, not Netflix's internal analysis or a unique correct answer.

## Learning goals and teaching plan

This case practices monetization reasoning when the payer and user differ,
model discipline, protection against mistaken restrictions, and decisions under
uncertainty. Netflix's public announcements supply mechanics and chronology;
the operational alternatives and economics are entirely a teaching simulation.

Use 10 minutes for framing and customer roles, 15 for source scrutiny and
alternatives, 15 for calculations, 10 for a provisional choice, 10 for the staged
challenge, 15 for rollout and memo defense, and 15 for feedback and revision.
For a 30-minute interview, use one sensitivity question and a spoken memo.

Begin by asking who actually pays and who might lose access. An answer that
equates users, profiles, households, accounts, and subscriptions should be
clarified before discussing market size. Do not introduce a global sharing
estimate to fill the missing Canadian eligibility denominator. The four
decision-time documents do not report the exercise's cohort or conversions.

## Checked calculations

**Derived calculations from exercise assumptions:** All values below are CAD per
month at the modeled end of month three. The CAD$7.99 fee is the public input
[NF-01]; other quantities and unit revenues are synthetic.

| Option | Extra-member revenue | Standalone revenue | Lost payer revenue | Support | Incremental balance |
|---|---:|---:|---:|---:|---:|
| A | 12,000 × 7.99 = 95,880 | 4,000 × 12 = 48,000 | 1,000 × 16 = 16,000 | 20,000 | **107,880** |
| B | 22,000 × 7.99 = 175,780 | 12,000 × 12 = 144,000 | 6,000 × 16 = 96,000 | 100,000 | **123,780** |
| C | 18,000 × 7.99 = 143,820 | 9,000 × 12 = 108,000 | 3,000 × 16 = 48,000 | 70,000 | **133,820** |

C exceeds B by CAD$10,040 and A by CAD$25,940 under the supplied assumptions.
Those differences establish neither statistical confidence nor actual customer
value. Per original eligible payer, C's modeled balance is CAD$1.3382 monthly.
That denominator is 100,000 original payers, not just converted borrowers.

Useful break-even checks:

- Holding B's other inputs fixed, its support cost must fall below
  `175,780 + 144,000 − 96,000 − 133,820 = CAD$89,960` to exceed base-case C.
- Holding C's other inputs fixed, cancellation of
  `(143,820 + 108,000 − 70,000) / 16 = 11,363.75` original payers eliminates
  its positive balance. At whole-household counts, 11,364 crosses below zero.
  This 11.36% threshold is an economic model boundary, not an acceptable churn
  target or a license to harm that many customers.
- The staged downside gives C
  `143,820 + 108,000 − 6,000 × 16 − 110,000 = CAD$45,820`, a decline of
  CAD$88,000. A then exceeds stressed C by CAD$62,060.
- If a learner deliberately assumes C has just two possible states, its
  expected balance is `133,820 − 88,000p`, where p is the probability of the
  downside state. It exceeds A only when `p < 25,940 / 88,000 ≈ 29.48%`.
  That probability model is invented; neither source evidence nor the exercise
  provides p. Other states could make the two-state model misleading.

Ask learners to label whether they are optimizing an ending run rate, accumulated
cash, or durable customer value. A numerically correct table paired with the
wrong objective is still a decision-quality problem.

## Three defensible recommendations

**Guided, staged C:** A learner can choose C because its base assumptions combine
the highest modeled balance with fewer cancellations than B. A strong version
begins with a limited, measurable cohort, establishes reliable recovery, measures
incremental net revenue and legitimate-access failures, and holds expansion until
those measures meet declared thresholds. It recognizes that the margin over B
is small and that the challenge makes operational reliability central.

**Voluntary A as a learning step:** A learner can prefer A when error rates and
durability are too uncertain to justify restrictions. Its base model sacrifices
CAD$25,940 monthly relative to C but remains less exposed to the specific stressed
recovery scenario. A strong version sets a time-bounded learning objective and
an expansion or escalation rule. An indefinite “wait for more data” answer without
specifying the decision-relevant information is weak.

**Firm B with a narrower scope:** A learner can defend B if they can justify a
population with low false-positive risk and operational costs below the relevant
threshold. The packet does not supply evidence that such a segment exists. The
recommendation must therefore make segment validation a gate, maintain recovery
and customer-protection constraints, and model its implementation costs. Reject
arguments that treat the assumed conversion advantage as an observed causal fact.

A temporary pause can be defensible after the challenge if a concrete validation
or recovery failure violates a predeclared rule. The scenario alone does not
prove that every restriction fails or that A is safe. Reward learners who apply
comparable skepticism to all alternatives.

## Rollout and causal reasoning

A good design defines eligibility before assignment and analyzes everyone
assigned, including people who never encounter or complete the transition. One
candidate design randomizes at the original payer household and attempts to
keep connected borrower relationships in the same assignment group. Acknowledge
that imperfect linkage and cross-household communication create contamination.
Do not pretend profile-level randomization isolates a household-wide experience.

The primary metric could be incremental collected subscription revenue minus
specified operational costs per originally eligible household over a defined
window, with a later retention follow-up. Document what costs are excluded.
Conversion is a diagnostic metric, not a sufficient success criterion.

Candidate guardrails include audited mistaken restrictions per reviewed
restriction, access failures per eligible household, support contacts per 1,000
eligible households, recovery time, and incremental payer cancellation. Sampling
only support callers misses people who abandon without contacting support. A
strong response proposes independent sampling and states the audit's uncertainty.

Ask who can pause exposure and who fixes communication, identity, support, and
measurement issues. A learner may propose numerical stop limits but must label
them as targets, explain the tradeoff, and avoid claiming Netflix used them.
The packet lacks variance and effect-size data for a defensible power calculation;
the next step is to obtain them, not invent a required sample size.

## Challenge branches and common mistakes

If the learner chooses C, ask which recovery signal would invalidate it before
churn fully appears. If they choose A, ask what evidence would justify moving
beyond voluntary adoption. If they choose B, ask how they will prevent a segment
selection process from hiding people most likely to be harmed.

Watch for counting one borrower as both an extra member and a new subscriber;
retaining extra-member revenue after its payer cancels; using the US ads price
as a Canadian price; multiplying an ending run rate by three; calling the model
profit; and treating company announcements as customer-research evidence.

## Rubric anchors and debrief

Use the shared six-dimension rubric. Evidence discipline is strong when the
learner respects source dates and identifies issuer concentration. Quantitative
reasoning is strong when they compute the balances, show a reversal threshold,
and name exclusions. Validation is strong when the assignment unit, spillover,
harm audit, duration, denominator, and pause owner fit the actual proposal.

Do not demand your favorite strategy. Ask for one revised paragraph connecting
the challenge to the decision, then transfer the question: how would this model
change for a collaborative workplace subscription where several users create
value for one buyer?

## Optional later history — after assessment

On May 23, 2023, Netflix announced that it would begin emailing US members who
shared outside their household. [NF-05] This is evidence of later rollout activity,
not evidence that any simulated option or synthetic economics was correct. The
outcome source is excluded from the learner packet. It supplies no controlled
estimate of revenue, churn, customer harm, or the counterfactual.
