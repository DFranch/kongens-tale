# National-mood indicators published before the New Year's speech (collected 2026-12-07)

**Consumer confidence (`consumer_confidence.csv`, `fetch_consumer_confidence.py`).** This is Statistics Denmark's forbrugertillidsindikator, StatBank table **FORV1**, indicator `F1`. The script fetches it with `POST https://api.statbank.dk/v1/data`, body `{"table":"FORV1","format":"BULK","lang":"en","variables":[{"code":"INDIKATOR","values":["F1"]},{"code":"Tid","values":["*"]}]}`. It is a net balance built from five survey questions. Coverage runs from 1974-10 to 2026-11 (618 rows).
- **Gaps:** 111 months have no value (`..` in StatBank, written as an empty value). Before 1986 the survey was only run a few times a year, and July is missing for 1986-1995.
- **Timing:** the December value comes out before 31 December (19 Dec 2025, published as `dst.dk/nyt/51621`). Other months come out around the 20th-22nd. The December 2026 value was not out on 2026-12-07; based on past releases it should arrive around 18-22 Dec.
- **Revisions:** values are as published on the fetch date. Whether StatBank revises past values was not checked.
- This is the most reliable indicator here: it covers every year and is always out before the speech.

**Word of the year (`word_of_year.json`).** Coverage is 2006-2025.
- **Organisers:** Mål & Mæle ran it in 2006-2008. DR P1 Sproglaboratoriet joined from 2009 and Dansk Sprognævn from 2010/2012. DR P1 Klog på Sprog with Dansk Sprognævn ran it from 2017 (2018 at the latest) to 2025, and K-Live has run it since 2026. In 2010 and 2012 there were two winners.
- **Exact announcement dates** are confirmed for 2019 and 2021-2025. All fell on a Friday between 8 and 17 December.
- **Before 31 December, date unknown:** 2014, 2015, 2018 and 2020 are known to fall before the 31st only from dated press reports.
- **Timing unknown:** for 2006-2013 and 2016-2017 the announcement date (and so whether it fell before the 31st) is unknown, and is left `null`. For 2007-2008, the Mål & Mæle citations point to publication early in the following year, so treat those years as probably not before the speech.
- **Shortlists** are complete only for 2019, 2020, 2023, 2024 and 2025. Elsewhere they are partial or empty.
- **2026:** not announced yet. Nominations close 8 Dec, and the winner is due on **Monday 14 Dec 2026, 14:03-15:00, live on DR P1 K-Live**. No official candidate list has been published.
- **Source caveat:** the pre-2014 winners come only from Wikipedia and Lex.dk. A sandsyn.dk prediction-game page about 2026 was ignored as unofficial.

**Search and media year lists (`year_lists.json`).** These are Google Year in Search Denmark category top-10s, scraped from `trends.google.com/trends/yis/{year}/DK/`. They cover 2008, 2009 and 2011-2025; there is no Denmark page for 2010 or 2023 (HTTP 404). Categories change from year to year: the overall list is "Mest trendende / Største vækst", plus people, "Hvad/Hvordan/Hvorfor" questions and others.
- **Exact publication dates:** only 2024 (10 Dec) and 2025 (4 Dec), taken from Google's global launch posts and assumed to apply to the Denmark page.
- **Upper-bound dates:** for 2015, 2018, 2019, 2020 and 2022 we only know the list was out by the date of a Danish press article (all between 7 and 17 Dec).
- **Other years:** no date was found.
- **2026:** not published as of 2026-12-07; the 2026/dk page returns 404 and the hub still shows 2025.
- **Caveats:** the lists rank *rising* searches, not volume. Scraping the HTML may mis-split items that contain a number.
- **Danish media lists:** no December lists from Danish media were collected (see Gaps).

**Trust and security surveys (`surveys.json`).**
- **TrygFonden Tryghedsmåling** comes out every other year since 2004, and roughly annually from 2023. Headline figures found:
  - Share insecure in everyday life (18-65): 8.4% in 2005, 12% in 2011, 17.7% in 2015, 19.9% in 2019, and 22% in 2024. For 2021 and 2025 the sources only say "more than / about one in five" (left `null`).
  - Tryghedsscore: 88 in 2004 and 68 in 2024.
  - Share economically insecure: 12.5% in 2021, 21.5% in 2022, 22.3% in 2023.
- **Tryghedsmåling timing varies a lot.** Releases came in December in 2021 and 2025 (both 18 Dec), October in 2023, June in 2024, and 2020 for the 2019-20 wave. Dates for 2004-2017 are unknown because the PDFs were re-saved in 2020. So it is **not reliably out before 31 December**, and it always refers to fieldwork done months earlier. The 2026 report ("Danmark ruster sig", April 2026 fieldwork) is thematic and has no comparable headline.
- **Eurobarometer** autumn wave: only EB102 (autumn 2024) was collected. In it, 58% of Danes tend to trust the government (EU27: 33%). Its publication date was not established; the factsheet PDF dates from Nov 2024. EB104 (autumn 2025) results were public by 12-17 Dec 2025, but the Danish value was not collected. Historically some winter/autumn waves were published in January-April of the next year, so timing needs checking per wave.
- **Loneliness and wellbeing measure:** none collected (see Gaps).

**Additions.**
- **Ipsos "What Worries Denmark"** is a monthly survey (n=500). The November wave was published 1-6 Dec in 2023-2025, so it is out before the speech; it reports the top "biggest worries" with shares. It is online only from 2023, so the history is short. The November 2026 wave was not online on 2026-12-07; October 2026 put immigration (12.2%) and climate (10.6%) at the top.
- **December consumer-confidence releases** (DST "Nyt" items) are noted in `surveys.json` because they also give the annual average.

**Gaps.**
- **Word of the year:** announcement dates for 2006-2013 and 2016-2018, and full shortlists for most years before 2019.
- **Google Year in Search:** publication dates for most years before 2024, and the 2010 and 2023 Denmark pages, which do not exist.
- **Danish media December lists** (e.g. DR's or Infomedia's most-read or most-mentioned lists): not collected.
- **Eurobarometer:** only one wave collected. The Eurobarometer site is a JavaScript application, and the trend data would need the GESIS data files or each national factsheet.
- **TrygFonden:** exact headline values for 2021 and 2025, and publication dates before 2021.
- **Loneliness and wellbeing:** no regular measure was collected. Candidates are Sundhedsstyrelsen's "Danskernes Sundhed", published in spring every four years, so not before December, and DST's quality-of-life statistics; the timing of both was not checked.
