# Government voice corpus: coverage report

Retrieved 2026-12-07. 112 text files in `text/`, listed in `manifest.json`.
Rebuild with `python3 fetch_government_voice.py`. Use `--check` to compare only, and `--offline` to use the cached HTML in `cache/raw/`.

| kind | files | years |
|---|---|---|
| opening_speech | 55 | 1972–2026, every year |
| pm_new_year | 52 | 1973–2026, except 1975 and 1984 (no speech was given) |
| other_2026 | 5 | June–October 2026 |

## A. Opening speech to the Folketing (åbningstale), 1972–2026: complete

The source for all 55 speeches is dansketaler.dk, using the tag "Folketingets åbning". The speaker and date come from each page's schema.org metadata.

- **1990–2026:** complete, 37 of 37.
- **1972–1989:** complete, 18 of 18.
- **Missing years:** none.
- **1972:** given on 3 Oct 1972 by Jens Otto Krag, the day after the EC referendum. At the end of the speech he announces that he is resigning. Anker Jørgensen became PM on 5 Oct 1972.
- **1979:** given on 6 Nov 1979, after the election of 23 Oct, not on the first Tuesday of October.
- **2011:** given on 4 Oct by Helle Thorning-Schmidt, who became PM on 3 Oct.
- **2026:** the dansketaler.dk text is close to the spoken delivery. Statsministeriet's manuscript has different wording and is stored separately as `2026-10-06-aabningstale-stm-manuskript` (kind `other_2026`). It is the same occasion, so do not count it twice.
- Dansketaler.dk also has opening speeches from 1953–1971. They are outside the scope and were not collected.

## B. The Prime Minister's New Year's speech (1 January), 1973–2026: 52 of 54 years

The source is dansketaler.dk, using the tag "Nytårstale", filtered to sitting Prime Ministers and to a date of 1 January.

