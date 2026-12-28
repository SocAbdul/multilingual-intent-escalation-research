# Three candidate sub-questions, scored (2026-12-28)

Scores 1–5 are the author's judgement after the week-1 literature map, not measurements. Criteria: novelty, data available today, feasibility in 8–12 weeks, actionable value for a real shop/service.

## A. One threshold, unequal errors? (RECOMMENDED)

*Does a single global confidence threshold for human escalation create unequal error rates by language (English vs Spanish vs Urdu on MASSIVE) — and does a per-language threshold calibrated on a small dev set equalise risk at the same automation rate?*

- Novelty 4 — accuracy-by-language is common; risk–coverage fairness of the escalation rule is not.
- Data 5 — MASSIVE is parallel across en/es/ur, gold intents, public.
- Feasibility 5 — frozen multilingual encoder / embeddings + logistic head; CPU-feasible; clear baselines.
- Actionable value 5 — output is a recipe: "calibrate one threshold per language on ~N dev examples" with the cost of not doing it, in numbers.
- **Total 19/20**

## B. The missing Catalan intent dataset

*Can a small, human-validated Catalan intent test set (translated + native-speaker checked) reveal failures that Spanish results hide?*

- Novelty 4 — no public gold Catalan intent set found; MASSIVE has no Catalan.
- Data 2 — the dataset must be built and validated; translation quality is a confound.
- Feasibility 3 — doable, but validation with speakers is the bottleneck in 8–12 weeks.
- Actionable value 4 — directly relevant to Barcelona services.
- **Total 13/20** — strong cycle-2 candidate, or an extension of A if time allows.

## C. Script variation: Urdu vs Roman Urdu

*How much does intent detection degrade when Urdu is written in Roman script, as many users actually type — and does transliteration or script-aware training recover it?*

- Novelty 4 — real deployment failure mode, thin literature.
- Data 2 — Roman Urdu gold data is scarce; synthetic transliteration must be labelled and validated.
- Feasibility 3 — transliteration quality decides everything.
- Actionable value 4 — messaging apps are where this bites.
- **Total 13/20**

## Recommendation

Start with **A**. It is the only one that produces a defensible, actionable result inside one cycle with data that already exists, and B/C become grounded follow-ups instead of guesses. Author validation pending (≤15 min); if no objection, week 2 freezes A, its hypotheses and the dataset audit.
