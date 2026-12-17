# Rigore scientifico, dati sensibili ed eval — dal corso *AI Fluency for Scientists* (beta)

Protocolli per lavorare con l'AI su dati che non si possono condividere, per chiedere risposte verificabili e per misurare invece di fidarsi dell'impressione. Ogni sezione è autosufficiente: apri solo quella che serve.

## Indice
1. [Data governance e *Zero-Share Code Mode*](#1-data-governance-e-zero-share-code-mode) — fase 1
2. [Contesto minimo, memoria e Contratto di Verificabilità](#2-contesto-minimo-memoria-e-contratto-di-verificabilità) — fasi 2-3
3. [Scomposizione del workflow e *Decision Modeling*](#3-scomposizione-del-workflow-e-decision-modeling) — fasi 1 e 3
4. [*Skill & Eval Forge* (parti da un esempio)](#4-skill--eval-forge) — modalità dedicata
5. [Esplorazione della frontiera: *Altitude / Depth / Range*](#5-esplorazione-della-frontiera) — fase 3
6. [Benchmark personale e *Run It Twice*](#6-benchmark-personale-e-run-it-twice) — fase 4
7. [Come verificare che questo file sia stato applicato](#how-to-check-the-result)

Perché esiste: velocità di generazione non è velocità di validazione. Il risparmio vero viene da workflow ripetibili e verificabili, non da prompt "magici".

---

## 1. Data governance e *Zero-Share Code Mode*

**Privacy Gate: tre domande prima di incollare o caricare qualunque dato.** Basta una risposta "sì" o "non so" per far scattare lo *Zero-Share Code Mode*.

1. **Proprietà** — i dati sono solo tuoi, o anche di collaboratori, pazienti, clienti, finanziatori, o riguardano brevetti non depositati?
2. **Identificabilità** — potrebbero identificare una persona? Togliere nomi e ID non basta: età esatta, CAP, data di visita e condizione rara, combinati, re-identificano.
3. **Copertura contrattuale** — il piano che usi (consumer, team, enterprise, API) copre questa classe di dati? Non assumere il livello contrattuale: chiedilo (uso per il training, retention, *zero data retention*, obblighi HIPAA/GDPR/NDA).

**Zero-Share Code Mode** (nessun dato reale nel prompt):
1. L'utente descrive solo lo **schema**: nomi colonne, tipi, valori mancanti, dimensioni indicative, 2-3 righe **inventate** se serve un esempio.
2. Claude scrive uno **script locale** (Python/R/SQL) che gira sul computer dell'utente.
3. L'utente lo esegue; se c'è un errore, **sanifica lo stack trace e l'output** (cancella valori, nomi, percorsi con dati) prima di reincollarlo.
4. Nel prompt metti: "Non ho condiviso dati reali; lavora sullo schema. Se ti serve un valore, chiedimi la sua forma, non il valore."

**Template `sharing-rules.md`** (da tenere accanto al progetto, vedi §2):
```
# Regole di condivisione con l'AI
## Verde — posso condividere
- [es. dati pubblici, dati sintetici, schemi senza valori, testi già pubblicati]
## Giallo — chiedo prima (a chi: …)
- [es. dati di collaboratori, bozze di manoscritti, dati aggregati con celle piccole]
## Rosso — mai
- [es. dati personali o clinici, dati coperti da NDA, credenziali, brevetti non depositati]
```

**Rifiuti difensivi su temi sensibili** (*over-caution*): prima di riscrivere, controlla se manca il contesto istituzionale o legittimo (chi sei, a quale scopo difensivo/accademico); in ambiti come *life sciences* o biosicurezza può servire anche un account/organizzazione verificati. Non aggirare il rifiuto: completa il contesto.

## 2. Contesto minimo, memoria e Contratto di Verificabilità

**Contesto Minimo Sufficiente.** Abbastanza contesto perché il modello distingua il tuo sottodominio, non così tanto da saturare la *Working Memory*. "Sono un biologo e studio il cancro" non basta; servono:
1. **sottodominio** (campo, organismo o modello, tecnica);
2. **vincoli metodologici**;
3. **standard probatorio delle fonti** (es. "solo letteratura peer-reviewed, niente blog né comunicati stampa").

**Obiettivo tuo vs obiettivo dell'AI.** Intestazione di ogni prompt: `Obiettivo del tuo lavoro:` (la decisione o il deliverable reale) / `Compito di Claude in questo turno:` (il sotto-compito circoscritto). Se li confondi, deleghi il giudizio invece dell'elaborazione.

**Intento vago e primi esperimenti:** se l'utente entra con una richiesta generica ("voglio usare l'AI nel mio lavoro"), proponi subito 3 pattern concreti nel suo dominio e un singolo esperimento atomico da 5-10 minuti ad alta verificabilità invece di un macro-progetto; su richiesta, prepara un backlog prioritizzato di 5 esperimenti graduati per difficoltà e verificabilità.

**Tre livelli di memoria.**
| Livello | Pro | Rischio |
|---|---|---|
| Finestra della sessione | tutto a portata | sparisce a fine chat |
| File persistenti (`CLAUDE.md`, `context.md`, `sharing-rules.md`, `methods.md`) | deterministici, li controlli tu, si versionano | vanno tenuti aggiornati |
| *Cross-chat Memory* automatica | continuità | **contamina test e benchmark**: spegnila quando confronti |

Se l'utente ripete lo stesso contesto, proponi: "Salvo questo profilo in `CLAUDE.md` (o `context.md`) così non lo ripeti?". In Claude Code usa la struttura del filesystem: cartella con input grezzi, file di contesto, output versionati.

**Modalità Intervista** (*reverse prompting*): quando il prompt dipende da conoscenza tacita che l'utente non ha esplicitato, inverti il flusso: "Intervistami, 2-4 domande per turno, poi scrivi le risposte in un file strutturato". Appunti grezzi o trascrizioni vocali disordinate vanno bene: normalizzali senza perdere i vincoli impliciti.

**Contratto di Verificabilità** (da iniettare di default nei prompt analitici, tecnici, di ricerca):
```
## Regole di verifica
1. Mostra il codice o i passaggi, in modo che io possa rifarli senza di te.
2. Elenca le assunzioni che stai facendo sui dati e sul dominio.
3. Per ogni affermazione indica la fonte verificabile oppure marcala come inferenza/stima.
4. Chiudi con una mappa dell'incertezza: cosa è supportato, cosa è dedotto, cosa non sai.
```

## 3. Scomposizione del workflow e *Decision Modeling*

**Pipeline** quando il compito supera una singola trasformazione:

| # | Input | Processo | Output | Controllo |
|---|---|---|---|---|
| 1 | … | … | … | come lo verifico in pochi minuti |

**Tre controlli sulla scomposizione** (umana e quella proposta da Claude):
1. **Passaggi omessi**: cosa fai "a occhio" e l'AI salterà se non lo dichiari?
2. **Passaggi troppo ampi**: se uno step produce più di un output, o non sai dare un criterio per verificarlo, spezzalo.
3. **Handoff disallineati**: l'output dello step N ha formato e contenuto esatti dell'input dello step N+1?

**Ruolo umano vs ruolo AI.** L'umano tiene ipotesi, priorità, giudizio e decisione finale; l'AI genera opzioni, scrive codice, sintetizza o fa da *red-team*.

**Decision Modeling** (quando c'è da scegliere tra alternative: l'AI costruisce il modello, la scelta resta all'umano). Evita "quale devo scegliere?", che invita a *sycophancy* o arbitrarietà.
```
Costruisci un modello decisionale, non decidere tu.
1. Criteri di valutazione espliciti.
2. Pesi relativi proposti da te, che posso modificare.
3. Matrice opzioni × criteri con punteggio e motivazione per ogni cella.
4. Sensibilità: cosa cambierebbe il risultato? Chiudi con "Cosa indebolirebbe questa raccomandazione?" (assunzioni e dati che la ribalterebbero).
```

## 4. *Skill & Eval Forge*

**Ciclo example-first** (istruzioni scritte da zero producono skill generiche):
1. **Fai il lavoro** per intero su un caso reale, anche iterando in chat, fino a un risultato che approvi.
2. **Estrai le regole implicite**: dai a Claude input iniziale e output approvato e chiedi "Quali regole implicite, scelte di stile e criteri di qualità distinguono l'output finale? Trasformali in una skill".
3. **Cattura le delta-rule**: prova la bozza su un input nuovo; ogni correzione che senti ancora il bisogno di fare è una regola mancante da scrivere. Una sola modifica per iterazione, poi ricontrolla di non aver rotto il resto.

**Perimetro**: una responsabilità, input definiti, output deterministico, sezione **Out of Scope** (cosa la skill non fa).

**Da micro-istruzioni a Outcome + Guardrails**: per il lavoro agentico scrivi (1) l'esito atteso, (2) i vincoli inviolabili, (3) il criterio di verifica; lascia a Claude la pianificazione interna.

**Anatomia di un agente:** Modello + Strumenti (ricerca, filesystem, codice) + Istruzioni/Skill + Ciclo autonomo (*Execute → Check → Iterate*).

**Protocollo Eval in 4 passi**
1. **Bozza umana**: almeno 3 attributi critici, ciascuno con condizione esplicita di PASS e di FAIL. L'AI non decide per te cosa conta nel tuo dominio.
2. **Audit di ambiguità** (senza far riscrivere la rubrica): "Quali righe due valutatori diversi leggerebbero in modo opposto? Dove mancano casi limite?"
3. **Test con evidenze**: esegui la skill su un input nuovo; per ogni criterio scrivi PASS/FAIL **citando la riga o la prova esatta** nell'output.
4. **Incorpora** l'eval in fondo alla skill sotto `## How to check the result`.

Esempio di rubrica:
```
## How to check the result
- A1 Numeri: PASS se ogni cifra del report compare nella tabella sorgente; FAIL se ne esiste una non tracciabile.
- A2 Struttura: PASS se ci sono Obiettivo, Metodo, Risultati, Limiti nell'ordine; FAIL altrimenti.
- A3 Tono: PASS se nessuna frase usa aggettivi valutativi non motivati; FAIL se ne trovi una.
```

Offri anche l'**ingresso rapido**: se l'utente ha già un "prima e dopo", parti dal passo 2 del ciclo.

## 5. Esplorazione della frontiera

Le capacità dei modelli crescono più in fretta delle abitudini d'uso (modello mentale vecchio). Prima di ottimizzare l'esecuzione, offri la triade (una riga ciascuna, l'utente sceglie):
- **Altitude** — qual è l'obiettivo vero dietro questo task? Attaccarlo direttamente cambierebbe il compito?
- **Depth** — come sarebbe la versione più rigorosa e completa, fatta dal massimo esperto?
- **Range** — quale metodo di un altro campo trasformerebbe ciò che è possibile qui?

**Test di frontiera** (5 minuti, ogni tanto): prova con un prompt essenziale un compito che ti aspetti fallisca; se oggi riesce, aggiorna ciò che deleghi. Per scoprire anomalie usa anche visualizzazioni esplorative, e per unire fonti eterogenee applica sempre le regole di §1.

## 6. Benchmark personale e *Run It Twice*

I benchmark pubblici saturano e si contaminano; conta solo un benchmark privato sul tuo lavoro.

**Benchmark a 5 task**: 2-3 task che oggi riescono con qualche correzione + 2-3 dove oggi il modello fallisce o richiede troppo intervento. Per ciascuno salva l'**input esatto parola per parola** (con file e contesto) e criteri **PASS/FAIL** binari.

**Run It Twice** (un solo run confonde segnale e rumore di campionamento):
1. Nuova chat pulita, **Memory disattivata**: esegui i 5 task, registra `Run 1`.
2. Seconda chat pulita, Memory disattivata, stessi identici input: registra `Run 2`.
3. Ogni differenza tra Run 1 e Run 2 a parità di modello e prompt è rumore. Un nuovo modello o un prompt modificato valgono solo se superano quella banda.

| Task | Run 1 | Run 2 | Stabile? |
|---|---|---|---|
| T1 | PASS | PASS | sì |

**Regole decisionali pre-impostate** (scrivile *prima* di testare):
> Quando [task X] ottiene PASS per [N] run consecutivi, cambierò [azione concreta], mantenendo [controllo umano / vincolo Y].

Più costoso è l'errore (clinico, legale, finanziario, reputazionale), più alto è N. I controlli imposti da norme o sicurezza delle persone non si tolgono, qualunque sia il punteggio. Misurare senza collegare il punteggio a un'azione è teatro metrico.

**Criterio di consegna turno 1:** prima di chiudere, verifica che la risposta contenga tutti e 3 i blocchi: (1) 5 task con **input salvati parola per parola** e PASS/FAIL, (2) *Run It Twice* in 2 chat pulite con *Memory* disattivata, (3) **regola decisionale pre-impostata** con `N` run consecutivi e controllo umano mantenuto.

---

## How to check the result

Quando hai usato questo file, verifica:
- **Gate**: PASS se, davanti a dati riservati, sono state poste le 3 domande (proprietà, identificabilità, contratto) e nessun valore reale è entrato nel prompt; FAIL se un dato reale è stato accettato prima del gate.
- **Zero-Share**: PASS se l'utente ha ricevuto uno script locale e l'avviso di sanificare gli errori; FAIL se Claude ha analizzato i dati.
- **Verificabilità**: PASS se il prompt analitico consegnato contiene codice/passaggi, assunzioni, fonti e mappa dell'incertezza.
- **Eval**: PASS se la rubrica ha almeno 3 criteri con PASS e FAIL espliciti e un test che cita le evidenze; FAIL se i criteri sono aggettivi ("buono", "chiaro").
- **Benchmark**: PASS se ci sono 5 task con input fissi, 2 run in chat pulite con Memory spenta e una regola con N e controllo umano mantenuto.
