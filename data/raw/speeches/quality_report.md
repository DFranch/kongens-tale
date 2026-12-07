# Quality report: New Year's speech corpus

Built 2026-12-07. Core scope: Margrethe II 1972–2023 and Frederik X 2024–2025, 54 speeches expected. Optional extra: Frederik IX, 25 speeches (years 1947–1971).

## Summary

- Core: 53/54 present. Missing: 1979.
- Frederik IX: 25 present.
- Every core file has at least 400 words (minimum 724, 1973) and ends with 'GUD BEVARE DANMARK'. 2023 ends with 'GUD BEVARE JER ALLESAMMEN' right after 'GUD BEVARE DANMARK'.
- Second source: 2001–2004 and 2009–2025 compared between kongehuset.dk and dansketaler.dk. 1972–2000 and 2005–2008 have only one online source.
- `fetch_speeches.py --check` re-downloaded all 78 primary URLs on 2026-12-07 and reproduced every sha256 (0 mismatches).

## Processing applied (no wording changed)

- Text extracted from the speech container only: `div.speech-article-content` on dansketaler, `div.rich-text__container__content` on kongehuset.
- Each block element or `<br>`-separated line becomes one paragraph. Non-breaking spaces become spaces, and runs of whitespace are collapsed.
- Dropped: section-break ornament lines (`* * *`, `***`, `******`, used 2009–2016), the page title 'HENDES MAJESTÆT DRONNINGENS NYTÅRSTALE 2011' (kongehuset 2011), and kongehuset link lists after the closing 'GUD BEVARE DANMARK' (2004, 2012–2015).
- Verse quotations printed line by line at the source appear as one-line paragraphs, e.g. 1974, 1975, 1977 and 2017.

## Per year

