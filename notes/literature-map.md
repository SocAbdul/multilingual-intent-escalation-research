# Literature map — week 1 (2026-12-28)

Reading level is stated honestly: **A** = abstract + key tables/figures screened this week, full read scheduled before citing in the manuscript; **F** = full text read. Nothing here is cited in a paper yet.

## 1. Multilingual intent datasets

1. **FitzGerald et al. (2022), MASSIVE** — 1M parallel utterances, 51 languages, 60 intents, 55 slots, localised from SLURP by professional translators; XLM-R/mT5 baselines. *Key for us:* includes `es-ES` and `ur-PK` but **no Catalan** — checked against the released language list. Germanic/Latin-script languages perform best; pretraining data volume tracks performance. (A) arXiv:2204.08582
2. **Bastianelli et al. (2020), SLURP** — English seed dataset MASSIVE was localised from; 18 domains. (A)
3. **Larson et al. (2019), CLINC150** — 150 intents, 10 domains, 22,500 in-scope + 1,200 out-of-scope queries. Classifiers do well in-scope and struggle to detect out-of-scope: the escalation problem in miniature. English only. (A) arXiv:1909.02027
4. **Casanueva et al. (2020), BANKING77** — 13,083 queries, 77 fine-grained banking intents; fine-grained confusion is the hard case. English only. (A) arXiv:2003.04807
5. **Liu et al. (2019), HWU64 / MultiATIS++ lineage** — home-assistant intents; multilingual variants show transfer gaps. (A)
6. **Larson et al. (2022), survey of intent/slot datasets** — 50 corpora catalogued; most benchmarks are English, few cover less-resourced languages with gold labels. (A) arXiv:2207.13211

## 2. Multilingual models and transfer gaps

7. **Conneau et al. (2020), XLM-R** — masked LM on 100 languages, >2 TB CommonCrawl; large gains on low-resource languages (e.g. Urdu +11.4 XNLI accuracy over prior XLM) but a gap to English remains. (A)
8. **Hu et al. (2020), XTREME** — 40 languages, 9 tasks; English near human performance on many tasks, sizable cross-lingual gap, wide spread across languages. (A) arXiv:2003.11080
9. **Devlin et al. (2019), mBERT** — the baseline multilingual encoder; weaker than XLM-R on low-resource languages. (A)
10. **Armengol-Estapé et al. (2021), BERTa / CLUB** — Catalan is "moderately under-resourced": a monolingual model + Catalan benchmark (POS, NER, TC, QA, STS) — **no intent-classification task**, confirming the Catalan intent-data gap. (A) arXiv:2107.07903

## 3. Urdu / Roman Urdu intent work

11. **Hassan et al. (2025), Enhanced Urdu Intent Detection with LLMs** — few-shot Urdu intent detection (ATIS/Web Queries, translated); Urdu intent work is underdeveloped despite ~10th most spoken language. (A) arXiv:2505.07857
12. **Bhalla & Huang (2025), Intent Classification on Low-Resource Languages with Query Similarity Search** — retrieval instead of a classifier head; zero-shot on MASSIVE Swahili/Urdu/Indonesian; ~5% of training data can suffice in some settings. Directly relevant baseline design. (A) arXiv:2505.18241
13. **Shabbir (2021), NUBOT** — Roman Urdu intent generation with RASA; script variation (Urdu script vs Roman Urdu) is a real deployment failure mode. (A) arXiv:2102.10410

## 4. Selective prediction, calibration, escalation

14. **Geifman & El-Yaniv (2017), Selective Classification for Deep Neural Networks** — answer above a confidence threshold, abstain below; risk–coverage trade-off is the core curve. (A) arXiv:1705.08500
15. **Guo et al. (2017), On Calibration of Modern Neural Networks** — modern nets are miscalibrated; temperature scaling helps. Calibration may differ by language — untested in intent systems. (A)
16. **Angelopoulos & Bates (2021), conformal prediction intro** — distribution-free prediction sets; set size as an escalation signal. (A) arXiv:2107.07511
17. **Chow (1970), optimum error–reject trade-off** — the classic reject-option foundation. (A)

## 5. What is missing (the gap this project targets)

- Benchmarks report **accuracy by language**; deployed agents need a **decision rule**: answer automatically or escalate to a human. Almost nobody measures whether **one global confidence threshold** — the industry default — produces **unequal error rates by language** at the same automation rate.
- Catalan has models and benchmarks but **no public gold intent dataset**; MASSIVE covers Spanish and Urdu in parallel, which makes a controlled per-language risk comparison possible today, with Catalan as a documented extension.
- Escalation rules are rarely evaluated as **risk–coverage curves per language** with a practical calibration recipe a small shop or public service could actually run (small dev set, per-language threshold).

## Datasets shortlist for week 2 audit

| Dataset | Languages | Intents | Licence (to verify) | Fit |
|---|---|---|---|---|
| MASSIVE | 51 (es, ur; no ca) | 60 | CC BY 4.0 (verify) | Primary |
| CLINC150 | en | 150 + OOS | CC BY 3.0 | OOS/escalation sanity check |
| BANKING77 | en | 77 | CC BY 4.0 (verify) | Fine-grained confusion check |
