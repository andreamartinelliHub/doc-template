# Manuale

> **Per chi:** chi usa · **Risponde a:** a cosa serve?, come si installa?, come si usa?, cosa faccio se non funziona? · **Non contiene:** perché è fatto così (→ [DEV_ROADMAP](0_DEV_ROADMAP.md)), come è stato verificato (→ [VALIDAZIONE](3_VALIDAZIONE.md))

> Guida: è il documento principale. Chi lo legge deve poter usare la consegna senza aprire gli altri. Passi numerati, un comando per passo, sempre il risultato atteso.

**In breve:** <cosa fa e per chi, in una frase>. Non fa <…>. Versione **<vX.Y.Z>** del **<AAAA-MM-GG>**: <cosa cambia per chi usa>.

## 1. Cosa ti serve

> Guida: al massimo 5 righe. Per credenziali e permessi scrivi dove si impostano, mai il loro valore.

| cosa | dettaglio |
|---|---|
| sistema | <sistema operativo, linguaggi, versioni> |
| dati | <quali file, quanto pesano> |
| accessi | <dove si impostano> |

## 2. Installazione e primo risultato

> Guida: al massimo 5 passi, ognuno con comando e risultato atteso.

1. <Passo.>
   ```bash
   <comando>
   ```
   Risultato atteso: <…>
2. **Primo risultato:** `<comando>`, poi apri `<file>`: <cosa si vede>.

## 3. Uso

> Guida: una riga per operazione, nell'ordine della pipeline ([PROGETTO §2](2_PROGETTO.md#2-il-sistema)). Se un'operazione ha bisogno di più di una riga, il dettaglio va in `allegati/1_manuale_uso_<topic>.md`.

| operazione | comando | descrizione| 
|---|---|---|
| <…> | `<…>` | <…> |

**File di configurazione**:

| file | path | cosa regola |
|---|---|---|
| <…> | <…> | <…> |

## 4. Leggere i risultati

> Guida: una riga per output.

| output | cosa contiene | come si legge |
|---|---|---|
| <…> | <…> | <…> |

## 5. Se qualcosa non va

> Guida: i problemi dal più frequente, al massimo 5. Poi chi contattare se nessuna soluzione funziona.

| sintomo | causa | soluzione |
|---|---|---|
| <…> | <…> | <…> |

**Contatti:** <nomi, email, cosa allegare alla richiesta (es. il messaggio d'errore)>
