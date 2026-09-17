# Duolingo: What Should the Next Product Team Optimize? — facilitator packet

Case: duolingo-retention · Version: 1.0.0

SPOILERS. Use after the learner has submitted a recommendation, or for facilitation. The learner brief and its evidence remain in the separate learner packet.

---

# Facilitator guide: Duolingo — What Should the Next Product Team Optimize?

> **Spoiler warning:** This guide contains checked calculations, sample recommendations, the staged shock, and post-cutoff outcomes. Do not distribute it with the learner packet before the exercise.

## Purpose

The case asks learners to manage a system in which retention, learning quality, access, and revenue can move in different directions. It is not a prediction contest or a reconstruction of Duolingo's private roadmap. The role, options, capacity, financial model, and pilot are fictional.

Learners should choose a segment before a feature; separate reported facts, calculations, interpretations, and assumptions; compare financial and learning outcomes without inventing an exchange rate between them; design learning-quality guardrails; and revise a decision when its causal story weakens.

## 80-minute plan

| Time | Activity | Focus |
|---:|---|---|
| 0–8 min | Silent read | Mark the four evidence types |
| 8–18 min | Frame the segment | Name the learner and problem |
| 18–32 min | Calculate | Check reach, percentage points, units, and overlap |
| 32–47 min | Recommend in groups | Require a rejected alternative |
| 47–57 min | Design experiment | Require outcomes, guardrails, and thresholds |
| 57–67 min | Reveal Stage 2 | Revise before debate |
| 67–77 min | Decision council | Compare reasoning, not historical agreement |
| 77–80 min | Debrief | Reveal outcome and causal limits |

For 60 minutes, pre-assign the math. For 90 minutes, add a segment-specific experiment review.

## Checked calculations

All inputs are synthetic. The eligible cohort is 10,000,000 learners. Convert percentage-point changes to decimals.

| Result | A. Habit | B. Deeper English | C. Max |
|---|---:|---:|---:|
| Reached learners | 6,500,000 | 4,000,000 | 2,000,000 |
| Incremental D28 retained | 117,000 | 28,000 | -6,000 |
| Learning wins | 14,625 ≈ 15,000 | 144,000 | 14,000 |
| Direct incremental paid subscribers | 0 | 0 | 28,000 |
| Incremental contribution before fixed cost | $471,744 ≈ $472,000 | $112,896 ≈ $113,000 | $2,159,808 ≈ $2,160,000 |
| Net after fixed cost | -$928,256 ≈ -$928,000 | -$1,887,104 ≈ -$1,887,000 | $359,808 ≈ $360,000 |

Formulas:

- A retained: `10,000,000 × 65% × 1.8% = 117,000`. A learning wins: `10,000,000 × 65% × 45% × 0.5% = 14,625`. Contribution: `117,000 × $4.032 = $471,744`.
- B retained: `10,000,000 × 40% × 0.7% = 28,000`. B learning wins: `10,000,000 × 40% × 60% × 6% = 144,000`. Contribution: `28,000 × $4.032 = $112,896`.
- C retained: `10,000,000 × 20% × -0.3% = -6,000`. C learning wins: `10,000,000 × 20% × 35% × 2% = 14,000`. Paid subscribers: `10,000,000 × 20% × 1.4% = 28,000`. Contribution: `28,000 × $78 - 6,000 × $4.032 = $2,159,808`.
- D has no modeled benefit and a **-$550,000** instrumentation cost. Its defensible value is information or avoided harm, which the learner must specify.

For Max break-even, let `x` be conversion lift: `2,000,000 × x × $78 - $24,192 - $1,800,000 = 0`. Thus `x = 0.0116935`, or **1.17 pp**. Ignoring the retention loss produces 1.15 pp; use that difference to discuss small harms at scale.

The model favors C by pricing direct monetization while leaving learning, access, reputation, and information unpriced. Strong learners say so rather than calling C the automatic winner. The learner brief explicitly assumes stable assessment completion, no mastery change among non-completers, and non-overlap between C's retention losses and its incremental Max subscribers. If these assumptions fail, the displayed arithmetic cannot establish causal learning wins or additive contribution; require joint outcomes and an intent-to-treat assessment.

