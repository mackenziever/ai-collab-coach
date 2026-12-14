# ai-collab-coach: pubblicazione

**Stato (14/12/2026): il repository è pubblico.** Le voci "da fare" sotto non sono più preliminari: vanno chiuse il prima possibile, perché storia dei commit, email e testo sono già visibili a chiunque.

Questo documento raccoglie l'obiettivo dichiarato, le modalità d'uso previste dalla licenza, la struttura del progetto file per file e la checklist di cosa resta da fare prima e dopo aver reso il repository pubblico. È la fonte di verità sull'intento: se uno dei punti sotto non riflette più la tua intenzione, correggilo qui prima di pubblicare.

## Obiettivo

Il repository (`github.com/mackenziever/ai-collab-coach`) è pubblico. Gli obiettivi della pubblicazione sono:

1. **Mettere a disposizione un metodo, non solo un prompt**: una skill che trasforma i concetti dei tre corsi Claude Academy (4D Framework, 4 proprietà del modello, 4 impronte del fine-tuning, livello team uomo-agente) in un flusso operativo con criteri di passaggio, punteggio ed esempi completi, verificabile da chiunque la installi.
2. **Dimostrare che funziona**: batteria di 12 casi con controlli automatici (26/38 al primo giro, 38/38 dopo le correzioni) e autotest dell'hook. I numeri sono nel README con i limiti dichiarati.
3. **Restare una rielaborazione, non una copia**: la skill non è un prodotto Anthropic e non riporta il testo dei corsi, ma concetti e terminologia. Licenza e attribuzione seguono da questo (vedi sotto).
4. **Tenere bassi i costi di manutenzione**: repo pubblico che accetta segnalazioni ma non promette tempi di risposta (vedi checklist).

## Modalità d'uso previste (licenza)

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), testo completo in [`LICENSE`](LICENSE): la stessa del corso *AI Fluency: Framework and foundations* da cui deriva.

| Chi | Cosa può fare |
|---|---|
| Chiunque | Leggere, clonare, installare la skill e usarla per sé |
| Chi la adatta | Modificarla e ripubblicarla con attribuzione, indicando le modifiche e **con la stessa licenza** (ShareAlike) |
| Uso commerciale diretto | Non concesso (NonCommercial): vendere la skill o includerla in un prodotto o servizio a pagamento richiede un accordo separato |
| Prompt prodotti dalla skill | Liberi: l'output generato per l'utente non è il contenuto della skill |
| Contributor esterni (PR) | Da decidere (vedi checklist): se accetti PR, ogni contributo rientra nella stessa licenza |

NC e SA sono scelte obbligate, non preferenze: derivano dalla licenza del corso. Per passare a una licenza più permissiva (MIT, Apache 2.0) bisogna prima verificare di non riprodurre contenuto coperto da CC BY-NC-SA.

## Struttura del progetto, in dettaglio

```
ai-collab-coach/
├── SKILL.md                         # flusso: triage, 5 fasi con criteri di passaggio, regole, formato delle risposte
├── README.md                        # presentazione, installazione, quando si attiva, prove eseguite, licenza
├── PUBLISHING.md                    # questo file
├── LICENSE                          # CC BY-NC-SA 4.0
├── references/                      # letti dal modello solo quando servono
│   ├── capabilities-diagnostic.md   # continuum capacità-limite, impronte, collisioni, matrice sintomo → rimedio
│   ├── fluency-4d-playbook.md       # 4D, modalità, tecniche, loop Description-Discernment, checklist di Diligence
│   ├── question-bank.md             # domande per fase e per sintomo, trasformazioni debole → solido
│   ├── multiplayer-teams-playbook.md # livello team: single/multiplayer, 4 principi, autonomia graduale, pre-controllo, prontezza
│   ├── audit-scorecard.md           # scheda di 12 voci con punteggio, malus per collisioni, report prima/dopo
│   ├── templates.md                 # template per modalità e tipi di prompt, nota di trasparenza
│   └── worked-examples.md           # 5 sessioni complete, una per tipo di ingresso
└── extras/
    └── trigger-hook.py              # facoltativo: hook UserPromptSubmit che garantisce l'attivazione
```

### Come lavorano insieme

- **`SKILL.md`** è l'unico file caricato all'attivazione. Fa il triage (percorso rapido o completo), guida le cinque fasi e dice quando aprire un file di `references/`: il contesto resta piccolo.
- **Punteggio**: quando l'utente porta un prompt, `SKILL.md` impone di aprire prima `audit-scorecard.md` e di dare sempre i numeri. Senza questa regola il modello stimava a occhio ("punteggio basso").
- **Attivazione**: la descrizione nel frontmatter è l'unico testo che il modello vede nell'elenco delle skill. Con molte skill installate l'elenco supera il budget e la descrizione sparisce: `extras/trigger-hook.py` copre questo caso e ha un autotest (`python extras/trigger-hook.py --selftest`).

## Checklist di pubblicazione (da chiudere ora che il repo è pubblico)

Verificato in questo giro (14/12/2026):

