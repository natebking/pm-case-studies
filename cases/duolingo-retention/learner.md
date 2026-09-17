# Duolingo: What Should the Next Product Team Optimize?

## Decision brief

It is March 1, 2024. Duolingo has just reported a year of rapid growth. You are the **fictional Group Product Manager for Language Learning Growth**. This role, team, budget, operating data, and decision meeting are exercise assumptions; they do not describe Duolingo's actual organization or private deliberations.

Your assignment is to recommend how one cross-functional team should spend the next two quarters. Three routes compete for the same people:

1. make the daily habit and social loop stronger;
2. improve advanced English course depth and measurable learning; or
3. expand the higher-priced, AI-powered Max experience.

A shorter daily action could lift retention while reducing meaningful practice. Deeper lessons could improve mastery but add friction. Premium AI could fund future investment while restricting useful support or introducing quality failures.

The **evidence cutoff is February 29, 2024**. Treat every fact below as knowable by then. Do not use later results when making the initial decision.

## Your authority and constraints

**Exercise assumptions — synthetic, not company data.** You control one 24-full-time-equivalent team for two quarters. Choose one primary program; unused capacity may support reliability, instrumentation, or a small test. You can select the first segment, experiment, and rollout recommendation. You cannot change the mission, set company-wide prices, or authorize global launch.

The team must ship an interpretable experiment within eight weeks and cannot fully build more than one option. Finance asks for a one-year contribution view, Learning for a measured outcome, and Growth for Day-28 retention.

Definitions used in the case:

- **Day-28 retention:** percentage of a starting cohort active on day 28.
- **Percentage point (pp):** absolute rate change; 20% to 21.8% is +1.8 pp, or +9% relative.
- **Learning win:** a modeled additional learner crossing a pre-set mastery threshold under the exercise's measurement assumptions; not a Duolingo-reported metric or an observed causal result.
- **Incremental contribution:** attributable revenue minus transaction and variable serving costs, before fixed program cost.

## What the public record says

Duolingo's mission is to develop the best education in the world and make it universally available. Its freemium model keeps learning content available without payment. The company said subscribers represented 8.3% of trailing average MAUs, while free users supplied scale, word of mouth, and more than one billion daily exercises for experimentation and machine learning [DU-02].

For Q4 2023, Duolingo reported 88.4 million MAUs, 26.9 million DAUs, and 6.6 million paid subscribers, up 46%, 65%, and 57% year over year. Full-year revenue was $531.1 million, up 44%, and R&D expense was $194.4 million, up 29% [DU-01] [DU-02]. The company said its internally measured operating metrics were not independently validated and methods could change [DU-01].

Management named three relevant 2024 priorities: immersive lessons plus gamification and social features; efficacy, especially for English learners; and free, Super, and Max tier experiments. Advanced English content had launched in 17 courses [DU-01]. This public agenda does not reveal actual team allocation.

Roughly 20 million DAUs had a streak of at least seven days and roughly 5 million had one of at least 365 days in December 2023 [DU-02]. A 2021 registration filing described streaks, leaderboards, and other game mechanics as integrated with the learning experience [DU-03]. That documents a product approach; it does not establish that any new habit intervention will improve proficiency. The possibility that retention and learning intensity diverge is a hypothesis to test in this exercise.

In its Q3 2022 shareholder letter, Duolingo described Practice Hub drills reviewing earlier units and practicing speaking and listening, alongside redesigned advanced English content [DU-04]. Those descriptions establish product direction, not independent evidence of learning gains.

In March 2023, Duolingo announced Max, a higher tier using GPT-4 for Explain My Answer and Roleplay, initially on iOS in the United States and select markets [DU-05]. In May it described using GPT-4 to accelerate intermediate and advanced course-content creation [DU-06]. That filing does not establish a specific human-review workflow or generated-content error rate. Max still reached only part of the user base at year end, and the 10-K described accuracy, bias, implementation, and reputation risks [DU-02].

