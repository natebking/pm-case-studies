# Facilitator guide: GitLab Premium pricing and packaging

> **Spoiler warning:** This guide contains calculations, sample recommendations, the branch-shock analysis, and outcomes published after the learner evidence cutoff. Do not include it in a learner packet before discussion.

## Learning goals

This case tests whether learners can separate a public list-price decision from the remaining product work: migration, offer design, segmentation, measurement, and reversal. A strong participant should recognize that “platform value” can be true at the portfolio level while willingness to pay varies by use case and role. They should also resist treating aggregate net retention as clean proof of pricing success.

The facilitator should reward a clear chain from segment to value hypothesis to economics to rollout. Agreement with GitLab's historical choice is not the grading target. Alternatives A, B, C, and scoped hybrids can all be defensible.

## Suggested 80-minute plan

| Time | Activity | Aim |
|---:|---|---|
| 0–8 min | Silent read and individual decision | Force an initial position before group convergence. |
| 8–20 min | Frame the problem and segment | Separate list price, packaging, and migration; surface missing evidence. |
| 20–38 min | Calculate the three alternatives | Check units, retention thresholds, and the difference between ARR and profit. |
| 38–52 min | Debate recommendations | Require a rejected alternative and explicit tradeoffs. |
| 52–62 min | Reveal branch shock | Test whether the recommendation adapts without becoming arbitrary discounting. |
| 62–74 min | Design experiment and guardrails | Move from opinion to a learning system. |
| 74–80 min | Reveal history and debrief | Compare reasoning with later evidence while preserving causal humility. |

## Calculation key

All portfolio numbers are **exercise assumptions — synthetic, not company data**.

Current ARR is `43,400 seats × $19/seat/month × 12 months = $9,895,200/year`.

For Alternative A, projected retained seats are `21,883 + 9,884 + 2,480 = 34,247 seats`. Billed ARR is `34,247 × $24 × 12 = $9,863,136/year`. Billed ARR less the $120,000 first-year incremental program cost is **$9,743,136**, or **$9.743M**. Use the displayed whole-seat inputs; no hidden source projections are part of the exercise.

For Alternative B, Premium seats are `21,600 + 3,600 + 500 = 25,700`; Focus seats are `8,640 + 3,600 = 12,240`. Billed ARR is `(25,700 × $24 × 12) + (12,240 × $15 × 12) = $7,401,600 + $2,203,200 = $9,604,800`. After the $420,000 program cost, the planning value is **$9,184,800**, or **$9.185M**.

For Alternative C, seats are `23,040 + 13,104 + 4,500 = 40,644`. Billed ARR is `40,644 × $19 × 12 = $9,266,832`. After $80,000 of program cost, the planning value is **$9,186,832**, or **$9.187M**.

The ARR-neutral seat-retention threshold at $24 is `$19 / $24 = 79.17%`. Alternative A's displayed seat retention is `34,247 / 43,400 = 78.91%`; it misses the before-cost threshold by about 0.26 percentage points. At $29, the static threshold is `$19 / $29 = 65.52%`. Emphasize that this is a break-even identity, not an elasticity estimate.

A useful Alternative A sensitivity is five percentage points around its exact retained-seat rate. Add or subtract `43,400 × 5% = 2,170` seats: 32,077 seats yield `$9,238,176`, and 36,417 yield `$10,488,096`. Each percentage point of starting-seat retention at $24 is worth `43,400 × 1% × $24 × 12 = $124,992` of ARR. Rounded retention percentages should not replace the exact seat inputs during intermediate calculations.

## Three defensible recommendations

**1. Execute A, with a narrow commercial bridge.** Optimize first for platform consolidators, where the cross-lifecycle value claim is strongest. Keep packaging simple, use the public transition, and give sales a rules-based credit for named strategic accounts with heterogeneous roles. The strongest version makes the credit expire, captures role-level usage, and sets a packaging review after two renewal cohorts. This answer values speed and price integrity. Its weakness is that credits can hide a structural packaging problem and create negotiation inequity.

**2. Run B as a gated pilot.** Optimize for CI/collaboration-focused accounts and former Starter migrators whose needs do not map cleanly to the full platform. Accept lower first-year economics to preserve 37,940 billable seats and learn whether a paid step between Free and Premium expands lifetime value. A strong answer limits eligibility, prevents sales from using Focus as a universal discount, and defines a graduation path based on adoption of Premium controls. Its weakness is product and billing complexity plus possible cannibalization. B clears the stated $9.5M billed-ARR floor, which explicitly applies before program cost. Its lower $9.185M after-cost planning value is a tradeoff, not a violation of that floor.

**3. Use C as a short discovery bridge.** Target recent Starter migrators or small renewals with a six- to twelve-month legacy extension while collecting feature and role usage. This preserves the most seats and buys time without immediately building a new SKU. A defensible answer must constrain eligibility and reject permanent grandfathering. C misses the $9.5M billed-ARR preference and produces almost the same after-cost planning value as B without testing a durable package; that is the key challenge to surface.

Hybrids are acceptable if they preserve falsifiability. “Give discounts when sales asks” is not a strategy; a valid hybrid names segment rules, duration, economics, and the evidence that ends the exception.

## Branch-shock analysis

