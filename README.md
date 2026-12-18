# Documentazione · <Nome progetto>

<Una frase: cosa è il progetto.> Contatti: <nomi, email>.

## Chi legge cosa

```mermaid
flowchart LR
  U([chi usa]) --> M[MANUALE]
  S([chi sviluppa]) --> R[DEV_ROADMAP]
  V([chi valuta]) --> P[PROGETTO e VALIDAZIONE]
```

## I file

```
DOC/
├── 0_DEV_ROADMAP.md   chi sviluppa · stato, prossimi passi, scelte recenti
├── 1_MANUALE.md       chi usa      · installare, usare, leggere i risultati
├── 2_PROGETTO.md      chi valuta   · problema, requisiti, sistema
├── 3_VALIDAZIONE.md   chi valuta   · le prove delle scelte
├── GLOSSARIO.md       tutti        · i termini
├── RATIONALE.md       chi scrive   · le regole di questa documentazione
└── allegati/          tutti        · il dettaglio che appesantirebbe una sezione
```
