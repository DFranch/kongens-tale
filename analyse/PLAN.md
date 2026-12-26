# Plan: predicting the words of the King's New Year's speech

Status: **the original plan of 7 December 2026, kept as it was written.** Section 14 lists what the first findings changed. What happened afterwards is in `docs/locked-run.md`, `docs/experiments.md` and `docs/decisions.md`. Target: the speech on 31 December 2026 at 18:00 (Frederik X's third).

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
| H5 | The government's autumn agenda shows up in the themes | The first draft is written in the Prime Minister's Office (section 2) |
| H6 | Word-form and rule differences between bookmakers | Same topic, different exact word, different price |
| H7 | The theme is an *answer* to the year, not an echo of it: a hard year gets togetherness and hope, a comfortable year gets responsibility | The theme word never appears in the headlines, so news-counting misses it |
| H8 | The "vibe" is visible earlier in texts by the same authors: the King's, the Queen's and the Prime Minister's speeches during the autumn | Nobody reads those against the word list |
| H9 | Most of the speech is fixed about a month ahead, so January–November matters far more than December | Public betting overweights whatever is in the news at Christmas |

Each hypothesis maps to a rung of the experiment ladder in section 8 and is kept or dropped by the backtest in section 9.

## 2. How the speech is made, and what that means for the model

Press accounts (commentators and former insiders; the process itself is not public) describe three steps:

1. **The Prime Minister's Office writes a first draft**, starting in early autumn. It is typically ready about a month before New Year's Eve.
2. **The King rewrites it**, with the Lord Chamberlain and the Cabinet Secretary. Accounts differ on how much: some say the office does not decide the subjects, others that the King most likely picks the main theme himself.
3. **The Prime Minister's Office approves the final text**, because the government carries responsibility for what the monarch says and the speech must not be politically contentious.

Consequences for modelling:

- **Two voices.** The text is a blend of a civil-service draft (predictable from the government's own autumn texts) and the King's personal layer (family, sport, nature, his own turns of phrase). They are modelled as separate sources (rung E4).
- **A timing window.** Content is weighted toward what was known by late November. December events enter only if they are exceptional. The event-to-mention table (section 7.3) measures this window from past years instead of guessing it.
- **A political filter.** Anything partisan is removed or abstracted, which is the mechanism behind H1.
- **A change of government or of key staff changes the draft's voice.** The dossier records who was Prime Minister, and whether the office or the court changed hands during the year.

Phase 1 includes a short research task to firm this up from better sources (the royal house's own "behind the speech" material, interviews, memoirs).

## 3. What we predict: themes, topics or words?

All three, as a chain. Words are what pays; themes and topics are the route to them.

```
year context  ->  themes  ->  topics and slots  ->  exact words
(what happened,   (the message:   (what is talked      (what the bet
 and the mood)     1-3 per speech)  about: ~40)          settles on)
```

### 3.1 Why "highest accuracy" is the wrong yardstick

| Level | Raw accuracy | Can it be bet? | Role |
|---|---|---|---|
| Slots (Greenland, the Faroe Islands, the armed forces, the family) | Very high | Yes, at odds near 1.0, so no value | Sanity check |
| Themes (about 12) | Moderate | Rarely | Drives the value words |
| Topics (about 40) | Moderate | Sometimes ("grøn omstilling") | Drives event words and names |
| Exact words | Lowest | Yes | The target |

The coarser the target, the higher the accuracy and the lower the payout. A model that predicts "Greenland and the family will be mentioned" is right every year and earns nothing. So every level is judged on **skill over a baseline** (section 9.4), and the project is judged on skill at the word level for words that are not said most years.

### 3.2 Word types, because different words are predicted by different things

| Type | Examples | Predicted mainly by |
|---|---|---|
| Ritual | Grønland, Færøerne, "Gud bevare Danmark" | Genre habit (near-certain) |
| Value words | fællesskab, håb, tillid, ansvar, sammenhold | **Theme** |
| Event words | krig, valg, OL | Topic, from the year's events |
| Names and places | people, countries, towns | Topic, plus the named-or-alluded tendency |
| Personal | family members, sport, nature, anecdotes | The King's own speeches and the royal calendar |
| Forward-looking | next year's jubilees and events | The lookahead list |

Every word on a bookmaker's list is tagged with a type, and the type decides which route does most of the work. Value words are where the theme layer earns its keep; for event words and names it should add little.

### 3.3 Themes and the "vibe"

The observation behind H7: some years the theme is togetherness or looking after each other, without the press having written about a lack of it. Someone caught the mood and wrote it in. Three ways to make that measurable:

- **Theme as response.** Learn the mapping from the kind of year (war, crisis, division, prosperity, national celebration) to the virtue the speech prescribes. This needs only the year's tone, not the theme word in the news.
- **Upstream texts by the same authors.** The draft comes from the Prime Minister's Office and the King edits it, so their own autumn texts are the best preview: the opening speech to the Folketing, the Prime Minister's other set-piece speeches, and the King's and Queen's speeches during the year. Themes are measured in these with the same lexicons as in the speech.
- **Mood measurements.** Consumer confidence, published trust and security surveys, and the "word of the year" shortlist give a reading of the mood that does not depend on news volume.

Two further checks: whether last year's headline theme is *less* likely to repeat (speechwriters avoid repetition), and how themes were divided between the monarch's speech and the Prime Minister's speech the next day in past years (historical analysis only, since that speech comes afterwards).

**Themes are defined twice**, so the fuzzy concept has a hard edge: (a) a headline theme assigned by annotators, and (b) a theme intensity computed from a fixed word cluster per theme (the share of the speech made up of that cluster). The second ties themes directly to bettable words. If the two definitions disagree often, the theme list is revised before modelling.

**Caveat.** The theme model has at most 54 speeches to learn from, so it must stay very small: a handful of features and strong pooling. A language model is naturally good at reading a vibe, but can only be tested going forward (section 9.2).

## 4. Constraints that the plan is built around

- **Tiny sample.** 52 speeches by Margrethe II (1972–2023), 2 by Frederik X (2024, 2025). One new data point per year.
- **Speaker change.** Margrethe's speeches teach the genre; they do not teach Frederik's style. His other speeches fill that gap.
- **Hindsight contamination.** Year summaries written after 31 December know what the speech said. Language models have read the old speeches. Both would make a backtest look better than reality.
- **Overfitting to the backtest.** With so few years, trying many ideas guarantees that some look good by luck. The experiment ladder is fixed in advance and the most recent years are locked away until the end (section 9.2).
- **No historical odds** (decision: skip the ROI backtest). We can show prediction skill and calibration, not past profit. Profitability is judged against this year's live odds only.
- **Free sources only**, with a design that lets a paid archive be added later.
- **Market mechanics.** Usually only the "said" side can be bet, margins are hidden and high, stake limits are low, and bookmakers may void or change markets. The speech text exists before broadcast, so late odds moves can reflect better information than ours.

## 5. Phases and timeline

| Phase | Dates (2026) | Output | PR |
|---|---|---|---|
| 0. Setup and market rules | 7–9 Dec | Project skeleton; settlement rules, market types and current word lists per bookmaker | 2 |
| 1. Data collection | 8–12 Dec | Speech corpus, upstream texts, year dossiers, past market word lists | 2–4 |
| 2. Processing and annotation | 11–15 Dec | Word-by-year matrix, labelled speeches, theme lexicons, event-to-mention table | 5–6 |
| 3. Experiment ladder and backtest | 14–19 Dec | Development results, then one locked run, then go/no-go | 7–8 |
| 4. 2026 forecast, pre-registered | 19–22 Dec | Committed probabilities for the full candidate list, before any bet | 9 |
| 5. Live pricing and bets | 22–31 Dec | Edge table against live odds; refreshes on 27 and 30 Dec for late events | 10+ |
| 6. Post-mortem | 1–3 Jan 2027 | Scored predictions, lessons, updated corpus | last |

If time runs short, the order of sacrifice is: news features for early years, then double annotation, then rung E4. The lexical model, the settlement matcher, the theme lexicons and the pre-registration are not optional.

## 6. Data collection with sub-agents

All sub-agents run on **Opus**; the main session only coordinates and reviews. All agents write to a fixed JSON schema and attach a source URL and a publication date to every item. A separate verifier agent checks each output; the collecting agent never grades its own work.

### 6.1 Collection agents (run in parallel)

| Agent | Task | Sources | Fan-out |
|---|---|---|---|
| **A0 Market rules** | Settlement and word-form rules, limits, void conditions, every market type offered (word said, counts, either/or), current 2026 lists and odds | Bookmaker rule and market pages, press releases | 1 per bookmaker |
| **A1 Speech corpus** | Full text of all 54 New Year's speeches, noting manuscript vs. spoken version | Royal house site, Danske Taler | 1 per decade |
| **A2 The King's voice** | Every other public speech by Frederik X since January 2024, plus major speeches as Crown Prince; the Queen's speeches | Royal house site | 1 |
| **A3 Year dossier** | For year Y, a dated record of what was known by 20 December Y (schema below) | See 6.2 | 1 per year: 2005–2026 in full, 1972–2004 reduced |
| **A4 Market history** | Which words were offered in past years, and prices where they turn up for free | News articles, press releases, Wayback Machine | 1 per year 2015–2025 |
| **A5 Post-speech commentary** | What commentators found surprising each year | News analysis after the speech | 1 per year 2015–2025; interpretation only, never a model input |
| **A6 The government's voice** | The Prime Minister's opening speech to the Folketing and other set-piece speeches each year; the Prime Minister's New Year's speeches (for the historical division-of-themes analysis) | Prime Minister's Office site, Danske Taler | 1 per decade |
| **A7 Mood indicators** | Consumer confidence, trust and security surveys, word-of-the-year shortlists, by year | Statistics Denmark, survey publishers, the language council | 1 |
| **A8 Production process** | How the speech is drafted, by whom, and on what timetable, year by year where known | Royal house material, interviews, memoirs | 1 |
| **V Verifier** | Re-fetch a sample of sources, check dates against the cutoff, flag anything that mentions the speech itself | Outputs of A1–A7 | 1 per agent output |

Even with ROI backtesting skipped, A4 stays because past word *lists* define a realistic test vocabulary (section 9.1). Prices are a bonus, not a requirement.

### 6.2 Year dossier schema (A3)

Each dossier covers 1 January to 20 December of year Y, with every item dated so the timing window can be measured, plus a separate "late events" file for 21–30 December.

- **Events timeline**: Danish Wikipedia year page *as it stood on 20 December Y* (via revision history), English page as a cross-check.
- **News salience**: GDELT theme and entity volumes for Danish media, by month (roughly 2015 onward).
- **Royal calendar**: state visits in and out, official trips, births, deaths, weddings, jubilees, illnesses, new patronages.
- **Realm**: Greenland and Faroe Islands events and royal visits.
- **Government**: who was Prime Minister, elections, and changes at the top of the office or the court.
- **Next-year lookahead**: anniversaries and scheduled events in Y+1 that were already known.
- **Public mood markers**: major sports results, disasters, extreme weather, notable deaths.
- **Tone summary**: the kind of year (war, crisis, division, prosperity, celebration) and its valence, scored on a fixed rubric.

Each item records: date, type, short description, people and places, whether the royal family was involved, and a salience score. No article text is stored, only links and derived fields.

## 7. Processing: breaking down each speech

### 7.1 Deterministic steps (code, not agents)

- Tokenise and lemmatise every speech and every upstream text (Danish NLP pipeline).
- Build the **word-by-year matrix** in three forms: exact form, lemma, and compound-part. This is the ground truth for every backtest.
- Build the **settlement matcher**: one function per bookmaker rule set that answers "would this bet have won on this speech?".
- Build the **theme lexicons** (one word cluster per theme) and compute theme intensity for every speech and every upstream text.
- Compute structural features: speech length, position of each passage, share of text per section.

### 7.2 Annotation agents

Each speech is split into passages, and each passage is labelled by two independent agents; a third adjudicates disagreements. Agreement is reported (Cohen's kappa) so we know which labels are trustworthy.

| Label | Values |
|---|---|
| Slot | Opening, world situation, domestic theme, moral appeal, Greenland, Faroe Islands, South Schleswig, armed forces and emergency services, royal family, thanks, closing |
| Theme | Controlled list of about 12 (togetherness, care for each other, hope, responsibility, freedom and democracy, security, youth, gratitude, trust, change, the unity of the Realm, nature) |
| Topic | Controlled list of about 40 |
| Tone | Worried, hopeful, admonishing, grateful, celebratory, mourning |
| Referent | Link to the dossier event the passage is about, or "none / timeless" |
| Explicitness | Named, described without naming, or only implied |
| Time direction | Past year, timeless, or next year |
| Voice | Reads as institutional or as personal (a rough label, used for E4) |

Each speech also gets one to three headline themes at the whole-speech level.

### 7.3 Event-to-mention table

Joining dossiers with annotated speeches gives one row per (year, event): was it mentioned, how explicitly, with which words, and how long before the speech it happened. This table teaches *which kinds of events get in* (H1, H2, H4) and *how late an event can still get in* (H9), separately from which words are used once a topic is in.

## 8. Experiments and models

The project is run as a fixed ladder. Each rung adds one idea and stays only if it improves the pre-chosen metric on the development years.

| Rung | Adds | Model | Tests |
|---|---|---|---|
| **E0** | Baselines | Word frequency, said-last-year, news volume, and a blend of the three | Reference |
| **E1** | Words directly | Regularised logistic model per word: base rate, recency, slot membership, speaker effect with Frederik partially pooled toward the genre | H3 |
| **E2** | Topic route | `P(word) = P(topic enters) × P(word form \| topic, explicitness)`, topic entry driven by dossier events and the timing window | H1, H2, H4, H9 |
| **E3** | Theme route | `P(value word) = Σ P(theme) × P(word \| theme)`, theme driven by the year's tone, upstream texts and mood indicators | H5, H7, H8 |
| **E4** | Two voices | Separate word preferences for the government draft and the King's personal layer, blended | H3, H5 |
| **E5** | LLM panel | Several independent Opus agents each read the 2026 dossier, upstream texts and past speeches, and give probabilities with reasons; answers are averaged | Forward test only |
| **Final** | Ensemble | Weighted blend of surviving rungs, recalibrated walk-forward; E5's weight is capped until it has a track record | All |

E2 and E3 are what can give a sensible probability to a word that has never appeared in a New Year's speech, by going through the topic or the theme.

Starting expectation, to be confirmed or refuted by the ladder: E1 wins on ritual words (where there is no value), E2 on event words and names, E3 on value words, and the rarely-said words that matter for betting are improved mostly by E2 and E3.

## 9. Verification

### 9.1 What is scored

One observation is a (year, word) pair; the label is the settlement matcher's answer. The test vocabulary for each year must be chosen without knowing the speech, or the test is trivially easy:

- **Real lists** where A4 recovers them.
- **Simulated lists** otherwise: built from the dossier alone by a fixed recipe (top news entities and themes, royal calendar terms, recurring speech words).

Themes and topics are scored the same way, as (year, theme) and (year, topic) pairs.

### 9.2 Walk-forward backtest with a locked final test

For each test year Y, the model sees speeches up to Y−1 and the dossier for Y up to 20 December, then predicts the speech of Y. Nothing from later years is used, including for calibration and for choosing settings.

| Set | Test years | Use |
|---|---|---|
| Development | about 1990–2019 | Climbing the ladder, choosing features and settings |
| Locked | 2020–2025 (includes both Frederik years) | Run **once**, after the ladder is frozen |
| Forward | 2026 onward | Pre-registered; the only clean test of language-model forecasts |

Dated news features exist from roughly 2015, so rungs that depend on them have few development years; this is reported plainly rather than hidden.

Language models cannot be backtested honestly on past years, because they have read the past speeches. In the development and locked sets they are used only for labelling inputs, and their forecasts are evaluated in the forward set. A leak probe (does a model given no dossier still "predict" old speeches well?) quantifies the contamination.

Leave-one-year-out cross-validation is reported as a secondary number only, since it lets the model learn from the future.

### 9.3 Baselines the model must beat

- **B0**: historical frequency of the word.
- **B1**: said last year, or said in the last three years.
- **B2**: news volume alone.
- **B3**: a blend of B0–B2, standing in for "what a sensible odds compiler would do".

### 9.4 Metrics

- Brier score and log loss, with skill scores against each baseline, at each level (theme, topic, word).
- Calibration curve and slope: when we say 30%, does it happen about 30% of the time?
- Results split by word type (section 3.2) and by base rate. The **low base-rate segment (under 20%)** is the one that matters, because that is where long odds live.
- Precision of the top-k "non-obvious" picks per year.
- Confidence intervals from a bootstrap that resamples whole years, since words within a year are not independent.
- Separate scores for the two Frederik years, with the caveat that two years prove little.

### 9.5 Stand-in market test

Without real past odds, a synthetic bookmaker is priced from B3 plus a margin, and the model bets against it walk-forward. This shows whether the model's disagreements with a sensible baseline are right more often than chance. It is a proxy, and is labelled as one everywhere it appears.

### 9.6 Go/no-go gates before any money is placed

1. Skill over B3 on the low base-rate segment is positive in the development set, with the bootstrap interval excluding zero.
2. The locked run confirms the sign: positive skill over B3, and a positive stand-in market result in at least 4 of the 6 locked years.
3. Calibration slope between 0.8 and 1.2.
4. The dossier verifier finds no cutoff violations in the sampled items.

If gates fail, the honest output is "no demonstrated edge": bet nothing, or only token amounts for the sake of the forward record.

### 9.7 Pre-registration

Before betting, the full probability table for 2026 is committed to this repo. The commit timestamp makes the forecast tamper-evident, and the public record accumulates one clean test year at a time.

## 10. From probabilities to bets

1. Collect live odds for every offered word from each bookmaker (A0, refreshed).
2. Shrink the model probability toward the market's implied probability (a fixed, conservative blend, since we have no odds history to fit it on).
3. Compute edge = shrunk probability × odds − 1. Shortlist only words above a threshold (starting point: 15%).
4. Take the best price across bookmakers, and check the exact word form against that bookmaker's rule (H6).
5. Size with fractional Kelly and a per-word cap, treating words on the same topic or theme as one correlated position.
6. Re-check on 27 and 30 December for late events and for odds that have moved sharply against us, which is treated as a warning rather than an opportunity.

Other market types found by A0 (for example counts of a word, or either/or markets) are assessed the same way where the models can price them.

Stakes, bankroll and account details are not part of this repo.

## 11. Repo and working conventions

- Public repo: plan, code, speech-derived data, dossier metadata, backtest results, and pre-registered predictions and picks.
- Never committed: stake amounts, bankroll, account or personal details, credentials, and copyrighted article text (links and derived features only).
- One pull request per phase step, squash-merged into `main`.
- Sub-agents always run on Opus.

Project structure:

| Path | Contents |
|---|---|
| `data/raw/` | Fetched items with source and date, never edited by hand |
| `data/processed/` | Model tables: word-by-year matrix, theme intensities, event-to-mention table |
| `data/markets/` | Rules, word lists and odds snapshots |
| `docs/data-dictionary.md` | Every table and column, including the theme and topic lists |
| `src/` | Settlement matcher, features, models, backtest |
| `experiments/` | One config per ladder rung, plus a registry of every run and its scores |
| `reports/` | Backtest, calibration and locked-run reports |
| `predictions/2026/` | The pre-registered forecast and the scored outcome |
| `docs/decisions.md` | What was tried, kept and dropped, and why |

One command reruns the whole backtest from `data/raw/`, with fixed random seeds.

## 12. Honest expectations

- The most likely useful result is a short list of three to eight bets with a modest positive expected value, capped by low stake limits.
- One speech a year means results swing widely; a good model can lose in any single year, and it takes several forward years to confirm an edge.
- The backtest can show that the model predicts words better than sensible baselines. It cannot show that it beats the bookmaker's actual prices, because those prices were not collected.
- The theme layer is the least testable part: few speeches, fuzzy labels. It is included because it targets a class of words nothing else reaches, and it is dropped if the ladder shows no gain.

## 13. Decisions still needed

1. The exact set of bookmakers, once A0 has compared rules, limits and prices.
2. Whether to store full speech texts in the repo or only links plus derived data (to be checked against the terms of the sources in Phase 1).

## 14. What Phase 0 and Phase 1 changed

Findings from the first collection round, and the change each one makes to the plan above. Sources are in `data/markets/`, `data/raw/` and `docs/literature/`.

| Finding | Change |
|---|---|
| Bookmakers whose rules could be read (Danske Spil, Unibet) settle on the **text published on kongehuset.dk**, not on the broadcast. Inflected forms count only when the selection lists them ("Krig/-en"). | The target is the published manuscript. The settlement matcher works on exact listed forms. Section 1's worry about spoken deviations no longer applies to these bookmakers. |
| Other market types exist: over/under on how often a word appears (two-sided) and three-word combinations. | Count markets are added as a target; they are the only two-sided markets found. Combinations need joint probabilities, which the topic and theme routes can give. |
| Real multi-bookmaker prices exist for 2025 (about 500 words across five bookmakers) and partial lists for 2023–2024, plus full 2026 snapshots. | A real market comparison is possible for 2025, as part of the locked run. It is one year, so it is an illustration, not proof. Section 9.5's stand-in market stays for the other years. |
| In 2018 and 2019 about one word in ten on the list was said (34 of 300+, 26 of 265). | Sets the base rate for a listed word, and a first sanity check for calibration. |
| Research on "mention markets": a word's own history is the baseline to beat, language-model gains shrink sharply in honest tests, and "yes" tends to be overpriced. | "Said in recent speeches" (B1) is the headline baseline. Any language-model backtest is reported as an upper bound. Expect few value bets and keep the edge threshold high. |
| Research: a damped update of the market price beat both the market and the model alone. | Section 10 step 2 stands; the blending weight is fixed and written down before odds are compared. |
| Research: borrow from an earlier regime with a discounted prior; score calibration with stable reliability diagrams; bootstrap over whole speeches. | E1's pooling of Margrethe's speeches uses a discount fixed in advance, with a sensitivity check. Calibration plots follow that method. |
| The draft reaches the monarch around mid-November; the text went to the broadcaster's subtitler two days ahead in 2023; the press gets no advance copy. The latest outside event ever included came five days before the speech. | Supports H9. Late odds moves remain a warning sign. The 27 and 30 December refreshes stay. |
| The office of Cabinet Secretary was abolished in January 2024; who helps Frederik X write is not documented. | The "two voices" rung (E4) rests on weaker ground for Frederik and is first to be dropped. |
| Pilot dossiers (2024, 2025, 2026) pass the cutoff check, but the agents report that event selection leaned on their own memory, several Danish news sites could not be read, and salience is a judgement. | For the remaining years, the Wikipedia as-of pages and the royal house news archive are fetched by script first and handed to the agents, so selection starts from dated documents. Salience is cross-checked against measured news volume where available. |
| The 1979 speech is missing from every reachable source. | 53 of 54 speeches are in the corpus; 1979 is treated as missing unless a library copy turns up. |
| Ready-made resources exist: a Danish NLP pipeline, a dated corpus of Danish speeches, and a multi-country corpus of royal year-end speeches. | Adopted for Phase 2 where licences allow; the royal corpora are used to cross-check our texts. |
