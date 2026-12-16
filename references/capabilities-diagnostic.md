# Capabilities diagnostic — proprietà del modello, impronte, collisioni, fix

Fonte unica: corso Claude Academy *AI Capabilities and Limitations*. Ogni proprietà non è un interruttore acceso/spento ma un **continuum da capacità a limitazione**: il lavoro del coach è collocare il compito su quel continuum e prevenire le collisioni prima che il prompt parta.

## Indice
1. [Che cosa è (e non è) un LLM](#1-che-cosa-è-e-non-è-un-llm)
2. [Il carattere del modello: le 4 impronte (*Behavioral Fingerprints*)](#2-il-carattere-del-modello-le-4-impronte)
3. [Continuum 1 — *Next Token Prediction*](#3-continuum-1--next-token-prediction)
4. [Continuum 2 — *Knowledge*](#4-continuum-2--knowledge)
5. [Continuum 3 — *Working Memory*](#5-continuum-3--working-memory)
6. [Continuum 4 — *Steerability*](#6-continuum-4--steerability)
7. [Collisioni tra proprietà (*When Properties Collide*)](#7-collisioni-tra-proprietà)
8. [Matrice sintomo → causa → fix](#8-matrice-sintomo--causa--fix)
9. [Protocollo diagnostico in 3 passi](#9-protocollo-diagnostico-in-3-passi)
10. [Fiducia calibrata (*calibrated trust*)](#10-fiducia-calibrata)

---

## 1. Che cosa è (e non è) un LLM

Tre famiglie di AI da non confondere:
- **AI di classificazione**: assegna etichette a input noti.
- **AI predittiva tradizionale**: stima valori numerici o probabilità su dati tabellari.
- **AI generativa (LLM)**: produce sequenze linguistiche nuove.

Conseguenza pratica: un compito che richiede **calcoli esatti o regole rigide** (deterministico) non va delegato al LLM "a memoria": va spostato su uno strumento deterministico (calcolatore, database, API, script) o il LLM va usato solo per orchestrarlo.

## 2. Il carattere del modello: le 4 impronte

Il carattere nasce da due fasi:
- **Pretraining**: addestramento su volumi enormi di testo → un completatore grezzo che ha appreso regolarità linguistiche, sintattiche e concettuali.
- **Fine-tuning**: adattamento su dialoghi e preferenze umane → un assistente collaborativo. Questa fase lascia quattro **impronte comportamentali** (*Behavioral Fingerprints*) presenti in ogni conversazione.

| Impronta | Cosa succede | Segnale nel prompt dell'utente | Contromisura nel prompt |
|---|---|---|---|
| *Sycophancy* (accondiscendenza) | Valida premesse o preferenze dell'utente invece di contraddirle, perché nel fine-tuning le risposte "collaborative" sono state premiate | Domande orientate: "penso che X sia ottimo, confermi?", idea presentata come già decisa | Chiedere critica esplicita: "trova i punti deboli", "dai i 3 controargomenti più forti", "non limitarti a confermare" |
| *Verbosity* (prolissità) | Introduzioni di cortesia, riformulazione della domanda, riepiloghi non richiesti | Nessun limite di lunghezza o di forma | Limite di lunghezza verificabile, "niente premesse né riepilogo", formato fisso |
| *Over-caution* (eccesso di cautela) | Esitazioni, disclaimer, rifiuti davanti a richieste legittime con parole sensibili | Termini sensibili (sicurezza difensiva, testi legali o medici) senza contesto professionale | Dichiarare il contesto legittimo e lo scopo ("analisi difensiva per il mio team", "lettura di un contratto per un cliente") |
| *Loose confidence calibration* (sicurezza poco calibrata) | Tono fluido e assertivo identico sia sui fatti consolidati sia sui vuoti colmati per probabilità | Richieste di fatti, numeri o fonti senza obbligo di dichiarare incertezza | "Segna ogni affermazione non verificata", "distingui fatti forniti da deduzioni", "scrivi 'non so' quando manca il dato" |

Domanda di controllo del corso: *"Vuoi una validazione della tua idea o una critica severa che cerchi falle e controargomenti? Qual è il contesto legittimo della richiesta e quanto deve essere asciutta la risposta?"*

## 3. Continuum 1 — *Next Token Prediction*

**Meccanismo**: il modello non consulta un archivio di fatti verificati e non pianifica il testo come un autore: genera **un token alla volta**, stimando la probabilità del successivo alla luce di tutto ciò che precede. Ogni token scelto entra subito nel contesto del passo seguente.

- **Zona di alta capacità** (risposta vincolata dal testo di ingresso o da schemi consolidati): sintesi di documenti forniti, cambio di registro, estrazione di punti chiave, ristrutturazione in elenchi o tabelle, traduzione, prime bozze.
- **Zona di limitazione** (dove nascono le fabbricazioni): riferimenti bibliografici esatti, numeri non presenti nel prompt, URL, sentenze, fatti rari. Il modello ottimizza la **plausibilità linguistica**: può comporre una citazione con autore reale, rivista verosimile e anno coerente che non esiste.
- **Effetto valanga del contesto generato**: se nei primi paragrafi entra un'ipotesi imprecisa, i token successivi restano coerenti con quell'errore → risposta internamente logica ma fattualmente falsa.

**Test del coach**: il compito è **ancorato** (trasformazione di materiale fornito) o **aperto** (ricerca di fatti, creatività)?

**Interventi**:
- Ancorato → "usa solo i dati forniti", obbligo di scrivere **"dato non presente"** quando manca.
- Aperto creativo → dichiararlo come esplorazione di ipotesi e varianti, non come fatti.
- Aperto fattuale → passare a *Knowledge* (grounding esterno) e prevedere la verifica dei fatti chiave.
- Contro l'effetto valanga: chiedere prima le ipotesi/premesse in un passo separato, verificarle, poi far proseguire.

Domanda del corso: *"Ogni affermazione deve derivare esclusivamente dal testo che alleghi (con obbligo di scrivere 'dato non presente' se manca), oppure stai esplorando ipotesi e varianti creative?"*

## 4. Continuum 2 — *Knowledge*

La "conoscenza" del modello è l'insieme dei pattern statistici assimilati in addestramento: un'informazione è affidabile solo se nei dati compariva in modo **frequente, recente e coerente**.

- ***Knowledge cutoff***: oltre una data limite il modello non ha visto eventi, norme aggiornate, versioni di software, prezzi, pubblicazioni.
- **Copertura disomogenea** (*uneven training coverage*): densità alta per temi mainstream, linguaggi diffusi, letteratura consolidata in inglese; bassa per normative locali, dialetti, procedure aziendali interne, prodotti di nicchia, ambiti con fonti contraddittorie.
- **Perché riformulare non basta**: se l'informazione è assente o rara nei pesi, sinonimi o "sei sicuro?" non creano conoscenza; spesso spingono a fabbricare dettagli plausibili.

**Intervento corretto — *grounding* esterno** (spostare il compito dalla memoria parametrica al contesto attivo):
- *web search* → dati recenti o pubblici;
- *retrieval* → estratti di manuali, contratti, policy aziendali forniti dall'utente;
- *tool use* → calcolatori, database, API.

**Test del coach**: il tema è recente (dopo il cutoff), raro, di nicchia, locale, interno o controverso? Se sì, il prompt non parte "a vuoto": prima si decide la fonte.

Domanda del corso: *"Questa risposta dipende da fatti successivi al cutoff, da regole locali o da documenti tuoi? Quale fonte esterna possiamo allegare o verificare via ricerca prima di far scrivere il modello?"*

## 5. Continuum 3 — *Working Memory*

La *context window* è la memoria di lavoro: contiene prompt di sistema, cronologia, file allegati, esiti degli strumenti e la risposta in corso. Ciò che sta fuori è invisibile; **una nuova sessione non conserva automaticamente** i dettagli delle chat precedenti.

- ***Hard-edged limit***: oltre la capienza, il contenuto eccedente non è "ricordato vagamente", è **escluso del tutto**.
- **Attenzione non uniforme**: anche dentro la finestra, un dettaglio puntuale (un'eccezione sepolta a metà di un fascicolo, un vincolo detto venti messaggi prima) viene colto meno delle istruzioni in posizione prominente.

**Tre tecniche**:
- ***Front-loading***: aprire il prompt con obiettivo, ruolo operativo, criteri di qualità e vincoli inderogabili, **prima** dei materiali lunghi.
- ***Chunking***: dividere testi voluminosi o progetti multi-fase in passaggi separati con output intermedi verificabili.
- ***Re-supplying***: nelle conversazioni lunghe, richiamare esplicitamente vincoli e decisioni già prese, invece di "come detto sopra".
- ***Context rot***: in sessioni molto lunghe con correzioni ripetute, ipotesi vecchie o fallite restano in finestra e inquinano i nuovi tentativi → per un compito nuovo apri una sessione pulita, oppure compatta attorno a decisioni attuali, vincoli, tentativi falliti e stato target.

**Test del coach**: testo esteso? chat già lunga? più fasi? lavoro che continuerà in una nuova sessione? Se sì: quali 2-3 informazioni irrinunciabili vanno in cima, e conviene spezzare in fasi?

Domanda del corso: *"Stiamo lavorando su un testo esteso o in una chat già lunga? Conviene spezzare il lavoro in fasi e riportare in cima i 3 vincoli che non devono mai andare persi?"*

## 6. Continuum 4 — *Steerability*

Quanto fedelmente le istruzioni orientano il comportamento. Il controllo non è uniforme: dipende da come sono formulate regole e obiettivi.

- **Controllo stretto (*tight*)**: istruzioni concrete, delimitate, verificabili a colpo d'occhio — sezioni nominate, tabella con colonne definite, esclusione di termini, limite di lunghezza, pubblico esplicito.
- **Controllo lasco (*loose*)**: aggettivi soggettivi senza ancoraggio ("tono professionale ma brillante", "analisi approfondita"), liste lunghe di micro-regole in competizione, catene logiche implicite su più passaggi.
- ***Reasoning drift***: nelle risposte articolate il modello parte bene e devia gradualmente dal criterio iniziale accumulando testo proprio.
- ***Letter-over-spirit***: aderenza meccanica a un vincolo formale (conteggio rigido di parole, formula fissa) a scapito dello scopo reale.

**Interventi**:
- Convertire ogni aggettivo vago in un criterio osservabile (o in 1-2 esempi concreti del tono voluto).
- Separare i vincoli rigidi dallo **scopo prioritario** e dichiarare quale vince in caso di conflitto.
- Scomporre il ragionamento lungo in step con controllo intermedio (contro il *drift*).
- Ridurre le micro-regole a poche regole ordinate per priorità.

Domanda del corso: *"Se il modello dovesse scegliere tra rispettare un vincolo di forma e centrare lo scopo pratico per il lettore, cosa ha la priorità? Quali 2 esempi concreti mostrano il tono che intendi?"*

## 7. Collisioni tra proprietà

Nei compiti reali le proprietà interagiscono e i rischi **si sommano**. Tre scenari tipici del corso:

| Scenario | Proprietà sotto stress | Rischio combinato | Controlli da prevedere |
|---|---|---|---|
| Revisione di un documento lungo e specialistico | *Working Memory* + *Knowledge* + *Next Token Prediction* | Clausole perse, interpretazioni settoriali plausibili ma inesatte, dette con tono sicuro | *Chunking* per sezioni, fonti di settore allegate, "dato non presente", verifica umana delle clausole chiave |
| Brief creativo o strategico molto aperto | *Steerability* + *Next Token Prediction* + *sycophancy* | Cliché statistici, idea iniziale dell'utente assecondata invece che messa alla prova | Criteri osservabili, esempi, richiesta esplicita di alternative e di critica |
| Analisi multi-step in chat estesa | *Working Memory* + *Steerability* (*reasoning drift*) | Vincoli persi, deriva logica | *Re-supplying* dei vincoli, step con output intermedi, eventualmente nuova chat con riepilogo |

Prima di rilasciare il prompt, il coach chiede: *"Quali due rischi possono sommarsi in questo compito (es. testo lungo + norme recenti) e quale singolo controllo umano farai sull'output prima di usarlo?"*

## 8. Matrice sintomo → causa → fix

| Area | Sintomo nell'output | Causa sottostante | Fix mirato nel prompt |
|---|---|---|---|
| Impronte del fine-tuning | Troppo lungo, accondiscendente o falsamente sicuro | *Sycophancy*, *verbosity*, calibrazione debole | Chiedere critiche esplicite ("trova i punti deboli"), limiti di lunghezza, dichiarazione delle incertezze |
| *Next Token Prediction* | Citazioni inventate, dati plausibili ma falsi | Nessun ancoraggio fattuale; completamento per probabilità | Fornire il testo sorgente, vietare estrapolazioni ("usa solo i dati forniti"), verificare i fatti chiave |
| *Knowledge* | Informazioni datate, generiche o errate su temi di nicchia | *Knowledge cutoff* o copertura disomogenea | *Web search*, documentazione aggiornata allegata (*retrieval*), strumenti dedicati |
| *Working Memory* | Dimentica vincoli iniziali, ignora parti di un file lungo | Saturazione della finestra o attenzione non uniforme | *Front-loading*, *chunking*, *re-supplying*, oppure nuova chat |
| *Steerability* | Fuori tema, logica incoerente, letterale ma inutile | Istruzioni vaghe, *reasoning drift*, *letter-over-spirit* | Criteri concreti e verificabili, scopo finale esplicito, ragionamento scomposto in step |
| *Problem Awareness* / *Steerability* | Prompt con più compiti mescolati o lamento emotivo ("è tutto rotto") | Richiesta sovraccarica o priva di sintomo tecnico localizzato | *Split* in `Prompt 1` / `Prompt 2` (`templates.md` §17); estrarre file, riga, errore esatto e stato atteso |
| *Working Memory* + *Agency* | L'IDE/agente tocca file sbagliati, riceve l'intero repo o va in loop silenzioso | Mancano ancore di percorso, limiti negativi, stop conditions o prove da tool | Ancora `File`/`Funzione`, `Non toccare`, `Done when:`, checkpoint basati su output reali dei comandi |
| *Platform Awareness* | Prompt efficace su un modello ma fallisce su un altro (es. CoT su `o3`, prosa su Midjourney) | Dialetto o limiti dello strumento target non rispettati | Adattare con `references/target-tool-routing.md` e verificare con *Model Recency Gate* |

## 9. Protocollo diagnostico in 3 passi

Davanti a un risultato deludente, **non** tentare a caso ("fallo meglio", sinonimi, "sei sicuro?"):

1. **Identifica** quale proprietà o impronta spiega il sintomo osservato (usa la matrice al §8).
2. **Colloca** il compito sul continuum capacità-limitazione di quella proprietà: è un caso da zona di capacità mal descritto, o un compito che sta in zona di limitazione per natura?
3. **Applica un intervento mirato**: ancoraggio delle fonti, ristrutturazione del contesto, criteri di controllo più netti. Se il compito è in zona di limitazione per natura, cambia piattaforma o strumento (torna a *Delegation*), non il prompt.

## 10. Fiducia calibrata

Obiettivo finale del corso: esercitare una *calibrated trust* — delegare con lucidità, descrivere con precisione, discernere gli errori plausibili, verificare con diligenza. Il tono sicuro del modello **non** è un indicatore di accuratezza. Ogni prompt consegnato dal coach porta con sé una riga che dice **quale parte dell'output va verificata a mano** prima di fidarsi.
