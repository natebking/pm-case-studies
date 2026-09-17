# Review record

## Quiz generation and source-separation audit — September 17, 2026

For edition 1.1.0, added a standalone generator for fresh fictional scenarios,
variations on public cases, and short newly researched public-source quizzes.
The prompt defines individual questioning, delayed answers, adaptive difficulty,
assessment boundaries, and a transfer check. This extends the existing case-coach
instructions; it does not imply that a model or learner study was run.

A second static prompt review checked these behaviors and packet completeness.
It caught and resolved a conflict between diagnostic mode's delayed feedback and
the general hint rule. Diagnostic and interview modes now defer hints until debrief;
coached mode can use hints with assistance recorded.

A separate agent audited the published v1.0.0 commit `26a5495`, its 43 tracked
files, and all reachable history (one commit at that point). No private coaching
or course-source material, private links or identifiers, completed learner
records, source bodies, transcripts, screenshots, or archive copies were found.
The blank private-practice template contains no learner data.

The 19 case source records comprise 8 SEC-hosted filings, 5 Netflix publications,
3 GitLab publications, 1 Duolingo investor announcement, 1 GitHub publication,
and 1 GitLab investor PDF on its document CDN. No coach-authored source appears
in these registries. Source records contain URLs, dates, locators, short factual
summaries, and limitations. The audit checked recorded provenance and distributed
contents, not permanent future URL access or every source's copyright status.

**Authoring-process boundary:** an initial sizing check viewed headings and word
counts from a separate private casebook to gauge depth. Its case bodies were not
read or copied for these public cases. Research and case prose were produced from
public sources and labeled exercise assumptions. This process history is distinct
from what the Git audit can independently establish; the audit is not a claim of
zero conceptual similarity to any private course.

The new source policy and generator reiterate exclusion of private course inputs.
Public coach-authored works may be used only through their verified public
publication and applicable reuse terms. Public accessibility does not establish
public-domain status. See [the source policy](SOURCE-POLICY.md).

## Initial edition — September 17, 2026

This edition was researched, drafted, and reviewed with AI assistance. A second
agent reviewed the Netflix case and shared coaching/rubric instructions; the
coordinating editor reviewed the GitLab and Duolingo drafts against public
sources and checked their quantitative models. This was an AI-assisted editorial
review, not human peer review, company review, or learner-outcome validation.

| Area | Review performed |
|---|---|
| Source support | Opened public source bodies and checked the material claims, figures, dates, and source locators. Source notes retain issuer bias and metric limitations. |
| Historical evidence | Checked publication timing against each cutoff. Excluded the undated GitLab pricing FAQ and its uncorroborated true-up mechanics. Excluded the July 2023 Netflix profile-transfer amendment from the February exercise. Replaced three Duolingo blogs with dated SEC filings because the live pages had later modification dates and no pre-cutoff capture was verified; removed unsupported experiment and workflow details. |
| Calculations | Recomputed all three Netflix balances and break-evens; GitLab ARR, retained seats, sensitivity, and account-credit example; Duolingo reach, retention, mastery, contribution, and Max break-even. |
| Assumptions | Clarified Netflix's counterfactual deltas and separated support cost from refunds. Clarified GitLab's cost horizon and finance floor. Made Duolingo's completion-selection, monetization-overlap, and retention-persistence assumptions explicit. |
| Teaching consistency | Unified scoring on the shared six-dimension rubric. Retained several defensible strategies and explicit decision-reversal conditions. |
| Packet construction | Learner packets contain learner material, decision-time source notes, coaching instructions, rubric, and templates. Facilitator notes and outcome sources are separate. |
| Automated checks | File structure, source-ID resolution, dates, local file links, generated-packet freshness, and exclusion of outcome IDs/URLs from learner packets. |
| Distribution | Reproducible allowlisted ZIP with per-file SHA-256 manifest; original content and source metadata are included, third-party source bodies are excluded. |

## Limits that remain

- Source coverage is concentrated in company announcements and filings. These do
  not provide independent customer views or private cohort data.
- Synthetic inputs are teaching assumptions, not estimates or forecasts of the
  real companies. Historical outcomes do not validate those inputs.
- Public web pages may change; source notes explain known amendments and limits.
  Publication metadata alone does not establish the exact wording of every older
  page at the historical cutoff.
- Automated checks do not establish source truth, copyright ownership, causal
  validity, or the quality of an argument. No proprietary plagiarism database or
  formal academic review was used.
- No systematic learner study or cross-model coaching benchmark has been run.
  Arbitrary AI models may reveal prior knowledge, ignore instructions, or score
  inconsistently. Use feedback as a teaching aid and inspect its evidence.

Report a correction with the case version, source ID, disputed passage, and
public evidence. Future editions should preserve the correction in the changelog
and update this record with the actual review performed.
