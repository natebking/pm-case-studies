# PM Case Studies

Public-source product management cases for deliberate practice with an AI, a
study partner, or a facilitator. Make a decision, defend it with evidence, test
its assumptions, and revise it when conditions change.

These are original teaching simulations, grounded in cited public material.
Reported facts, calculations, interpretations, and invented practice data are
explicitly separated. No subscription, course enrollment, API key, or coding
setup is needed to practice.

## Start a session in two minutes

1. Pick a case below and open its **Learner packet**. Use GitHub's download-raw-file
   button to save the Markdown file, or download the [complete ZIP](https://github.com/natebking/pm-case-studies/archive/refs/heads/main.zip)
   and open its `practice/` folder.
2. Upload that one learner packet to your AI chat. If file uploads are unavailable,
   paste its contents. Do not upload the facilitator packet for a first attempt.
3. Send: **“Run this case as my coach. Follow the coaching instructions in the
   packet, ask one question at a time, and wait for my answer.”**
4. After submitting your decision memo, ask for rubric-based feedback. Then upload
   the facilitator packet for a worked debrief and a second attempt.

For a fixed edition, use the [versioned release](https://github.com/natebking/pm-case-studies/releases/latest).
AI behavior varies; if it gives away the answer, start a fresh chat and use
interview mode. The packet contains the evidence needed for the exercise, so
browsing is optional and should stay off during the historical simulation.

## Choose a case

Prefer fresh examples and individual knowledge checks? Upload the standalone
**[AI quiz generator](practice/quiz-generator.md)** and say: “Generate a 15-minute
quiz on PM experimentation. Ask one question at a time, adapt to my answers, and
assess my reasoning.” It can create fictional scenarios, variations on an uploaded
public case, or new cases using verified public sources. It includes instructions
for withholding answers, checking calculations, adapting difficulty, and testing
transfer after feedback. No private course material is needed.

| Case | Practice focus | Time | Start / debrief |
|---|---|---|---|
| Netflix: paid sharing | Monetization strategy, customer trust, rollout economics | 75–90 min | [Learner packet](practice/netflix-paid-sharing-learner.md) · [Facilitator](practice/netflix-paid-sharing-facilitator.md) |
| Duolingo: retention investment | Growth, cohort measurement, learning quality | 75–90 min | [Learner packet](practice/duolingo-retention-learner.md) · [Facilitator](practice/duolingo-retention-facilitator.md) |
| GitLab: pricing and platform value | SaaS packaging, retention, migration tradeoffs | 75–90 min | [Learner packet](practice/gitlab-pricing-learner.md) · [Facilitator](practice/gitlab-pricing-facilitator.md) |

Netflix is intermediate; Duolingo and GitLab are advanced. New to PM? Begin with the [practice guide](docs/PRACTICE-GUIDE.md)
and ask your coach to explain one unfamiliar term at a time. Experienced learners
can use the 30-minute interview mode or the extended sensitivity questions.

## What is inside

- Decision briefs with a historical evidence cutoff, competing options, exhibits,
  uncertainty, quantitative exercises, and a final decision memo.
- Claim-level source IDs, public URLs, exact source locators, publication dates,
  access dates, and limits on what the evidence establishes.
- Facilitator notes with checked calculations, branching challenges, multiple
  defensible answers, and a shared [scoring rubric](docs/RUBRIC.md).
- Portable [AI coaching instructions](prompts/coach.md), a [decision memo template](templates/decision-memo.md),
  and a [session record](templates/session-record.md) you can keep privately.
- Editable case files, a [new-case template](templates/new-case.md), and a
  dependency-free Python build that regenerates all upload packets.

The cases support rigorous practice through traceable evidence and inspectable
reasoning. They are AI-assisted original educational materials, not peer-reviewed
academic cases or company-endorsed accounts of internal decisions. The
[review record](docs/REVIEW.md) states what was checked and what remains uncertain.

## Reuse, corrections, and contribution

Original teaching content is **CC BY 4.0**; the Python tools are **MIT licensed**.
Linked source works and company marks retain their own rights. See [LICENSE](LICENSE)
and [source methodology](docs/METHODOLOGY.md). You may adapt the cases and use them
with an AI under those licenses; preserve citations, assumption labels, and attribution.

The [source policy](docs/SOURCE-POLICY.md) excludes private coaching and course
material. Public coach-authored sources are eligible under the same citation and
reuse rules as other public sources; public accessibility does not mean public domain.

To propose a correction or a new case, read [CONTRIBUTING.md](CONTRIBUTING.md).
Keep your own answers outside a public fork unless you intend to publish them.

## Build locally (optional)

Requires Python 3.10 or later; no third-party packages.

```sh
git clone https://github.com/natebking/pm-case-studies.git
cd pm-case-studies
python3 scripts/check.py
python3 scripts/build.py
python3 scripts/build.py --check
python3 scripts/build.py --archive
```

`practice/` contains the generated upload packets. `dist/` contains the complete
release ZIP, a per-file checksum manifest inside it, and the ZIP's SHA-256 file.
The build never fetches or packages third-party source bodies.