- [x] **Segreti**: nessuna chiave, token, password o `.env` nei file né nella storia (4 commit), controllato con ricerca testuale su tutto l'albero.
- [x] **Percorsi e riferimenti personali**: nessun percorso locale, nessun nome di progetti o strumenti privati. Unica occorrenza dello username: l'URL del repo nel README, voluta.
- [x] **Struttura**: 25/25 controlli (intestazione, indici, link interni, file citati). Autotest dell'hook superato.
- [x] `LICENSE` presente e citata nel README, con attribuzione al corso e dichiarazione "non è un prodotto ufficiale di Anthropic".
- [x] Descrizione GitHub e argomenti (`claude-code`, `claude-skill`, `prompt-engineering`, `ai-fluency`, `prompt-audit`, `llm`) impostati.

Da fare:

- [x] **Licenza del secondo corso (priorità alta)**: la CC BY-NC-SA è confermata solo per *AI Fluency: Framework and foundations*. Per *AI Capabilities and Limitations* non ho verificato la licenza. Controllare i termini d'uso del corso: se non consente la rielaborazione, `capabilities-diagnostic.md` e le parti collegate vanno riscritte con parole proprie o tolte prima di pubblicare. **Esito (14/12/2026)**: nessuna licenza dichiarata sulle pagine del corso (Anthropic Academy, Coursera). Stessa situazione per il terzo corso, *Building Effective Human-Agent Teams* (beta), aggiunto in v0.2.0 senza verificarne i termini sul sito. La skill ne riprende solo concetti e nomi, in parole proprie, e il README lo dichiara. Se Anthropic pubblicasse termini restrittivi, rivalutare.
- [x] **Citazioni dai corsi**: rileggere `references/` e verificare che non ci siano frasi copiate alla lettera dalle schede dei corsi. Le definizioni vanno in parole proprie con rimando al corso; le citazioni letterali, se restano, tra virgolette e attribuite. **Esito**: i testi di `references/` sono rielaborazioni scritte da zero; i PDF di partenza sono analisi personali, non i materiali dei corsi.
- [x] **Email nei commit**: i 4 commit portano `un indirizzo personale` come autore e è già visibile a chiunque guardi i commit. Per nasconderla: attivare "Keep my email address private" in GitHub (Settings → Emails), riscrivere la storia con l'email `noreply` e fare force-push. Farlo presto: ogni fork o clone fatto nel frattempo conserva la vecchia storia. **Fatto**: storia riscritta con `76253404+mackenziever@users.noreply.github.com`, force-push eseguito.
- [x] **Trailer `Co-Authored-By: Claude`** nei commit: decidere se tenerlo (dichiara come è stata scritta la skill) o toglierlo, nella stessa riscrittura della storia. **Deciso**: tenuto, dichiara come è stata scritta la skill.
- [x] **Decidere su Issues e Pull Request**: se sì, aggiungere un `CONTRIBUTING.md` (come proporre un caso di prova, come lanciare l'autotest dell'hook, licenza dei contributi); se no, scrivere nel README "repo pubblico, non accetta PR" e disattivare Issues in Settings. **Deciso**: accettati; `CONTRIBUTING.md` aggiunto e linkato dal README.
- [x] **Prove ripetibili**: la batteria dei 12 casi vive fuori dal repo. Aggiungere una cartella `tests/` con i prompt e i controlli, oppure togliere dal README ogni frase che suggerisce di ripeterle. **Fatto**: `tests/run_suite.py` e `tests/README.md`.
- [x] **Prova da installazione pulita**: clonare in una cartella vuota, installare in un profilo senza altre skill e verificare l'attivazione con `/ai-collab-coach` e a frase libera. Finora provata solo nel profilo di sviluppo. **Fatto (14/12/2026)**: clone dal repo pubblico, autotest hook, sintassi della suite e link interni senza errori.
- [x] **Compatibilità**: l'hook usa `python` e il formato di `settings.json` di Claude Code. Indicare nel README le versioni provate e che su macOS e Linux il comando può essere `python3`. **Fatto**: nel README.
- [x] **Visibilità**: cambiata in pubblico. Da quel momento tutta la storia dei commit, non solo l'ultimo stato, è visibile e copiabile; se la licenza del secondo corso risultasse incompatibile, si può tornare privato (Settings → Danger Zone) mentre si corregge.

## Checklist dopo la pubblicazione

- [x] Primo tag di versione (`v0.1.0`) e un `CHANGELOG.md` minimo, per dare un punto di riferimento stabile. Fatto: `v0.1.0`.
- [x] Release GitHub con il testo del README e l'elenco dei file. Fatto.
- [x] Controllare la scheda "Community standards" di GitHub (README, licenza, contributing, codice di condotta) e completare ciò che manca. Fatto: aggiunti template di issue e PR; resta fuori il codice di condotta, scelta voluta per un progetto così piccolo.
- [x] Se accetti segnalazioni, dichiarare la cadenza ("rispondo quando ho tempo" è meglio del silenzio). Fatto: nel `CONTRIBUTING.md`.
- [ ] Separare la copia di lavoro da quella installata: oggi `~/.claude/skills/ai-collab-coach` è la cartella del repo, quindi ogni modifica di lavoro finisce nel repo.
- [ ] Rieseguire la batteria di prove quando cambia il modello di riferimento o l'hook: la skill dipende dal comportamento del modello.
