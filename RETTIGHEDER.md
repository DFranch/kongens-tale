# Rettigheder

## Det må du bruge

| Hvad | Vilkår |
|---|---|
| Koden: `analyse/src/`, `analyse/scripts/`, `analyse/tests/` og scripts i `analyse/data/raw/` | [MIT](LICENSE) |
| Projektets egne tekster, figurer, tabeller, bud og mærkninger af talerne (for eksempel tema og tone) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.da). Skriv "Daniel Franch, kongens-tale", og link til projektet |

## Det ejer projektet ikke

Det her er med, for at resultaterne kan regnes efter. Licenserne ovenfor gælder ikke for det:

- **Talerne** i `analyse/data/raw/speeches/text/`, `kings-voice/text/` og `government-voice/text/`. De tilhører dem, der har holdt og udgivet dem. Hver tale har et link til kilden i mappens `manifest.json`, og [her](analyse/data/raw/speeches/reuse_terms.md) står, hvad kilderne selv skriver om brug.
- **Wikipedia-siderne** i `analyse/data/raw/wikipedia_asof/`. De er under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.da). Versionerne og dermed forfatterne kan findes via numrene i `index.json`.
- **Korte citater og overskrifter** fra medier og fra kongehuset.dk. De står med kilde.
- **Bookmakernes ordlister, regler og odds**, uanset hvilken mappe de ligger i. Det meste er i `analyse/data/markets/`, men ord og odds går igen i tabeller i `analyse/data/processed/`, `analyse/data/forecasts/` og `analyse/predictions/`. De kommer fra bookmakerne selv og fra sammenligningssider, især odds.dk. Kilden står ved hver linje i `analyse/data/markets/`.
- **Tal og lister fra andre** i `analyse/data/raw/mood/`, blandt andet fra Danmarks Statistik, TrygFonden, Ipsos, Eurobarometer og Google. De følger udgivernes egne vilkår.

Ejer du noget af det, og vil du have det fjernet, så [sig til](https://github.com/DFranch/kongens-tale/issues).

---

**In English:** Code is MIT. The project's own text, figures, tables, labels and forecasts are CC BY 4.0 (credit "Daniel Franch, kongens-tale" with a link). The speeches, the Wikipedia pages (CC BY-SA 4.0), short quotations and headlines, the bookmakers' lists and odds (wherever in the repo they appear) and the survey figures and lists in `analyse/data/raw/mood/` belong to others and are not covered by these licences. If you own any of it and want it removed, open an issue.
