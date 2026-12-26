# King's voice corpus – coverage report

Retrieved 2026-12-07; two speeches added on 2026-12-14 (see the end of the 2026 table). 120 speeches, 67,722 words. Files: `manifest.json`, `text/<id>.txt`,
`fetch_kings_voice.py`. The New Year's speeches of 31 Dec 2024 and 31 Dec 2025 are excluded on purpose;
kongehuset.dk keeps them on a separate page and they are not in the speech archive.

## Counts by speaker and year

| Speaker | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Total | Words |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Frederik X | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 16 | 12 | 53 | 29,839 |
| Dronning Mary | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 7 | 4 | 18 | 11,972 |
| Kronprins Frederik | 8 | 5 | 4 | 7 | 14 | 11 | 0 | 0 | 0 | 49 | 25,911 |
| **All** | 8 | 5 | 4 | 7 | 14 | 11 | 32 | 23 | 16 | 120 | 67,722 |

## Counts by speaker and type

| Speaker | state_banquet | official_visit | birthday_jubilee | award | opening | realm_visit | greeting | memorial | other |
|---|---|---|---|---|---|---|---|---|---|
| Frederik X | 15 | 10 | 3 | 3 | 4 | 2 | 0 | 1 | 15 |
| Dronning Mary | 1 | 3 | 4 | 0 | 5 | 0 | 0 | 0 | 5 |
| Kronprins Frederik | 0 | 12 | 4 | 4 | 10 | 0 | 0 | 1 | 18 |

Type rules: `state_banquet` covers banquets, gala dinners and return receptions/dinners at state visits.
Business conferences, lunches and forums during state visits are `official_visit`. Business delegations and
official visits abroad are also `official_visit`.

## Counts by language

| Speaker | da | en | other |
|---|---|---|---|
| Frederik X | 26 | 23 | 4 |
| Dronning Mary | 10 | 8 | 0 |
| Kronprins Frederik | 15 | 32 | 2 |

`language` is the language the speech was given in. In three cases kongehuset.dk prints the speech in the
foreign language and then a Danish version on the same page, and the text file keeps both, exactly as published:
Élysée 2025-03-31 (French), Schloss Bellevue 2024-10-21 (German) and Utah Beach 2024-06-06 (French).
The 2019-02-21 Tour de France speech (English/French) is the same case.
Each affected speech says this in its `notes` field. Kiel 2024-10-22 begins in German and then switches to English.

## 2026 in detail (King and Queen)

| Date | id | Occasion | Lang | Words |
|---|---|---|---|---|
| 2026-01-27 | `2026-01-27-frederik-x-statsbanket-estland` | Statsbanket i Skt. Nikolaj Kirke under statsbesøg i Estland | da | 639 |
| 2026-01-28 | `2026-01-28-frederik-x-statsbanket-litauen` | Statsbanket på Præsidentpaladset under statsbesøg i Litauen | da | 665 |
| 2026-02-25 | `2026-02-25-dronning-mary-psykiatrifonden-30` | Psykiatrifondens 30-års jubilæum | da | 610 |
| 2026-03-15 | `2026-03-15-frederik-x-statsbanket-australien` | Statsbanket i Government House under statsbesøg i Australien | en | 816 |
| 2026-03-18 | `2026-03-18-frederik-x-returreception-australien` | Returreception i Royal Botanical Garden under statsbesøg i Australien | en | 170 |
| 2026-03-18 | `2026-03-18-dronning-mary-returreception-australien` | Returreception i Royal Botanical Garden under statsbesøg i Australien | en | 929 |
| 2026-04-24 | `2026-04-24-frederik-x-roede-kors-150` | Røde Kors' 150-års jubilæum | da | 521 |
| 2026-05-12 | `2026-05-12-frederik-x-red-barnet-ai` | Red Barnet-konferencen 'Keeping our Children and Families Safe in the AI Era' | en | 657 |
| 2026-05-21 | `2026-05-21-frederik-x-kfcol-konference` | Kong Frederiks Center for Offentlig Ledelses konference 2026 | da | 475 |
| 2026-10-19 | `2026-10-19-frederik-x-gallataffel-vietnam` | Gallataffel i anledning af statsbesøg fra Vietnam | da | 874 |
| 2026-10-20 | `2026-10-20-frederik-x-di-erhvervskonference-vietnam` | Erhvervskonference i Dansk Industri under statsbesøg fra Vietnam | en | 314 |
| 2026-11-09 | `2026-11-09-dronning-mary-cop31` | COP31 klimatopmødet | en | 1012 |
| 2026-11-11 | `2026-11-11-frederik-x-kastellet-ukraine` | Tale på Kastellet ved arrangement med Ukraines præsident Zelenskyj og danske forsvarsvirksomheder | en | 306 |
| 2026-11-24 | `2026-11-24-dronning-mary-bogota-reception` | Reception i Bogotás botaniske have under besøg i Colombia | en | 766 |
| 2026-12-09 | `2026-12-09-frederik-x-ambassade-tunesien` | Officiel åbning af Danmarks ambassade i Tunesien (added 2026-12-14) | other (French) | 986 |
| 2026-12-14 | `2026-12-14-frederik-x-geografiske-selskab-150` | Det Kgl. Danske Geografiske Selskabs 150-års jubilæum (added 2026-12-14) | da | 364 |

