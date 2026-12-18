# Roadmap per chi sviluppa

> **Per chi:** chi mantiene o sviluppa · **Risponde a:** da dove viene, dove è, dove va, perché è fatto così? · **Non contiene:** istruzioni d'uso (→ [MANUALE](1_MANUALE.md)), le prove delle scelte (→ [VALIDAZIONE](3_VALIDAZIONE.md))

> Guida: le righe `> Guida` e le parti tra `< >` si tolgono nel documento finale.

**In breve:** versione **<vX.Y.Z>** del **<AAAA-MM-GG>**: <dove è, in una frase>. Prossimo passo: <il primo di §1>.

## 1. Stato e prossimi passi

> Guida: una riga per componente. Poi al massimo 5 passi, dal più importante; se un passo dipende da un altro, scrivilo nel "perché".

| componente | stato | nota |
|---|---|---|
| <…> | fatto / parziale / da fare | <una riga> |

| # | prossimo passo | perché | decisione |
|---|---|---|---|
| 1 | <…> | <…> | [<P1>](#p1) |

## 2. Decisioni di fondo

> Guida: le scelte principali, per ricordare la storia più recente del progetto. Blocco completo solo per le decisioni **attive e portanti**, al massimo 5. Le altre attive stanno nell'indice, una riga ciascuna; le superate stanno in §4. La prova di ogni scelta sta nella [VALIDAZIONE](3_VALIDAZIONE.md): qui solo il link (V1).

P = problema (dati, dominio) · S = soluzione (codice, struttura, strumenti).

Lo stato di una decisione viene dalla sua validazione: superata → **valida** · parziale o da fare → **da confermare** · non superata → **da rivedere**.

| # | decisione | stato | prova |
|---|---|---|---|
| [P1](#p1) | <titolo> | valida / da confermare / da rivedere | [V1](3_VALIDAZIONE.md#v1) |

<a id="p1"></a>
### P1 · <titolo> · <AAAA-MM-GG> · <valida / da confermare / da rivedere>
- **Ipotesi:** <fatti e vincoli dati per buoni>
- **Tesi:** <la scelta>
- **Dimostrazione:** [V1](3_VALIDAZIONE.md#v1) <la prova in una riga>
- **Conseguenze:** <cosa cambia a valle>

## 3. Come si sviluppa

> Guida: inserire sotto il ciclo di lavoro e le indicazioni principali riguardo la macro-struttura del progetto.

1. **Decisione:** <...>

**Strategia git**

- **Un ramo, `main`.** Un commit per punto chiuso, push quando il punto è concluso. Il lavoro è lineare e lo segue una persona.
- **Messaggi di una riga, in italiano:** `[ADD]: …` qualcosa di nuovo, `[MOD]: …` una modifica, `[DEL]: …` qualcosa che si toglie. Presente, terza persona, maiuscola iniziale (es. `[MOD]: Riscrive la sezione 2 del report`). Nessun corpo, nessun trailer.
- **Mai su git:** dati grezzi, cache, segreti (`.env`), output che si rigenerano. Stanno nel `.gitignore`.
- **Versioni e tag `vX.Y.Z`:** un tag su ogni versione consegnata, con una riga in §4. Un progetto nuovo parte da `v0.y.z`; uno già avviato prosegue con la sua numerazione.

## 4. Storia

> Guida: le ultime 3 versioni, dalla più recente, e al massimo 5 decisioni superate. Il resto va in `allegati/0_dev_roadmap_storia_<topic>.md`.

| versione | data | cosa cambia | decisioni |
|---|---|---|---|
| <vX.Y.Z> | <AAAA-MM-GG> | <…> | <P1, S1> |

**Decisioni superate**

| # | decisione | superata da | data |
|---|---|---|---|
| <P0> | <…> | <P1> | <…> |
