# Contributing

Corrections and carefully sourced new cases are welcome. For a factual issue,
identify the case/version, source ID, disputed passage, public evidence, and
proposed correction. Avoid publishing personal learner records or private data.

For a new case, follow [the case standard](docs/CASE-STANDARD.md) and
[authoring worksheet](templates/new-case.md). Read the actual sources, retain
chronology, mark synthetic data, and supply facilitator notes with checked math
and more than one defensible strategy. Each new case must work without a private
course, paid archive, or company access.

Before a pull request:

1. Review every material claim and figure against its cited public source.
2. Check alternative arguments, assumptions, and source limitations.
3. Run `python3 scripts/check.py`, then `python3 scripts/build.py`, then
   `python3 scripts/build.py --check`.
4. Open the generated learner packet and verify it stands alone and excludes
   facilitator answers and outcome sources.
5. Update the review record and changelog for meaningful changes. Describe the
   validation performed and any remaining limitations in the pull request.

Contributions are offered under the repository's applicable content or software
license. Do not submit third-party bodies, images, or assets without compatible
rights and explicit attribution. Source links do not transfer source copyright.
