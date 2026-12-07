# Working rules for this repo

- **Sub-agents always run on Opus.** Pass the Opus model explicitly whenever an agent or workflow is started.
- **Public repo.** Never commit stake amounts, bankroll, account or personal details, credentials, or copyrighted article text (store links and derived data only). The texts of the speeches themselves are stored in `data/raw/*/text/` by the owner's decision of 7 December 2026.
- **Pull requests only**, one per step, squash-merged into `main`.
- **Follow `PLAN.md`.** The experiment ladder and the locked test years (2020–2025) are fixed in advance; do not look at locked-year results before the ladder is frozen.
- **Be proactive.** Start the next phase without waiting. Ask the project owner only before something that cannot be undone (placing or recommending a final bet list, deleting data, anything costing money) or when a direction needs their steer.
- bet365 is the first bookmaker to check; other Danish-licensed bookmakers are used where their rules or prices are better.
- Sub-agents write to a staging folder outside the repo; their output is reviewed before it is committed.