- **1975 and 1984 are missing because no speech was held.** Statsministeriet (https://stm.dk/statsministeren/nytaarstaler-siden-1940/) says there was no New Year's speech in 1968, 1972, 1975 and 1984. In 1968, 1975 and 1984 this was because of the "political blackout" ("politisk spærretid") before a general election (9 Jan 1975 and 10 Jan 1984). In 1972 a New Year's conversation replaced the speech. 1972 is before the start of scope B.
- In every entry, `follows_royal_speech_year` = delivered year − 1.
- **2005:** short (959 words). Fogh Rasmussen put ordinary politics aside because of the tsunami disaster. The text is complete as published.
- Statsministeriet's own site has written texts only from 1998 onwards. The texts for 1973–1997 exist only on dansketaler.dk.

## C. Other set-piece speeches by the PM, June–December 2026

| id | date | source | notes |
|---|---|---|---|
| 2026-06-11-folkemoede-aabningstale | 11 Jun | stm.dk | Folkemødet on Bornholm. First major speech by the new government. |
| 2026-09-05-flagdag-udsendte | 5 Sep | stm.dk | Flag Day for Danish personnel deployed abroad (defence, Ukraine, Arctic). |
| 2026-09-12-socialdemokratiet-aarsmoede | 12 Sep | dansketaler.dk | Speech as party chair at the Social Democrats' annual meeting. |
| 2026-09-22-groenland-usa-aftale | 22 Sep | dansketaler.dk | **In English.** Her remarks at the signing of the Greenland–Denmark–USA agreement. stm.dk only has a machine transcript of all the speakers. |
| 2026-10-06-aabningstale-stm-manuskript | 6 Oct | stm.dk | Manuscript version of the opening speech (see A). |

Found but not collected:

- **Outside June–December 2026:** 1 Jan New Year's speech (in B), 13 Jan press conference on Greenland, 28 Jan statement at the Élysée, 26 Feb election call, 25 Mar election-night speech, 1 May speech.
- **Press statements, not speeches:** the 20 Nov 2026 statement on Russia (an assassination attempt on Danish soil), in Danish and English on stm.dk. Press-conference transcripts from 2 Jun, 19 Aug, 7 Sep, 10 Sep and 22 Sep 2026.
- **Publication, not a speech:** the "Marienborg Manifestet" of 27 Oct 2026 (PDF on stm.dk).
- **Constitution Day (5 Jun) 2026:** no text found on stm.dk or dansketaler.dk. Altinget's programme listed her at a Social Democratic event in Engesvang (Ikast-Brande). The stm.dk Grundlovsdag speech at Rødding Højskole is dated 5 Jun 2025, so it is not 2026.
- **Not found as texts:** her NATO summit remarks (Ankara, July 2026) and any UN speech.

Method: the list of stm.dk speeches came from https://stm.dk/sitemap.xml. The listing page is filled in by JavaScript and was not queried. The list of dansketaler.dk speeches came from the speaker page https://www.dansketaler.dk/taler/frederiksen-mette.

## D. Government timeline (`government_timeline.json`)

Covers 1972–2026, one record per year.

- `parties` lists the governing parties on 31 Dec. Support parties are excluded.
- `parties_on_oct_1` and `parties_on_dec_31` are given separately because they differ in 1973, 1979, 1990, 1996, 2001, 2011, 2016 and 2022.
- `pm_change_date` is set only when the person holding the office changes: 1972, 1973, 1975, 1982, 1993, 2001, 2009, 2011, 2015 and 2019.
- Sources: da.wikipedia "Danmarks regeringer", the articles on each government, and the "Folketingsvalget YYYY" articles for election dates.

## 2026 political facts (checked against current sources)

- **General election:** held Tuesday 24 March 2026. Mette Frederiksen called it on 26 Feb 2026. The Social Democrats got about 21.8–21.9 %, their worst result since 1903.
- **Government formation:** Frederiksen II (S–V–M) handed in its resignation on 25 Mar and continued as a caretaker government. There were three rounds of royal consultations ("kongerunder"):
  - Frederiksen was first appointed royal investigator ("kongelig undersøger").
  - After a second round on 8 May, Troels Lund Poulsen (V) took over that role. His proposal for a V–LA–K government failed.
  - On 1 Jun the King asked Frederiksen to form a government.
- **Current government:** Mette Frederiksen III, the "Firkløverregeringen", in office since **3 June 2026**.
  - Parties: Socialdemokratiet, SF, Moderaterne and Radikale Venstre.
  - It has 82 of 179 seats, a minority government supported by Enhedslisten and Alternativet.
  - Lars Løkke Rasmussen (M) is foreign minister and Pia Olsen Dyhr (SF) is minister for economy and the interior.
  - Reshuffle on 27 Oct 2026: Signe Munk (SF) left and Karina Lorentzen Dehnhardt became minister for cities, rural areas and transport.
- **Prime Minister now:** Mette Frederiksen (S). She has held the office without a break since 27 Jun 2019, so the PM did not change in 2026, but the coalition did.

Sources:
- https://stm.dk/regeringen/regeringer-siden-1848/regeringen-mette-frederiksen-iii/
- https://stm.dk/presse/pressemeddelelser/2026/aendringer-i-regeringen/
- https://stm.dk/statsministeren/taler/statsminister-mette-frederiksens-tale-ved-folketingets-aabning-den-6-oktober-2026/
- https://da.wikipedia.org/wiki/Regeringen_Mette_Frederiksen_III
- https://da.wikipedia.org/wiki/Folketingsvalget_2026
- https://www.dst.dk/da/Statistik/temaer/folketingsvalg2026 (seen in search results only)

lex.dk could not be reached from this environment.

## Notes and caveats

- **Text handling:** nothing was edited or repaired. HTML block elements become paragraphs, separated by a blank line. stm.dk texts keep their opening line "Det talte ord gælder." ("check against delivery").
- **Source versions:** dansketaler.dk and stm.dk versions can differ, as in 2026. Each manifest entry names its publisher.
- **Reproducibility:** see the run result at the end of this file.

## Reproducibility run (2026-12-07)

The script was run in two ways. Both reproduced all 112 files exactly (SHA-256 identical):

- `python3 -I fetch_government_voice.py --check --offline` (from the cached HTML): `identical=112 differing=0 failed=0 total=112`.
- `python3 -I fetch_government_voice.py --check --cache cache/verify` (fresh network fetch, 1.5 s between requests): `identical=112 differing=0 failed=0 total=112`.

Note: stm.dk sometimes answers with an empty reply or a 302 from www.stm.dk to stm.dk. The script follows redirects and retries with back-off.
