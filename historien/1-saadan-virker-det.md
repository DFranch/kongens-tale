# Sådan virker det

Idéen er enkel: Giv hvert ord en procent, før talen bliver holdt. Tæl op bagefter, og se, om procenterne passede.

## Ordet skal stå der helt præcist

Da dronning Margrethe gik af i nytårstalen for 2023, havde 344 danskere spillet på, at hun ville sige "abdicere". De havde ret, og de [fik ikke en krone](https://www.seoghoer.dk/kongelige/344-danskere-spillede-paa-dronning-margrethe-ville-abdicere-men-de-faar-ikke-en-krone). Hun sagde "træde tilbage".

Sådan er reglen: Det præcise ord skal stå i den tekst, kongehuset lægger på sin hjemmeside. Siger kongen kun "fællesskabet", tæller det ikke, når der står "Fællesskab" på listen.

Derfor gætter projektet på ord og ikke på emner. Det er let at sige, at kongen nok kommer ind på krigen i Europa. Det svære er, om han siger "Ukraine", "krig" eller "krigen".

## Hvad er der puttet i?

- **53 nytårstaler** fra 1972 til 2025. Talen fra 1979 har ingen af kilderne.
- **Kongens andre taler** i årets løb og **regeringens taler**, for eksempel statsministerens åbningstale i Folketinget.
- **Nyheder med dato på:** Wikipedias side om året, som den så ud 20. december, og overskrifterne fra kongehusets egen hjemmeside.
- **En årbog for hvert år siden 2011**, skrevet af AI-agenter. Hver begivenhed har en dato og et link til kilden. Den for 2026 er pensum for panelet, som du møder om lidt.
- **Bookmakernes lister og odds**, så der er noget at måle sig mod.

## To slags bud, lagt sammen

**En statistisk model.** Den ser på, hvor tit og hvor nylig et ord er sagt, om det er dukket op i årets andre taler og nyheder, og hvilken slags ord det er. "Grønland" bliver sagt hvert år. "Rizz" er aldrig blevet sagt.

**Et panel af tre AI-agenter.** De læser årets begivenheder og kongens to første nytårstaler, skriver hver for sig en skitse til den tale, de venter, og sætter en procent på hvert ord. De må ikke se odds, modellens tal eller hinandens svar.

Modellen tæller to tredjedele og panelet en tredjedel. Panelet tæller mindst, fordi det ikke har bevist noget endnu.

## Reglerne blev skrevet først

Prøver man nok idéer af på gamle taler, vil nogen af dem se gode ud ved et tilfælde. Det er der gjort tre ting ved:

1. **Seks år blev låst væk.** Alt blev udviklet på talerne fra 1990 til 2019. Først da modellen lå fast, blev den prøvet på 2020 til 2025. Det skete én gang.
2. **Hvert forsøg fik en regel på forhånd.** Hvad tror vi, og hvor meget skal det hjælpe, før vi beholder det? De fleste idéer røg ud igen.
3. **Buddet er offentligt før talen.** Det kan ikke rettes til bagefter, uden at det kan ses her på GitHub.

Panelet er et særligt problem. En AI har læst de gamle taler, så det beviser ingenting, hvis den "gætter" dem rigtigt. Talen i 2026 er dens første ærlige prøve.

## Hvem har lavet hvad?

Jeg har valgt retningen og taget beslutningerne undervejs. Claude-agenter har samlet kilderne, skrevet koden, regnet på det og gennemgået hinandens arbejde. Alle beslutninger står i [logbogen](../analyse/docs/decisions.md), også dem, der blev lavet om.

---

Næste side: [Hvor godt rammer det?](2-hvor-godt-rammer-det.md)