The King has no published speech between 22 May and 18 October 2026.

On 2026-12-14 every item of type "Tale" in `data/raw/royal_news/2026.json` (refreshed that day) was checked against this manifest: all 2026 speeches up to 14 December are in it.

## How the listing was confirmed to be complete

kongehuset.dk lists speeches through a JSON endpoint behind its news archive
(`/umbraco/api/NewsArchiveApi/Initialize?culture=da&typeFilter=speechPage&royalTagFilter=<tag>&currentPage=<n>`).
Page 1 returns 45 items and each later page returns 15. I stopped at the first empty page.
The raw JSON for every page is in `cache/api/`.

- **H.M. Kongen** (tag 1357): 10 pages with results plus the empty page 11. That is 168 speeches from 2011 to 2026, with no duplicates.
  The tag includes his Crown Prince speeches.
- **H.M. Dronningen** (tag 1358): 17 pages plus the empty page 18. That is 280 speeches.
- **All speeches, no person filter**: 37 pages plus the empty page 38. That is 574 speeches.
  I checked this list against the two tagged lists. In 2024–2026 one speech by Mary is not tagged
  (Global Fashion Summit, 22 May 2024), and I added it. The other untagged speeches are by other members of the family.
- **All 2026 news items of every type** (no type filter): 25 pages plus the empty page 26, 405 items. 14 of them are of type "Tale",
  and all 14 are in the corpus (10 King, 4 Queen). The other 2026 items are news, press releases, galleries and Instagram posts.
  I opened the ones that might hold speech text: the King's Greenland visit (days 1–3), the first flag consecration,
  the King's birthday, the new embassy in Tunisia and KONGEORD. None of them gives a speech text.
- **dansketaler.dk**: the speaker pages `/taler/frederik-konge-x` (51 speeches; `?page=2` returns the same list)
  and `/taler/mary-dronning` (30 speeches), plus searches for "Kong Frederik X", "Kronprins Frederik", "Kongens tale",
  "Dronning Mary" and the 50th birthday.
  Only one speech in scope is missing from kongehuset.dk: the King's speech to the men's handball team for their world championship, 3 Feb 2025.
  It is included, and dansketaler.dk transcribed it. Every other dansketaler.dk speech in scope is also on kongehuset.dk,
  so I used the kongehuset.dk version.
- English site (`/en/`): it has no speech archive of its own, and the API returns an empty list for `culture=en`.

**Confidence that 2026 is complete:** high for the speeches the royal house has published. Each 2026 "Tale" item appears in all
three listings (tagged, untagged, all 2026 news). The archive does not cover every time the King spoke in public. See the gaps below.

## Reproducibility

`python3 fetch_kings_voice.py --outdir <dir>` downloads every manifest URL again, with a 1.5 s pause and a generic User-Agent.
It rebuilds the texts and checks them against the `sha256` values in the manifest. I ran it without the cache into a separate directory.
All 118 texts matched (`entries=118 ok=118 mismatched=0 failed=0`), and `diff -r` showed no differences.
The extraction takes the body of the speech only: on kongehuset.dk the `rich-text__container__content` element,
on dansketaler.dk the `speech-article-content` element. It drops the line "(Det talte ord gælder)" and the cross-link labels
"Læs H.M. Kongens/Dronningens …". It changes nothing else.
Helper scripts used to build the corpus: `walk_archive.py`, `newswalk.py`, `dl.py`, `build_manifest.py`. The raw HTML is in `cache/pages/`.

## Gaps and caveats

