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
