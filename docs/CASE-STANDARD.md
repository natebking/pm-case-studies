# Case standard

Cases are original public-source decision simulations. They are designed for
serious practice; they do not claim academic accreditation, peer review,
company endorsement, or knowledge of private deliberations.

Each case directory has:

1. `case.json`: id, title, version, difficulty, estimated_minutes, decision_date,
   evidence_cutoff, learning_objectives (array), tags (array).
2. `learner.md`: a substantive decision brief, role and decision rights, public
   context, alternative strategies including a baseline, constraints explicitly
   marked as hypothetical, at least three exhibits, uncertainty, quantitative
   work, staged decision questions, and a concrete final deliverable.
3. `facilitator.md`: spoiler warning, learning goals, a 60–90 minute teaching
   plan, calculations with units, multiple defensible recommendations, common
   errors, staged challenge prompts, and grading anchors. Separate any historical
   outcome from the decision-time analysis and identify its limitations.
4. `sources.json`: array of source objects, each containing id, title, publisher,
   url, published (ISO date or honest unknown), accessed (ISO date), locator,
   supports (array of concise facts), limitations, and `phase` (`decision` or
   `outcome`). Use at least four publicly accessible primary sources where
   feasible; disclose concentration and missing perspectives.
5. `sources.md`: human-readable source notes using the same source IDs and URLs.

## Evidence rules

Use source IDs at the point of each reported fact. Tie figures to a period,
population, denominator, unit, geography, and definition where available.
Use the earliest date the information was publicly available, not the period it
describes, when checking the evidence cutoff. Inspect the full relevant source,
not a search snippet. Do not backdate a current dynamic page. For an undated or
substantively updated source, exclude it from decision-time evidence unless a
dated primary document independently establishes the needed fact.

Company reports describe what the company said; distinguish that from independent
validation or causal proof. Record gaps rather than inventing evidence. An
observational association, before/after result, or management explanation cannot
by itself establish causation. A historical simulation may discuss a publicly
announced choice; the learner's role and remaining decisions must be clearly
fictional and internally consistent with the cutoff.

## Four labels

- **Reported fact:** attributed to a public source with its limitations.
- **Derived calculation:** formula, inputs, units, and rounding stated.
- **Interpretation:** the author's reasoned reading, open to challenge.
- **Exercise assumption:** invented solely for practice, never company data.

Every synthetic table must state “Exercise assumptions — synthetic, not company
data.” Every staged shock or stakeholder statement must also be labeled as an
exercise assumption. No fabricated quotations attributed to real people.

## Depth and assessment

The case must have a real conflict among customer value, business outcomes, and
feasibility. Require a segment choice, a rejected alternative, a calculation or
sensitivity analysis, an experiment or rollout design, explicit guardrails, and
a decision-reversal condition. Give enough data to reason, and enough uncertainty
to prevent a mechanical answer. Provide definitions for specialist terms.

Suggested size: 1,200–2,000 words for the learner brief and 800–1,500 for the
facilitator. Depth and coherence matter more than word count. A sample answer
illustrates reasoning; it is never the sole correct company strategy.

Use the shared rubric in `docs/RUBRIC.md`. Facilitators can judge reasoning under
uncertainty, but cannot certify job readiness from one simulated case.

## Review and reproducibility

Manually verify every decision-critical claim and figure against its public
source. Check chronology, source bias, math, scenario labels, links, and learner
packet spoiler isolation. Automated checks cover structure and consistency;
they cannot validate the truth of a source or the quality of a recommendation.
Document actual review in `docs/REVIEW.md`, including unresolved limitations.
Keep third-party source works outside the distributed package.
