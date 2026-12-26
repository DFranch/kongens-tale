# Hvad siger kongen nytårsaften?

Hver nytårsaften klokken 18 holder kongen sin tale. Inden da kan man spille på, hvilke ord der kommer med. "Grønland" giver næsten ingenting tilbage. "Skibidi" giver 100 gange pengene.

Kan man regne ud, hvilke ord han vælger? Det har jeg prøvet, med statistik, 53 gamle nytårstaler og en flok AI-agenter. Buddet på talen 31. december 2026 ligger her, før talen bliver holdt. Så kan alle se bagefter, om det holdt.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="historien/figurer/ord-gennem-tiden-moerk.svg">
  <img src="historien/figurer/ord-gennem-tiden-lys.svg" alt="Prikker for hver nytårstale siden 1972, hvor et ord blev sagt. Grønland er med næsten hvert år. Corona er kun med i 2020-2022. NATO er med i 1974, 1975, 2024 og 2025." width="610">
</picture>

## Kort fortalt

- **Buddet giver hvert ord en procent.** 594 ord og vendinger fra bookmakernes lister har fået en. Buddet regner med, at cirka 67 af dem bliver sagt.
- **Procenterne passer nogenlunde.** Jeg prøvede metoden på talerne fra 2020 til 2025, som var låst væk indtil da. Når modellen sagde omkring 70 procent, blev ordet sagt 67 procent af gangene.
- **Bookmakerne er svære at slå.** Metoden er bedre end et enkelt gæt, men jeg har ikke fundet en gevinst, man kan regne med. Spillede man på alt, tabte man to tredjedele af pengene.

## Buddet på 2026

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="historien/figurer/bud-2026-moerk.svg">
  <img src="historien/figurer/bud-2026-lys.svg" alt="Udpluk af buddet: Verden 99 procent, Grønland 98, Børn 94, Dronning Mary 80, Sikkerhed 71, NATO 56, Fællesskab 48, Tillid 45, Ukraine 41, Klima 8, Kunstig intelligens 6, Trump og Skibidi under 1 procent." width="610">
</picture>

Se [hele buddet, og hvor det er uenigt med bookmakerne](historien/3-buddet-paa-2026.md). Facit kommer på samme side efter talen.

## Læs videre

1. [Sådan virker det](historien/1-saadan-virker-det.md): hvad der er puttet i, og hvordan det bliver til en procent
2. [Hvor godt rammer det?](historien/2-hvor-godt-rammer-det.md): testen, fejlene og det, der ikke virkede
3. [Buddet på 2026](historien/3-buddet-paa-2026.md): ordene, uenighederne og snart facit
4. [Sjovt om talerne](historien/4-sjovt-om-talerne.md): "søens folk", tronskiftet i ét ord og 33 ord, der altid er med
5. [Spørg din egen agent](historien/5-spoerg-din-egen-agent.md): sådan bruger du Claude Code på projektet

## Sådan er det delt op

| Mappe | Til hvem | Hvad ligger der |
|---|---|---|
| [`historien/`](historien/) | Mennesker | Fortællingen på dansk, til at læse på et kvarter |
| [`analyse/`](analyse/README.md) | AI-agenter og meget nysgerrige | Data, kode, plan, forsøg og logbog på engelsk |

Du behøver ikke læse analysen selv. Hent repoet, åbn det i Claude Code, og spørg:

```
git clone https://github.com/DFranch/kongens-tale
cd kongens-tale
claude "Hvor sandsynligt er det, at kongen siger 'fællesskab', og hvorfor?"
```

## Godt at vide

- Alt bygger på offentlige kilder. Ingen her har set talen på forhånd, og projektet har intet med kongehuset, Statsministeriet eller bookmakerne at gøre.
- Det er et forsøg med sprog og sandsynlighed, ikke spilleråd. Fylder spil for meget, så er der gratis hjælp hos [StopSpillet](https://www.stopspillet.dk).
- Du må gerne bruge kode, tekst og data, når du nævner, hvor det kommer fra. Talerne og enkelte andre kilder er undtaget. Se [rettigheder](RETTIGHEDER.md).

Lavet af Daniel Franch med Claude Code.

---

**In English:** This project forecasts which words King Frederik X of Denmark will say in his New Year's speech on 31 December 2026, and tests honestly whether such forecasts are any good. The pages for people are in Danish. The analysis in [`analyse/`](analyse/README.md) is in English: clone the repo and let your coding agent read it for you.