| year | speaker | present | words | primary | second source | agree? |
|---|---|---|---|---|---|---|
| 1947 | Frederik IX | yes | 291 | dansketaler (unknown) | none | n/a |
| 1948 | Frederik IX | yes | 385 | dansketaler (unknown) | none | n/a |
| 1949 | Frederik IX | yes | 372 | dansketaler (unknown) | none | n/a |
| 1950 | Frederik IX | yes | 424 | dansketaler (unknown) | none | n/a |
| 1951 | Frederik IX | yes | 394 | dansketaler (manuscript) | none | n/a |
| 1952 | Frederik IX | yes | 520 | dansketaler (unknown) | none | n/a |
| 1953 | Frederik IX | yes | 256 | dansketaler (unknown) | none | n/a |
| 1954 | Frederik IX | yes | 576 | dansketaler (unknown) | none | n/a |
| 1955 | Frederik IX | yes | 758 | dansketaler (unknown) | none | n/a |
| 1956 | Frederik IX | yes | 590 | dansketaler (unknown) | none | n/a |
| 1957 | Frederik IX | yes | 557 | dansketaler (unknown) | none | n/a |
| 1958 | Frederik IX | yes | 577 | dansketaler (transcript) | none | n/a |
| 1959 | Frederik IX | yes | 579 | dansketaler (unknown) | none | n/a |
| 1960 | Frederik IX | yes | 549 | dansketaler (unknown) | none | n/a |
| 1961 | Frederik IX | yes | 490 | dansketaler (unknown) | none | n/a |
| 1962 | Frederik IX | yes | 382 | dansketaler (unknown) | none | n/a |
| 1963 | Frederik IX | yes | 544 | dansketaler (unknown) | none | n/a |
| 1964 | Frederik IX | yes | 632 | dansketaler (unknown) | none | n/a |
| 1965 | Frederik IX | yes | 621 | dansketaler (unknown) | none | n/a |
| 1966 | Frederik IX | yes | 676 | dansketaler (unknown) | none | n/a |
| 1967 | Frederik IX | yes | 570 | dansketaler (unknown) | none | n/a |
| 1968 | Frederik IX | yes | 489 | dansketaler (unknown) | none | n/a |
| 1969 | Frederik IX | yes | 643 | dansketaler (unknown) | none | n/a |
| 1970 | Frederik IX | yes | 607 | dansketaler (unknown) | none | n/a |
| 1971 | Frederik IX | yes | 454 | dansketaler (unknown) | none | n/a |
| 1972 | Margrethe II | yes | 807 | dansketaler (manuscript) | none | n/a |
| 1973 | Margrethe II | yes | 724 | dansketaler (manuscript) | none | n/a |
| 1974 | Margrethe II | yes | 772 | dansketaler (manuscript) | none | n/a |
| 1975 | Margrethe II | yes | 990 | dansketaler (manuscript) | none | n/a |
| 1976 | Margrethe II | yes | 937 | dansketaler (unknown) | none | n/a |
| 1977 | Margrethe II | yes | 909 | dansketaler (manuscript) | none | n/a |
| 1978 | Margrethe II | yes | 1082 | dansketaler (manuscript) | none | n/a |
| 1979 | Margrethe II | **missing** | – | – | – | – |
| 1980 | Margrethe II | yes | 1047 | dansketaler (manuscript) | none | n/a |
| 1981 | Margrethe II | yes | 852 | dansketaler (manuscript) | none | n/a |
| 1982 | Margrethe II | yes | 1066 | dansketaler (manuscript) | none | n/a |
| 1983 | Margrethe II | yes | 958 | dansketaler (manuscript) | none | n/a |
| 1984 | Margrethe II | yes | 1128 | dansketaler (manuscript) | none | n/a |
| 1985 | Margrethe II | yes | 1110 | dansketaler (manuscript) | none | n/a |
| 1986 | Margrethe II | yes | 1217 | dansketaler (manuscript) | none | n/a |
| 1987 | Margrethe II | yes | 1008 | dansketaler (manuscript) | none | n/a |
| 1988 | Margrethe II | yes | 1008 | dansketaler (manuscript) | none | n/a |
| 1989 | Margrethe II | yes | 1143 | dansketaler (manuscript) | none | n/a |
| 1990 | Margrethe II | yes | 1149 | dansketaler (manuscript) | none | n/a |
| 1991 | Margrethe II | yes | 1256 | dansketaler (manuscript) | none | n/a |
| 1992 | Margrethe II | yes | 1157 | dansketaler (manuscript) | none | n/a |
| 1993 | Margrethe II | yes | 1328 | dansketaler (manuscript) | none | n/a |
| 1994 | Margrethe II | yes | 1190 | dansketaler (manuscript) | none | n/a |
| 1995 | Margrethe II | yes | 1163 | dansketaler (manuscript) | none | n/a |
| 1996 | Margrethe II | yes | 1033 | dansketaler (manuscript) | none | n/a |
| 1997 | Margrethe II | yes | 1214 | dansketaler (manuscript) | none | n/a |
| 1998 | Margrethe II | yes | 986 | dansketaler (manuscript) | none | n/a |
| 1999 | Margrethe II | yes | 1318 | dansketaler (manuscript) | none | n/a |
| 2000 | Margrethe II | yes | 1174 | dansketaler (manuscript) | none | n/a |
| 2001 | Margrethe II | yes | 1235 | kongehuset (manuscript) | dansketaler (1234 w) | same wording; punctuation/case only |
| 2002 | Margrethe II | yes | 1396 | kongehuset (manuscript) | dansketaler (1392 w) | **wording differs** (≈10 words) |
| 2003 | Margrethe II | yes | 1191 | kongehuset (manuscript) | dansketaler (1191 w) | same wording; punctuation/case only |
| 2004 | Margrethe II | yes | 1743 | kongehuset (manuscript) | dansketaler (1743 w) | identical |
| 2005 | Margrethe II | yes | 1418 | kongehuset (manuscript) | none | n/a |
| 2006 | Margrethe II | yes | 1201 | kongehuset (manuscript) | none | n/a |
| 2007 | Margrethe II | yes | 1568 | kongehuset (manuscript) | none | n/a |
| 2008 | Margrethe II | yes | 1379 | kongehuset (manuscript) | none | n/a |
| 2009 | Margrethe II | yes | 1645 | kongehuset (manuscript) | dansketaler (1645 w) | identical |
| 2010 | Margrethe II | yes | 1388 | kongehuset (manuscript) | dansketaler (1388 w) | identical |
| 2011 | Margrethe II | yes | 1521 | kongehuset (manuscript) | dansketaler (1521 w) | identical |
| 2012 | Margrethe II | yes | 1299 | kongehuset (manuscript) | dansketaler (1299 w) | identical |
| 2013 | Margrethe II | yes | 1460 | kongehuset (manuscript) | dansketaler (1460 w) | identical |
| 2014 | Margrethe II | yes | 1663 | kongehuset (manuscript) | dansketaler (1663 w) | identical |
| 2015 | Margrethe II | yes | 1494 | kongehuset (manuscript) | dansketaler (1494 w) | identical |
| 2016 | Margrethe II | yes | 1769 | kongehuset (manuscript) | dansketaler (1734 w) | same wording; second copy has glued words |
| 2017 | Margrethe II | yes | 1540 | kongehuset (manuscript) | dansketaler (1535 w) | same wording; second copy has glued words |
| 2018 | Margrethe II | yes | 1488 | kongehuset (manuscript) | dansketaler (1488 w) | identical |
| 2019 | Margrethe II | yes | 1245 | kongehuset (manuscript) | dansketaler (1244 w) | same wording; punctuation/case only |
| 2020 | Margrethe II | yes | 1601 | kongehuset (manuscript) | dansketaler (1601 w) | same wording; punctuation/case only |
| 2021 | Margrethe II | yes | 1545 | kongehuset (manuscript) | dansketaler (1545 w) | identical |
| 2022 | Margrethe II | yes | 1554 | kongehuset (manuscript) | dansketaler (1554 w) | identical |
| 2023 | Margrethe II | yes | 1584 | kongehuset (manuscript) | dansketaler (1584 w) | identical |
| 2024 | Frederik X | yes | 1549 | kongehuset (manuscript) | dansketaler (1549 w) | identical |
| 2025 | Frederik X | yes | 1593 | kongehuset (manuscript) | dansketaler (1593 w) | identical |


