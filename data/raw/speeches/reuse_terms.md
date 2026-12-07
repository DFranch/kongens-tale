# Reuse terms: what the source sites say

Collected 2026-12-07. These are quotes, not a legal opinion. The project owner decides whether full texts can go in a public repo. Decision of 7 December 2026: the texts are committed, so that results can be recomputed even if a source page changes (see `docs/decisions.md`).

## dansketaler.dk (Danske Taler)

There is no site-wide terms-of-use page. `/om-os`, `/viden-om-talen` and the footer contain no reuse statement, apart from a photo-credit note on `/om-os`. Each speech page instead has its own **"Ophavsret"** field, and the field is **not consistent** across the New Year's speeches.

1. Most Margrethe II speeches (1972–2000, 2009–2011, 2013–2015, 2017–2023) and most Frederik IX speeches (1949, 1953–1971) say:
   > "Materialet er beskyttet af ophavsret"
   e.g. https://www.dansketaler.dk/tale/dronningens-nytaarstale-1972 and https://www.dansketaler.dk/tale/h-m-dronning-margrethe-ii-s-nytarstale (2023)

2. 2001–2004 and 2012 (also Frederik IX 1952, which is filed here as year 1951) say:
   > "Materialet er fri af ophavsret. Taler, som er holdt i offentligheden, er ikke omfattet af ophavsret (Jf. ophavsretslovens § 26 og 32). Det betyder, at når en tale er indgået i Danske Talers database, kan de bruges af tredjeparter, fx til undervisning eller forskning."
   (2012 and 1952 add: "Ved al brug skal taleren krediteres.")
   e.g. https://www.dansketaler.dk/tale/dronningens-nytaarstale-2002, https://www.dansketaler.dk/tale/dronningens-nytarstale-2012

3. 2016 says only:
   > "Materialet er fri af ophavsret"
   https://www.dansketaler.dk/tale/dronningens-nytaartale-2016

4. 2024 (Frederik X): the Ophavsret field says
   > "Manuskript taget fra ft.dk. med tilladelse fra udgiver."
   and the Kilde field says "Manuskript taget fra kongehuset.dk med tilladelse fra udgiver."
   https://www.dansketaler.dk/tale/h-m-kong-frederik-x-s-nytarstale_2024

5. 2025 (Frederik X) has no Ophavsret field. Kilde: "Manuskript taget fra kongehuset.dk med tilladelse fra udgiver."
   https://www.dansketaler.dk/tale/h-m-kong-frederik-x-s-nytarstale-2025

6. Christian X, 1 Jan 1947 (not in the corpus):
   > "Ophavsretten er bortfaldet, jf. ophavsretsloven § 63."

Several pages also give a "Kilde" field naming where dansketaler got the text: danmarkshistorien.dk (1972–1989), kongehuset.dk, DR-arkivet / Det Kgl. Bibliotek, or billedbladet.dk (1976). For several 2002–2025 texts it says the text was taken "med tilladelse fra udgiver" (with the publisher's permission). The per-year values are recorded in `manifest.json` notes for the dansketaler-primary years.

## kongehuset.dk (the Royal House)

No statement found about reuse of the **speech texts**. What the site does say:

- Every page footer: "Copyright 2026 KONGEHUSET ©"
- About **images**, on https://www.kongehuset.dk/om-kongehuset/kongelige-kendetegn-og-billeder:
  > "Billeder på Kongehusets hjemmeside må ikke benyttes, distribueres eller gengives uden tilladelse fra den pågældende fotograf eller Kongehuset."
- The same page restricts use of royal symbols and portraits:
  > "Symbolerne må kun bruges af Kongehuset, statslige institutioner og af de virksomheder, som har hofprædikat."
- The press page (https://www.kongehuset.dk/om-kongehuset/presse) has a "Taler" tile. It links only to the speech archive (https://www.kongehuset.dk/nyhedsarkiv/?currentPage=1&typeFilter=speechPage) and gives no reuse terms.
- The speech pages carry no "det talte ord gælder" note and no licence.

## Other source used for a check (not stored)

- altinget.dk, 2025 text, headed "Det talte ord gælder." The page is a commercial news site and was used only for comparison.

## Note

Danske Taler's free-of-copyright wording cites ophavsretsloven §§ 26 and 32. The site applies that wording to only some years, and labels other years of the same speech series "beskyttet af ophavsret". The site is not consistent with itself.
