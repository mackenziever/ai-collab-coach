# Fluency 4D playbook — Delegation, Description, Discernment, Diligence

Fonte unica: corso Claude Academy *AI Fluency: Framework and foundations* (Rick Dakan, Joseph Feller e Anthropic, CC BY-NC-SA 4.0). Il corso non insegna "prompt ad effetto" ma **competenze durevoli**, stabili al cambiare dei modelli. Le liste statiche di trucchi invecchiano; il framework resta.

## Indice
1. [Postura e 4 criteri guida](#1-postura-e-4-criteri-guida)
2. [Le 3 modalità di ingaggio](#2-le-3-modalità-di-ingaggio)
3. [Le 4D in sintesi](#3-le-4d-in-sintesi)
4. [*Delegation*](#4-delegation)
5. [*Description*: Product, Process, Performance](#5-description)
6. [Tecniche di prompting efficaci](#6-tecniche-di-prompting-efficaci)
7. [*Discernment*: Product, Process, Performance](#7-discernment)
8. [Il loop *Description-Discernment*](#8-il-loop-description-discernment)
9. [*Diligence*: Creation, Transparency, Deployment](#9-diligence)
10. [Checklist pre-invio (4D × 4 proprietà)](#10-checklist-pre-invio)
11. [Chiusura: dal prompt riuscito al modello personale](#11-chiusura)

---

## 1. Postura e 4 criteri guida

Collaborare bene con un assistente generativo richiede un cambio di postura: non "dare un comando a un motore di ricerca", ma **gestire un collaboratore linguistico potente ma privo di responsabilità autonoma**.

Quattro criteri guida per valutare ogni intervento dell'AI:
- **Efficacia**: raggiungere uno scopo reale di qualità.
- **Efficienza**: risparmiare tempo e attrito senza creare lavoro extra di correzione.
- **Eticità**: rispettare persone, fonti e contesto.
- **Sicurezza**: evitare danni, fughe di dati e decisioni cieche.

Domanda del corso: *"Quale dei quattro obiettivi conta di più in questa richiesta: qualità del risultato (efficacia), rapidità (efficienza), correttezza verso terzi (eticità) o riduzione del rischio (sicurezza)?"*

Due errori simmetrici da evitare (approfondimento *What is Generative AI?*):
- **Sotto-utilizzazione**: rinunciare all'AI dove eccelle (sintesi, strutturazione, esplorazione).
- **Sovra-fiducia**: accettare senza controllo affermazioni plausibili, dati non verificati, giudizi delicati.

## 2. Le 3 modalità di ingaggio

| Modalità | Cosa fa l'AI | Quando | Effetto sul prompt |
|---|---|---|---|
| ***Automation*** | Esegue un compito definito dall'utente secondo istruzioni chiare e ripetibili | Compito ben definito, ripetibile, criterio di riuscita chiaro | Prompt completo e autosufficiente, formato fisso, nessun dialogo atteso |
| ***Augmentation*** | Uomo e AI lavorano insieme in modo iterativo: bozze, critiche, riformulazioni, scelte umane | Lavoro creativo, strategico o esplorativo; criterio di riuscita che emerge strada facendo | Prompt di avvio + regole del dialogo (fare domande, proporre alternative, fermarsi per le scelte) |
| ***Agency*** | Opera in modo più autonomo per conto dell'utente entro obiettivi, confini e regole stabiliti prima | Compiti multi-passo delegati (agenti, automazioni con strumenti) | Obiettivo, confini, cosa può e non può fare, quando fermarsi e chiedere, come rendicontare |

Domanda del corso: *"Vuoi delegare un'esecuzione diretta (Automation), co-progettare passo per passo (Augmentation) o definire regole perché l'AI agisca entro paletti precisi (Agency)?"*

## 3. Le 4D in sintesi

| Competenza | Sotto-dimensioni | Domanda chiave | Effetto sul prompt |
|---|---|---|---|
| *Delegation* | *Problem Awareness*, *Platform Awareness*, *Task Delegation* | Quale parte tieni sotto giudizio umano e quale modalità usi? | Delimita il perimetro del compito e la modalità di lavoro |
| *Description* | *Product*, *Process*, *Performance Description* | Cosa vuoi ottenere, con quali passaggi di metodo e con quale atteggiamento dell'AI? | Sostituisce richieste vaghe con specifiche su tre livelli |
| *Discernment* | *Product*, *Process*, *Performance Discernment* | Quale errore (contenuto, logica o tono) devi verificare per primo? | Aggiunge criteri di controllo e attiva il loop iterativo |
| *Diligence* | *Creation*, *Transparency*, *Deployment Diligence* | Ci sono dati riservati da escludere o serve una nota di trasparenza? | Protegge riservatezza, verifica finale e responsabilità |

## 4. *Delegation*

La decisione strategica che **precede** la scrittura del prompt: quale parte del lavoro spetta all'umano, quale all'AI e come integrarle.

- ***Problem Awareness***: definire obiettivo, contesto, vincoli, destinatari e posta in gioco **prima** di coinvolgere l'AI.
- ***Platform Awareness***: valutare quali strumenti, modelli e capacità sono davvero adatti al compito, **e quali dati non vanno inseriti**.
- ***Task Delegation***: scomporre un progetto complesso in sotto-attività, assegnando all'AI le parti in cui accelera o arricchisce, e tenendo all'umano direzione creativa, giudizio di valore e decisioni finali.

Domanda del corso (obiettivo ampio o confuso): *"Quali parti di questo progetto vuoi tenere rigorosamente sotto il tuo giudizio umano e quali sotto-compiti concreti possiamo affidare all'AI adesso?"*

Collegamento con le proprietà della macchina: la *Platform Awareness* decide se il compito sta nella zona di alta capacità di un LLM (trasformazione linguistica, sintesi, struttura) o se richiede **strumenti deterministici, ricerca o retrieval** (calcoli esatti, regole rigide, dati recenti o privati). Vedi `capabilities-diagnostic.md` §1 e §4.

## 5. *Description*

La qualità della comunicazione con l'AI, su **tre livelli complementari** (non solo "descrivere l'output"):

- ***Product Description***: cosa deve essere generato — formato, struttura, pubblico, lunghezza, esclusioni, criteri di qualità.
- ***Process Description***: come arrivarci — sequenza di passaggi, ragionamento esplicito, domande preliminari da porre, alternative da confrontare prima di scegliere.
- ***Performance Description***: come l'AI interagisce con l'utente — tono, livello di sintesi, ruolo critico o didattico, gestione esplicita delle incertezze.

Domanda del corso: *"Oltre al risultato finale (Product), vuoi imporre un ordine preciso di ragionamento (Process) e un atteggiamento specifico dell'AI, ad esempio critico o essenziale (Performance)?"*

## 6. Tecniche di prompting efficaci

Approfondimento *Effective prompting techniques*: tecniche **fondative e trasferibili tra modelli**, da attivare **solo quando risolvono un'ambiguità reale** (non formule da applicare sempre):

1. **Contesto essenziale e delimitato**: dare ciò che serve, non tutto.
2. **Criteri di valutazione espliciti** al posto di aggettivi vaghi.
3. **Esempi concreti di riferimento** quando formato o stile contano.
4. **Scomposizione** delle richieste articolate in passaggi verificabili.
5. **Dichiarazione di dubbi e ipotesi mancanti**: chiedere all'AI di elencarli prima o insieme alla risposta.

Si combinano con le tecniche del corso *Capabilities*: *front-loading*, *chunking*, *re-supplying*, ancoraggio alle fonti ("usa solo i dati forniti", "dato non presente"), anti-piaggeria ("trova i punti deboli").

Domanda del corso: *"Hai un breve esempio del risultato ideale che possiamo inserire nel prompt, oppure preferisci che l'AI elenchi prima le ipotesi e i dati mancanti?"*

**Ordine consigliato del prompt finale** (deriva da *front-loading* + 3P):
1. Obiettivo e scopo reale (lo "spirito" della richiesta).
2. Ruolo operativo / atteggiamento (*Performance*).
3. Vincoli inderogabili e criteri di qualità verificabili (*Product*).
4. Passi e regole di verifica, fonti ammesse (*Process*).
5. Formato di uscita (con esempio se serve).
6. Gestione dell'incertezza (cosa fare se manca un dato).
7. Materiali lunghi **in fondo**, delimitati.

## 7. *Discernment*

Valutare criticamente ciò che l'AI produce **senza farsi convincere dalla fluidità linguistica**. Speculare alla *Description*, su tre piani:

- ***Product Discernment***: accuratezza fattuale, coerenza interna, completezza, pertinenza per il destinatario, assenza di omissioni o distorsioni.
- ***Process Discernment***: solidità del percorso logico, passaggi decisivi saltati, premesse non giustificate.
- ***Performance Discernment***: come si comporta l'AI nella conversazione — troppo accondiscendente, prolissa, evasiva o rigida rispetto allo scopo.

Domanda del corso: *"Quando leggerai la risposta, quale aspetto dovrai controllare per primo: esattezza dei contenuti (Product), tenuta del ragionamento (Process) o tono/obiettività (Performance)?"*

**Mini-griglia di controllo** da consegnare insieme al prompt (2-4 voci, ognuna verificabile):
- Product: "ogni cifra compare nel documento fornito?", "i 5 punti richiesti ci sono tutti?"
- Process: "ha confrontato le alternative prima di scegliere?", "le premesse sono quelle date?"
- Performance: "ha segnalato le incertezze?", "ha criticato o solo confermato?"

## 8. Il loop *Description-Discernment*

Il cuore della collaborazione quotidiana non è il "prompt perfetto al primo colpo" ma il **ciclo iterativo**: descrivi (Product, Process, Performance) → valuti la risposta (Product, Process, Performance) → trasformi **ogni difetto osservato** in un affinamento mirato della descrizione successiva.

Riduce la frustrazione: niente riscritture da zero né richieste generiche come "fallo meglio"; ogni turno corregge con precisione l'asse risultato, processo o comportamento.

Domanda del corso (output insoddisfacente): *"Nel risultato appena ottenuto, cosa non funziona esattamente: il contenuto finale, il metodo seguito o il modo in cui l'AI ti ha risposto?"*

Mappatura difetto → correzione della *Description*:
| Difetto osservato (*Discernment*) | Asse da correggere (*Description*) | Esempio di affinamento |
|---|---|---|
| Contenuto sbagliato, incompleto, fuori pubblico | *Product* | Aggiungere criterio verificabile, esclusione, pubblico esplicito, esempio |
| Ragionamento saltato, premesse inventate, deriva | *Process* | Imporre passi con output intermedi, fonti ammesse, "prima elenca le premesse" |
| Tono accondiscendente, prolisso, evasivo, rigido | *Performance* | Ruolo critico, limite di lunghezza, obbligo di dichiarare incertezze |

## 9. *Diligence*

La responsabilità umana sull'intero ciclo:
- ***Creation Diligence***: scegliere strumenti, dati e modalità di co-creazione in modo lecito, rispettoso di riservatezza, proprietà intellettuale e integrità del lavoro.
- ***Transparency Diligence***: comunicare in modo onesto e **proporzionato al contesto** come l'AI ha contribuito (sul modello della *AI diligence statement*).
- ***Deployment Diligence***: verificare, correggere e approvare il risultato **prima** di pubblicarlo, inviarlo o usarlo per decisioni reali, mantenendo la responsabilità finale.

Domanda del corso (output destinato all'esterno): *"Questo output verrà condiviso con clienti, colleghi o pubblico? Serve rimuovere dati sensibili e aggiungere una breve nota di trasparenza sul ruolo dell'AI?"*

**Checklist di *Diligence*** (spuntare prima di usare l'output):
- [ ] Nel prompt non ci sono dati che non dovevano entrarci (riservati, personali, di terzi). (*Creation*)
- [ ] Fonti e materiali usati sono leciti e attribuibili. (*Creation*)
- [ ] Ho deciso se e come dichiarare il contributo dell'AI, in proporzione al contesto. (*Transparency*)
- [ ] Ho verificato i punti indicati dalla griglia di *Discernment* prima di pubblicare/inviare/decidere. (*Deployment*)
- [ ] Mi assumo la responsabilità finale: il tono sicuro del modello non ha sostituito la mia verifica. (*Deployment*)

## 10. Checklist pre-invio

Unisce le competenze umane (4D) alle proprietà della macchina (corso *Capabilities*):
- ***Delegation***: il compito sta nella zona di alta capacità del modello o richiede giudizio umano, dati privati o strumenti esterni?
- ***Description***: ho fatto *front-loading* delle istruzioni chiave, esplicitato lo spirito dell'obiettivo e definito criteri di output concreti e verificabili?
- ***Discernment***: so già quali parti della risposta possono soffrire di fabbricazione, *knowledge cutoff* o *reasoning drift*, e come le verificherò?
- ***Diligence***: ho evitato di fidarmi del tono sicuro del modello, assumendomi la responsabilità finale di accuratezza e uso etico?

## 11. Chiusura

Il messaggio conclusivo del corso: l'AI **amplifica la chiarezza di pensiero** di chi la guida. Più sono nitide delega, descrizione, discernimento e diligenza, più la collaborazione resta affidabile al cambiare degli strumenti.

A fine sessione il coach propone **una riga di sintesi riusabile** (obiettivo, vincoli, controlli che hanno funzionato) per trasformare i prompt riusciti in modelli personali consolidati. Formato suggerito:
`[tipo di compito] — modalità: … | vincoli chiave: … | fonte/ancoraggio: … | controllo che ha funzionato: …`
