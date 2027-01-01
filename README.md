# Hvad siger kongen nytårsaften?

Hver nytårsaften klokken 18 holder kongen sin tale. Nogle ord er faste gæster: "Grønland" har været med næsten hvert år siden 1972. Andre kommer og går. "Arbejdsløshed" blev sidst sagt i 1992, og "NATO" kom først rigtigt tilbage med kong Frederik.

Kan man regne ud, hvilke ord han vælger? Det har jeg prøvet med statistik, 53 gamle nytårstaler og en flok AI-agenter. Buddet på talen 31. december 2026 blev lagt frem på forhånd. Nu er talen holdt, og [facit er talt op](historien/3-buddet-paa-2026.md#facit).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="historien/figurer/ord-gennem-tiden-moerk.svg">
  <img src="historien/figurer/ord-gennem-tiden-lys.svg" alt="En prik for hver nytårstale siden 1972, hvor et ord blev sagt. Grønland er med næsten hvert år. Corona er kun med fra 2020 til 2022. NATO er med i 1974, 1975, 2024 og 2025." width="440">
</picture>

## Kort fortalt

- **55 ord kom med i 2026.** Buddet regnede med cirka 67. Det ramte 10 procent mindre ved siden af end det enkle gæt, hvor man bare ser på, hvad der plejer at blive sagt.
- **Hvert ord får en procent.** Det er chancen for, at kongen siger det. 594 ord og vendinger fra bookmakernes lister er med.
- **Procenterne passer nogenlunde.** Den statistiske model bag buddet blev prøvet på talerne fra 2020 til 2025, som var gemt væk, til den var færdig. Når den sagde omkring 70 procent, blev ordet sagt 67 procent af gangene. Buddet bygger også på tre AI-agenters gæt. Talen for 2026 var deres første prøve, og den klarede de bedre end modellen.
- **Bookmakerne er svære at slå.** Man kan spille på ordene, så der er odds at måle sig med. Modellen rammer lidt bedre, end hvis man bare ser på, hvor tit et ord plejer at blive sagt. Men jeg har ikke fundet en gevinst, man kan regne med.

## Buddet på 2026

Den blå prik er buddet. Den orange er bookmakernes odds lavet om til procent: Får man det dobbelte igen, svarer det til 50 procent.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="historien/figurer/bud-2026-moerk.svg">
  <img src="historien/figurer/bud-2026-lys.svg" alt="Udpluk af buddet: Verden 99 procent, Grønland 98, Børn 94, Dronning Mary 80, Sikkerhed 71, NATO 56, Fællesskab 48, Tillid 45, Ukraine 41, Klima 8, Kunstig intelligens 6, Trump og Skibidi under 1 procent." width="440">
</picture>

Se [hele buddet, og hvor det er uenigt med bookmakerne](historien/3-buddet-paa-2026.md). Facit står på samme side.

## Læs videre

1. [Sådan virker det](historien/1-saadan-virker-det.md): hvad der er puttet i, og hvordan det bliver til en procent
2. [Hvor godt rammer det?](historien/2-hvor-godt-rammer-det.md): testen, fejlene og det, der ikke virkede
3. [Buddet på 2026](historien/3-buddet-paa-2026.md): ordene, uenighederne og facit
4. [Sjovt om talerne](historien/4-sjovt-om-talerne.md): "søens folk", tronskiftet i ét ord og 33 ord, der altid er med
5. [Spørg din egen agent](historien/5-spoerg-din-egen-agent.md): sådan bruger du Claude Code på projektet

## Sådan er det delt op

| Mappe | Til hvem | Hvad ligger der |
|---|---|---|
| [`historien/`](historien/README.md) | Mennesker | Fortællingen på dansk. Den kan læses på et kvarter |
| [`analyse/`](analyse/README.md) | AI-agenter og meget nysgerrige | Data, kode, plan, forsøg og logbog på engelsk |

Du behøver ikke læse analysen selv. Hent projektet, åbn mappen i Claude Code (et program, hvor en AI arbejder med filerne på din computer), og spørg:

```
git clone https://github.com/DFranch/kongens-tale
cd kongens-tale
claude "Hvor sandsynligt er det, at kongen siger 'fællesskab', og hvorfor?"
```

## Godt at vide

- Alt bygger på offentlige kilder. Hverken jeg eller agenterne har set talen på forhånd, og kongehuset, Statsministeriet og bookmakerne har ikke noget med projektet at gøre.
- Det er et forsøg med sprog og sandsynlighed, ikke spilleråd. Fylder spil for meget, er der gratis hjælp hos [StopSpillet](https://www.stopspillet.dk).
- Du må gerne bruge kode, tekst og data, når du nævner, hvor det kommer fra. Talerne og enkelte andre kilder er undtaget. Se [rettigheder](RETTIGHEDER.md).

Lavet af Daniel Franch med Claude Code.

---

**In English:** This project forecast which words King Frederik X of Denmark would say in his New Year's speech of 31 December 2026, and tests honestly whether such forecasts are any good. The speech has been given and [the forecast scored](analyse/docs/postmortem-2026.md). The pages for people are in Danish. The analysis in [`analyse/`](analyse/README.md) is in English: clone the repo and let your coding agent read it for you.
