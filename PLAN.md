# Plan: predicting the words of the King's New Year's speech

Status: **plan only, nothing built yet.** Target: the speech on 31 December 2026 at 18:00 (Frederik X's third).

## 1. The question, stated so it can be tested

For every word `w` a bookmaker offers, estimate `P(w is said in the speech)` well enough that, for some words, our probability is reliably higher than the probability implied by the odds.

Two things follow from that framing and shape the whole plan:

- **The goal is expected value, not the highest odds.** A word at odds 15 with a true 4% chance loses money; a word at odds 2.5 with a true 55% chance makes it. Novelty markets usually overprice longshots (favourite–longshot bias), so the edge may sit in the middle of the list rather than at the top. The plan tests where it sits instead of assuming.
- **The prediction target is the bookmaker's settlement rule, not "the topic came up".** If the King says "grønlandske" and the market is "Grønland", most rule sets pay nothing. Royal speeches also allude rather than name ("krigen i Europa", not "Putin"). Every prediction is therefore made per exact word form, per bookmaker rule.

### Where an edge could plausibly come from (hypotheses to test)

| # | Hypothesis | Why the market might miss it |
|---|---|---|
| H1 | Named vs. alluded: the monarch rarely names politicians or brands, and uses abstract words instead | Lists and public money follow headlines and proper nouns |
| H2 | The royal calendar predicts content: state visits, trips, patronages, jubilees, family milestones | Odds compilers work from the news agenda, not the court calendar |
| H3 | Frederik's own vocabulary (from his ~3 years of other speeches) differs from Margrethe's | Only two New Year's speeches exist, so the market leans on genre habit |
| H4 | The speech looks forward: next year's anniversaries and events get mentioned | News-based intuition looks backward at the year |
| H5 | The government's autumn agenda (Folketing opening speech) leaks into the themes | The speech is given under ministerial responsibility |
| H6 | Word-form and rule differences between bookmakers | Same topic, different exact word, different price |

Each hypothesis maps to a feature group in section 5 and is kept or dropped by the backtest in section 6.

## 2. Constraints that the plan is built around

- **Tiny sample.** 52 speeches by Margrethe II (1972–2023), 2 by Frederik X (2024, 2025). One new data point per year.
- **Speaker change.** Margrethe's speeches teach the genre; they do not teach Frederik's style. His other speeches fill that gap.
- **Hindsight contamination.** Year summaries written after 31 December know what the speech said. Language models have read the old speeches. Both would make a backtest look better than reality (section 6.2).
- **No historical odds** (decision: skip the ROI backtest). We can prove prediction skill and calibration, not past profit. Profitability is judged against this year's live odds only.
- **Free sources only**, with a design that lets a paid archive be added later.
- **Market mechanics.** Usually only the "said" side can be bet, margins are hidden and high, stake limits are low, and bookmakers may void or change markets. The speech text exists before broadcast, so late odds moves can reflect better information than ours.
- **This cloud environment currently blocks all the source websites** (direct fetches to kongehuset.dk, Wikipedia, GDELT and others were refused; only web search works). Phase 0 fixes that with a dedicated environment and an explicit host allowlist.

## 3. Phases and timeline

| Phase | Dates (2026) | Output | PR |
|---|---|---|---|
| 0. Setup and market rules | 7–9 Dec | Environment with source hosts allowed; settlement rules and current word lists per bookmaker | 1 |
| 1. Data collection | 8–12 Dec | Speech corpus, Frederik style corpus, year dossiers, past market word lists | 2–4 |
| 2. Processing and annotation | 11–15 Dec | Word-by-year matrix, segmented and labelled speeches, event-to-mention links | 5–6 |
| 3. Models and backtest | 14–19 Dec | Walk-forward results, calibration, go/no-go decision | 7–8 |
| 4. 2026 forecast, pre-registered | 19–22 Dec | Committed probabilities for the full candidate list, before any bet | 9 |
| 5. Live pricing and bets | 22–31 Dec | Edge table against live odds; refreshes on 27 and 30 Dec for late events | 10+ |
| 6. Post-mortem | 1–3 Jan 2027 | Scored predictions, lessons, updated corpus | last |

If time runs short, the order of sacrifice is: Tier B news features for early years, then the LLM panel, then double annotation. The lexical model, the settlement matcher and the pre-registration are not optional.

## 4. Data collection with sub-agents

All agents write to a fixed JSON schema and attach a source URL and a publication date to every item. A separate verifier agent checks each output; the collecting agent never grades its own work.

### 4.1 Collection agents (run in parallel)

| Agent | Task | Sources | Fan-out |
|---|---|---|---|
| **A0 Market rules** | Settlement rules, word-form rules, limits, void conditions, opening dates, current 2026 word list and odds | Bookmaker rule pages and market pages, press releases | 1 per bookmaker |
| **A1 Speech corpus** | Full text of all 54 New Year's speeches, with a note on whether the text is the manuscript or the spoken version | kongehuset.dk, dansketaler.dk | 1 per decade |
| **A2 Frederik style corpus** | Every other public speech by Frederik X since January 2024, plus major speeches as Crown Prince | kongehuset.dk | 1 |
| **A3 Year dossier** | For year Y, a dated record of what was known by 20 December Y (schema below) | See 4.2 | 1 per year, 2005–2026 in full, 1972–2004 in reduced form |
| **A4 Market history** | Which words were offered in past years, and prices where they turn up for free | News articles, press releases, Wayback Machine | 1 per year 2015–2025 |
| **A5 Post-speech commentary** | What commentators found surprising each year | News analysis after the speech | 1 per year 2015–2025; for interpretation only, never a model input |
| **V Verifier** | Re-fetch a sample of sources, check dates against the cutoff, flag any item that mentions the speech itself | Outputs of A1–A4 | 1 per agent output |

Even with ROI backtesting skipped, A4 stays because past word *lists* define a realistic test vocabulary (section 6.1). Prices are a bonus, not a requirement.

### 4.2 Year dossier schema (A3)

Each dossier covers 1 January to 20 December of year Y, plus a separate "late events" file for 21–30 December.

- **Events timeline**: Danish Wikipedia year page *as it stood on 20 December Y* (via revision history), English page as a cross-check.
- **News salience**: GDELT theme and entity volumes for Danish media, by month (roughly 2015 onward).
- **Royal calendar**: state visits in and out, official trips, births, deaths, weddings, jubilees, illnesses, new patronages, from the royal house news archive.
- **Realm**: Greenland and Faroe Islands events and royal visits.
- **Government agenda**: the Prime Minister's opening speech to the Folketing in October of year Y.
- **Next-year lookahead**: anniversaries and scheduled events in Y+1 that were already known.
- **Public mood markers**: "word of the year" candidates, major sports results, disasters, extreme weather, notable deaths.
- **Tone summary**: crisis level and valence of the year (war, pandemic, economy, national celebration), scored on a fixed rubric.

Each item records: date, type, short description, people and places, whether the royal family was involved, and a salience score. No article text is stored, only links and derived fields.

## 5. Processing: breaking down each speech

### 5.1 Deterministic steps (code, not agents)

- Tokenise and lemmatise every speech (Danish NLP pipeline).
- Build the **word-by-year matrix** in three forms: exact form, lemma, and compound-part. This is the ground truth for every backtest.
- Build the **settlement matcher**: one function per bookmaker rule set that answers "would this bet have won on this speech?".
- Compute structural features: speech length, position of each passage, share of text per section.

### 5.2 Annotation agents

Each speech is split into passages, and each passage is labelled by two independent agents; a third adjudicates disagreements. Agreement is reported (Cohen's kappa) so we know which labels are trustworthy.

| Label | Values |
|---|---|
| Slot | Opening, world situation, domestic theme, moral appeal, Greenland, Faroe Islands, South Schleswig, armed forces and emergency services, royal family, thanks, closing |
| Topic | Controlled list of about 40 topics (war and security, climate, youth, loneliness, technology, sport, culture, …) |
| Tone | Worried, hopeful, admonishing, grateful, celebratory, mourning |
| Referent | Link to the dossier event the passage is about, or "none / timeless" |
| Explicitness | Named, described without naming, or only implied |
| Time direction | Past year, timeless, or next year |

### 5.3 Event-to-mention table

Joining dossiers with annotated speeches gives one row per (year, event): was it mentioned, how explicitly, and with which words. This table is what lets us learn *which kinds of events get into the speech* (H1, H2, H4), separately from *which words are used once a topic is in*.

## 6. Verification

### 6.1 What is scored

One observation is a (year, word) pair; the label is the settlement matcher's answer. The test vocabulary for each year must be chosen without knowing the speech, or the test is trivially easy:

- **Real lists** where A4 recovers them.
- **Simulated lists** otherwise: built from the dossier alone by a fixed recipe (top news entities and themes, royal calendar terms, recurring speech words).

### 6.2 Walk-forward backtest (the main test)

For each test year Y, the model sees speeches up to Y−1 and the dossier for Y up to 20 December, then predicts the speech of Y. Nothing from later years is used, including for calibration and for choosing settings.

| Tier | Test years | What can be tested | Clean? |
|---|---|---|---|
| A | about 1990–2025 | Lexical and structural model (base rates, recency, slots) | Yes |
| B | 2015–2025 | Plus dated news, royal calendar and government features | Yes, if dossiers pass the verifier |
| C | 2026 onward | Everything, including language-model forecasters | Yes, and the only clean test for those |

Language models cannot be backtested honestly on past years, because they have read the past speeches. So in Tiers A and B they are used only for labelling inputs, and their forecasts are evaluated prospectively in Tier C. A leak probe (does a model given no dossier still "predict" old speeches well?) quantifies the contamination rather than assuming it away.

Leave-one-year-out cross-validation is reported as a secondary number only, since it lets the model learn from the future.

### 6.3 Baselines the model must beat

- **B0**: historical frequency of the word.
- **B1**: said last year, or said in the last three years.
- **B2**: news volume alone.
- **B3**: a blend of B0–B2, standing in for "what a sensible odds compiler would do".

### 6.4 Metrics

- Brier score and log loss, with skill scores against each baseline.
- Calibration curve and slope: when we say 30%, does it happen about 30% of the time?
- Results split by base rate. The **low base-rate segment (under 20%)** is the one that matters, because that is where long odds live.
- Precision of the top-k "non-obvious" picks per year.
- Confidence intervals from a bootstrap that resamples whole years, since words within a year are not independent.
- Separate scores for the two Frederik years, reported with the honest caveat that two years prove little.

### 6.5 Stand-in market test

Without real past odds, a synthetic bookmaker is priced from B3 plus a margin, and the model bets against it walk-forward. This shows whether the model's disagreements with a sensible baseline are right more often than chance. It is a proxy, and is labelled as one everywhere it appears.

### 6.6 Go/no-go gates before any money is placed

1. Skill over B3 on the low base-rate segment is positive, with the bootstrap interval excluding zero.
2. Calibration slope between 0.8 and 1.2 in Tier B.
3. Positive result in the stand-in market test in at least 8 of 11 Tier B years.
4. Dossier verifier finds no cutoff violations in the sampled items.

If gates fail, the honest output is "no demonstrated edge": bet nothing, or only token amounts for the sake of the Tier C record.

### 6.7 Pre-registration (Tier C)

Before betting, the full probability table for 2026 is committed to this repo. The commit timestamp makes the forecast tamper-evident, and the public record accumulates one clean test year at a time.

## 7. Models

| Model | Idea | Tests |
|---|---|---|
| **M1 Lexical** | Hierarchical logistic model per word: base rate, recency, slot membership, speaker effect with Frederik partially pooled toward the genre | H3 |
| **M2 Topic route** | `P(word) = P(topic enters the speech) × P(word form \| topic, speaker, explicitness)`, with topic entry driven by dossier features | H1, H2, H4, H5 |
| **M3 LLM panel** | Several independent agents each read the 2026 dossier, the style corpus and past speeches, and give probabilities with reasons; answers are averaged | Tier C only |
| **M4 Ensemble** | Weighted blend of M1–M3, recalibrated walk-forward; M3's weight is capped until it has a track record | All |

M2 is the part aimed at the "unexpected but predictable" words: it can give a sensible probability to a word that has never appeared in a speech, by going through the topic.

## 8. From probabilities to bets

1. Collect live odds for every offered word from each bookmaker (A0, refreshed).
2. Shrink the model probability toward the market's implied probability (a fixed, conservative blend, since we have no odds history to fit it on).
3. Compute edge = shrunk probability × odds − 1. Shortlist only words above a threshold (starting point: 15%).
4. Take the best price across bookmakers, and check the exact word form against that bookmaker's rule (H6).
5. Size with fractional Kelly and a per-word cap, treating words on the same topic as one correlated position.
6. Re-check on 27 and 30 December for late events and for odds that have moved sharply against us, which is treated as a warning rather than an opportunity.

Stakes, bankroll and account details are worked out in chat and never written to the repo.

## 9. Repo and working conventions

- Public repo: plan, code, speech-derived data, dossier metadata, backtest results, and pre-registered predictions and picks.
- Never committed: stake amounts, bankroll, account or personal details, credentials, and copyrighted article text (links and derived features only).
- One pull request per phase step, squash-merged into `main`.
- Proposed layout: `data/speeches/`, `data/dossiers/`, `data/markets/`, `src/` (matcher, features, models, backtest), `reports/` (backtest and calibration), `predictions/2026/`.

## 10. Honest expectations

- The most likely useful result is a short list of three to eight bets with a modest positive expected value, capped by low stake limits.
- One speech a year means results swing widely; a good model can lose in any single year, and it takes several years of Tier C to confirm an edge.
- The backtest can show that the model predicts words better than sensible baselines. It cannot show that it beats the bookmaker's actual prices, because those prices were not collected.

## 11. Decisions still needed

1. Approval to create a dedicated cloud environment for this repo with the source websites allowed.
2. The exact set of bookmakers, once A0 has compared rules, limits and prices.
3. Whether to store full speech texts in the repo or only links plus derived data (to be checked against the terms of the sources in Phase 1).
