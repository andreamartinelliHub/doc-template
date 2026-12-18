# Progetto

> **Per chi:** chi valuta · **Risponde a:** quale problema risolve, con quali requisiti, come è costruita la soluzione? · **Non contiene:** il registro delle decisioni (→ [DEV_ROADMAP](0_DEV_ROADMAP.md)), i termini (→ [GLOSSARIO](GLOSSARIO.md)), le prove delle scelte (→ [VALIDAZIONE](3_VALIDAZIONE.md))

**In breve:** risolve <il problema, in una frase> per <chi>, con <la soluzione, in una frase>.

## 1. Requisiti di dominio

> Guida: ogni requisito ha un criterio misurabile e la validazione che lo prova. Al massimo 5-6 requisiti principali; gli altri vanno in `allegati/2_progetto_requisiti_<topic>.md`.

| # | requisito | criterio di accettazione | validazione |
|---|---|---|---|
| R1 | <…> | <soglia misurabile> | [V1](3_VALIDAZIONE.md#v1) |

## 2. Il sistema

> Guida: la pipeline, con al massimo 5-6 blocchi ([RATIONALE §3](RATIONALE.md#3-gli-schemi)). Se gli step sono di più, raggruppali in macro-step: i sotto-step stanno nel log o in un allegato.

**Approccio:** <...>

```
<input> → <step 1> → <step 2> → <step 3> → <output>
```

| step | input | output | descrizione |
|---|---|---|---|
| <1. …> | <…> | <…> | <…> |

## 3. Struttura della consegna

> Guida: descrizione del ruolo di ogni cartella in <ROOT/>. Se serve anche di sottocartelle, qualora ritenute importanti.

| file o cartella | ruolo |
|---|---|
| <…> | <…> |
