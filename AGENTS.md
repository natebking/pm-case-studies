# Authoring rules

This is a public, independently authored teaching repository. Use public sources
that readers can inspect without a paid subscription or private account. Do not
import private course materials, licensed archives, meeting notes, personal
records, or employer/client documents.

- Read `docs/CASE-STANDARD.md` before authoring a case.
- Apply `docs/SOURCE-POLICY.md` to authoring and quiz generation. Publicly
  accessible is not synonymous with public domain. Never transform private
  coaching content into a public case by paraphrasing or changing names.
- Cite factual claims with stable source IDs such as `[GL-01]`; record the URL,
  publisher, publication date, access date, locator, supported facts, and limits
  in the case's `sources.json` and readable `sources.md`.
- Separate reported facts, calculations, interpretations, and exercise assumptions.
  Never present invented operating data or dialogue as company evidence.
- Set a historical evidence cutoff. Later events belong in facilitator notes.
- Write original prose. Link to source works; do not copy their bodies or assets.
- Keep learner cases separate from facilitator analysis. Do not grade agreement
  with the historical decision as correctness.
- Run `python3 scripts/check.py` and `python3 scripts/build.py` before publishing.
  Review both generated learner and facilitator packets for source and spoiler leaks.
- Stage changed files explicitly. Commit and push completed authorized changes.
