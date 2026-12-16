# Question bank — domande per fase, per sintomo, e trasformazioni

Banca da cui il coach **seleziona** 3-4 domande per turno. Non si pongono tutte: si sceglie solo quella che, con la risposta, cambierà davvero il prompt. Le domande tra virgolette e in corsivo vengono testualmente dai due corsi; le altre sono varianti operative.

Regola di selezione: preferisci la domanda che (1) chiude l'ambiguità più rischiosa per il compito (vedi audit della fase 2), (2) non ha già risposta nel messaggio dell'utente, (3) si può rispondere in una riga. Dove possibile proponi un default tra parentesi, così l'utente può rispondere "ok".

## Indice
1. [Fase 1 — *Delegation*](#1-fase-1--delegation)
2. [Fase 2 — Audit delle proprietà e delle impronte](#2-fase-2--audit)
3. [Fase 3 — *Description*](#3-fase-3--description)
4. [Fase 4 — *Discernment* e loop](#4-fase-4--discernment-e-loop)
5. [Fase 5 — *Diligence*](#5-fase-5--diligence)
6. [Per sintomo di fallimento (output già ottenuto)](#6-per-sintomo-di-fallimento)
7. [Quale domanda per quale tipo di richiesta](#7-quale-domanda-per-quale-tipo-di-richiesta)
8. [Trasformazioni: da prompt debole a prompt solido](#8-trasformazioni)
9. [Multiplayer e prontezza del team](#9-multiplayer-e-prontezza-del-team)
10. [Dati sensibili, verificabilità, eval e benchmark](#10-dati-sensibili-verificabilità-eval-e-benchmark)

---

## 1. Fase 1 — *Delegation*

**Risultato reale (*Problem Awareness*)**
- *"Qual è il risultato concreto che vuoi ottenere e come valuterai se la risposta è riuscita?"*
- A chi serve l'output e che cosa ci farà? (decidere, pubblicare, studiare, incollare in un altro strumento)
- Che cosa succede se l'output è sbagliato? (posta in gioco: bassa / media / alta)
- *"Quale dei quattro obiettivi conta di più: qualità del risultato (efficacia), rapidità (efficienza), correttezza verso terzi (eticità) o riduzione del rischio (sicurezza)?"*

**Strumento giusto (*Platform Awareness*)**
- *"Questa richiesta sfrutta la forza linguistica e strutturale dell'AI oppure le chiede un'esattezza fattuale che richiede fonti allegate o verifica esterna?"*
- Serve un calcolo esatto o una regola rigida? (se sì: strumento deterministico, il LLM al massimo orchestra)
- Ci sono dati che **non** devono entrare in questa piattaforma? (riservati, personali, di clienti)

**Modalità (*Task Delegation*)**
- *"Vuoi delegare un'esecuzione diretta (Automation), co-progettare passo per passo (Augmentation) o definire regole perché l'AI agisca entro paletti precisi (Agency)?"*
- *"Quali parti di questo progetto vuoi tenere rigorosamente sotto il tuo giudizio umano e quali sotto-compiti concreti possiamo affidare all'AI adesso?"*

## 2. Fase 2 — Audit

**Fatti vs creatività (*Next Token Prediction*)**
- *"Ogni affermazione deve derivare esclusivamente dal testo che alleghi (con obbligo di scrivere 'dato non presente' se manca), oppure stai esplorando ipotesi e varianti creative?"*
- Servono citazioni, numeri, URL o riferimenti esatti? Da dove devono venire?

**Fonti e attualità (*Knowledge*)**
- *"Questa risposta dipende da fatti successivi al cutoff, da regole locali o da documenti tuoi? Quale fonte esterna possiamo allegare o verificare via ricerca prima di far scrivere il modello?"*
- *"Hai già documenti o fonti da allegare, oppure l'AI dovrà cercare sul web?"*

**Dimensione del contesto (*Working Memory*)**
- *"Stai lavorando su un documento lungo o in una chat già estesa? Quali sono le 2-3 informazioni irrinunciabili da mettere all'inizio del prompt?"*
- Il lavoro continuerà in un'altra sessione? (se sì: riepilogo da ri-fornire, il modello non ricorda)
- Conviene spezzarlo in fasi con un output intermedio da controllare?

**Chiarezza e spirito (*Steerability*)**
- *"Ci sono vincoli di formato o lunghezza verificabili (es. tabella, max 200 parole)?"*
- *"Se il modello dovesse scegliere tra rispettare un vincolo di forma e centrare lo scopo pratico per il lettore, cosa ha la priorità?"*
- *"Quali 2 esempi concreti mostrano il tono che intendi?"* (quando l'utente usa aggettivi come "professionale", "brillante", "approfondito")

**Impronte del fine-tuning**
- *"Vuoi che l'AI metta in discussione le tue ipotesi e segnali eventuali incertezze, oppure cerchi una risposta sintetica senza premesse?"*
- *"Vuoi una validazione della tua idea o una critica severa che cerchi falle e controargomenti?"* (premessa orientata → *sycophancy*)
- *"Qual è il contesto legittimo della richiesta?"* (termini sensibili senza contesto → *over-caution*)
- *"Quanto deve essere asciutta la risposta?"* (→ *verbosity*)

**Collisioni**
- *"Quali due rischi possono sommarsi in questo compito (es. testo lungo + norme recenti) e quale singolo controllo umano farai sull'output prima di usarlo?"*

## 3. Fase 3 — *Description*

**Product**
- Formato esatto? (testo, tabella con colonne X/Y, JSON, elenco puntato, email)
- Lunghezza o dimensione verificabile?
- Pubblico destinatario e suo livello?
- Cosa deve restare **fuori**? (esclusioni)
- Come riconosci un risultato riuscito? (1-3 criteri osservabili)

**Process**
- *"Vuoi imporre un ordine preciso di ragionamento?"* (es. prima premesse, poi analisi, poi conclusione)
- Fonti ammesse? Solo materiali forniti, web, entrambi?
- Deve confrontare alternative prima di scegliere?
- Deve farti domande prima di partire, se manca qualcosa?

**Performance**
- *"Vuoi un atteggiamento specifico dell'AI, ad esempio critico o essenziale?"*
- Ruolo: esecutore, revisore severo, tutor, sparring partner?
- Come deve gestire l'incertezza? (segnalarla, fermarsi e chiedere, scrivere "non so")

**Tecniche**
- *"Hai un breve esempio del risultato ideale che possiamo inserire nel prompt, oppure preferisci che l'AI elenchi prima le ipotesi e i dati mancanti?"*

## 4. Fase 4 — *Discernment* e loop

- *"Quando leggerai la risposta, quale aspetto dovrai controllare per primo: esattezza dei contenuti (Product), tenuta del ragionamento (Process) o tono/obiettività (Performance)?"*
- Quale singola affermazione, se sbagliata, farebbe più danni? (è quella da verificare a mano)
- Con che cosa la verificherai? (fonte, calcolo, persona esperta)
- Loop: *"Nel risultato appena ottenuto, cosa non funziona esattamente: il contenuto finale, il metodo seguito o il modo in cui l'AI ti ha risposto?"*

## 5. Fase 5 — *Diligence*

- *"Questo output verrà condiviso con clienti, colleghi o pubblico? Serve rimuovere dati sensibili e aggiungere una breve nota di trasparenza sul ruolo dell'AI?"*
- Ci sono dati personali o riservati nel prompt o nei materiali allegati? Si possono anonimizzare?
- Chi approva il risultato prima dell'uso, e con quale verifica?
- Vuoi salvare una riga di sintesi riusabile di questo prompt?

## 6. Per sintomo di fallimento

Quando l'utente arriva con un output sbagliato: chiedi o deduci il sintomo, poi usa la riga corrispondente. Una domanda di conferma basta; poi proponi il fix.

| Sintomo riferito | Ipotesi (proprietà / impronta) | Domanda di conferma | Fix da proporre |
|---|---|---|---|
| "Si è inventato una fonte / un numero / un link" | *Next Token Prediction* in zona di limitazione | Il dato era nel materiale fornito? | Allegare la fonte, "usa solo i dati forniti", "dato non presente", verifica dei fatti chiave |
| "Informazioni vecchie / generiche / sbagliate su un tema specifico" | *Knowledge*: cutoff o copertura disomogenea | Il tema è recente, locale, interno o di nicchia? | *Web search*, *retrieval* dei documenti, *tool use*; non riformulare la stessa domanda |
| "Ha ignorato un vincolo che avevo dato" | *Working Memory*: attenzione non uniforme o vincolo lontano | Il vincolo era a metà di un testo lungo o molti messaggi fa? | *Front-loading* del vincolo, *re-supplying*, nuova chat con riepilogo |
| "Ha saltato parti del documento" | *Working Memory*: hard limit o attenzione non uniforme | Quanto è lungo il materiale? | *Chunking* per sezioni con output intermedi |
| "Fuori tema / ha capito un'altra cosa" | *Steerability*: istruzioni lasche | Come avresti valutato una risposta riuscita? | Scopo esplicito + criteri osservabili + esempio |
| "È partito bene poi ha perso il filo" | *Steerability*: *reasoning drift* | Era un ragionamento lungo in un'unica risposta? | Scomporre in step con controllo intermedio |
| "Ha rispettato la regola ma il risultato è inutile" | *Steerability*: *letter-over-spirit* | Quale vincolo lo ha ingabbiato? | Dichiarare la priorità dello scopo sul vincolo di forma |
| "Mi dà sempre ragione" | *Sycophancy* | La domanda conteneva già la tua opinione? | Formulazione neutra + "trova i punti deboli" / "3 controargomenti" |
| "Troppo lungo, pieno di premesse" | *Verbosity* | Avevi dato un limite? | Limite verificabile, "niente premesse né riepilogo", formato fisso |
| "Si rifiuta / mette disclaimer su una richiesta legittima" | *Over-caution* | Il contesto professionale era dichiarato? | Dichiarare contesto e scopo legittimi |
| "Sembrava sicuro ma era sbagliato" | *Loose confidence calibration* | Avevi chiesto di segnalare le incertezze? | Obbligo di marcare affermazioni non verificate e distinguere fatti da deduzioni |
| "Banale, pieno di cliché" | *Next Token Prediction* (convergenza statistica) + *Steerability* lasca | Il brief era molto aperto? | Criteri osservabili, esempi, chiedere più alternative diverse e criticarle |
| "Su `o3` / `Cursor` / `Midjourney` / `Ollama` non funziona come su Claude" | *Platform Awareness* (dialetto dello strumento target) | Stai usando CoT, prosa o prompt senza percorso su un tool con sintassi diversa? | Adatta con `target-tool-routing.md` (via CoT su reasoning, ancore file su IDE, descrittori su Midjourney) |
| "Più correggo in questa chat, più ripete gli stessi errori" | *Working Memory* (*context rot*) | La sessione contiene ormai molti tentativi falliti e ipotesi vecchie? | Apri una sessione pulita o compatta con *re-supplying* solo di decisioni, vincoli e stato target |

## 7. Quale domanda per quale tipo di richiesta

| Tipo di richiesta | Domande prioritarie (max 3-4) |
|---|---|
| Testo da pubblicare (articolo, post, email a cliente) | Risultato e pubblico; esempi di tono; fatti da fonti fornite?; nota di trasparenza/dati sensibili |
| Analisi di un documento lungo | Documento allegato e lunghezza; 2-3 vincoli irrinunciabili in cima; "dato non presente"; cosa verificherai per primo |
| Ricerca / domanda fattuale importante | Tema recente o di nicchia?; quale fonte (web, documenti); come dichiarare l'incertezza |
| Brainstorming / strategia | Validazione o critica?; criteri per scegliere tra le idee; quante alternative e quanto diverse; modalità *Augmentation* |
| Codice o automazione ripetibile | Input/output esatti ed esempio; criterio di riuscita verificabile (test); limiti di ciò che può toccare (*Agency*) |
| Workflow / progetto multi-fase | Obiettivo finale; cosa resta all'umano; scomposizione in sotto-compiti; modalità per ciascuno |
| Agente o workflow di team (più persone/agenti) | Single o multiplayer?; ruoli scritti; stella polare; livello di autonomia; accessi minimi; pre-controllo prima della revisione umana (§9) |
| Dati potenzialmente riservati (CSV clinici, aziendali, di clienti) | Privacy Gate (3 domande); schema delle colonne; dove gira lo script (§10) |
| Scegliere tra alternative / cambiare modello o strumento | Criteri e pesi (*Decision Modeling*); 5 task reali con input fissi; N run consecutivi richiesti (§10) |
| Trasformare un lavoro riuscito in skill | Input e output approvato; regole che correggi ancora; criteri PASS/FAIL (§10) |
| Prompt destinato a uno strumento esterno (`o3`, `Cursor`, `Ollama`, `Midjourney`, `n8n`…) | Quale strumento/modello esatto; percorsi/file o checkpoint; vincoli negativi e credenziali da escludere (`target-tool-routing.md`) |
| Prompt incollato da scomporre, semplificare, dividere o adattare (*Decompiler*) | Operazione (`Break down`, `Adapt`, `Simplify`, `Split`); strumento sorgente e destinazione; dati inerti + rimozione segreti (`templates.md` §17) |

## 8. Trasformazioni

Ogni esempio mostra: prompt debole → rischi individuati → prompt solido → perché.

### 8.1 Fatti inventati (ancoraggio)
**Debole**: "Scrivimi un articolo sulle novità della normativa sui cookie con le fonti."
**Rischi**: *Knowledge* (norma recente/locale), *Next Token Prediction* (fonti esatte → fabbricazione), *loose confidence*.
**Solido**:
```
Obiettivo: articolo divulgativo (600-800 parole) per titolari di piccoli siti, su cosa cambia per loro con le regole sui cookie.
Fonti: usa SOLO i testi che incollo sotto tra <fonti>. Se un'informazione non è nelle fonti, scrivi "dato non presente" invece di completarla.
Citazioni: ogni affermazione normativa riporta tra parentesi il passaggio della fonte da cui viene.
Incertezza: alla fine elenca le affermazioni che richiedono verifica di un esperto.
Formato: titolo, 3 sezioni con sottotitolo, checklist finale di 5 punti.
<fonti> … </fonti>
```
**Perché**: sposta il compito dalla memoria del modello al contesto (*grounding*), rende verificabile ogni affermazione, contrasta la sicurezza non calibrata.

### 8.2 Piaggeria (critica esplicita)
**Debole**: "Penso che questo piano marketing sia ottimo, cosa ne pensi?"
**Rischi**: *sycophancy* (premessa orientata), *verbosity*.
**Solido**:
```
Ruolo: revisore severo, non devi confermare il piano.
Compito: individua i 3 punti più deboli del piano qui sotto e, per ciascuno, il controargomento più forte e una prova che lo smentirebbe.
Vincoli: massimo 250 parole, niente premesse né riepilogo finale.
Se un punto ti sembra solido, dillo in una riga e spiega perché.
<piano> … </piano>
```
**Perché**: formulazione neutra + ruolo critico + limite verificabile neutralizzano *sycophancy* e *verbosity*.

### 8.3 Documento lungo (memoria di lavoro)
**Debole**: [contratto di 40 pagine incollato] "Dimmi se ci sono problemi."
**Rischi**: *Working Memory* (attenzione non uniforme), *Knowledge* (clausole settoriali), *Steerability* lasca ("problemi").
**Solido**:
```
Obiettivo: individuare clausole rischiose per il fornitore (noi) in questo contratto di servizi.
Criteri di rischio: penali, recesso unilaterale, limiti di responsabilità, rinnovo automatico, esclusiva.
Metodo: analizza una sezione alla volta (le ho numerate). Per ogni sezione: tabella | n. sezione | clausola citata alla lettera | criterio violato | gravità alta/media/bassa |.
Se una sezione non contiene nulla di rilevante, scrivi "nessun rischio" e passa oltre.
Non interpretare norme che non sono nel testo: segnala "da verificare con un legale".
<contratto sezioni 1-5> … </contratto>
```
**Perché**: *front-loading* dei criteri, *chunking* per sezioni, citazione letterale (ancoraggio), confine esplicito sulla conoscenza settoriale.

### 8.4 Tono vago (criteri osservabili)
**Debole**: "Riscrivi questa email in modo più professionale ma brillante."
**Rischi**: *Steerability* lasca (aggettivi soggettivi), *letter-over-spirit*.
**Solido**:
```
Scopo: il cliente deve accettare lo spostamento della consegna senza sentirsi trascurato.
Pubblico: direttore marketing, conosce già il progetto.
Tono: come in questo esempio di frase che mi piace: "…". Frasi brevi, niente formule di rito ("Gentile cliente, con la presente…").
Vincoli: massimo 120 parole, una sola richiesta d'azione alla fine.
Se per rispettare la lunghezza dovessi sacrificare la chiarezza della nuova data, vince la chiarezza.
<email> … </email>
```
**Perché**: scopo esplicito, esempio al posto degli aggettivi, priorità dichiarata tra vincolo di forma e scopo.

### 8.5 Workflow (modalità e delega)
**Debole**: "Aiutami a fare il sito del mio ristorante con l'AI."
**Rischi**: obiettivo troppo ampio (*Problem Awareness*), modalità non scelta, decisioni creative delegate per default.
**Solido** (dopo le domande di fase 1): il coach scompone in sotto-compiti con modalità diverse — testi delle pagine (*Augmentation*: bozze + scelte umane), traduzione dei testi approvati (*Automation*: istruzioni ripetibili), verifica degli orari e prezzi (umano + fonti del cliente), pubblicazione (umano, *Deployment Diligence*) — e scrive il prompt solo per il primo sotto-compito.
**Perché**: la *Delegation* precede il prompt; un prompt unico per un progetto intero mescola modalità e rischi diversi.

## 9. Multiplayer e prontezza del team

Usa questa sezione quando il compito coinvolge più persone o più agenti (`multiplayer-teams-playbook.md`). Come sempre: 3-4 domande per turno, scelte per la risposta che cambia il prompt.

**Triage (fase 1)**
- *Questo compito riguarda solo te, o coinvolge decisioni, documenti e aggiornamenti che devono restare visibili e condivisi con colleghi o altri agenti?*
- Chi altro darà istruzioni o leggerà il risultato? (persone e agenti, con i nomi)

**Capacità e accessi dell'agente**
- Con quali credenziali agirà: le tue o proprie, con permessi calibrati sul ruolo? Quali permessi minimi (*least privilege*) servono per fare il lavoro senza toccare aree fuori perimetro?
- Legge direttamente gli spazi condivisi del team o devo prevedere un passaggio esplicito di contesto (allegati, riepilogo delle decisioni)?
- Ricorda scadenze e regole tra una conversazione e l'altra, o va riassegnato ogni volta?

**Ruoli, stella polare, autonomia**
- Chi possiede cosa, agenti compresi? Cosa non deve toccare l'agente, e di chi è?
- Qual è la stella polare scritta che l'agente tiene come criterio guida? Dove sta scritta?
- Quale livello di autonomia concediamo in questa fase: sola bozza, proposta con approvazione umana o esecuzione controllata? Quale segnale ci farà passare al livello successivo?
- Quali azioni sono irreversibili o esterne (invii, pagamenti, pubblicazioni) e richiedono sempre un'approvazione?

**Pre-controllo (fase 4)**
- Come verificheremo l'output dell'agente prima della revisione umana finale: rubrica esplicita, test automatico o secondo passaggio di un revisore?
- Se il revisore è un altro agente: ha istruzioni indipendenti (avvocato del diavolo) o rischia di assecondare il primo?

**Prontezza organizzativa e avvio**
- Da 1 a 5, quanto sei d'accordo con: informazioni aperte e ricercabili invece che in DM; responsabili scritti, agenti inclusi; strumenti giusti per ogni compagno; un controllo prima che una persona veda il lavoro; una stella polare che tutti possono indicare? (parti dal punto più basso)
- Quali decisioni recenti sono rimaste in chat private o a voce e vanno portate in un documento condiviso?
- Qual è il primo esperimento piccolo e a basso rischio, chi ne risponde e quale segnale osservabile dirà tra una o due settimane che funziona?

## 10. Dati sensibili, verificabilità, eval e benchmark

Dal corso *AI Fluency for Scientists* (`scientific-rigor-and-evals.md`). Le domande già presenti sopra (fonti, ancoraggio, pre-controllo) non si ripetono: qui solo ciò che è nuovo.

**Privacy Gate (fase 1)**
- *I dati sono solo tuoi, o anche di collaboratori, pazienti, clienti, finanziatori, o riguardano brevetti non depositati?*
- *Potrebbero identificare una persona, anche combinando età, CAP, date e condizioni rare?*
- *Il piano che usi (consumer, team, API) copre questa classe di dati? Che uso/retention prevede?* (non assumere il tier)

**Zero-Share (fase 1, se il gate scatta)**
- Puoi descrivermi solo lo schema: colonne, tipi, valori mancanti, dimensioni? (default: sì, con 2-3 righe inventate)
- Dove eseguirai lo script (locale, ambiente autorizzato)? Se dà errore, sanifichi lo stack trace prima di reincollarlo?

**Verificabilità e ruoli (fasi 1-3)**
- *Puoi verificare l'output in pochi minuti, o un errore passerebbe inosservato?* (se no: parti da un caso più verificabile)
- Cosa decidi tu (ipotesi, priorità, decisione finale) e cosa fa l'AI (opzioni, codice, sintesi, critica)?
- Qual è la **decisione reale** e qual è il **sotto-compito** di questo turno? (obiettivo tuo vs obiettivo dell'AI)
- Che sottodominio, che vincoli metodologici e che standard di fonti (es. solo peer-reviewed)?
- Quali conoscenze tacite do per scontate? Vuoi che ti intervisti? (Modalità Intervista)

**Scomposizione e decisione (fasi 1 e 3)**
- Per ogni step: input, processo, output, come lo controlli. Quale passaggio fai "a occhio"? Quale step produce più di un output? L'output dello step N è l'input esatto dello step N+1?
- Quali criteri contano per scegliere, con che pesi (modificabili da te)? Quale dato nuovo ribalterebbe la raccomandazione?

**Memoria e contesto (fase 2)**
- Ripeti spesso lo stesso contesto? Lo salviamo in `CLAUDE.md`/`context.md`?
- Stai confrontando prompt o modelli? Allora la *Memory* va spenta.

**Ambizione (fase 3)**
- *Altitude*: qual è l'obiettivo vero dietro il task? *Depth*: come lo farebbe il massimo esperto? *Range*: quale metodo di un altro campo lo cambierebbe?
- Qual è un compito che ti aspetti fallisca e non hai provato di recente?

**Skill & Eval Forge**
- Hai un input e un output che approvi? Quali correzioni continui a fare a mano sull'output?
- Cosa NON deve fare questa skill (*Out of Scope*)?
- Per l'eval: quali 3 attributi decidono se l'output è accettabile e come si riconoscono PASS e FAIL? Quale riga leggerebbero in modo opposto due valutatori?

**Benchmark (fase 4)**
- Quali 5 task reali (2-3 che riescono con correzioni, 2-3 che oggi falliscono)? Input esatti salvati?
- Quanto costa un errore su questo task (clinico, legale, finanziario, reputazionale)? Da lì: quanti run consecutivi PASS (N) prima di cambiare workflow, e quale controllo umano resta comunque?

**Diligence (fase 5)**
- Prima di inviare: verifichi riga per riga numeri, citazioni e affermazioni? Chi firma risponde di tutto.
- Chi richiede una dichiarazione sull'uso dell'AI (rivista, finanziatore, datore di lavoro, cliente), dove e con che dettaglio?

**Per sintomo**
| Sintomo | Ipotesi | Fix |
|---|---|---|
| "Mi ha dato una risposta che non so controllare" | Contratto di Verificabilità assente | Chiedi codice/passaggi, assunzioni, fonti, mappa dell'incertezza |
| "Mi dice sempre quale opzione scegliere, ma non mi convince" | Decisione delegata (*sycophancy*) | *Decision Modeling*: criteri, pesi, matrice, "cosa indebolirebbe la raccomandazione" |
| "Il nuovo modello sembra migliore" | Un solo run, rumore non misurato | Benchmark a 5 task + *Run It Twice* con Memory spenta |
| "La skill funziona a volte" | Regole implicite mancanti | Delta-rule dal caso nuovo + eval PASS/FAIL con evidenze |