## The alternatives

**A. Habit with purpose (18 FTE).** Give new free English learners a low-pressure streak and friend-accountability loop plus a weekly meaningful-practice checkpoint. Early consistency could create more chances to learn and subscribe; the streak could also displace mastery.

**B. Deeper English (22 FTE).** Give active intermediate English learners advanced speaking and listening, a common mastery check, and human-reviewed AI-assisted content. Better learning could build trust and retention; delivery is slower and lessons may add friction.

**C. Max expansion (20 FTE).** Expand AI explanations and roleplay for eligible intermediate Spanish and French non-subscribers. Differentiated tutoring could fund more learning investment; model cost, wrong feedback, and restricted access could damage trust.

**D. Baseline and instrument (8 FTE).** Standardize learning and retention measurement before a major bet; return 16 FTE to other funded work. This reduces measurement risk but delays action during fast growth.

## Exhibit 1 — public operating context

| Metric | Q4 or FY 2023 reported value | Comparison | Why it matters |
|---|---:|---:|---|
| MAUs, Q4 average | 88.4 million | +46% YoY | Large top of funnel |
| DAUs, Q4 average | 26.9 million | +65% YoY | Engagement growing faster than MAUs |
| Paid subscribers, period end | 6.6 million | +57% YoY | Monetization growing rapidly |
| FY revenue | $531.1 million | +44% YoY | More ability—and pressure—to reinvest |
| FY R&D expense | $194.4 million | +29% YoY | Product capacity is material but finite |

The values are **reported facts**; “Why it matters” is **author interpretation**. Sources: [DU-01] [DU-02]. Q4 MAU and DAU are averages over the three months ended December 31, 2023; paid subscribers are measured at period end. The three user metrics do not share the same denominator or timing. A **derived calculation** gives a Q4 DAU/MAU engagement ratio of `26.9 / 88.4 = 30.4%`, rounded to one decimal. That ratio is descriptive, not a retention rate and not causal evidence.

## Exhibit 2 — what each route promises and leaves unknown

| Route | Public evidence available by cutoff | Decision-critical unknown |
|---|---|---|
| Habit/social | Large streak population; filing describes game mechanics integrated with learning [DU-02] [DU-03] | Will a new loop increase meaningful practice rather than minimal activity? |
| Learning depth | Company committed to advanced English and described review, speaking, and listening drills [DU-01] [DU-04] | Which learning gain will be detectable within two quarters, and for whom? |
| Max | Higher tier offered AI explanations and roleplay; limited rollout remained [DU-05] [DU-02] | Will conversion cover build and serving cost without eroding trust or access? |
| Baseline | Duolingo described high-volume testing as a core capability [DU-02] | Is waiting for cleaner measurement more valuable than learning through a bounded launch? |

**Interpretation.** The table organizes public disclosures into a decision frame. It is not evidence of Duolingo's internal option set.

## Exhibit 3 — planning model

**Exercise assumptions — synthetic, not company data.** The figures describe one hypothetical 10,000,000-learner portfolio over one year. Each option targets a different eligible subset; the common portfolio is a planning denominator, not proof that raw lifts from different segments are comparable. Effects are absolute percentage-point changes unless stated otherwise. “Reach” means the share of that portfolio exposed to a complete treatment. Fixed program cost includes the two-quarter build and one-year fixed operations. All monetary values are USD. The $78 Max value is incremental one-year contribution after variable AI serving and transaction costs, relative to the learner's otherwise expected spending.

