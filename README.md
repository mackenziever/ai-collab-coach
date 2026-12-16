# ai-collab-coach

Skill per Claude Code che fa da **coach della collaborazione uomo-AI**: prima di scrivere un prompt (o di eseguire un compito complesso) pone poche domande mirate, al massimo 3-4 per turno, poi consegna un prompt pronto all'uso insieme a una griglia per controllare la risposta.

Si basa esclusivamente su quattro corsi Claude Academy:
- *AI Capabilities and Limitations*: le 4 proprietà del modello (*Next Token Prediction*, *Knowledge*, *Working Memory*, *Steerability*), le impronte del fine-tuning (*sycophancy*, *verbosity*, *over-caution*, *loose confidence calibration*) e le collisioni tra proprietà;
- *Building Effective Human-Agent Teams* (beta): dal single-player al multiplayer AI, le 3 capacità di un agente compagno di squadra, i 4 principi di un team sano (ruoli chiari, stella polare scritta, rilascio graduale, giusto accesso alle informazioni) e la checklist di prontezza in 5 punti;
- *AI Fluency for Scientists* (beta): Privacy Gate a 3 domande e *Zero-Share Code Mode* per dati riservati, Contratto di Verificabilità, *Decision Modeling*, eval PASS/FAIL a 4 passi, benchmark personale a 5 task con *Run It Twice* e regole decisionali pre-impostate;
- *AI Fluency: Framework and foundations*: il 4D Framework (*Delegation*, *Description*, *Discernment*, *Diligence*), le modalità *Automation / Augmentation / Agency* e il loop *Description-Discernment*.

## Cosa fa

Cinque fasi, ognuna con un criterio di passaggio esplicito:

1. **Delegation**: risultato reale, strumento giusto (LLM o strumento deterministico, ricerca, retrieval), modalità di ingaggio.
2. **Audit preventivo**: dove il compito cade sui 4 continuum capacità-limite e quali impronte del fine-tuning vanno neutralizzate.
3. **Description**: *Product*, *Process* e *Performance* raccolti con domande brevi; il prompt arriva in un blocco copiabile con 2-3 righe sulle scelte fatte.
4. **Discernment**: una mini-griglia di controllo e una riga di fiducia calibrata. Se l'output è sbagliato, il coach fa una diagnosi in 3 passi e propone un affinamento mirato, non una riscrittura.
5. **Diligence**: dati sensibili, nota di trasparenza, verifica prima dell'uso e una riga di sintesi riusabile.

Se il compito riguarda un team o più agenti (un agente nel canale condiviso, un workflow ricorrente), la fase 1 aggiunge il triage single-player / multiplayer: ruoli scritti, stella polare, livello di autonomia (bozza, proposta con approvazione, esecuzione controllata), accessi minimi, e la fase 4 un pre-controllo (rubrica, test o secondo agente) prima che una persona veda il lavoro.

Tre modalità di avvio: **guidata** (intervista breve, default), **diagnostica** (prompt o output fallito) e **Skill & Eval Forge**, che trasforma un lavoro già fatto bene in una skill con rubrica PASS/FAIL e mini-benchmark. Se i dati sono riservati, la fase 1 pone il Privacy Gate e passa a *Zero-Share*: nessun dato reale nel prompt, solo lo schema e uno script da eseguire in locale.

Se la richiesta è già chiara e a basso rischio, il coach salta le domande, dichiara i default che ha adottato e consegna subito il prompt.

Quando porti un prompt già scritto, il coach lo valuta con una scheda di 12 voci (4D, 4 proprietà del modello, 4 impronte del fine-tuning, più un malus per le collisioni) e ti mostra il punteggio prima e dopo la riscrittura, così il miglioramento si misura e non si dichiara.

Ha template pronti per le tre modalità (*Automation*, *Augmentation*, *Agency*) e per i tipi di prompt con regole proprie: system prompt e CLAUDE.md, istruzioni per agenti e sotto-agenti, descrizioni di skill, prompt per altri strumenti AI, ripresa di un lavoro in una nuova sessione, nota di trasparenza sull'uso dell'AI.

## Struttura

```
ai-collab-coach/
├── SKILL.md                              # flusso in 5 fasi, regole del coach, formato delle risposte
├── references/
│   ├── capabilities-diagnostic.md        # continuum, impronte, collisioni, matrice sintomo → fix
│   ├── fluency-4d-playbook.md            # 4D, modalità, tecniche, loop, checklist di Diligence
│   ├── question-bank.md                  # domande per fase e per sintomo, trasformazioni debole → solido
│   ├── audit-scorecard.md                # punteggio di un prompt (4D × 4 proprietà × 4 impronte), report prima/dopo
│   ├── templates.md                      # template per modalità e tipi di prompt (system prompt, agenti, skill…), nota di trasparenza
│   ├── worked-examples.md                # 5 sessioni complete, una per ogni tipo di richiesta
│   ├── multiplayer-teams-playbook.md     # livello team: single/multiplayer, 4 principi, autonomia graduale, pre-controllo, checklist di prontezza
│   ├── scientific-rigor-and-evals.md     # dati sensibili, verificabilità, decision modeling, Skill & Eval Forge, benchmark, Run It Twice
│   └── eval-prompts.md                   # 3 casi PASS/FAIL del livello scientifico (privacy, forge, benchmark)
├── extras/
│   └── trigger-hook.py                   # facoltativo: attivazione garantita (vedi sotto)
└── tests/
    └── run_suite.py                      # batteria di 16 casi con controlli automatici (vedi tests/README.md)
```