The synthetic account's transition-price renewal is `$576,000/year`. A role-based bridge with 350 developer seats at $24 and 1,650 light-collaborator seats at the maximum $18 costs `(350 × $24 × 12) + (1,650 × $18 × 12) = $100,800 + $356,400 = $457,200/year`. That is $118,800 below uniform transition pricing, 20.6% lower than $576,000, and $22,800 below procurement's cap. It remains $1,200 above the account's old uniform $19 cost of `$456,000/year`.

An A-oriented learner can recommend the manual credit for this account and up to 14 peers, provided each meets predeclared role-mix and ARR criteria. The credit becomes a research instrument for a later role-based package. A B-oriented learner can treat the shock as confirming the Focus hypothesis but should acknowledge that the eight-week SKU cannot solve mixed entitlements; an account-level credit is still the near-term bridge. A C-oriented learner may extend $19, but should explain why that learns more than the $457,200 role-based construct.

Operational debt includes manual entitlement verification, credit approval, renewal reconciliation, customer-success training, and perceived unfairness among ineligible accounts. A good answer assigns an owner, caps the number of exceptions, and dates their expiration.

## Measurement design and guardrails

A credible design uses renewal cohorts rather than comparing all pre- and post-launch customers. Match or stratify accounts by segment, size, deployment, tenure, prior contraction, renewal month, and use of Premium-only capabilities. Where randomization is commercially acceptable, randomize an enablement or offer treatment inside an eligibility band; where it is not, use a predeclared matched comparison and report uncertainty.

Good primary metrics include expected 12-month ARR per eligible starting seat or renewal ARR retained. Require decomposition into price, retained logos, seats, and tier/package moves. Useful guardrails include gross logo retention, billable-seat retention, Free downgrades, support tickets per 100 renewals, quote-to-close time, exception rate, and Ultimate upgrade rate.

One illustrative exercise rule for A is: narrow or introduce a package pilot if two successive monthly cohorts of CI/collaboration-focused renewals retain fewer than 75% of starting billable seats and underperform a credible same-segment comparison by at least 10 percentage points. A proposed floor of 30 eligible accounts per cohort is an operational minimum, not a power calculation; variance, effect size, and account concentration must inform statistical adequacy. Thresholds can differ, but must include metric, segment, window, and uncertainty. A B recommendation might stop Focus if Premium cannibalization exceeds preserved-at-risk ARR or if fewer than 20% of Focus accounts activate a Premium-value signal within six months. These thresholds are invented teaching examples, not GitLab policy.

## Common errors and challenge prompts

- **Error:** “A 52.6% price increase means revenue rises 52.6%.” Ask: *What retained-seat rate makes revenue flat?*
- **Error:** Treating dollar-based net retention as a churn metric. Ask: *Which components can move its numerator?*
- **Error:** Benchmarking GitHub Team and GitLab Premium as equivalent. Ask: *Which buyer, capabilities, and deployment choices differ?*
- **Error:** Choosing “SMB” without a value or behavior definition. Ask: *What observable behavior puts an account in your segment?*
- **Error:** Calling ARR less program cost “profit.” Ask: *Which costs and revenue-recognition effects are missing?*
- **Error:** An experiment with no counterfactual. Ask: *What would have happened to these renewals without your treatment?*
- **Error:** Permanent bespoke exceptions. Ask: *When and by what rule does the exception end?*

## Historical outcome, revealed only after the decision

The dated announcement establishes the intended $29 list price and $24 transition. [GL-01] Later aggregate data do not cleanly isolate the pricing effect. By September 5, 2023, GitLab reported 7,815 customers with more than $5,000 ARR, 810 with more than $100,000 ARR, and dollar-based net retention of 124%, down from the above-130% threshold reported before the decision. [GL-07] Those movements combine many causes and cannot be attributed to price from the release alone.

In March 2024 prepared remarks, management said customer behavior after the Premium increase had been in line with expectations and forecast $10–$20 million of incremental FY2025 revenue from the change. [GL-08] This is management's later assessment and a forward-looking estimate, not independent causal proof or realized revenue at the March 2023 decision point. It supports neither “the increase worked” nor “packaging did not matter” without cohort-level seat, tier, discount, and churn data.

## Grading anchors

Use the shared six-dimension rubric, 0–4 per assessed dimension (24 possible).

| Dimension | Strong evidence |
|---|---|
| Problem and customer | Distinguishes use cases and roles; states decision rights. |
| Evidence discipline | Separates facts, calculations, interpretations, and assumptions; names missing data. |
| Alternatives and tradeoffs | Connects segment, value, economics, and feasibility; rejects with reasons. |
| Quantitative reasoning | Correct units and formulas; checks thresholds and sensitivity. |
| Validation and protection | Defines comparison, metric decomposition, timing, guardrails, and ownership. |
| Decision and adaptation | Revises coherently after the shock and sets a falsifiable reversal rule. |

A score reflects reasoning in this simulation. It does not certify job readiness or imply a single correct company strategy.

## Source limits to emphasize

Most decision-time evidence comes from GitLab, which has incentives to present platform value and growth favorably. The public record does not disclose Premium customer count, Premium ARR, segment-level elasticity, seat-role mix, discounts, or cost-to-serve by tier. GitHub's public price is an incomplete competitive benchmark. The synthetic portfolio creates a calculable decision but must never be presented as GitLab data.
