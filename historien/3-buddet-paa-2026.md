# Buddet på 2026

Buddet gælder kongens nytårstale 31. december 2026 klokken 18. Procenterne blev lagt på GitHub første gang 7. december og er sidst ændret 21. december.

594 ord og vendinger fra bookmakernes lister har fået en procent. Lægger man procenterne sammen, får man cirka 67. Så mange af ordene regner buddet med bliver sagt. I de seks prøveår blev det til mellem 60 og 85.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figurer/bud-2026-moerk.svg">
  <img src="figurer/bud-2026-lys.svg" alt="Tretten ord med buddets procent og bookmakernes odds lavet om til procent. De fleste af tallene står i tabellerne på siden." width="440">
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

Det er de her ord, der viser, om buddet er andet end fast inventar. Nogle af dem skal komme, og nogle skal blive væk. Kommer alle fem med, eller bliver alle fem væk, var procenterne nok skæve. Men det er kun én tale, så den afgør ikke det hele.

## Her er buddet uenigt med bookmakerne

Oddsene er de bedste, der er fundet til og med 20. december, lavet om til procent.

| Ord | Buddet | Oddsene | Hvorfor? |
|---|---|---|---|
| Ukraine | 41 % | 77 % | Modellen siger 25, panelet siger 75. Sidste år sagde kongen "ukrainerne", men ikke "Ukraine" |
| Prinsesse Isabella | 21 % | 77 % | Kongen nævnte hende sidste år, men det er eneste gang, så modellen siger kun 9. Panelet lægger vægt på, at hun er blevet student og værnepligtig i år, og siger 65 |
| Klima | 8 % | 50 % | Kongen har ikke sagt ordet i sine to første taler |
| Kunstig intelligens | 6 % | 40 % | Dronning Margrethe talte om det i 2023, men det er eneste gang. Panelet hæfter sig ved, at kongen talte om børn og AI i maj, og siger 25 |

Læs ikke for meget i afstanden. Oddsene svarer til en del mere, end bookmakeren reelt tror på, og forskellen er fortjenesten. I talerne fra 2020 til 2025 blev ord, hvor oddsene svarede til mellem 35 og 60 procent, kun sagt cirka hver fjerde gang.

## De kommer nok ikke

"Trump", "Skibidi", "Woke" og "Halloween" har alle fået under 1 procent. Man kan spille på dem alligevel. Ordene på listerne er bookmakernes egne, også de mærkelige.

## Facit

*Kommer her, når teksten ligger på kongehuset.dk og er talt op.*

Reglerne for opgørelsen blev skrevet 7. december og udvidet 21. december: Hvert ord bliver tjekket mod den tekst, kongehuset lægger ud. Modellen, panelet og bookmakernes odds får hver sin karakter. Buddet bliver ikke rettet bagefter. Se [hele planen](../analyse/docs/postmortem-plan.md) (på engelsk).

## Hele listen

- [Alle 594 ord med procenter](../analyse/data/forecasts/2026/word_probabilities.csv). Kolonnen `p_forecast` er buddet, `p_E4` er modellen alene, og `p_panel` er panelet.
- [161 ord, der kom på listerne senere](../analyse/data/forecasts/2026/added_selections.csv), blandt andre "Vietnam". De har også fået en procent, men er ikke talt med i de 67. Her er `p_forecast_E4` buddet.
- [De få ord, metoden selv ville spille på](../analyse/predictions/2026/README.md). De er skrevet ned på forhånd, så de kan gøres op bagefter. Der står ingen beløb. Da reglen blev prøvet på gamle taler, var gevinsten tæt på nul, så brug den ikke som tip.

---

Næste side: [Sjovt om talerne](4-sjovt-om-talerne.md)