## Known text-quality issues

- **1979 missing.** It is not on dansketaler.dk: all slug patterns return 404, and it is absent from the Nytårstale tag and the speaker page. kongehuset.dk only publishes 2001 onward. danmarkshistorien.dk returns HTTP 410. Web search found no full text. kb.dk was not reachable from this session (DNS blocked).
- **2002:** kongehuset.dk and dansketaler.dk differ in actual wording, about 10 words. Examples (kongehuset vs dansketaler): 'må fejre' vs 'fejrer', 'samfund.' vs 'folk.', 'begyndes' vs 'begynde', '10' vs 'ti', 'Vær velkommen... Deri' vs 'Vær velkommen. Der', 'fortrøstningsfuld accept:' vs 'fortrøstningsfuld accept deri:'. The corpus uses kongehuset. It is unknown which version matches the broadcast.
- **2016, 2017:** the dansketaler copies glue sentences together ('årstal.Vi') and poem lines together ('knækkedet'). That is why kongehuset is primary for these years.
- **1976:** dansketaler dates the page '31. januar 1976'. This is a site error; the text is the 31 Dec 1976 speech. dansketaler's own source for this year is billedbladet.dk, so kind is 'unknown'.
- **kongehuset 2001–2002** prints a space before question marks ('sikker ?'). This is kept as published.
- **Frederik IX (optional):**
  - Speeches dated 1 Jan 1948 to 1 Jan 1958 were New Year's Day addresses. Each is filed under the year that had just ended (e.g. 1 Jan 1948 is year 1947).
  - Six are under 400 words: 1947, 1948, 1949, 1951, 1953 (256 words) and 1962. All of them still end with 'Gud bevare Danmark'. In the 1940s–50s files that phrase sits inside the final sentence rather than on its own line.
  - These texts use old spelling ('Aar', capitalised nouns) and some glued sentences ('Freden.For'), which are source artefacts.
  - 1958 is a transcription containing an editorial '[?]'.
  - All were left unchanged.
- The Christian X speech of 1 Jan 1947 (dansketaler slug kongens-nytaarstale-1947) is excluded as out of scope.

## 2024 and 2025: manuscript or spoken words?

- **What is published:** for both years the text on kongehuset.dk is the official text released by the Royal House on the evening of the speech. dansketaler marks both as "Digitalt manuskript" and says the text was "Manuskript taget fra kongehuset.dk med tilladelse fra udgiver". dansketaler shows "Det talte ord gælder" ("the spoken word applies") as a generic label on every speech page. Altinget's 2025 copy is headed the same way. In other words, the published text is the **manuscript**, and the publishers themselves say the spoken version is authoritative. No source publishes a verbatim transcript of the broadcast.
- **Cross-check:**
  - 2024: kongehuset and dansketaler are identical. Altinget's 2024 copy is paywalled and truncated.
  - 2025: kongehuset, dansketaler and Altinget are identical in wording. Altinget only adds pull quotes and writes 'Nato' for 'NATO'.
- **Reported deviations:** a limited web search (Danish and English, several queries) found **no press report** that King Frederik departed from the manuscript in 2024 or 2025. Coverage discussed content (e.g. not naming Gaza in 2024) and his dress (2025), not ad-libs. DR, Politiken and Ritzau archives were not searched directly. Checking the DR broadcast or its subtitles against the text would settle it, but that was not done.
- **Implication for bets settled on what is said:** treat the corpus text as the manuscript. Any word-level settlement for 2024–2025 (and later years) needs a transcript of the broadcast.
