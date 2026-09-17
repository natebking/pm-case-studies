# GitLab Premium: Price the Platform Without Breaking the Path Into It — facilitator packet

Case: gitlab-pricing · Version: 1.0.0

SPOILERS. Use after the learner has submitted a recommendation, or for facilitation. The learner brief and its evidence remain in the separate learner packet.

---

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

---

# Public source notes

These are original factual summaries, not copies of the linked works.

## [GL-01] New pricing for GitLab Premium

Publisher: GitLab · Published: 2023-03-02 · Accessed: 2026-09-17

[Open source](https://about.gitlab.com/blog/gitlab-premium-update/)

Locator: Opening paragraph and 'GitLab Premium evolution and benefits' section

- Premium list price would increase from $19 to $29 per user per month effective April 3, 2023
- Eligible existing customers would receive a one-time $24 transition price for upcoming renewals through April 2, 2024
- GitLab characterized the change as its first price increase in more than five years and said Premium had added more than 400 features

Limits: Company-authored announcement and value framing; it provides no customer-level elasticity, tier mix, discount, churn, or causal outcome data.

## [GL-02] GitLab is moving to a three-tier product subscription model

Publisher: GitLab · Published: 2021-01-26 · Accessed: 2026-09-17

[Open source](https://about.gitlab.com/blog/new-gitlab-product-subscription-model/)

Locator: 'Why phase out the Bronze and Starter tiers?', 'Name change for the GitLab tiers', and 'Timeline and transition offers'

- GitLab phased out Bronze/Starter and standardized Free, Premium, and Ultimate tier names across deployment models
- GitLab framed the change as a move from source-code-management or CI adoption toward a complete DevOps platform
- Published small-customer transition offers included $6, $9, and $15 per-user monthly Premium prices across three renewal years

Limits: Company-authored rationale; realized customer uptake and outcomes of transition offers are not disclosed, and the post may have live links to pages that changed later.

## [GL-03] GitLab Reports Third Quarter Fiscal Year 2023 Financial Results

Publisher: GitLab · Published: 2022-12-05 · Accessed: 2026-09-17

[Open source](https://about.gitlab.com/press/releases/2022-12-05-gitlab-reports-third-quarter-fiscal-year-2023-financial-results/)

Locator: Fiscal Third Quarter Highlights and management statements

- Quarterly revenue was $113.0 million, up 69% year over year
- GAAP operating margin was negative 50% and non-GAAP operating margin was negative 19%
- GitLab reported dollar-based net retention above 130%

Limits: Issuer press release with non-GAAP measures and management framing; the page does not disclose Premium-specific customers, ARR, price realization, or elasticity.

## [GL-04] GitLab Inc. Form 10-Q for the quarter ended October 31, 2022

Publisher: U.S. Securities and Exchange Commission · Published: 2022-12-06 · Accessed: 2026-09-17

[Open source](https://www.sec.gov/Archives/edgar/data/1653482/000162828022031412/gtlb-20221031.htm)

Locator: Management's Discussion and Analysis, pp. 35–38; Key Business Metrics; Risk Factors, pp. 76–80

- GitLab reported 6,469 customers with more than $5,000 ARR and 638 customers with at least $100,000 ARR as of October 31, 2022
- Dollar-based net retention includes upsells, price adjustments, user growth, contraction, and attrition
- Typical self-managed or SaaS subscription terms were one to three years
- GitLab disclosed risks from customer downtiers, seat decreases, prices, competitors, and limited historical purchasing-trend data

Limits: Regulatory filing contains issuer-reported data and broad risk disclosures; it does not isolate Premium tier economics or customer behavior by segment.

## [GL-05] GitHub is free for teams

Publisher: GitHub · Published: 2020-04-14 · Accessed: 2026-09-17

[Open source](https://github.blog/news-insights/product-news/github-is-now-free-for-teams/)

Locator: Announcement body; page notes update on May 31, 2022

- GitHub made private repositories with unlimited collaborators available on its Free plan
- GitHub reduced its Team plan from $9 to $4 per user per month
- GitHub described Team and enterprise upgrades as adding advanced features, enterprise features, or personalized support

Limits: Competitor-authored announcement; its plans are not feature-equivalent to GitLab Premium, and the post does not provide total customer cost or migration cost.

## [GL-07] GitLab Reports Second Quarter Fiscal Year 2024 Financial Results

Publisher: GitLab, filed with the U.S. Securities and Exchange Commission · Published: 2023-09-05 · Accessed: 2026-09-17

[Open source](https://www.sec.gov/Archives/edgar/data/1653482/000162828023031380/gitlab-ex99120230731fy24.htm)

Locator: Exhibit 99.1, Business Highlights

- GitLab reported 7,815 customers with more than $5,000 ARR and 810 customers with more than $100,000 ARR
- GitLab reported dollar-based net retention of 124%

Limits: Post-cutoff issuer release with aggregate metrics. It does not isolate the price increase, Premium, cohorts, seats, discounts, or causal effects.

## [GL-08] GitLab Q4 FY2024 Earnings Prepared Remarks

Publisher: GitLab Investor Relations · Published: 2024-03-04 · Accessed: 2026-09-17

[Open source](https://s204.q4cdn.com/984476563/files/doc_financials/2024/q4/Gitlab-Q4-FY24-Earnings-Transcript.pdf)

Locator: Page 8, CFO remarks on Premium pricing (paragraph beginning: There are a number of drivers)

- Management said customer behavior following the Premium price increase had been in line with expectations
- Management forecast $10 million to $20 million of incremental FY2025 revenue from the price increase

Limits: Post-cutoff management assessment and forward-looking estimate; not independent validation, realized revenue, or causal evidence, and no segment-level behavior is disclosed.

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
