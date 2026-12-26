# Spørg din egen agent

Mappen [`analyse/`](../analyse/README.md) er ikke skrevet til at blive læst fra ende til anden. Den er skrevet til en AI-agent, der kan slå op i den for dig.

## Kom i gang

Du skal have [Claude Code](https://claude.com/claude-code). Så skriver du:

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

> Regn selv efter, hvor tit modellen ramte i 2020 til 2025. Passer tallene på siden?

> Kunne man have slået bookmakerne? Giv mig det ærlige svar og det tynde grundlag.

## Prøv at gøre det bedre

> Lav dit eget bud på ti ord, før du ser på modellens tal. Sammenlign bagefter.

> Jeg har en idé: Ord fra kongens tale ved et statsbesøg skal tælle mindre. Skriv den op som et forsøg efter projektets regler, og prøv den på årene 1990 til 2019.

Efter nytårsaften:

> Find talens tekst på kongehuset.dk, og gør buddet op ord for ord.

## Hvis agenten skal regne

At slå op kræver ingenting. Skal agenten køre koden, skal den bruge Python 3.13 og et par pakker, som den selv kan installere. At regne alle resultater forfra tager omkring 25 minutter. Alt foregår i din egen kopi, så du kan ikke ødelægge noget.

Finder du en fejl, må du meget gerne [skrive det her](https://github.com/DFranch/kongens-tale/issues).

---

Tilbage til [forsiden](../README.md)
