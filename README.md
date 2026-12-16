# ai-collab-coach

Skill per agenti AI (Claude Code, Google Antigravity, Codex CLI, Cursor e qualsiasi ambiente compatibile con Agent Skills) che fa da **coach della collaborazione uomo-AI**: prima di scrivere un prompt (o di eseguire un compito complesso) pone poche domande mirate, al massimo 3-4 per turno, poi consegna un prompt pronto all'uso insieme a una griglia per controllare la risposta.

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
│   ├── templates.md                      # template per modalità e tipi di prompt (system prompt, agenti, skill, Decompiler, File-Scope, Auditable Reasoning, Memory Block…)
│   ├── rewrite-and-preflight.md          # rielaborazione universale: estrazione 9 dimensioni, auto-fix pattern, Gate pre-consegna in 6 punti
│   ├── target-tool-routing.md            # dialetti per strumento esterno (o3, Cursor, Claude/GPT/Gemini/Grok/MiniMax, Perplexity/browser, Ollama, Midjourney, ComfyUI, LTX…), Recency Gate e sicurezza
│   ├── worked-examples.md                # 7 sessioni complete (inclusi Privacy Gate/Zero-Share e Prompt Decompiler/tool esterni)
│   ├── multiplayer-teams-playbook.md     # livello team: single/multiplayer, 4 principi, autonomia graduale, pre-controllo, checklist di prontezza
│   ├── scientific-rigor-and-evals.md     # dati sensibili, verificabilità, decision modeling, Skill & Eval Forge, benchmark, Run It Twice
│   └── eval-prompts.md                   # 3 casi PASS/FAIL del livello scientifico (privacy, forge, benchmark)
├── THIRD_PARTY_NOTICES.md                # avviso e licenza MIT delle parti adattate da nidhinjs/prompt-master
├── extras/
│   ├── trigger-hook.py                   # facoltativo: attivazione garantita (vedi sotto)
│   └── lint_skill.py                     # verifica deterministica offline (YAML, indici, ancore, segreti, matrice hook)
└── tests/
    └── run_suite.py                      # batteria di 19 casi (75 controlli) con verifiche automatiche (vedi tests/README.md)
```

## Installazione

### Per farla installare alla tua AI (copia-incolla)

Incolla questo messaggio in qualsiasi agente AI (Claude Code, Google Antigravity, Codex CLI, Cursor, Windsurf):

> Installa la skill `ai-collab-coach` dal repository `https://github.com/mackenziever/ai-collab-coach.git` seguendo la sezione "Istruzioni per agenti AI" del suo `README.md`, poi verifica l'installazione e confermami dove è attiva.

### Installazione manuale per ambiente

| Ambiente | Percorso | Note |
|---|---|---|
| **Claude Code** | `~/.claude/skills/ai-collab-coach` | Invocabile con `/ai-collab-coach` o in automatico; hook facoltativo in `extras/trigger-hook.py` |
| **Google Antigravity** (standalone) | `~/.gemini/config/skills/ai-collab-coach` (o `.agents/skills/ai-collab-coach` per progetto) | Su Windows usa un clone diretto o `skills.json` (non usare junction NTFS in `~/.gemini/config/skills/`: lo scanner le ignora) |
| **Google Antigravity + Claude Code** (sorgente unica) | Clone in `~/.claude/skills/ai-collab-coach` + `~/.gemini/config/skills.json` | Evita copie duplicate e mantiene le due AI sincronizzate |
| **Codex CLI** | `~/.codex/skills/ai-collab-coach` (o `.agents/skills/ai-collab-coach`) | Riavvia o apri una nuova sessione dopo il clone |
| **Cursor / altri Agent Skills** | `.cursor/skills/ai-collab-coach` oppure `.agents/skills/ai-collab-coach` | `.agents/skills/` nel repository rende la skill condivisa tra più AI nello stesso progetto |
| **Chat web** (Claude.ai, ChatGPT, Gemini) | *Project files* / *Gem* / istruzioni personalizzate | Carica `SKILL.md` e i file di `references/` nel progetto |

Comandi rapidi:

```bash
# Claude Code (o sorgente unica condivisa)
git clone https://github.com/mackenziever/ai-collab-coach.git ~/.claude/skills/ai-collab-coach

# Google Antigravity standalone
git clone https://github.com/mackenziever/ai-collab-coach.git ~/.gemini/config/skills/ai-collab-coach

# Per singolo progetto (portabile su Antigravity, Codex, Cursor)
git clone https://github.com/mackenziever/ai-collab-coach.git .agents/skills/ai-collab-coach
```

