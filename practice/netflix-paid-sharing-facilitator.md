# Netflix: paid sharing without losing the household — facilitator packet

Case: netflix-paid-sharing · Version: 1.0.0

SPOILERS. Use after the learner has submitted a recommendation, or for facilitation. The learner brief and its evidence remain in the separate learner packet.

---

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

---

# Public source notes

These are original factual summaries, not copies of the linked works.

## [NF-01] An Update on Sharing

Publisher: Netflix · Published: 2023-02-08 · Accessed: 2026-09-17

[Open source](https://about.netflix.com/en/news/an-update-on-sharing)

Locator: Opening rollout paragraph and bullets: Set primary location; Manage account access and devices; Transfer profile; Watch while you travel; Buy an extra member.

- Announced rollout in Canada, New Zealand, Portugal, and Spain.
- Canadian extra-member fee was CAD$7.99 per month per person, with eligible Standard or Premium plans supporting outside-household members.
- Described transfer to a new paying account, access-management tools, and travel use.

Limits: Company announcement, not independent validation. It provides no Canadian conversion, churn, error-rate, or cost data and does not establish the synthetic cohort. Historical prices and mechanics must not be treated as current.

## [NF-02] Paying to Share Netflix Outside Your Household

Publisher: Netflix · Published: 2022-03-16 · Accessed: 2026-09-17

[Open source](https://about.netflix.com/en/news/paying-to-share-netflix-outside-your-household)

Locator: Paragraph announcing tests in Chile, Costa Rica, and Peru; Add an Extra Member and Transfer Profile to a New Account bullets.

- Announced tests of extra-member and profile-transfer features in Chile, Costa Rica, and Peru.

Limits: Describes announced tests, not observed adoption or a causal result. Does not establish Canadian willingness to pay or transfer completion.

## [NF-03] Netflix Starting From $6.99 a Month

Publisher: Netflix · Published: 2022-10-13 · Accessed: 2026-09-17

[Open source](https://about.netflix.com/en/news/announcing-basic-with-ads-us)

Locator: Opening Basic with Ads announcement; Unmissable entertainment and Available in 12 countries bullets.

- Announced a US$6.99 monthly US price for Basic with Ads and a November 3 US launch.
- Listed Canada among 12 launch countries.

Limits: The stated price is for the US, not Canada. Announcement is not evidence of realized advertising economics, borrower adoption, or long-term retention.

## [NF-04] With Profile Transfer, Keep Your Netflix Experience a Constant Even in Times of Change

Publisher: Netflix · Published: 2022-10-17 · Accessed: 2026-09-17

[Open source](https://about.netflix.com/en/news/profile-transfer-keeps-netflix-experience-constant)

Locator: Original opening paragraph describing transfer when starting a new membership. Exclude the separately dated July 11, 2023 update at the end.

- Announced preservation of recommendations, viewing history, My List, saved games, and other settings when starting a new membership.

Limits: Page contains a later July 11, 2023 update about transfer to existing accounts; that feature is excluded. NF-01 independently corroborates the decision-time new-account transfer claim. No completion-rate or customer-satisfaction result is reported.

## [NF-05] Update on Sharing

Publisher: Netflix · Published: 2023-05-23 · Accessed: 2026-09-17

[Open source](https://about.netflix.com/en/news/update-on-sharing-may-us)

Locator: Opening paragraph announcing emails to US members sharing outside their household.

- Announced that emails to US members sharing outside their household would begin that day.

Limits: Later than the case cutoff. Facilitator-only history; no controlled economic or customer-harm estimate and no evidence for any exercise assumption.

---

# Decision-quality rubric

Score each dimension from 0 to 4 using evidence from the learner's answer. An
unanswered dimension is **not assessed**, not an invented zero. Report a total
out of 24 only after all six dimensions have been assessed. This is a teaching
rubric, not a validated measurement instrument.

| Dimension | 1 — emerging | 2 — workable | 3 — strong | 4 — exceptional |
|---|---|---|---|---|
| Problem and customer | Restates the prompt; customer is vague | Names a segment, problem, and objective | Connects the decision to customer value and decision rights | Identifies tension between payer, user, and excluded segments; makes scope explicit |
| Evidence discipline | Mixes assumptions with facts | Cites key facts and flags some gaps | Maintains source boundaries, timing, and metric definitions | Uses source bias and missing evidence to change confidence or research priorities |
| Alternatives and tradeoffs | One favored idea | Compares two options with a baseline | Explains opportunity cost and the strongest rejected alternative | Identifies conditions under which a rival option wins; avoids false certainty |
| Quantitative reasoning | Numbers without defensible units | Correct basic calculation with stated inputs | Checks denominators, incrementality, and sensitivity | Identifies model limitations and a decision-relevant break-even or uncertainty range |
| Validation and protection | “A/B test” or “monitor” without detail | Names an outcome metric and guardrail | Specifies population, comparison, duration, owner, and stop rule | Handles spillovers, selection, delayed effects, and customer harm with a feasible plan |
| Decision and adaptation | Ambiguous recommendation | Clear choice and next step | Coherent rollout, tradeoff, and reversal condition | Revises consistently after the challenge and communicates the remaining uncertainty |

Use **0** when the learner attempts a dimension but offers no usable reasoning or
fundamentally contradicts the evidence after clarification. Use 1–4 for the
anchors above; do not infer ability from fluency, length, confidence, or jargon.

For every score return: (a) a short quote or faithful paraphrase of the learner's
answer, (b) the anchor it meets, and (c) one change that would improve it.
Self-corrected math errors should be recorded without erasing the correction.
Do not award points for choosing what the company later did.

Suggested debrief: strongest reasoning → highest-impact gap → one revised
paragraph or calculation → one transfer question in a different setting.

---

PM Case Studies contributors · [Repository](https://github.com/natebking/pm-case-studies) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party sources retain their own rights. AI-assisted educational content; not peer-reviewed or company endorsed.