- **Speeches that were given but not published (2026).** The news items show events where the King took part,
  but the archive has no speech text for them. Examples: the Greenland visit (Feb), the first flag consecration (May, where the news item says the
  regent gives a speech), the 2026 Royal Run and his birthday, the summer cruise on Kongeskibet Dannebrog (June–July), the opening of the
  embassy in Tunisia (30 Nov) and the opening of the KAI water-culture house (5 Dec).
  The listing for late August–September 2026 has a state visit to Belgium that was postponed and a period of mourning (half-mast flags, a letter of condolence to King Haakon VIII).
  The archive has no King speeches in that period.
- **No Christmas or other greetings** are published as speeches, so the type `greeting` has 0 entries.
  KONGEORD (Jan 2026) is a sound recording and is not a speech.
- **Crown Prince 2018–2023:** this period has all 49 speeches by the Crown Prince on kongehuset.dk. Neither site has his speech for his own 50th birthday (26 May 2018).
  Speeches by Queen Margrethe and Crown Princess Mary on that day exist on dansketaler.dk, but they are not in scope.
  The gala at Queen Margrethe's 50-year jubilee (2022-09-11) is included. Speeches he gave as Crown Prince before 2018
  are on dansketaler.dk (weddings, the Queen's 70th and 75th birthdays and others) but are not in scope.
- **Dates:** the archive listing date is sometimes later than the event (for example, the Brain Prize was listed on 31 May 2018 but held on 9 May).
  `date` is the event date given in the title, and otherwise the listing date.
- **Places:** filled in only from the title or text. A place I could not confirm is left empty.
- Three speeches by the King in 2024 (Sweden and Norway) carry both the King tag and the Queen tag. They count only under the King.
- 2026-03-18: the King gave a short introduction (170 words) and handed the floor to Queen Mary. Both are separate entries.

## Subjects the King returned to in 2026 (from the 10 speeches of 2026)

Each subject is listed with the speech ids that support it. Search terms were checked across all 10 texts.

1. **Russia's war in Ukraine and security in Europe; standing together in NATO, the EU and NB8.**
   `2026-01-27-frederik-x-statsbanket-estland`, `2026-01-28-frederik-x-statsbanket-litauen`, `2026-11-11-frederik-x-kastellet-ukraine`
   (defence and security are also in `2026-03-15-frederik-x-statsbanket-australien`).
2. **Uncertain and changing times, and the need to adapt.**
   `2026-01-28-frederik-x-statsbanket-litauen` ("øget usikkerhed i Europa"), `2026-03-15-frederik-x-statsbanket-australien` ("global uncertainty"),
   `2026-05-21-frederik-x-kfcol-konference` ("uforudsigelig tid", "føre skib under forandrede forhold"), `2026-11-11-frederik-x-kastellet-ukraine` ("adapt much faster").
3. **Community, cohesion and acting together** ("sammenhold", "fællesskab", "together").
   `estland`, `litauen`, `2026-04-24-frederik-x-roede-kors-150` (volunteering, "medmenneskelighed"), `kfcol-konference`, `2026-10-19-frederik-x-gallataffel-vietnam`, `2026-10-20-frederik-x-di-erhvervskonference-vietnam`, `kastellet-ukraine`.
4. **Energy security and independence, and the green transition.**
   `statsbanket-litauen`, `statsbanket-australien`, `gallataffel-vietnam`, `di-erhvervskonference-vietnam`.
5. **Children, young people, learning and reading.**
   `2026-05-12-frederik-x-red-barnet-ai` (children and AI), `gallataffel-vietnam` (books, libraries, children's reading), `di-erhvervskonference-vietnam` (young students and wind turbines), `statsbanket-estland` (the Rakett69 science playground), `statsbanket-litauen` (students at Aarhus University).
6. **Technology, digitalisation, AI and cyber/drones.**
   `red-barnet-ai`, `statsbanket-estland` (digitalisation and cyber security), `kastellet-ukraine` (drones), `gallataffel-vietnam` (Niels Bohr, innovation), `kfcol-konference` (IT security).
7. **Personal and family memories as the way into a speech.** His father Prince Henrik: `gallataffel-vietnam`, `roede-kors-150`.
   His mother Queen Margrethe and his first state visits: `statsbanket-estland`, `statsbanket-litauen`. His student years at Aarhus University: `estland`, `litauen`.
   Mary and Australia: `statsbanket-australien`, `2026-03-18-frederik-x-returreception-australien`.
8. **Freedom, democracy and shared values.** `statsbanket-estland`, `statsbanket-litauen`, `statsbanket-australien`.

Greenland and the Inuit appear once (`statsbanket-australien`). The Faroe Islands do not appear in the 2026 speeches.
