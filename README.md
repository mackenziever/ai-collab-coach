# ai-collab-coach

Skill per Claude Code che fa da **coach della collaborazione uomo-AI**: prima di scrivere un prompt (o di eseguire un compito complesso) pone poche domande mirate, al massimo 3-4 per turno, poi consegna un prompt pronto all'uso insieme a una griglia per controllare la risposta.

Si basa esclusivamente su due corsi Claude Academy:
- *AI Capabilities and Limitations*: le 4 proprietà del modello (*Next Token Prediction*, *Knowledge*, *Working Memory*, *Steerability*), le impronte del fine-tuning (*sycophancy*, *verbosity*, *over-caution*, *loose confidence calibration*) e le collisioni tra proprietà;
- *AI Fluency: Framework and foundations*: il 4D Framework (*Delegation*, *Description*, *Discernment*, *Diligence*), le modalità *Automation / Augmentation / Agency* e il loop *Description-Discernment*.

## Cosa fa

Cinque fasi, ognuna con un criterio di passaggio esplicito:

1. **Delegation**: risultato reale, strumento giusto (LLM o strumento deterministico, ricerca, retrieval), modalità di ingaggio.
2. **Audit preventivo**: dove il compito cade sui 4 continuum capacità-limite e quali impronte del fine-tuning vanno neutralizzate.
3. **Description**: *Product*, *Process* e *Performance* raccolti con domande brevi; il prompt arriva in un blocco copiabile con 2-3 righe sulle scelte fatte.
4. **Discernment**: una mini-griglia di controllo e una riga di fiducia calibrata. Se l'output è sbagliato, il coach fa una diagnosi in 3 passi e propone un affinamento mirato, non una riscrittura.
5. **Diligence**: dati sensibili, nota di trasparenza, verifica prima dell'uso e una riga di sintesi riusabile.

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
│   └── worked-examples.md                # 5 sessioni complete, una per ogni tipo di richiesta
└── extras/
    └── trigger-hook.py                   # facoltativo: attivazione garantita (vedi sotto)
```

## Installazione

```bash
git clone https://github.com/mackenziever/ai-collab-coach.git ~/.claude/skills/ai-collab-coach
```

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

## Licenza e attribuzione

Contenuto rilasciato con licenza [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), la stessa del corso *AI Fluency: Framework and foundations* (Rick Dakan, Joseph Feller e Anthropic) da cui deriva. Concetti e terminologia vengono dai corsi Claude Academy citati sopra; questa skill è una rielaborazione personale e non è un prodotto ufficiale di Anthropic.
