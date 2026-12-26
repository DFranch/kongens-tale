# Price refresh, 14 December 2026

Written by the collecting agent (brief: `docs/agent-briefs/a0-price-refresh-2026-12-14.md`). 1,296 rows from 6 bookmakers. Baselines in the repository: Danske Spil and Unibet 7 December, Betano 4 December, Merkur Bets 1 December.

**bet365 (65 rows, 53 distinct words, affiliate pages only).**
- bet365.dk: headless Chromium got HTTP 200 but was redirected to bet365.dk/usa?isoCode=US. This is a geo-redirect and was not circumvented.
- Sources: spilxperten's bet365 page (26 rows, dated 11 December 11:22), spilxperten's main page (7 rows, 14 December 10:28) and livetipsportal's table (32 rows, 14 December). Where they overlap, the prices agree.
- Coverage: spilxperten says bet365 lists 337 words. Count lines and "no" sides are not confirmed for bet365.

**Danske Spil (420 rows: 391 word, 13 combination, 16 count).**
- New: 14 selections. Four are relabels (Arktis → Arktis/-ke, Mangfoldighed → Mangfoldig/-hed, GTA 6 → GTA / GTA6, Den amerikanske præsident → Amerikanske præsident). Genuinely new ones include Finland, Vietnam, Chatbot/-s, Ufred and AGF.
- Dropped: Rasmus Wallbridge and the GRØNLAND/-S 4.5 count line.
- Changes: 31 prices. Moves over 25%: PISA 6 → 12, Freya 8 → 12, Influencer 12 → 18, Vingegaard 50 → 75, Sociale Medier 3 → 4, TikTok 15 → 20, Valdemar 6 → 4, Letland 3.5 → 2.5.

**Unibet (Kambi, 250 rows).** The same 250 yes-only selections as on 7 December, with no price changes. The Kambi codes `leodk` and `expektdk` have no speech event; `comeondk` and `888dk` are not Kambi customers. Further probes of other codes got HTTP 429, so the agent stopped.

**Bet25 (336 rows, new).** The 2026 market is open in Bet25's public sportsbook data (Specials > Danmark > Nytårstalen) as 5 yes-only events: Favoritterne, Outsiderne, Langskuddene, Personer and Steder.

**Merkur Bets (165 rows, 4 groups).**
- New: 21 selections, including 2026, Estland, Letland, Litauen and Washington.
- Dropped: 2 misspelled selections, now listed correctly.
- Changes: only Zelenskyj, 2.00 → 1.75. The first round's "Dronning Mary 2.05" was a duplicate from BetXpert.

**Betano (60 rows, 52 distinct, affiliate pages only).** betano.dk returned HTTP 403. The prices come from spilxperten and livetipsportal, both dated 14 December. Moves over 25%: USA 2.50 → 5.00.

**Market types.** "Jason & Lucia" (two names in one selection, at Bet25 and Merkur) is tagged `other`. Count and combination lines exist only at Danske Spil.

**Not readable.** NordicBet is country-blocked. LeoVegas's guide page shows no prices. Expekt has no speech event on its Kambi feed.