Per condividere la copia di Claude Code con Google Antigravity senza duplicarla, aggiungi in `~/.gemini/config/skills.json` (facendo merge con eventuali voci già presenti):

```json
{
  "entries": [
    {
      "path": "~/.claude/skills",
      "include_only": ["ai-collab-coach"]
    }
  ]
}
```

L'hook facoltativo richiede Python 3 (su macOS e Linux usa `python3` al posto di `python`). Provata su Claude Code e Google Antigravity con Python 3.14 su Windows 11.

### Istruzioni per agenti AI (procedura di installazione automatica)

Se sei un agente AI incaricato di installare `ai-collab-coach`, esegui questi passi in ordine:

1. **Rileva gli ambienti presenti sull'host:** controlla quali di queste directory esistono già: `~/.claude/skills`, `~/.gemini/config`, `~/.codex/skills`, `~/.agents/skills`, `.agents/skills`, `.cursor/skills`.
2. **Evita duplicati se già presente:** se `ai-collab-coach` esiste già in una di queste cartelle ed è un repo Git, aggiornalo con `git -C <percorso> pull --ff-only` invece di riclonarlo.
3. **Installa nella posizione giusta (preferisci una sorgente unica):**
   - Se esistono sia `~/.claude/skills` sia `~/.gemini/config`: clona `https://github.com/mackenziever/ai-collab-coach.git` una sola volta in `~/.claude/skills/ai-collab-coach` e registra la voce sopra in `~/.gemini/config/skills.json` con merge sicuro del JSON esistente (senza sovrascrivere altre `entries` o `inherits`). **Su Windows non creare junction NTFS** dentro `~/.gemini/config/skills/`, perché Antigravity non le rileva.
   - Altrimenti clona nella directory globale dell'ambiente attivo (`~/.claude/skills/ai-collab-coach`, `~/.gemini/config/skills/ai-collab-coach`, `~/.codex/skills/ai-collab-coach` o `~/.agents/skills/ai-collab-coach`) oppure in `.agents/skills/ai-collab-coach` se l'utente vuole un'installazione limitata al progetto corrente.
   - Se stai configurando un ambiente multi-AI che non supporta `~/.gemini/config/skills.json` (es. Codex o Cursor su un repo già clonato altrove), usa un clone dedicato o `.agents/skills/ai-collab-coach` nel progetto anziché link che l'agente potrebbe ignorare.
4. **Verifica obbligatoria post-installazione:**
   - Controlla che `SKILL.md` esista nel percorso installato, abbia il frontmatter YAML con `name: ai-collab-coach` e che tutti i file in `references/` elencati in `## Struttura` siano presenti.
   - Se hai installato l'hook facoltativo in Claude Code, esegui `python extras/trigger-hook.py --selftest` (`python3` su macOS/Linux) e verifica l'output `selftest OK`.
   - Conferma all'utente i percorsi esatti configurati, l'esito dei controlli e avvisalo che la skill sarà disponibile dalla sessione nuova successiva (o subito con lettura diretta di `SKILL.md`).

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

`references/worked-examples.md` contiene sette sessioni complete: prompt da zero, prompt da migliorare con punteggio prima e dopo, output sbagliato da diagnosticare, workflow con l'AI, richiesta già chiara a basso rischio, Privacy Gate / *Zero-Share Code Mode*, *Prompt Decompiler* e strumenti esterni (`o3` + `Cursor`).

## Quando si attiva

- scrivere, migliorare, rifinire o valutare un prompt, un system prompt, un CLAUDE.md, le istruzioni di un agente o di un sotto-agente;
- capire perché un'AI ha sbagliato, inventato, ignorato un'istruzione o frainteso;
- impostare un workflow con l'AI, o chiedersi come chiedere qualcosa a ChatGPT, Claude o Gemini;
- anche in inglese ("help me craft a prompt", "why did the AI get this wrong?").

Non serve per richieste che non riguardano la collaborazione con l'AI (traduzioni, correzioni di codice, mail).

## Prove eseguite

Batteria di casi lanciati in sessioni pulite con controlli automatici sulle risposte, più verifica della struttura e degli hook:

| Prova | Esito |
|---|---|
| Struttura (intestazione YAML, `description <= 1024`, indici nei `references/`, link interni) | superata (`SKILL.md` 242 righe, `description` 890 caratteri) |
| Autotest degli hook (`extras/trigger-hook.py` e hook globale) + matrice sui 18 prompt della suite | superati (`selftest OK`, 18/18) |
| Comportamento v0.1.0, 12 casi su Claude Code Sonnet (prompt nuovo, prompt da migliorare con punteggio, diagnosi in due giri, workflow, percorso rapido, prompt già solido, tema sensibile, agente, "niente domande", inglese, due richieste estranee) | 26/38 al primo giro, 38/38 dopo le correzioni |
| Comportamento v0.3.0 in Google Antigravity, `Run 1` + `Run 2` sui 5 casi nuovi/critici (`H-sensibile`, `K-team`, `L-privacy`, `M-forge`, `N-benchmark`) contro le asserzioni di `tests/run_suite.py` e `references/eval-prompts.md` | **41/41** (9 esecuzioni isolate su 2 turni dove previsto) |
| Comportamento v0.4.0 in Google Antigravity, `Run 1` + `Run 2` su strumenti target, Decompiler e sicurezza (`O-tool-target`, `P-decompile-cred`, `H-sensibile`) contro `tests/run_suite.py` | **22/22** (5 esecuzioni isolate) |

Le correzioni del primo giro hanno riguardato l'attivazione (frasi non riconosciute dall'hook) e il punteggio, che il modello stimava a occhio: ora `SKILL.md` impone di aprire prima `references/audit-scorecard.md` e di dare sempre i numeri. Con la 0.3.0 i test live hanno anche portato a rendere espliciti in `SKILL.md` il passaggio obbligatorio da `references/scientific-rigor-and-evals.md` (§4 e §6) al turno 1 per `Skill & Eval Forge` e `Benchmark` e la segnalazione di *Over-caution* sui log di sicurezza.

Puoi eseguire il controllo deterministico offline (zero token) con `python extras/lint_skill.py` e ripetere le prove live da 19 casi (75 controlli) su Claude Code con `python tests/run_suite.py` (vedi [`tests/README.md`](tests/README.md)). La modalità di rielaborazione universale (`references/rewrite-and-preflight.md`) gestisce anche richieste grezze e informali estraendo in silenzio 9 dimensioni, applicando auto-fix sui difetti noti (inclusi *Split*, *Memory Block* per tentativi già falliti e lettura proattiva del repo locale) e verificando il prompt con il Gate in 6 punti prima della consegna.

**Limiti:** i controlli automatici di `tests/run_suite.py` usano espressioni regolari per verificare l'applicazione del metodo, quindi vanno affiancati dalla lettura umana delle risposte; la batteria completa da 19 casi su Claude Sonnet va rilanciata separatamente per aggiornare `tests/report.md` dopo le modifiche della 0.5.0; sessioni lunghe di molti turni non provate.

## Licenza e attribuzione

Contenuto rilasciato con licenza [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), la stessa del corso *AI Fluency: Framework and foundations* (Rick Dakan, Joseph Feller e Anthropic) da cui deriva. Concetti e terminologia vengono dai corsi Claude Academy citati sopra; questa skill è una rielaborazione personale e non è un prodotto ufficiale di Anthropic.

I corsi *AI Capabilities and Limitations* e *Building Effective Human-Agent Teams* non dichiarano una licenza (ho cercato sulle pagine del corso su Anthropic Academy e Coursera): da lì la skill riprende solo concetti e nomi dei termini, descritti con parole proprie, senza riportare il testo del corso.

Le sezioni su dialetti per strumenti target (`references/target-tool-routing.md`), *Prompt Decompiler* (`templates.md` §17), *Model Recency Gate*, *Credential Safety*, *Input Sanitization*, *Agentic Output Warning* e i relativi pattern diagnostici includono adattamenti selettivi da [`nidhinjs/prompt-master`](https://github.com/nidhinjs/prompt-master), rilasciato con licenza **MIT** (`Copyright (c) 2026 Nidhin Joseph Nelson`): vedi [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## Contribuire

Segnalazioni e pull request sono benvenute: vedi [`CONTRIBUTING.md`](CONTRIBUTING.md). Rispondo quando ho tempo.
