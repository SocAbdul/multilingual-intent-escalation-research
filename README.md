# When should a multilingual support agent ask a human?

Open research log by **Abdullah Fasih** (Data Science student, Universitat Oberta de Catalunya; ORCID [0009-0004-1764-0204](https://orcid.org/0009-0004-1764-0204)).

**Research line:** multilingual AI for local commerce and digital inclusion.
**Question under study:** how do intent-detection / support-agent systems fail differently by language (English vs Spanish, Catalan, Urdu and other less-resourced languages), and what human-escalation rule fixes it in practice?

This repository is the public process record: literature notes, dataset audits, reproducible code, raw results, figures and a LaTeX manuscript draft, updated weekly. Small dated commits, including dead ends — the history is the evidence of the work.

Related practical project: [multilingual-ai-agents-local-commerce](https://github.com/SocAbdul/multilingual-ai-agents-local-commerce).

## Status (2026-12-28, week 1 of ~10)

- Literature and venue map done: [`notes/literature-map.md`](notes/literature-map.md), [`notes/venues.md`](notes/venues.md)
- Three candidate sub-questions scored; one recommended: [`notes/subquestions.md`](notes/subquestions.md)
- **Recommended sub-question:** *Does one global confidence threshold for human escalation create unequal error rates by language — and does a per-language threshold, calibrated on a small dev set, equalise risk at the same automation rate?*
- Next: freeze question + hypotheses, audit the dataset, preregister before final experiments.

## Rules I hold this work to

- Real, public, audited data only; synthetic data, if ever used, is labelled as such.
- Every number comes from executed, reproducible code (seeds, pinned environment, one command to regenerate figures/tables).
- Literature is cited only when actually read; reading level is noted honestly.
- Negative results and limits are reported, not hidden.
- No personal customer data. Any future field data: anonymised, with consent.
- Target: a legitimate peer-reviewed student workshop / conference venue. No predatory venues, no pay-to-publish without review.

## AI-use disclosure

AI tools (Muse) assist with literature search, code drafting, analysis and writing under the author's direction. The author reviews, understands and is responsible for all content, results and claims. AI use will be disclosed to any venue according to its policy.

## Layout

- `notes/` — literature map, venues, sub-question scoring
- `weekly-log/` — dated weekly progress entries
- `code/` — reproducible scripts (figure generation first; experiments next)
- `figures/` — versioned figures
- `paper/` — LaTeX manuscript draft and references