## Defensible recommendations

**A: habit with a learning floor.** Target new free English learners because early churn ends both learning and future word of mouth. Use Day-28 retention as primary, with mastery among all randomized learners—not only assessment completers—as the learning metric. One scale rule: retention +1.0 pp or more, weekly mastery-check attempts down no more than 1.0 pp, and intent-to-treat mastery non-inferior within 0.5 pp. Rejecting C is credible if the learner prioritizes broad access and acknowledges A's negative modeled one-year net.

**B: deeper English as a durable bet.** Target active intermediate English learners because Duolingo had named advanced English as a mission-aligned opportunity [DU-01]. The causal claim that learning will drive recommendation remains a hypothesis. A useful rule: mastery +4 pp or more, Day-28 retention down no more than 0.5 pp, lesson completion down no more than 1.5 pp, and verified content errors below 0.5% of served exercises. Reverse if human review cannot hold the error threshold at planned volume.

**C: fund the system through tutoring.** Target eligible intermediate Spanish and French learners as an exercise segment for Max's publicly described AI features [DU-05]. Protect universal access: do not remove core content or existing help from free users. An illustrative exercise rule is to scale if conversion rises at least 1.20 pp at the assumed $78 contribution after variable cost, retention is non-inferior within 0.3 pp, substantiated AI errors stay below 0.5% of conversations, and access complaints rise no more than 0.2 pp. Reverse if break-even requires moving essential explanations behind the paywall. All numerical scale rules in this guide are proposed teaching thresholds, not Duolingo policy or statistical power calculations.

**D: buy comparability.** This works only if the learner names the measurement failure and a decision date. The option estimates cover different segments, and assessment completion introduces selection. A good D answer standardizes an intent-to-treat mastery measure, runs bounded probes, and commits to choose by May 1. “Collect more data” alone is weak.

A blended answer may use 18 FTE on A and six on measurement or reliability. Two full builds violate the capacity constraint.

## Reading the shock

- **A** beats its retention forecast but use becomes shallower. Unchanged mastery among attemptors is selected evidence because attempts fell 6.0 pp. Pause scale, redesign the meaningful-practice prompt, and measure mastery across all assigned learners.
- **B** beats mastery expectations but creates friction and reported errors. Reports are not verified defects. Narrow the pilot, audit reports, increase human review for high-risk content, and determine whether lower completion reflects productive difficulty or abandonment.
- **C** beats conversion expectations and stays above modeled break-even, but trust complaints rise 0.5 pp. Audit the upgrade surface, separate incremental tutoring from core help, and recompute economics after the repair.

The pilots use different eligible populations and are directional. Reward learners who refuse to rank raw lifts across tests. Ask: “Who vanished from the denominator?”, “What remains free?”, and “Give me a date and threshold for reversal.”

## Common errors

- Treating the shock's 12% relative roleplay-completion change as 12 percentage points.
- Calling DAU/MAU Day-28 retention.
- Applying effects to all 10 million learners without reach.
- Converting learning wins to dollars without an explicit assumption.
- Claiming streaks caused 2023 growth.
- Treating company explanations as independent validation.
- Saying “monitor quality” without a denominator, limit, or date.

## Grading anchors

Use the shared 0–4 rubric in `docs/RUBRIC.md`: **Problem and customer, Evidence discipline, Alternatives and tradeoffs, Quantitative reasoning, Validation and protection,** and **Decision and adaptation**. Case-specific evidence of a strong answer includes an explicit first segment and decision-right boundary; correct source and cutoff treatment; a serious rejected option; the 1.17 pp break-even or an equally relevant sensitivity; an intent-to-treat learning measure with numerical stop rules; and a coherent update after the shock.

Use 0 only for an attempted dimension with no usable reasoning or a fundamental contradiction after clarification; leave an unattempted dimension unassessed. Report a total out of 24 only when all six dimensions are assessed. For each score, record answer evidence, the matched anchor, and one improvement. Do not award points for choosing the later company path. One simulation cannot certify job readiness.