| Input | A. Habit | B. Deeper English | C. Max expansion | D. Baseline |
|---|---:|---:|---:|---:|
| Treatment reach | 65% | 40% | 20% | 0% |
| Expected Day-28 retention change | +1.8 pp | +0.7 pp | -0.3 pp | 0 pp |
| Assessment completion among reached learners | 45% | 60% | 35% | — |
| Mastery-rate change among assessment completers | +0.5 pp | +6.0 pp | +2.0 pp | 0 pp |
| Direct paid-conversion change among reached learners | 0 pp | 0 pp | +1.4 pp | 0 pp |
| Contribution per incremental retained learner | $4.032 | $4.032 | $4.032 | — |
| Contribution per incremental Max subscriber | — | — | $78 | — |
| Fixed program cost | $1.40M | $2.00M | $1.80M | $0.55M |

The retained-learner contribution of $4.032 is itself a **derived exercise value**: `4% × $72 paid contribution + 96% × $1.20 free contribution = $4.032`. It assumes each incremental retained learner follows the same monetization mix. Do not mistake it for reported Duolingo economics.

For arithmetic, assume assessment completion and the tested population remain
identical between treatment and control, and the mastery lift applies to that
fixed group. Assume zero measurable mastery change among non-completers. These
strong assumptions make the learning-win calculation possible; a real experiment
must test them and avoid treating selected completers as a causal population.
For C, assume the negative retention effect concerns learners outside the direct
Max-conversion group. The two contribution terms are therefore additive in this
model; if those groups overlap or Max substitutes for another paid tier, estimate
the joint effect before summing. The mapping from Day-28 retention to one-year
contribution is also a scenario assumption, not established persistence.

For A, B, and C, calculate:

1. incremental Day-28 retained learners: `eligible cohort × reach × retention change`;
2. learning wins: `eligible cohort × reach × assessment completion × mastery-rate change`;
3. direct incremental paid subscribers, where applicable;
4. one-year incremental contribution before fixed cost and net contribution after fixed cost.

Then find the Max conversion lift at which C's net contribution becomes zero, holding all other C assumptions constant. Show units and round people to the nearest thousand, money to the nearest $1,000, and rates to two decimal places.

## Stage 1 — commit before seeing the pilot

Prepare a recommendation for the fictional investment council. Your initial answer must:

- choose a first target segment and one primary route, including the baseline if warranted;
- reject at least one serious alternative and state the opportunity cost;
- show the Exhibit 3 calculations and one sensitivity;
- define a primary outcome, a learning-quality metric, a business metric, and at least two guardrails;
- propose an eight-week experiment and a second-quarter rollout rule;
- state one condition that would reverse your decision.

Do not maximize a single column mechanically. Challenge the assumptions and explain which uncertainty you want the experiment to resolve.

## Stage 2 — pilot shock

Read this only after making the Stage 1 choice.

**Exercise assumptions — synthetic, not company data.** Four weeks into separate, small, non-overlapping prototypes, the analytics team reports directional results. Samples are too small for a final launch decision, and the three tests used different eligible populations.

| Prototype | Directional result | New concern |
|---|---|---|
| Habit with purpose | Forecast Day-28 retention +2.1 pp; share completing exactly one short review on active days +9.0 pp | Weekly mastery-check attempt rate -6.0 pp; mastery among those who attempted was unchanged |
| Deeper English | Forecast Day-28 retention +0.4 pp; mastery +7.5 pp among assessment completers | Lesson completion -2.0 pp; content-error reports 1.1% vs 0.3% in control |
| Max expansion | Paid conversion +1.7 pp; roleplay completion +12% relative | Day-28 retention -0.2 pp; complaints that useful explanations were paywalled rose from 0.4% to 0.9% of exposed learners |

Revise or defend your recommendation. Specify what you would stop, repair, or test next. If you continue a route despite a harmed metric, explain why, set a numerical limit, and name the decision date. End with a one-page memo or a five-slide outline that the investment council could act on.

## Evidence boundary

All cited sources are public and company-originated. They reveal reported performance, product descriptions, and management claims, not private causality or team-level economics. The exercise assumptions make the decision calculable; they are not estimates of Duolingo's actual data. A strong recommendation keeps these lanes separate and makes uncertainty visible.
