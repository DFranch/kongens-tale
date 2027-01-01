# Buddet på 2026

Buddet gjaldt kongens nytårstale 31. december 2026 klokken 18. Procenterne blev lagt på GitHub første gang 7. december og sidst ændret 21. december. Alt frem til [facit](#facit) står, som det blev skrevet før talen.

594 ord og vendinger fra bookmakernes lister har fået en procent. Lægger man alle chancerne sammen, svarer det til, at cirka 67 af dem bliver sagt. I de seks prøveår blev det til mellem 60 og 85.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figurer/bud-2026-moerk.svg">
  <img src="figurer/bud-2026-lys.svg" alt="Tretten ord med buddets procent og bookmakernes odds lavet om til procent. De fleste af tallene står længere nede på siden." width="440">
</picture>

## De næsten sikre

| Ord | Buddet |
|---|---|
| Verden | 99 % |
| Grønland | 98 % |
| Færøerne | 95 % |
| Børn | 94 % |
| Unge | 92 % |

Hilsenen til Grønland og Færøerne er fast inventar. Her er der ingen kunst i at ramme rigtigt.

## De svære

| Ord | Buddet |
|---|---|
| Fred | 59 % |
| NATO | 56 % |
| Fællesskab | 48 % |
| Tillid | 45 % |
| Sydslesvig | 42 % |

Det er de her ord, der viser, om buddet kan andet end at ramme de sikre. Nogle af dem skal komme, og nogle skal blive væk. Kommer alle fem med, eller bliver alle fem væk, var procenterne nok skæve. Men det er kun én tale, så den afgør ikke det hele.

## Her er buddet uenigt med bookmakerne

Oddsene er de bedste, der er fundet til og med 27. december, lavet om til procent.

- **Ukraine: buddet 41 %, oddsene 77 %.** Modellen siger 25, panelet siger 75. Sidste år sagde kongen "ukrainerne", men ikke "Ukraine".
- **Prinsesse Isabella: buddet 21 %, oddsene 77 %.** Kongen nævnte hende sidste år, men det er den eneste gang, så modellen siger kun 9. Panelet lægger vægt på, at hun er blevet student og værnepligtig i år, og siger 65.
- **Klima: buddet 8 %, oddsene 50 %.** Kongen har ikke sagt ordet i sine to første nytårstaler.
- **Kunstig intelligens: buddet 6 %, oddsene 44 %.** Dronning Margrethe talte om det i 2023, men det er den eneste gang. Panelet hæfter sig ved, at kongen talte om børn og AI i maj, og siger 25.

Læg ikke for meget i afstanden. Oddsene svarer til en højere procent, end bookmakeren reelt tror på, og forskellen er bookmakerens fortjeneste. I talerne fra 2020 til 2025 blev ord, hvor oddsene svarede til mellem 70 og 85 procent, kun sagt cirka hver tredje gang. Mellem 35 og 60 procent var det cirka hver fjerde.

## De kommer nok ikke

"Trump", "Skibidi", "Woke" og "Halloween" har alle fået under 1 procent. Man kan spille på dem alligevel. Ordene på listerne er bookmakernes egne, også de mærkelige.

## Facit

Talen er holdt, og teksten fra kongehuset.dk er talt op. Reglerne for opgørelsen blev skrevet før talen, og buddet er ikke rettet bagefter.

**55 af de 594 ord og vendinger blev sagt. Buddet regnede med cirka 67.** Kongen talte om tid, om mennesker og maskiner, om Jorden set fra rummet og om dem, der passer andre. Det var der færre af listernes ord i, end buddet troede.

### Ramte det?

Ja, for det meste. Buddet ramte 10 procent mindre ved siden af end det enkle gæt, hvor man bare ser på, hvor tit et ord plejer at blive sagt. Modellen alene ramte 3 procent mindre ved siden af, omtrent som i prøveårene. Resten kom fra panelet af AI-agenter, som klarede sin første rigtige prøve godt.

Men buddet var for sikkert på midterfeltet. 46 ord og vendinger fik mellem 40 og 80 procent. Cirka 26 af dem skulle være kommet. Der kom 18.

### De næsten sikre

"Verden", "Grønland" og "Færøerne" kom med. "Børn" og "Unge" gjorde ikke, selv om de havde fået over 90 procent. Det er de to største bommerter.

### De svære

| Ord | Buddet | Blev det sagt? |
|---|---|---|
| Fred | 59 % | Ja |
| NATO | 56 % | Nej |
| Fællesskab | 48 % | Nej |
| Tillid | 45 % | Nej |
| Sydslesvig | 42 % | Nej |

Et ud af fem. Der skulle være kommet to eller tre. "NATO" var tæt på: Kongen sagde "NATO-lande" og "NATOs", men kun det præcise ord tæller.

### Uenighederne med bookmakerne

Det endte to mod to.

- **Ukraine blev sagt.** Der havde oddsene ret.
- **Kunstig intelligens blev sagt.** Buddet gav det kun 6 procent, så der havde oddsene også ret.
- **Prinsesse Isabella blev ikke nævnt.** Der havde buddet ret.
- **Klima blev ikke sagt.** Der havde buddet også ret.

### Dem, buddet ikke så komme

"Solformørkelse" fik under 1 procent, og "Kong Harald" fik 2. Begge dele skete i 2026: Solen blev formørket i august, og den norske konge døde samme måned. Modellen kender de gamle taler, men den opdager ikke af sig selv, at noget stort er sket.

### Og bookmakerne?

Tager man de 55 ord, buddet troede mest på, blev 28 sagt. Tager man de 55 ord med de laveste odds, blev 28 også sagt. Så buddet og bookmakerne var lige gode til at pege ordene ud.

Havde man spillet på alle ordene, havde man tabt 74 kroner, hver gang man satte 100. Metodens egen liste fra 27. december klarede sig bedre: Tre af de fem ord blev sagt, og det gav et pænt plus. Men fem ord i én tale er alt for lidt til at bygge noget på, og på de gamle taler gav metoden ikke en gevinst, man kan regne med.

Hele opgørelsen ligger i [analysen](../analyse/docs/postmortem-2026.md) (på engelsk), og der er også [en liste med facit for hvert ord](../analyse/data/forecasts/2026/postmortem/selections.csv).

## Hele listen

- [Alle 594 ord med procenter](../analyse/data/forecasts/2026/word_probabilities.csv). Kolonnen `p_forecast` er buddet, `p_E4` er modellen alene, og `p_panel` er panelet.
- [161 ord, der kom på listerne senere](../analyse/data/forecasts/2026/added_selections.csv), blandt andre "Vietnam". De har også fået en procent, men er ikke talt med i de 67. Her er `p_forecast_E4` buddet.
- [De få ord, metoden selv ville spille på](../analyse/predictions/2026/README.md). De blev skrevet ned på forhånd, så de kunne gøres op bagefter. Der står ingen beløb. Da reglen blev prøvet på gamle taler, gav den ikke en gevinst, man kan regne med, så brug den ikke som tip.

---

Næste side: [Sjovt om talerne](4-sjovt-om-talerne.md)