## Historical outcome after the cutoff

Reveal only after Stage 2. In February 2025, Duolingo reported Q4 2024 MAUs of 116.7 million, DAUs of 40.5 million, and 9.5 million paid subscribers. It said DAU/MAU reached 34.7%, one-third of DAUs had a Friend Streak, and Max was available to a majority of users and represented 5% of paid subscribers. It linked Video Call to speaking practice and Max adoption, said AI improved content-production efficiency, and reported gross-margin pressure from generative-AI costs [DU-07].

These disclosures show simultaneous pursuit of social engagement, learning features, AI content, and Max. They do not reveal the March 2024 team allocation, validate the synthetic model, or prove any feature caused growth.

## Limitations

Every source is company-originated: SEC filings and investor materials. The record lacks independent learner and educator views, comparable competitor data, option-level costs, and common long-run proficiency measures. Earlier product descriptions do not establish effectiveness in a new 2024 cohort. Reward plans that close these gaps instead of hiding them.

---

# Public source notes

These are original factual summaries, not copies of the linked works.

## [DU-01] Q4 / FY 2023 Shareholder Letter

Publisher: Duolingo, Inc. (filed with the U.S. Securities and Exchange Commission) · Published: 2024-02-28 · Accessed: 2026-09-17

[Open source](https://www.sec.gov/Archives/edgar/data/1562088/000156208824000048/q4fy23shareholderletter.htm)

Locator: pp. 3-5, 10-13; headings 'Fourth Quarter Highlights,' 'Looking Ahead to 2024,' '2024 Financial Profile,' and 'Definitions'

- Q4 2023 MAU, DAU, paid-subscriber, revenue, and year-over-year growth figures
- FY 2023 revenue, R&D expense, and financial performance
- Management's stated 2024 priorities across engagement, gamification and social features, English efficacy, and subscription-tier experimentation
- Launch of advanced English content in 17 English-teaching courses in Q1 2024
- Definitions and limitations of company operating metrics

Limits: Company-authored investor communication. Several statements are forward-looking, adjusted EBITDA is non-GAAP, and user metrics are internally measured and not independently validated. It does not reveal team-level allocation or causal effects.

## [DU-02] Annual Report on Form 10-K for the year ended December 31, 2023

Publisher: Duolingo, Inc. / U.S. Securities and Exchange Commission · Published: 2024-02-29 · Accessed: 2026-09-17

[Open source](https://www.sec.gov/Archives/edgar/data/1562088/000156208824000050/duol-20231231.htm)

Locator: Item 1, Business, especially pp. 5-15; Item 1A, AI and mission-related risks; Item 7, pp. 65-75

- Mission, freemium model, subscriber penetration, and role of free usage in word of mouth, experimentation, and machine learning
- More than one billion exercises completed daily and approximately 8.3% paid-subscriber penetration of average MAUs over the trailing year
- Streak-population figures as of December 2023
- Max availability to a portion of the user base and AI-related product risks
- 2023 operating metrics, revenue, and R&D expense

Limits: Regulatory filing provides company representations and risk disclosures, not independent validation. Metrics use company definitions; several population and time bases differ. Risk factors describe possibilities rather than observed incidence.

## [DU-03] Registration Statement on Form S-1/A

Publisher: Duolingo, Inc. / U.S. Securities and Exchange Commission · Published: 2021-07-19 · Accessed: 2026-09-17

[Open source](https://www.sec.gov/Archives/edgar/data/1562088/000162828021013980/duolingos-1a1.htm)

Locator: Business section, pp. 126-130, especially 'Our Product Philosophy' and 'Motivating game mechanics'

- Company description of how streaks, leaderboards, and other gamification mechanics integrate with learning features
- Company report that more than half of DAUs had a streak longer than seven days and approximately one million learners had a streak longer than 365 days
- Company attribution of an almost 20% increase in average learning time to the launch of leaderboards
- Description of hundreds of A/B tests used to reduce onboarding and subscription friction

Limits: Fixed, dated SEC filing, but the product descriptions and performance attributions are company representations rather than independent validation. It provides no sample size, confidence interval, experiment design, or basis for the leaderboard attribution. It does not corroborate the later blog's precise 2020 streak-test lifts, which are excluded because the live page was modified after the evidence cutoff and no dated pre-cutoff capture was verified.

## [DU-04] Q3 2022 Shareholder Letter

Publisher: Duolingo, Inc. (filed with the U.S. Securities and Exchange Commission) · Published: 2022-11-10 · Accessed: 2026-09-17

[Open source](https://www.sec.gov/Archives/edgar/data/1562088/000156208822000163/q3fy22duolingoshareholde.htm)

Locator: pp. 4-9, especially 'Practice Makes Perfect' and 'Measuring Efficacy'

- Company strategy framing across growing users, teaching better, growing subscribers, proficiency, and subject expansion
- Q3 2022 company report of 10 million DAUs with streaks longer than seven days and 2.3 million with streaks longer than 365 days
- Practice Hub redesign with daily drills reviewing earlier units and practicing speaking and listening
- Company description of redesigned English courses with advanced content and new immersive exercise types

Limits: Fixed, dated investor filing containing management claims. It does not provide experiment design or establish that the described product changes caused retention or proficiency outcomes. It does not corroborate the later blog's precise spaced-repetition explanation, which is excluded because the live page was modified after the evidence cutoff and no dated pre-cutoff capture was verified.

## [DU-05] 'Duolingo Max' Shows the Future of AI Education

Publisher: Duolingo, Inc. Investor Relations · Published: 2023-03-14 · Accessed: 2026-09-17

[Open source](https://investors.duolingo.com/news-releases/news-release-details/duolingo-max-shows-future-ai-education)

Locator: Announcement body; feature bullets 'Explain My Answer' and 'Roleplay'

- Launch description of Max as a higher subscription tier powered by GPT-4
- Initial Explain My Answer and Roleplay feature descriptions
- Initial availability on iOS in the United States and select markets

Limits: Promotional company announcement issued at launch. It contains no adoption, retention, learning-outcome, model-cost, or controlled-experiment data and cannot establish efficacy.

## [DU-06] Q1 2023 Shareholder Letter

Publisher: Duolingo, Inc. (filed with the U.S. Securities and Exchange Commission) · Published: 2023-05-09 · Accessed: 2026-09-17

[Open source](https://www.sec.gov/Archives/edgar/data/1562088/000156208823000101/duolingo_q1-2023xshareho.htm)

Locator: pp. 4-6, especially 'How AI Fits Into Our Competitive Advantage'

- Company use of GPT-4 to accelerate creation of intermediate and advanced language-course content
- Company statement that GPT-4 could generate sentences and exercises in seconds, freeing its experts to focus on other course improvements
- Company description of combining GPT-4 with proprietary machine-learning systems rather than using it off the shelf
- Early-stage status and planned broader testing of Max

Limits: Fixed, dated investor filing containing management claims, not audited productivity or quality evidence. It gives no generated-content error rate, cost comparison, human-review workflow, or causal learning measure. The later blog's detailed prompt, editing, and quality-correction workflow is excluded because the live page was modified after the cutoff and no dated pre-cutoff capture was verified.

## [DU-07] Q4 / FY 2024 Shareholder Letter

Publisher: Duolingo, Inc. (filed with the U.S. Securities and Exchange Commission) · Published: 2025-02-27 · Accessed: 2026-09-17

[Open source](https://www.sec.gov/Archives/edgar/data/1562088/000156208825000039/q4fy24duolingo12-31x24shar.htm)

Locator: pp. 4-8 and 10-14; sections 'User growth,' 'Monetization,' and 'Profitability and operational efficiency'

- Q4 2024 MAU, DAU, paid-subscriber, and DAU/MAU figures
- Company statements about Friend Streak adoption and Max availability and subscriber share
- Company description of Video Call's role and AI-assisted content-production efficiency
- Reported gross-margin pressure from generative-AI costs

Limits: Post-cutoff company investor communication used only for facilitator outcome discussion. It reports a bundle of concurrent initiatives and cannot identify causal effects or reveal the actual March 2024 allocation decision.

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
