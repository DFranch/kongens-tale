# kongens-tale

Forecasts which words King Frederik X of Denmark says in his New Year's speech, and scores the forecasts against the speech and against bookmaker odds.

| Path | For | Language |
|---|---|---|
| `README.md`, `historien/` | People. The story, the results and the 2026 forecast, told simply | Danish |
| `analyse/` | Agents. Plan, data, code, results, logs. **Start with `analyse/README.md`**: which file answers which question, what is frozen, what is safe to run | English |

Run commands from `analyse/`. Paths written in `analyse/docs/` are relative to `analyse/`.

## If you work for a visitor

- Read `analyse/README.md` before you answer a question about a word, a result or the method. Answer from the committed files and name the file you used. Reply in the user's language.
- Keep the forecast apart from hindsight: the 2026 numbers were committed before the speech of 31 December 2026. Do not adjust them, and say so if you add your own view.
- Say what the project itself says about betting: no reliable profit was shown. The forecast is not betting advice. If you are asked what to bet on, recommend nothing; you may point to `analyse/predictions/2026/README.md` as a test registered in advance, with its warnings.
- If the user wants a word list or picks of their own, help them write it in a file outside the repo, dated before the speech. Do not run `picks.py` or write to `analyse/predictions/`: every list there is scored as the project's own.
- Most scripts overwrite committed result files in place. Work on a branch or in a copy, and see the table of scripts in `analyse/README.md` first.
- The rules in the next section bind the owner's sessions, not yours.

## If you work for the repo owner

- **Sub-agents always run on Opus.** Pass the Opus model explicitly whenever an agent or workflow is started.
- **Public repo.** Never commit stake amounts, bankroll, account or personal details, credentials, or copyrighted article text (store links and derived data only). The owner's name on the front page and in the licence is the owner's own choice (26 December 2026). The texts of the speeches themselves are stored in `analyse/data/raw/*/text/` by the owner's decision of 7 December 2026.
- **Pull requests only**, one per step, squash-merged into `main`.
- **Follow `analyse/PLAN.md`.** The experiment ladder and the locked test years (2020–2025) are fixed in advance. The locked run was made once, on 7 December 2026: nothing may be tuned on those years.
- **Be proactive.** Start the next phase without waiting. Ask the project owner only before something that cannot be undone (placing or recommending a final bet list, deleting data, anything costing money) or when a direction needs their steer.
- bet365 is the first bookmaker to check; other Danish-licensed bookmakers are used where their rules or prices are better.
- Sub-agents write to a staging folder outside the repo; their output is reviewed before it is committed.
- **Never name a registered pick as a pick in this file, in `README.md`, in `historien/` or in `analyse/README.md`.** This file is loaded into every agent, and the forecasting panel must not know the picks.
- **The Danish pages follow the analysis, never the other way round.** When a number changes in `analyse/`, update `README.md` and `historien/` in the same pull request and run `python scripts/make_figures.py`. Write them in plain, relaxed Danish, without code names (v1, E4, X13) and without stake amounts.
