# Audit scorecard — punteggio di un prompt (prima/dopo)

Strumento per l'ingresso "migliora questo prompt" (fase 2) e per la verifica finale della fase 3. Rende il miglioramento **misurabile** invece che a occhio: ogni voce deriva dai due corsi (4D Framework, 4 proprietà, 4 impronte del fine-tuning) ed è valutata su ciò che è **scritto nel prompt**, non sulle intenzioni dell'utente.

## Indice
1. [Come si usa](#1-come-si-usa)
2. [Scala dei punteggi](#2-scala-dei-punteggi)
3. [Blocco A — 4D Framework (8 punti)](#3-blocco-a--4d-framework)
4. [Blocco B — 4 proprietà del modello (8 punti)](#4-blocco-b--4-proprietà-del-modello)
5. [Blocco C — 4 impronte del fine-tuning (8 punti)](#5-blocco-c--4-impronte-del-fine-tuning)
6. [Collisioni (malus)](#6-collisioni-malus)
7. [Lettura del totale](#7-lettura-del-totale)
8. [Formato del report prima/dopo](#8-formato-del-report-primadopo)
9. [Esempio compilato](#9-esempio-compilato)

---

## 1. Come si usa

1. Prima di valutare, stabilisci **quali voci sono pertinenti** al compito (vedi "N/A" sotto): un prompt di traduzione non ha bisogno di *grounding* esterno. Le voci non pertinenti valgono N/A e non entrano nel totale.
2. Assegna 0, 1 o 2 a ogni voce pertinente, con **una prova testuale** (la frase del prompt che giustifica il punteggio, oppure "assente").
3. Calcola il punteggio in percentuale sulle voci pertinenti.
4. Riporta all'utente solo il riepilogo e le **3 voci più basse** con la correzione: la tabella completa solo se la chiede.
5. Dopo la riscrittura (fase 3), rivaluta lo stesso prompt con la stessa scheda e mostra il prima/dopo.

Non è un voto alla persona né al modello: misura **quanto il prompt previene i fallimenti noti**.

## 2. Scala dei punteggi

| Punti | Significato |
|---|---|
| 0 | Assente, oppure presente in forma che **peggiora** il rischio (es. premessa orientata che invita alla *sycophancy*) |
| 1 | Presente ma lasco: un'intenzione senza criterio verificabile ("sii preciso", "tono professionale") |
| 2 | Presente e verificabile: si può controllare a colpo d'occhio se la risposta lo rispetta |
| N/A | Voce non pertinente al compito (giustifica in 3-4 parole) |

## 3. Blocco A — 4D Framework

| Voce | 0 | 1 | 2 |
|---|---|---|---|
| **A1 *Delegation* — modalità e perimetro** | Non si capisce se l'AI deve eseguire, co-creare o agire in autonomia | Modalità implicita, perimetro vago | Modalità chiara (*Automation / Augmentation / Agency*) e cosa resta all'umano |
| **A2 *Description — Product*** | Nessun formato, pubblico o criterio | Formato o pubblico indicati con aggettivi | Formato, pubblico, lunghezza/esclusioni e almeno un criterio di riuscita verificabile |
| **A3 *Description — Process*** | Nessuna indicazione di metodo dove il compito ne richiede uno | Metodo accennato ("analizza bene") | Passi, fonti ammesse e regole di verifica espliciti |
| **A4 *Description — Performance*** | Nessun atteggiamento indicato dove conta | Tono con aggettivi soggettivi | Ruolo, tono (con esempio o criterio) e gestione dell'incertezza espliciti |

*Discernment* e *Diligence* non si valutano sul prompt in sé ma su ciò che il coach consegna insieme (griglia di controllo, riga di fiducia calibrata, note di *Diligence*): vedi §7.

## 4. Blocco B — 4 proprietà del modello

| Voce | 0 | 1 | 2 | N/A quando |
|---|---|---|---|---|
| **B1 *Next Token Prediction* — ancoraggio** | Chiede fatti, numeri, citazioni o URL senza fonte e senza regola | Dice "non inventare" senza alternativa | Fonte fornita + regola esplicita ("usa solo…", "scrivi 'dato non presente'"), oppure dichiarato esplicitamente come esercizio creativo | Compito puramente creativo dichiarato come tale |
| **B2 *Knowledge* — attualità e copertura** | Tema recente/locale/di nicchia affidato alla memoria del modello | Riconosce il limite ma non indica una fonte | *Grounding* deciso: *web search*, *retrieval* di documenti o *tool use* | Tema stabile e mainstream |
| **B3 *Working Memory* — contesto** | Vincoli chiave sepolti dopo/fra materiali lunghi; tutto in un unico passaggio | Vincoli in cima ma materiale lungo non diviso | *Front-loading* dei vincoli + *chunking* o *re-supplying* dove serve | Prompt breve senza materiali |
| **B4 *Steerability* — controllo** | Aggettivi vaghi, micro-regole in conflitto, ragionamento lungo in un solo blocco | Alcuni vincoli stretti, priorità non dichiarata | Vincoli stretti e verificabili + priorità scopo > forma dichiarata (contro *letter-over-spirit*) + step per ragionamenti lunghi (contro *reasoning drift*) | — |

## 5. Blocco C — 4 impronte del fine-tuning

| Voce | 0 | 1 | 2 | N/A quando |
|---|---|---|---|---|
| **C1 Anti-*sycophancy*** | Premessa orientata ("è ottimo, confermi?") | Domanda neutra ma nessun invito alla critica | Ruolo critico o richiesta di punti deboli/controargomenti | Compito senza giudizio (es. riformattazione) |
| **C2 Anti-*verbosity*** | Nessun limite di forma | Limite vago ("breve") | Limite verificabile + "niente premesse né riepilogo" o formato fisso | — |
| **C3 Anti-*over-caution*** | Termini sensibili senza contesto | Contesto accennato | Contesto e scopo legittimi dichiarati | Nessun tema sensibile |
| **C4 Calibrazione** (*loose confidence calibration*) | Nessuna richiesta di segnalare l'incertezza dove contano i fatti | "Se non sei sicuro dillo" generico | Obbligo di marcare affermazioni non verificate e distinguere fatti forniti da deduzioni | Compito senza affermazioni fattuali |

## 6. Collisioni (malus)

Sottrai **2 punti** per ogni collisione presente e **non** gestita (vedi `capabilities-diagnostic.md` §7):
- documento lungo **e** dominio specialistico/recente senza *chunking* né fonti;
- brief aperto **e** premessa orientata senza richiesta di alternative/critica;
- analisi multi-step **e** chat lunga senza *re-supplying* né step intermedi.

## 7. Lettura del totale

Totale massimo = 2 × (voci pertinenti) — malus. Riporta la percentuale.

| Fascia | Lettura | Azione del coach |
|---|---|---|
| ≥ 85% | Prompt solido | Limita le domande; aggiungi solo griglia di *Discernment* e note di *Diligence* |
| 60-84% | Funziona ma con rischi prevedibili | Correggi le 3 voci più basse; 1-2 domande al massimo |
| < 60% | Alto rischio di output plausibile ma sbagliato | Torna alla fase 1 se A1 = 0; altrimenti turno di domande sulle voci a 0 |

Completezza della consegna (non entra nel punteggio, è una checklist):
- [ ] griglia di controllo *Product / Process / Performance* (fase 4)
- [ ] riga di fiducia calibrata: cosa verificare a mano e con cosa
- [ ] note di *Diligence* se l'output va all'esterno (dati sensibili, trasparenza, chi approva)

## 8. Formato del report prima/dopo

```
Audit del prompt — prima: 7/18 (39%) → dopo: 16/18 (89%)
Voci non pertinenti: B2 (tema stabile), C3 (nessun tema sensibile)

Le 3 correzioni più importanti
1. B1 ancoraggio 0 → 2: aggiunta la fonte e la regola "dato non presente".
2. A2 Product 1 → 2: "breve" diventa "max 150 parole, 5 punti, pubblico non tecnico".
3. C1 anti-sycophancy 0 → 2: la premessa "è un'ottima idea" diventa "trova i 3 punti deboli".

Rischio residuo: [una riga]
```

## 9. Esempio compilato

Prompt dell'utente: *"Ho scritto questa strategia social per il mio ristorante, è buona vero? Dimmi cosa ne pensi in modo approfondito."* + strategia incollata (2 pagine).

| Voce | Prima | Prova | Dopo | Correzione |
|---|---|---|---|---|
| A1 | 1 | Valutazione implicita, nessun perimetro | 2 | *Augmentation*: l'AI critica, Yuri decide |
| A2 | 0 | "in modo approfondito" | 2 | Tabella: punto, debolezza, controargomento, prova che la smentirebbe; max 250 parole |
| A3 | 0 | assente | 2 | "Prima elenca gli obiettivi impliciti della strategia, poi valuta ogni punto contro quegli obiettivi" |
| A4 | 0 | assente | 2 | Ruolo: consulente severo; segnala ciò che non puoi valutare senza dati |
| B1 | 1 | Strategia fornita, nessuna regola | 2 | "Basati solo sul testo; dove servirebbero dati di mercato scrivi 'serve un dato'" |
| B2 | N/A | Valutazione interna, nessun fatto esterno | N/A | — |
| B3 | 2 | 2 pagine, vincoli in testa | 2 | — |
| B4 | 0 | "approfondito" = lasco | 2 | Criteri osservabili e formato fisso |
| C1 | 0 | "è buona vero?" | 2 | Formulazione neutra + richiesta dei 3 punti deboli |
| C2 | 0 | nessun limite | 2 | Max 250 parole, niente premesse |
| C3 | N/A | — | N/A | — |
| C4 | 1 | — | 2 | "Distingui ciò che deduci dal testo da ciò che supponi" |
| Collisione brief aperto + premessa orientata | −2 | non gestita | 0 | gestita da C1 + richiesta di alternative |

Totale: prima 3/20 (−2 malus) = **15%** → dopo **20/20 = 100%**. Rischio residuo: la critica resta un'opinione del modello senza dati di mercato; Yuri verifica i punti 1 e 2 con i dati reali del locale.
