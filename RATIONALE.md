# Rationale

Struttura basata su [doc-template](https://github.com/andreamartinelliHub/doc-template) <vX.Y.Z> di andreamartinelliHub, licenza [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.it), adattata a questo progetto.

> **Per chi:** chi scrive o legge la documentazione · **Risponde a:** con quali regole è costruita? · **Non contiene:** il progetto (→ [PROGETTO](2_PROGETTO.md))

**In breve:** template per documentazione composta da pochi documenti, uno per domanda e per pubblico: aiutano chi legge a orientarsi secondo le sue necessita'. Ognuno apre con la risposta e se necessario il dettaglio negli allegati. I file core sono compilati secondo le necessita' del progetto in cui questo folder e' inserito.

## 1. Pochi documenti e ben strutturati

- **Una domanda per file.** Una struttura classica (Design, Piano di sviluppo, Rilascio, Requisiti, Manuale, Validazioni) era lunga da compilare e si ripeteva. Qui ogni file risponde a una domanda sola, per un pubblico preciso. Ogni informazione ha un posto: gli altri documenti rimandano con un link. Le sezioni dei file sono fisse e aggregano topic per macro-categorie.
- **Una riga d'identità in testa a ogni documento.** *Per chi · Risponde a · Non contiene.* "Non contiene" dice dove sta ciò che manca, e impedisce a un documento di allargarsi verso gli altri.
- **Glossario separato.** Un termine si definisce una volta sola e vale per tutti i documenti.

## 2. La scrittura

- **Prima la risposta.** Ogni documento apre con un **In breve**: 1-3 righe che rispondono alla sua domanda. Niente premesse, niente riassunti in fondo. Davanti a un muro di testo chi legge perde il filo, e con lui le informazioni utili.
- **Decisioni come ipotesi e tesi.** Ogni decisione ha ipotesi (fatti e vincoli), tesi (la scelta), dimostrazione (il link alla sua prova) e conseguenze. Le decisioni sul problema (P) sono separate da quelle sulla soluzione (S). Le scelte stanno nella DEV_ROADMAP, le loro prove nella VALIDAZIONE (V1, V2…).
- **Markdown, con un'impalcatura da togliere.** I `.md` si leggono anche senza renderizzarli, si scrivono a mano e si confrontano bene in git. Le righe `> Guida` e le parti tra `< >` dicono cosa scrivere: si tolgono nel documento finale.
- **Una strategia git dichiarata.** Ogni progetto dice come usa rami, commit, push e tag ([DEV_ROADMAP §3](0_DEV_ROADMAP.md#3-come-si-sviluppa)). I messaggi hanno sempre la stessa forma: `[ADD]`, `[MOD]`, `[DEL]`, una riga in italiano.

## 3. Gli schemi

- **Uno schema, un concetto.** Le componenti principali del concetto da visualizzare sono accorpate in blocchi e delle frecce ne spiegano le interazioni.
- **Al massimo 5-6 blocchi.** Troppi blocchi o collegamenti impediscono a chi legge di comprendere al meglio. Se i blocchi sono di più, si raggruppano in macro-blocchi e se necessario il dettaglio di un macro-blocco è approfondito in un allegato. 
- **Solo il flusso principale.** Errori, eccezioni e casi rari non stanno nello schema d'insieme, ma nel testo o nello schema di dettaglio.
- **Testo o Mermaid.** I formati principali sono una catena lineare, tipo `input → step 1 → step 2 → output`, oppure schemi ramificati, (un blocco `mermaid` con `flowchart LR`). Tenendo strutture semplici con pochi blocchi si leggono anche non renderizzati.

## 4. Nomi e rimandi

- **Maiuscolo per i documenti principali, minuscolo per il resto.** `README.md`, `0_DEV_ROADMAP.md`, `1_MANUALE.md`… saltano all'occhio. Allegati, note e cartelle sono in minuscolo. Sempre `_` al posto degli spazi.
- **`_DEV_` per i documenti di chi sviluppa.** I non-DEV possono saltarli.
- **Rimandi brevi.** Un rimando mostra il nome del documento senza numero né estensione, più la sezione: `[PROGETTO §2](2_PROGETTO.md#2-il-sistema)`. Per la roadmap il nome è `DEV_ROADMAP`.
- **Atomicita' di `DOC/`.** È un'impalcatura isolata: questa documentazione non esce dai documenti di `DOC/`. Funge da plugin.
