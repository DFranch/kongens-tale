# Sådan virker det

Idéen er enkel: Giv hvert ord en procent, før talen bliver holdt. Tæl op bagefter, og se, om procenterne passede.

## Ordet skal stå der helt præcist

I nytårstalen for 2023 fortalte dronning Margrethe, at hun ville gå af. 344 danskere havde spillet på, at hun ville sige "abdicere". Hun gik af, men de [fik ikke en krone](https://www.seoghoer.dk/kongelige/344-danskere-spillede-paa-dronning-margrethe-ville-abdicere-men-de-faar-ikke-en-krone). Hun sagde nemlig "træde tilbage".

Sådan er reglen: Det præcise ord skal stå i den tekst, kongehuset lægger på sin hjemmeside. Siger kongen kun "fællesskabet", tæller det ikke, når der står "Fællesskab" på listen.

Derfor gætter projektet på ord og ikke på emner. Det er let at sige, at kongen nok kommer ind på krigen i Europa. Det svære er, om han siger "Ukraine", "krig" eller "krigen".

## Hvad er der puttet i?

- **53 nytårstaler** fra 1972 til 2025. Talen fra 1979 mangler, for den ligger ikke hos nogen af kilderne.
- **Kongens andre taler** i årets løb og **regeringens taler**, for eksempel statsministerens åbningstale i Folketinget.
- **Nyheder med dato på:** Wikipedias side om året, som den så ud 20. december, og overskrifterne fra kongehusets egen hjemmeside.
- **En årbog for hvert år siden 2011**, skrevet af AI-agenter, altså AI, der selv kan søge, læse og skrive. Hver begivenhed har en dato og et link til kilden.
- **Bookmakernes lister og odds**, så der er noget at måle sig med.

## To slags bud, lagt sammen

**En statistisk model.** Den ser på, hvor tit et ord er sagt, hvor længe det er siden, om det er dukket op i årets andre taler og nyheder, og hvilken slags ord det er. "Grønland" bliver sagt næsten hvert år. "Rizz" er aldrig blevet sagt.

**Et panel af tre AI-agenter.** De læser årbogen for 2026 og kongens to første nytårstaler, skriver hver deres eget gæt på, hvordan talen er bygget op, og sætter en procent på hvert ord. De må ikke se odds, modellens tal eller hinandens svar.

Modellen tæller to tredjedele og panelet en tredjedel. Panelet tæller mindst, fordi det ikke har bevist noget endnu. Det er ikke et almindeligt gennemsnit: Jo tættere et tal er på 0 eller 100, jo mere trækker det.

## Reglerne blev skrevet først

Prøver man nok idéer af på gamle taler, vil nogle af dem se gode ud ved et tilfælde. Derfor er der gjort tre ting:

1. **Seks år blev gemt væk.** Alt blev udviklet på talerne fra 1990 til 2019. Først da modellen lå fast, blev den testet på 2020 til 2025. Den test blev lavet én gang.
2. **Hver ny idé fik en regel på forhånd.** Hvad skal den kunne, før den bliver beholdt? De fleste idéer røg ud igen.
3. **Buddet er offentligt før talen.** Det kan ikke rettes til bagefter, uden at det kan ses her på GitHub.

Panelet er et særligt problem. AI'en kender de gamle taler i forvejen, så det beviser ingenting, hvis den "gætter" dem rigtigt. Talen for 2026 var dens første ærlige prøve. Den gik godt, men det er kun én tale. Se [facit](3-buddet-paa-2026.md#facit).

## Hvem har lavet hvad?

Jeg har valgt retningen og taget beslutningerne undervejs. AI-agenter (Claude fra firmaet Anthropic) har samlet kilderne, skrevet koden, regnet på det og gennemgået hinandens arbejde. Alle beslutninger står i [logbogen](../analyse/docs/decisions.md) (på engelsk), også dem, der blev lavet om.

---

Næste side: [Hvor godt rammer det?](2-hvor-godt-rammer-det.md)
