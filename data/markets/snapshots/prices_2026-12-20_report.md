# Price refresh, 20 December 2026

1,830 rows from 8 bookmakers. Compared with 14 December.

**bet365 (65 rows, affiliate pages only, no new information).** On bet365.dk (both `/` and `/#/AS/B1/`), headless Chromium got HTTP 200, then a geo-redirect to `bet365.dk/usa?isoCode=US` (not circumvented). extra/news.bet365.dk show no speech odds. Only one source is dated after 14 December: spilxperten's main page (18 Dec 15:02), with 7 bet365 rows, all unchanged. spilxperten's bet365 page is still dated 11 Dec (26 rows). livetipsportal is dated 14 Dec (32 rows), and bonus-betting.dk reprints the same table ("opdateret 14. december"). Searches of news and other affiliates (7.dk, oddsfan, spilfiduser, betxpert, Den Offentlige, Ritzau) found no newer bet365 prices. observed_date is the page's date.

**Danske Spil (441: 404 word, 13 combination, 24 count).**
- New words: Grønland, Færøerne, Dronningen, Kina, Våbenhvile, Oprustning, Militær/-et and 6 more.
- New count lines: MARY 4.5 and 5.5, EUROPA 2.5, VERDEN 2.5, KRONPRINSEN 1.5.
- Dropped: the FÆRØERNE 2.5 count line.
- 21 price changes. Moves over 25%: Kvindelandsholdet 12 → 20, Udkantsdanmark 25 → 40, Medmenneskelighed 4 → 2.5, Statsministeren 5 → 7.5, Folketingsvalg 10 → 15, Demokrati 3 → 4.5, Teknologi 4 → 3, Sverige 6 → 8, Forsvarssystem 3 → 4.

**Unibet (Kambi, 250).** Same selections as before. The only change is Grønland, 1.10 → 1.05. Kambi `leodk`/`expektdk`: no event.

**LeoVegas and Expekt (244 each, new).** Both brands now use the LeoVegas Group sportsbook, not Kambi. The market is "Kongens Nytårstale 2026" in 3 groups: Favoritterne 74, Outsiderne 88 and Langskudene 82. It has been open since at least 20 November. Prices are identical across the two, yes-only, settled "ordret efter kongehuset.dk". No 14 December baseline.

**Bet25 (339).** New: Far, Historie / Historier and Medmenneske/-t/-r. Nothing dropped. 71 small changes, mostly up by about 0.05. Over 25%: Cyberangreb 5.00 → 3.85.

**Merkur Bets (187).** New: 22 selections, among them Forskellige, Mor, Stolthed, Historie, Kina, Nordatlanten and Folketingsvalg. Nothing dropped. Over 25%: Letland 3.75 → 2.25.

**Betano (60, affiliate pages only).** betano.dk returned HTTP 403. spilxperten (18 Dec) and livetipsportal (14 Dec) are unchanged.

**Market types.** Count and combination lines exist only at Danske Spil; every count line has `line` and `side`. "Jason & Lucia" at Bet25 and Merkur is tagged `other`. A regex check found no over/under or "&" selection filed as `word_said`.

**Not readable.** NordicBet is country-blocked. A direct API call for Expekt got HTTP 403, so I read its data through the normal expekt.dk page instead.
