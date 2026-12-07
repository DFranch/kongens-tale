# Literature review: forecasting words in the King's New Year speech

Searched 2026-12-07 (OpenAlex, arXiv, Crossref, ACL Anthology, Hugging Face, GitHub, web search). SSRN, Springer, Zenodo and Kalshi's site were blocked here, so some entries are verified on metadata/abstract only (noted in `literature.json`).

## (a) Findings that matter

1. **The word's own history is the baseline to beat, and leaked backtests overstate skill.** Foley et al. (2026) forecast 70,231 Kalshi earnings-call word contracts. A leakage-free encoder improved only 2.7% in Brier score over the word's mention history, and backtests on years the encoder had read overstated gains 5.5-fold. *Change:* make "word used in recent speeches" the official baseline. Report themes and LLM layers as increments over it, and treat LLM-assisted backtests as upper bounds.

2. **Use the market as a prior.** Kim et al. (2026) find that treating the market price as a prior with a damped LLM update beats both the market and the LLM alone. *Change:* where odds exist, forecast a bounded update of the de-margined market probability. Pre-register the weight.

3. **"Yes" is overpriced in mention markets.** Cabrera Ordonez (2026) reports YES prices about 6.6 cents above realised rates, though barely tradable after fees. Delvecchio (2026) finds a strong longshot bias, a GitHub backtest finds the NO side profitable, and Bürgi, Deng & Whelan (2026) find a favourite-longshot bias across Kalshi. *Change:* bookmakers offer mostly "yes", so set high edge thresholds, especially on longshots. Make calibrated probabilities the headline output, not betting profit.

4. **Resolution rules define the target.** Kalshi's rules count plurals, possessives and open or hyphenated compounds. They exclude fused compounds, inflections and derivations. Danish fuses compounds ("klimaforandringer"). *Change:* store each bookmaker's rule per market and forecast the exact resolvable token set. Use lemmas only as features.

5. **Ritual structure dominates.** Hovland (2025) shows Scandinavian royal speeches "follow fixed patterns and present no news". Kjeldsen (2019) shows political issues appear via national-identity topoi. Kjeldsen et al. (2023) define a "royal crisis address" with thanks, empathy and exhortation. *Change:* model structural-slot words (high base rate, speaker-specific) separately from event words. Add a crisis-year switch.

6. **New King: discounted borrowing.** Use a power prior (Chen & Ibrahim 2000), normalised if the discount is estimated (Neuenschwander et al. 2009). Use shrinkage log-odds (Monroe et al. 2008) for Frederik-vs-Margrethe shifts. Čech (2014) shows head-of-state differences are measurable. *Change:* pre-register a fixed discount with sensitivity analysis. Optionally add Norwegian royal speeches (NewYeS) as a hierarchy level to learn how much monarchs differ.

7. **Model presence, not counts.** Words are bursty (Madsen et al. 2005), so Poisson rates overstate P(said at least once). *Change:* use a beta-binomial on per-speech presence with time decay.

8. **Leakage control beyond cutoff dates.** Effective cutoffs differ from stated ones (Cheng et al. 2024). Anonymising inputs reduces look-ahead and "distraction" effects (Glasserman & Lin 2023; Engelberg et al. 2026). Min-K% Prob detects memorised text (Shi et al. 2023). Prospectively, experts still beat LLMs (ForecastBench). *Change:* neuter year summaries (no year, names or unique events) in backtests. Probe each model for memorisation of each past speech.

9. **Evaluation with few cases.** Use CORP reliability diagrams and score decomposition (Dimitriadis et al. 2021, R `reliabilitydiag`), not binned plots. Bootstrap over speeches (clusters), not word-years, as in Le (2026).

10. **Staking.** Shrink Kelly for parameter uncertainty (Baker & McHale 2013) and use capped fractional Kelly (Uhrín et al. 2021). Optimise correlated words jointly over simulated speeches (Whitrow 2007). Expect limits on winners (Kaunitz et al. 2017). De-margin multi-outcome books with the power or Shin method (Clarke et al. 2017).

## (b) Thin or empty areas

- **Forecasting the content of SOTU, throne, royal or central-bank speeches:** nothing found beyond the two 2026 mention-market papers.
- **Quantitative studies of Danish royal speeches:** none peer-reviewed. The existing work is rhetorical (Madsen, Kjeldsen, Hovland), plus a linguistic note (Schack et al. 2019) and a student project. No speciale (Danish master's thesis) was found, and the university portals could not be searched (JS-rendered).
- **Exact-word vs variant resolution disputes:** only contract rules, no analysis.
- **Margins in yes-only specials:** nothing specific. The nearest is Newall et al. (2019) on request-a-bet longshots.
- **Lag from news to ceremonial speeches:** agenda-setting work (Mortensen et al. 2011; Vliegenthart et al. 2016; Green-Pedersen & Stubager 2010) covers parliaments and government speeches only.
- **Chronologically consistent Danish models:** none found; the existing ones are English.

## (c) Datasets and tools

- **DaCy:** https://github.com/centre-for-humanities-computing/DaCy (Apache-2.0).
- **Danish Dynaword** (HF `danish-foundation-models/danish-dynaword`): `danske-taler` has 2.9K dated speeches (CC0). It also has dated news (`tv2r` CC-BY-SA 2010–19; `nordjyllandnews` CC0) and Folketing debates.
- **NewYeS corpus** (DK 1946–2021, NO, UK, ES, IT, FR): https://github.com/annatramarin/a-corpus-of-New-Years-Speeches (CC BY 4.0).
- **Monarch-NewYear-Speeches** (78 Danish royal speeches 1948–2025, with R code): https://github.com/JW02S/Monarch-NewYear-Speeches (MIT). Use it to cross-check our texts.
- **ParlaMint II:** dated, annotated Folketing debates via CLARIN.SI (licence not re-checked).
- **Scandinavian Embedding Benchmark** for choosing a Danish encoder.
- **AFINN** (Apache-2.0, has Danish). **Sentida** is CC BY-NC 3.0, so prefer AFINN.
- **Kalshi MENTION terms PDF** as a template for our own resolution rules.
- **R `reliabilitydiag`** for CORP calibration.
