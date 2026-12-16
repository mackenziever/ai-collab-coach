# Changelog

## 0.5.0 (16/12/2026)

Motore di rielaborazione universale: da qualsiasi input grezzo o informale a un prompt pronto al primo tentativo (adattamenti selettivi da `nidhinjs/prompt-master`, licenza MIT, integrati nel metodo 4D).

- Nuovo `references/rewrite-and-preflight.md`: estrazione silenziosa su 9 dimensioni (inclusi tentativi già provati e falliti), scansione silenziosa e auto-fix dei pattern che bruciano token (Task, Context, Format, Scope, Reasoning, Agentic, *Split* automatico e divieto di tecniche simulate `MoE`/`ToT`/`GoT`/`USC` o CoT nascosto), e Gate pre-consegna in 6 punti (*front-loading* primo 30%, `DEVE`/`MAI`, zero segreti, efficienza token, *First-Try Check*).
- `references/target-tool-routing.md`: aggiunte §6 famiglie frontier generaliste (`Claude`, `GPT/ChatGPT`, `Gemini/Antigravity`, `Grok`, `MiniMax`) e §7 ricerca/orchestrazione e agenti browser (`Perplexity`, `Manus`, `Comet`, `Atlas`, `Claude in Chrome`), più rimando ai template §4 e §18.
- `references/templates.md`: aggiunti `§18 *File-Scope* per IDE e agenti di codice`, `§19 *Auditable Reasoning*` e `§20 *Memory Block* e *Few-Shot XML Lock*`.
- `SKILL.md`, hook (`extras/trigger-hook.py` e hook globale) e `tests/run_suite.py`: nuovo triage di rielaborazione universale, trigger IT/EN (`rielabor*`, `riformul*`, `trasform* ... prompt`, `rewrite`, `reword`, `polish`, `turn ... into ... prompt`) e 19° caso `Q-rewrite-grezzo` (75 controlli totali).

## 0.4.1 (16/12/2026)

Hardening, linter deterministico a zero token e ancoraggio automatico al codebase.

- Hook (`extras/trigger-hook.py` e hook globale): aggiunti trigger inglesi `adapt|split|simplify|decompile|break down` con casi in `--selftest`.
- `SKILL.md` e `references/target-tool-routing.md`: regola di ancoraggio proattivo al codebase locale (`Read`/`Glob`/`Grep` su `CLAUDE.md`, manifest e file citati per inserire percorsi, simboli e comandi di test reali nei prompt per IDE/agenti).
- Nuovo `extras/lint_skill.py`: controllo deterministico offline di YAML, `len(description) <= 1024`, indici/ancore nei `references/`, link interni, segreti e matrice hook sui 18 casi della suite.
- `references/worked-examples.md`: aggiunte 2 sessioni complete (F — Privacy Gate / *Zero-Share*; G — *Prompt Decompiler* + `o3`/`Cursor` + sicurezza).

## 0.4.0 (16/12/2026)

Strumenti target esterni, *Prompt Decompiler* e sicurezza operativa (con adattamenti selettivi da `nidhinjs/prompt-master`, licenza MIT).

- Nuovo `references/target-tool-routing.md`: *Model Recency Gate* (UI vs API), famiglie reasoning nativi (`o3`/`DeepSeek-R1`/`Qwen3`), IDE/agenti a file (`Cursor`, `Windsurf`, `Cline`, `Copilot`, `Codex`, `Claude Code`), modelli locali (`Ollama`/`Llama`/`Mistral`/`Qwen2.5`), immagine/ComfyUI/Reference Editing/3D/voce/workflow ed eccezione esplicita LTX Video (prosa continua).
- `references/templates.md`: stato iniziale/target e strategia di sessione in §4 (*Agency*), puntatore a `target-tool-routing.md` in §11 e nuova sezione §17 *Prompt Decompiler* (`Break down / Adapt / Simplify / Split`).
- `references/capabilities-diagnostic.md` e `question-bank.md`: *context rot*, prompt multi-compito/emotivi, *scope failures* sul codice e routing strumenti target.
- `SKILL.md`: *Credential Safety* (`[ENV_VAR_NAME]`), *Input Sanitization* (dati inerti contro prompt injection), *Agentic Output Warning* e `description` compattata con nuovi trigger.
- `THIRD_PARTY_NOTICES.md` e `README.md`: attribuzione MIT esplicita (`Copyright (c) 2026 Nidhin Joseph Nelson`).
- Casi `O-tool-target` e `P-decompile-cred` in `tests/run_suite.py` (18 casi totali, 70 controlli) e nuovi pattern negli hook.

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
