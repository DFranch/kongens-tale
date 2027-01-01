# Spørg din egen agent

Mappen [`analyse/`](../analyse/README.md) er ikke skrevet til at blive læst fra ende til anden. Den er skrevet til en AI-agent, der kan slå op i den for dig.

## Kom i gang

Du skal have [Claude Code](https://claude.com/claude-code). Det er et program, hvor en AI kan læse og arbejde med filerne på din computer. Åbn en terminal (et vindue, hvor man skriver kommandoer til computeren), og skriv:

```
git clone https://github.com/DFranch/kongens-tale
cd kongens-tale
claude
```

Agenten læser selv [CLAUDE.md](../CLAUDE.md) og ved derefter, hvor tingene ligger. Bruger du en anden agent, så bed den om at starte med [AGENTS.md](../AGENTS.md). Du kan skrive på dansk, selv om analysen er på engelsk.

## Prøv at spørge om et ord

> Hvor sandsynligt er det, at kongen siger "sammenhold"? Hvad siger modellen, hvad siger panelet, og hvorfor er de uenige?

> Find fem ord, som dronning Margrethe sagde tit, men som kongen ikke har sagt i en nytårstale endnu.

> Hvornår blev ordet "terror" sagt i en nytårstale, og hvad handlede det om?

## Prøv at være skeptisk

> Hvad er de tre største svagheder i testen? Vis mig, hvor det står.

> Regn selv efter, hvor tit modellen ramte i 2020 til 2025. Passer tallene på siden "Hvor godt rammer det?" i mappen historien?

> Kunne man have slået bookmakerne? Svar ærligt, og sig, hvor tyndt grundlaget er.

## Prøv at gøre det bedre

> Lav dit eget bud på ti ord, før du ser på modellens tal. Sammenlign bagefter.

> Jeg har en idé: Et ord, der er sagt tre år i træk, skal have et ekstra skub. Skriv den op som et forsøg efter projektets regler, og prøv den på årene 1990 til 2019.

Nu, hvor talen for 2026 er talt op:

> Hvilke ord i talen for 2026 havde buddet slet ikke set komme? Kunne man have vidst det?

## Hvis agenten skal regne

Det kræver ingenting at slå op. Skal agenten køre koden, skal den bruge Python 3.13 og et par pakker, som den selv kan installere. Det tager omkring 25 minutter at regne det hele forfra. Alt foregår i din egen kopi, så du kan ikke ødelægge noget.

Finder du en fejl, må du meget gerne [sige til](https://github.com/DFranch/kongens-tale/issues).

---

Tilbage til [forsiden](../README.md)