## Installazione

```bash
git clone https://github.com/mackenziever/ai-collab-coach.git ~/.claude/skills/ai-collab-coach
```

Richiede Claude Code. L'hook facoltativo richiede Python 3 (su macOS e Linux usa `python3` al posto di `python` nel comando). Provata su Claude Code con Python 3.14 su Windows 11.

Puoi invocarla esplicitamente con `/ai-collab-coach` oppure lasciare che Claude Code la scelga da solo quando chiedi di scrivere, migliorare o diagnosticare un prompt.

## Se la skill non si attiva da sola

Claude Code inserisce nel prompt l'elenco delle skill entro un budget di caratteri: circa l'1% del contesto, quindi ~8.000 caratteri con 200k di contesto. Se hai molte skill installate, l'elenco supera il budget e la descrizione resta solo alle skill più usate. Una skill nuova compare allora con il solo nome, e il modello non la sceglie (lo abbiamo verificato intercettando il prompt).

Ci sono due rimedi:
- alzare `skillListingBudgetFraction` nelle impostazioni (costa token a ogni sessione);
- usare `extras/trigger-hook.py`, un hook `UserPromptSubmit` che riconosce le frasi tipiche ("aiutami a scrivere un prompt", "perché l'AI ha sbagliato", "help me craft a prompt"…) e indica al modello di invocare la skill. Nelle prove è passato da 0 attivazioni su 2 a 2 su 2.

Per registrare l'hook, in `~/.claude/settings.json`:

```json
"hooks": {
  "UserPromptSubmit": [
    { "hooks": [ { "type": "command", "command": "python ~/.claude/skills/ai-collab-coach/extras/trigger-hook.py", "timeout": 5 } ] }
  ]
}
```

Prima di registrarlo puoi verificarlo con `python extras/trigger-hook.py --selftest`.

## Esempio d'uso

Richiesta: *"aiutami a scrivere un prompt per far analizzare all'AI un contratto di 40 pagine"*.

Il coach chiede al massimo 3-4 cose (che decisione serve prendere, che parti contano, che formato vuoi), poi consegna:
- il prompt in un blocco copiabile, con il documento in cima e la domanda in fondo (*front-loading*), l'istruzione di citare la clausola per ogni affermazione e il permesso esplicito di dire "non lo so";
- una griglia di controllo per la risposta (citazioni verificabili, clausole saltate, sicurezza dichiarata ma non motivata);
- una riga di fiducia calibrata: cosa fidarsi, cosa verificare a mano.

`references/worked-examples.md` contiene cinque sessioni complete, una per tipo di ingresso: prompt da zero, prompt da migliorare con punteggio prima e dopo, output sbagliato da diagnosticare, workflow con l'AI, richiesta già chiara a basso rischio.

## Quando si attiva

- scrivere, migliorare, rifinire o valutare un prompt, un system prompt, un CLAUDE.md, le istruzioni di un agente o di un sotto-agente;
- capire perché un'AI ha sbagliato, inventato, ignorato un'istruzione o frainteso;
- impostare un workflow con l'AI, o chiedersi come chiedere qualcosa a ChatGPT, Claude o Gemini;
- anche in inglese ("help me craft a prompt", "why did the AI get this wrong?").

Non serve per richieste che non riguardano la collaborazione con l'AI (traduzioni, correzioni di codice, mail).

## Prove eseguite

Batteria di 12 casi lanciati in sessioni pulite con controlli automatici sulle risposte, più verifica della struttura:

| Prova | Esito |
|---|---|
| Struttura (intestazione, indici, link interni, file citati) | 25/25 |
| Autotest dei due hook | superati |
| Comportamento, 12 casi (prompt nuovo, prompt da migliorare con punteggio, diagnosi in due giri, workflow, percorso rapido, prompt già solido, tema sensibile, agente, "niente domande", inglese, due richieste estranee) | 26/38 al primo giro, 38/38 dopo le correzioni |

Le correzioni del primo giro hanno riguardato l'attivazione (frasi non riconosciute dall'hook) e il punteggio, che il modello stimava a occhio: ora `SKILL.md` impone di aprire prima `references/audit-scorecard.md` e di dare sempre i numeri.

Puoi ripetere le prove con `python tests/run_suite.py` (vedi [`tests/README.md`](tests/README.md)).

**Limiti:** prove fatte su un solo modello (Sonnet) con un caso o due per tipo, quindi dimostrano che il metodo funziona, non quanto sia robusto su richieste molto diverse; i controlli sono espressioni regolari, non un giudizio umano; sessioni lunghe di molti turni non provate.

## Licenza e attribuzione

Contenuto rilasciato con licenza [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), la stessa del corso *AI Fluency: Framework and foundations* (Rick Dakan, Joseph Feller e Anthropic) da cui deriva. Concetti e terminologia vengono dai corsi Claude Academy citati sopra; questa skill è una rielaborazione personale e non è un prodotto ufficiale di Anthropic.

I corsi *AI Capabilities and Limitations* e *Building Effective Human-Agent Teams* non dichiarano una licenza (ho cercato sulle pagine del corso su Anthropic Academy e Coursera): da lì la skill riprende solo concetti e nomi dei termini, descritti con parole proprie, senza riportare il testo del corso.

## Contribuire

Segnalazioni e pull request sono benvenute: vedi [`CONTRIBUTING.md`](CONTRIBUTING.md). Rispondo quando ho tempo.
