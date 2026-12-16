# Prove di comportamento

`run_suite.py` lancia 19 casi (75 controlli) in sessioni nuove di Claude Code (`claude -p`, anche a più turni) e controlla le risposte con regole automatiche: attivazione della skill, numero di domande, blocco copiabile, punteggio numerico, termini dei corsi, diagnosi giusta, routing per strumenti esterni, rielaborazione da input grezzo e sicurezza su credenziali/injection. Due casi servono a verificare che la skill **non** si attivi (traduzione, correzione di sintassi).

## Uso

```bash
python extras/lint_skill.py                     # controlli statici offline (YAML, indici, ancore, segreti, matrice hook)
python tests/run_suite.py                       # tutti i casi, modello sonnet
python tests/run_suite.py --model opus          # un altro modello
python tests/run_suite.py --only A-nuovo,C-diagnosi
```

Servono la CLI `claude` installata e autenticata, e la skill installata in `~/.claude/skills/ai-collab-coach`. I risultati finiscono in `tests/results/<caso>.json` e in `tests/report.md`; le sessioni di prova in `tests/runs/`. Ogni giro consuma token del tuo abbonamento o della tua API (19 casi, fino a 2 turni ciascuno).

## Cosa dimostrano e cosa no

- I controlli sono espressioni regolari sul testo: verificano che il metodo sia applicato, non che la risposta sia buona. Per quello serve leggere le risposte.
- Un caso o due per tipo di richiesta, un solo modello alla volta: misurano che il metodo funziona, non quanto sia robusto su richieste molto diverse.
- Se un controllo fallisce, guarda la risposta prima di toccare la skill: due controlli del primo giro erano troppo stretti e sono stati allargati, non la skill cambiata.
- Se in `~/.claude` hai istruzioni globali (per esempio sulla lingua) le risposte ne risentono; `G-inglese` controlla solo che il metodo resti intatto.
