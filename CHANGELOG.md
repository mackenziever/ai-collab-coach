# Changelog

## 0.3.0 (16/12/2026)

Livello scientifico, dal corso *AI Fluency for Scientists* (beta).

- Nuovo `references/scientific-rigor-and-evals.md`: Privacy Gate e *Zero-Share Code Mode*, contesto minimo e memoria, Contratto di Verificabilità, scomposizione con 3 controlli, *Decision Modeling*, *Skill & Eval Forge*, *Altitude / Depth / Range*, benchmark a 5 task e *Run It Twice*.
- `SKILL.md`: tre modalità di avvio (guidata, diagnostica, Skill & Eval Forge), fase 1 con Privacy Gate, verificabilità e ruoli, fase 2 con memoria, fase 3 con intervista e contratto, fase 4 con draft zero e benchmark, fase 5 con accountability e disclosure.
- Banca di domande §10, `references/eval-prompts.md` (3 casi), casi `L-privacy`, `M-forge`, `N-benchmark` in `tests/run_suite.py`, nuovi pattern dell'hook.

## 0.2.0 (14/12/2026)

Livello team, dal corso *Building Effective Human-Agent Teams* (beta).

- Nuovo `references/multiplayer-teams-playbook.md`: single-player vs multiplayer, le 3 capacità dell'agente compagno di squadra, i 4 principi, rilascio graduale, pre-controllo, checklist di prontezza, piano di due settimane, esempio reale (Claude Tag).
- Fase 1: scelta single-player / multiplayer; fase 4: pre-controllo con rubrica, test o secondo agente.
- Banca di domande §9 (multiplayer e prontezza), template §16 (agente di un team), nuovi pattern dell'hook, caso di prova `K-team` (7/7).

## 0.1.0 (14/12/2026)

Prima versione pubblica.

- Flusso in cinque fasi (Delegation, audit preventivo, Description, Discernment, Diligence) con criteri di passaggio e percorso rapido.
- Scheda di audit con punteggio in percentuale (12 voci, malus per collisioni), template per modalità e tipi di prompt, 5 esempi completi.
- Hook facoltativo di attivazione (`extras/trigger-hook.py`) con autotest.
- Batteria di 12 casi (`tests/run_suite.py`): 26/38 al primo giro, 38/38 dopo le correzioni.
