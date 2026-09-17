# Netflix: paid sharing without losing the household

**Decision date:** February 9, 2023. **Evidence cutoff:** February 8, 2023.
**Format:** original public-source decision simulation; 75–90 minutes.

## The decision you own

Netflix has just announced paid-sharing changes in Canada, New Zealand, Portugal,
and Spain. Its announcement combines a household rule with tools for account
access, profile transfer, travel, and paid extra members. [NF-01] Your task is to
recommend how a hypothetical Canadian rollout team should sequence onboarding
and enforcement over the next 90 days.

**Exercise assumption:** You are the PM leading this fictional rollout team.
You can recommend the communication sequence, the support and recovery experience,
the pace of exposure, and measurement. You cannot change the content slate or
the already announced extra-member price. Leadership will consider a temporary
pause if customer harm exceeds your predeclared limits. The role, decision rights,
budget, and cohorts below are teaching constructs, not descriptions of Netflix's
internal organization or actual plans.

The strategic question is not simply whether sharing should generate revenue.
It is whether your chosen transition can produce durable incremental value while
preserving a paying household's ability to use the service. A payer and a viewer
may be different people. A viewer's willingness to accept a new account may
depend on who has been paying and whether their viewing history transfers.
Treat those relationships as hypotheses to investigate, not established customer
research.

At the end, choose one primary approach, define who enters first, specify the
evidence needed to expand, and identify a condition that would reverse your
decision. You must compare your recommendation with an unchanged baseline and
the strongest competing intervention.

## Exhibit 1 — the public record at the cutoff

**Reported facts, attributed to Netflix:**

| Source | What was publicly established | What it does not establish |
|---|---|---|
| March 16, 2022 test announcement [NF-02] | Netflix announced extra-member and profile-transfer tests in Chile, Costa Rica, and Peru. | Conversion rates, a randomized counterfactual, or applicability to Canada. |
| October 13, 2022 ads-plan announcement [NF-03] | Basic with Ads was announced for 12 countries including Canada, with a US launch price of US$6.99. | A Canadian price, actual borrower demand, or advertising margin. |
| October 17, 2022 profile-transfer announcement [NF-04] | A person starting a new membership could retain recommendations, viewing history, and other profile settings. | Completion rates or whether this resolved every household edge case. |
| February 8, 2023 sharing announcement [NF-01] | The Canadian extra-member fee was CAD$7.99 per month per person; eligible Standard or Premium members could add people outside their household. | Realized adoption, incremental churn, or the operating cost of the transition. |

The October profile-transfer page has a separately dated July 2023 update.
Exclude that update from this exercise; the February announcement independently
corroborates transfer to a new account. [NF-01] [NF-04]

All four sources come from Netflix. They establish announced product mechanics,
not independent customer satisfaction or causal business results. Do not turn a
company's explanation of the initiative into an estimate of how much revenue
your rollout will create. No actual Canadian segment-level retention, price
elasticity, support-load, or conversion dataset is supplied.

**Interpretation to examine:** Reducing transition friction might increase
conversion and reduce cancellations. It could also make the transition more
expensive or allow customers who would have paid quickly to delay. Your job is
to identify which uncertainties would change the decision and how to learn about
them without assuming all public announcements worked as intended.

## Customer frame and alternatives

**Exercise assumptions:** Start with 100,000 existing paying Canadian households
flagged for possible out-of-household use, with one potentially monetizable
borrower household linked to each. This is a deliberately simplified, invented
population. Flags can be wrong. Neither eligibility prevalence nor detection
accuracy is established by the public sources.

Compare these options:

- **Baseline — unchanged experience:** Make no additional transition intervention
  during the exercise window. Incremental model revenue and cost are zero by definition.
- **A — voluntary transition:** Explain the choices and offer profile transfer
  without adding an enforcement step within the window.
- **B — firm transition:** Communicate the deadline and apply the proposed access
  restriction soon afterward, with a standard support route.
- **C — guided transition:** Sequence communication, transfer assistance, and an
  exception/recovery route before staged enforcement.

These options are invented alternatives for a recommendation after the public
announcement. The packet does not claim Netflix used these names, tested these
variants, or gave a PM authority to change the announced policy. You may propose
a bounded modification, but price its assumptions separately instead of granting
your preferred option the best features of all three for free.

Before calculating, describe at least three customer situations you would want
to distinguish, such as the account payer, an outside borrower considering their
own membership, and a legitimate household member traveling. These examples are
research hypotheses. Identify who benefits, who pays, and who could be wrongly
interrupted in each situation.

## Exhibit 2 — an intentionally incomplete operating model

