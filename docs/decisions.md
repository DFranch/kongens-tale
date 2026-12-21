# Decision log

What was decided, tried, kept and dropped, and why. Newest last.

| Date | Decision | Why |
|---|---|---|
| 2026-12-07 | Bet with Bet25 and other Danish-licensed bookmakers; exact set chosen after the Phase 0 survey | Project owner's choice |
| 2026-12-07 | No ROI backtest against historical odds | Past odds are not available; prediction skill and calibration are tested instead |
| 2026-12-07 | Free data sources only, paid archive can be added later | Project owner's choice |
| 2026-12-07 | Predictions and picks are public before the speech; stakes and bankroll never are | Gives a timestamped track record |
| 2026-12-07 | Predict as a chain: year context, themes, topics, exact words | Words are what settles the bet; themes reach the value words that news counting misses |
| 2026-12-07 | Development years up to 2019; 2020–2025 locked for one final run | Guards against tuning to the backtest with so few years |
| 2026-12-07 | Sub-agents run on Opus | Project owner's requirement |
| 2026-12-07 | Network access opened by the project owner on the existing cloud environment rather than a dedicated one | Creating a dedicated environment was rejected by the service |
| 2026-12-07 | bet365 is checked first; other bookmakers are used where rules or prices are better | Project owner's steer |
| 2026-12-07 | Phases start without waiting for approval; approval only for irreversible steps or changes of direction | Project owner's instruction |
| 2026-12-07 | Full speech texts are not committed; the repo keeps links, a fetch script and derived data until reuse terms are checked | Sources publish the texts with the publisher's permission |
| 2026-12-07 | Year dossiers are piloted on 2024, 2025 and 2026 before the other years are collected | Checks that the schema and the no-hindsight rule work before spending on 20+ more years |
| 2026-12-07 | The prediction target is the text published on kongehuset.dk, in the exact forms a selection lists | That is what the bookmakers with readable rules settle on |
| 2026-12-07 | Remaining year dossiers start from script-fetched, dated documents rather than agent search | Pilot agents reported that their event selection leaned on memory past the cutoff |
| 2026-12-07 | Annotator disagreements are not sent to a third annotator; each label counts half | Agreement is high (kappa 0.79–0.94), and yearly shares average out paragraph-level noise |
| 2026-12-07 | The codebook stays at version 1 for the 2026 forecast; reported gaps are listed for a later version | Re-labelling 53 speeches twice would cost more than the gaps are likely to change |
| 2026-12-07 | Log loss is reported next to the Brier score; year numbers on the lists are read as "this year" and "next year" | Brier barely moves for words that are almost never said; a 2026 selection applied to 1995 must mean 1995 |
| 2026-12-07 | Ladder frozen: final model is history + government texts + news signals + kind of word + word families + the King's own speeches; theme and topic routes dropped | Run 8 in `docs/backtest.md` |
| 2026-12-07 | The locked test uses a synthetic bookmaker priced like the 2026 lists, not a flat 10% margin; real lists are fitted together with the stand-in vocabulary | The dry run on 2014–2019 showed the first design was too kind to the model |
| 2026-12-07 | The language-model panel gets one third of the weight against the final model; each round is a dated file that is never edited | No track record yet; the git history is the timestamp |
| 2026-12-07 | Every result is written to a file with a run record; one command recomputes and compares everything; the locked run refuses to start with uncommitted changes | Project owner asked for reproducible results before the locked test |
| 2026-12-07 | The speech texts are committed after all (replaces the earlier decision above) | Project owner's choice: without them a changed source page would make results impossible to recompute |
| 2026-12-07 | After the locked run, new ideas are experiments with a hypothesis and decision rule written before the run, scored on development years only; the frozen first version and its forecast are never changed | Keeps the locked years out of every choice and makes each attempt, kept or dropped, repeatable (`docs/experiments.md`) |
| 2026-12-07 | Version 2 = first version + word properties rated by two taggers + a calibration step; published next to version 1, not instead of it | The only two changes that met their rules (X06, X10a). The gain on past years is an upper bound because the taggers know those speeches |
| 2026-12-07 | Dropped after testing: earlier government use as a register signal, other penalties, speeches from 1947, new-monarch features, related words, closeness to the list year, recency weighting | None met its rule (X01–X05, X07–X09, X10b) |
| 2026-12-07 | A later version gets one labelled look at 2020–2025; what follows from it is written before it is made | The years have been seen once; a look must not turn into tuning |
| 2026-12-07 | Combination bets are estimated as product^0.8 × smallest^0.2 | Words are said together more often than independence implies; the weight fitted on earlier years is 0.15–0.20 (`results/combinations.csv`) |
| 2026-12-07 | The edge table is a dated reading aid per price collection and shows every version and the panel side by side; it is not a bet list | A final bet list is the project owner's decision after the last price refresh |
| 2026-12-14 | Inputs for 2026 refreshed to 14 December (royal news index, the King's speeches, year record); forecasts and edge table recomputed with unchanged models and panel | The project owner asked for the year record to be brought up to date; the formal refreshes around 20 and 27 December stay |
| 2026-12-14 | The fetch scripts take `--refresh` for the current year | Before, a year already fetched was always skipped |
| 2026-12-14 | Gap noted for a later codebook: no topic for crime and cyber-security (CPR leaks, hacker attacks) | Found when tagging the new 2026 events |
| 2026-12-14 | X13 (v2 blended with the change-of-monarch relation) met its rule on 1974–1981 and becomes an edge-table view, not a new version | +2.0% on the predecessor's words, better in 5 of 7 years, but the interval includes zero and it rests on one change of monarch |
| 2026-12-14 | Experiments that cannot be scored on 1990–2019 carry their own runner script; the generic runner skips them | X13 needs the years after the change of 1972 |
| 2026-12-14 | Prices go into dated snapshot files; a bookmaker read in full supersedes its older rows; the stand-in vocabulary is not rebuilt from snapshots | Keeps the locked run and the backtests reproducible while the edge table uses current prices |
| 2026-12-14 | bet365's list is taken from affiliate pages and marked partial | bet365.dk redirects this environment to its US site; that block was not circumvented |
| 2026-12-14 | Selections priced after the lists are tagged twice and forecast without being trained on | Lets the edge table cover Bet25's list and other new selections while leaving every tested probability unchanged (checked: largest difference 1e-18) |
| 2026-12-14 | The panel rates the selections priced after the lists in a round of their own; that round only adds forms the main round lacks | The main round's answers and every tested probability stay as they were; the panel's view reaches the 149 new selections in the edge table |
| 2026-12-15 | First pick list (six selections), pre-registered without stakes in `predictions/2026/`: the rule must pass on v1 and v2 with and without the panel, and either the panel agrees or all six views do, and the bet must break even at the low end of v2's range | Few picks, each backed by more than one view; the locked run showed an edge close to zero, so the list is kept short and stakes small |
| 2026-12-15 | X14 (a larger weight on the King's own speeches) is dropped; following the owner's steer, picks from 27 December must also pass the view of the King's own speeches | On 1974–1981 every larger weight predicted worse (0.75: −1.3%, 1.0: −4.2%), and in the 2025 look worse still; the steer is honoured where it costs nothing in accuracy: as an extra condition on bets |
| 2026-12-20 | Year record closed at its cutoff (20 December): 46 events added and checked by a separate verifier; prices of 20 December from 8 bookmakers; panel round 3 on all 594 listed and all 161 added selections | The formal pre-speech refresh of PLAN.md; the models and the betting rule are unchanged |
| 2026-12-20 | The panel's round on the added selections is redone in full (161 items) rather than only for the 12 new ones | Every selection's panel view then rests on the same year record and the same round-3 outline |
| 2026-12-20 | Owner's steer (10 December, in chat): no bet on a word whose panel probability is below the market's 1/odds | The owner asked on 20 December to see the pick list under this steer and under the rule of 15 December side by side; the pre-registered pick file of 15 December is not changed |
| 2026-12-21 | The agent-written inputs to the 2026 forecast are redone with the newer model generation: a fourth panel round on all 755 selections and a second round of word ratings (X15). Year records, speech labels and tags are kept | Owner's choice of scope; the frozen models do not use most of the inputs that are kept, and the statistics come out the same whichever model runs them |
| 2026-12-21 | Panel round 4 gets round 3's brief, year record and lists unchanged; only the members are new. By the existing rule the latest round is the one the forecast uses, whatever it says; the post-mortem scores rounds 3 and 4 side by side | Fixed before the round was run, so the choice between the rounds cannot depend on what they say about a bet |