**Exercise assumptions — synthetic, not company data.** Counts below are assumed
differences in end-of-month-three states relative to the unchanged experience,
for the same 100,000 original paying households. Ordinary conversion and churn
may still occur under that baseline. Its incremental value is zero by definition;
the treatment differences are invented, not measured counterfactual effects.
They are forecasts for comparing options, not experiment observations or
confidence intervals. A real analysis must estimate organic changes as well.

| Model input | A: voluntary | B: firm | C: guided |
|---|---:|---:|---:|
| Incremental extra members active at month three | 12,000 | 22,000 | 18,000 |
| Incremental standalone memberships active at month three | 4,000 | 12,000 | 9,000 |
| Original paying households cancelled because of intervention | 1,000 | 6,000 | 3,000 |
| Incremental monthly support cost at month three, CAD | 20,000 | 100,000 | 70,000 |

For this model, the extra-member fee is the publicly announced CAD$7.99 per month.
[NF-01] **Exercise assumptions:** each new standalone membership generates CAD$12
per month, and each cancelled original membership loses CAD$16 per month. These
two values are synthetic revenue before refunds, not advertised Canadian plan prices.
All amounts exclude tax. Active extra members and standalone memberships are
mutually exclusive outcomes among the modeled borrower households. Every extra
member has a retained payer; no extra-member revenue remains attached to a
cancelled payer. Ignore downgrades and subsequent cancellation for this first model.

Calculate a monthly incremental balance at the end of month three:

`extra members × 7.99 + standalone memberships × 12 − cancelled payers × 16 − support cost`

This is subscription revenue less one modeled operating-cost category. It is
**not profit, contribution margin, lifetime value, or cumulative 90-day cash
flow**: it omits content and delivery costs, refunds, advertising, acquisition, setup
expense, and the path taken to the ending state. Do not multiply by three and
call the result observed quarter revenue. A richer model may be needed for your
final decision, but begin by making this limited model internally consistent.

Compute the balance for each option. Then identify the uncertain input that most
threatens your preferred option. Show one break-even calculation or sensitivity
range. State what stays constant when you vary that input and why the assumption
may be unrealistic. Do not attach statistical significance to these synthetic
forecasts.

## Exhibit 3 — release after a provisional recommendation

**Exercise assumption — synthetic, not company data:** A design review identifies
a credible downside scenario for guided transition C. If recovery remains too
confusing, month-three incremental cancellations could be 6,000 instead of
3,000, and monthly support cost could be CAD$110,000 instead of CAD$70,000.
Keep C's other inputs unchanged for the stress calculation. Nothing new has been
observed about A or B; their original forecasts remain uncertain too.

Recalculate C and decide whether to retain it, narrow it, switch options, or
pause exposure. The scenario does not tell you its probability or whether a
redesign will resolve it. Describe the smallest useful investigation and a
decision threshold that would let the team distinguish a fixable onboarding
problem from a strategy whose economics or customer impact are unacceptable.

Explain how you would avoid overreacting to a memorable negative scenario while
still protecting customers. If you use an expected-value calculation, declare
your invented probability and show how the conclusion changes when it moves.

## Measurement and decision questions

Work through these sequentially with your coach:

1. What is the decision, whose problem matters first, and what evidence supports
   that focus? Which assumed customer behavior has the weakest foundation?
2. How does each option change the payer's and borrower's incentives? Why might
   an apparently successful conversion merely move revenue between products?
3. What does Exhibit 2 establish under its assumptions? Which excluded cost or
   behavior is most likely to reverse the ranking?
4. What is your provisional recommendation, including a rejected alternative?
5. After Exhibit 3, what changes in your recommendation or confidence?
6. What comparison would estimate incrementality? Define assignment and analysis
   units, eligibility before treatment, contamination risks between connected
   households, and a feasible observation window for delayed churn.
7. What would protect legitimate viewers while measuring monetization? Define a
   failure metric with a denominator, a way to audit mistaken restrictions, a
   response owner, and a stop threshold. A target is your proposal, not company policy.

## Final deliverable

Write a 600–900 word decision memo, plus a compact calculation table. Include a
segment, objective, source-backed facts, explicit assumptions, option comparison,
chosen rollout, measurement plan, guardrails, and a reversal condition. Name the
next action and the function responsible. Separate your recommendation from what
you believe the real company might later have done.

For an advanced extension, add a month-by-month cash-flow model with delayed
conversion and repeat churn, or examine how multi-borrower households break the
one-to-one model. Invented extensions must stay labeled. Finish by naming what
you would need to learn before applying this reasoning to another market.
