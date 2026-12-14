# Multiplayer teams playbook — dal single-player al team uomo-agente

Da leggere quando il compito non riguarda una persona sola con la sua chat, ma un **flusso condiviso** da più persone e/o più agenti: agenti che leggono i canali del team, workflow ricorrenti, sotto-agenti con un ruolo, un'organizzazione che sta introducendo agenti. Si basa sul corso Claude Academy *Building Effective Human-Agent Teams* (beta); le formulazioni sono rielaborate. Completa gli altri due livelli: come funziona il modello (`capabilities-diagnostic.md`) e come collaborare 1-a-1 (`fluency-4d-playbook.md`).

## Indice
1. [Single-player o multiplayer: il triage](#1-single-player-o-multiplayer-il-triage)
2. [Le 3 capacità di un agente che è un compagno di squadra](#2-le-3-capacità-di-un-agente-che-è-un-compagno-di-squadra)
3. [I 4 principi di un team uomo-agente sano](#3-i-4-principi-di-un-team-uomo-agente-sano)
4. [Rilascio graduale dell'autonomia](#4-rilascio-graduale-dellautonomia)
5. [Il pre-controllo prima che una persona veda il lavoro](#5-il-pre-controllo-prima-che-una-persona-veda-il-lavoro)
6. [Checklist di prontezza organizzativa (5 punti)](#6-checklist-di-prontezza-organizzativa-5-punti)
7. [Partire piccoli: il piano di due settimane](#7-partire-piccoli-il-piano-di-due-settimane)
8. [Come si innesta nelle 5 fasi](#8-come-si-innesta-nelle-5-fasi)
9. [Un esempio reale: Claude Tag](#9-un-esempio-reale-claude-tag)

## 1. Single-player o multiplayer: il triage

In modalità **single-player** una persona apre una chat privata e usa il modello come assistente personale: il contesto sta nella sua testa e nei suoi copia-incolla. Il costo nascosto è che le decisioni prese in riunione o nei canali comuni non arrivano agli assistenti, e ognuno rispiega a mano vincoli e aggiornamenti.

In modalità **multiplayer** l'unità di lavoro non è la chat individuale ma lo **spazio condiviso del team**: l'agente è un partecipante visibile, che riduce il lavoro di coordinamento e tiene allineati i membri.

**Domanda di triage (fase 1)**: *il compito riguarda solo te, o coinvolge decisioni, documenti o aggiornamenti che devono restare visibili e condivisi con colleghi o altri agenti?*

| Segnale | Lettura |
|---|---|
| "per me", "una tantum", nessun altro userà il risultato | single-player: resta sul percorso normale delle 5 fasi |
| "il team", "ogni settimana", "i colleghi devono vedere", più persone danno istruzioni allo stesso agente | multiplayer: aggiungi ruoli, stella polare, accessi, autonomia, pre-controllo (questo file) |
| un agente passa lavoro a un altro agente | multiplayer tra agenti: tratta ogni passaggio come un *re-supplying* completo (`templates.md` §9) |

## 2. Le 3 capacità di un agente che è un compagno di squadra

Un chatbot tradizionale "è te": usa le tue credenziali, eredita i tuoi permessi e sa solo ciò che incolli. Un agente multiplayer **opera come sé stesso**. Tre capacità lo distinguono:

| Capacità | Chatbot single-player | Agente compagno di squadra |
|---|---|---|
| **Identità e credenziali proprie** | agisce con le chiavi e i permessi dell'utente | ha nome, accesso e permessi propri, calibrati sul ruolo; lascia una traccia del lavoro (*audit trail*) su cui fare *coaching* nel tempo |
| **Memoria condivisa** | ogni chat riparte da zero, o ricorda solo le preferenze di uno | accumula memoria interagendo con tutti: scadenze, regole, decisioni, tra conversazioni diverse |
| **Contesto condiviso** | conosce solo ciò che una persona copia a mano | legge direttamente ciò che il team scrive negli spazi comuni, senza aggiornamenti manuali |

**Esempio dal corso** (team di lancio di un'app): se le tre capacità sono attive, l'agente prepara la checklist il lunedì; il martedì la aggiorna ricordando la data di lancio e la regola di blocco delle modifiche (memoria condivisa); il mercoledì legge nel canale che una funzione è stata tagliata e riadatta il piano del giovedì (contesto condiviso); il giovedì si ferma davanti alla cartella di fatturazione perché le sue credenziali coprono solo il ruolo di tracciamento del lancio (identità e permessi); il venerdì invia il riepilogo senza che nessuno debba rispiegare nulla.

**Esercizio diagnostico "strumento o compagno?"** — per uno strumento AI già in uso:
1. Agisce con nome e login propri o con i tuoi?
2. Ricorda gli obiettivi tra una conversazione e l'altra o riparte da zero?
3. Legge ciò che il team scrive negli spazi condivisi o solo ciò che incolli tu?

Più "no" ci sono, più il lavoro di coordinamento ricade sulle persone. Riflessione utile: quali decisioni recenti del team sono state prese solo a voce e mai scritte?

**Implicazione per il prompt**: se l'agente *non* ha una di queste capacità, non dare per scontato il contesto: progetta un passaggio esplicito (allega le decisioni, scrivi le regole nel prompt, dichiara cosa può e non può toccare).

## 3. I 4 principi di un team uomo-agente sano

Agenti tecnicamente capaci non bastano: servono norme di lavoro esplicite.

| Principio | In pratica | Rischio se manca |
|---|---|---|
| **Ruoli chiari** (*clear roles*) | per iscritto chi possiede cosa, persone **e** agenti, con confini di responsabilità | lavoro duplicato, passaggi confusi, nessuno risponde del risultato |
| **Stella polare scritta** (*written north star*) | un obiettivo condiviso e scritto a cui chiunque, umano o agente, può riferirsi per decidere in modo coerente | né persone né agenti riescono a essere proattivi sul passo successivo |
| **Rilascio graduale** (*gradual release*) | autonomia concessa per gradi: si parte con supervisione e approvazioni, si allarga il perimetro man mano che l'affidabilità è dimostrata | delega prematura ad alto rischio, oppure sfiducia cronica che azzera il valore |
| **Giusto accesso alle informazioni** (*right information access*) | l'agente ha strumenti e documenti che gli servono, né di meno né di più | senza accesso: lavoro superficiale, risposte tirate a indovinare; con troppo: permessi eccessivi (*least privilege* violato) |

Traduzione nel prompt di un agente: **ruolo** (cosa possiede, cosa non tocca), **stella polare** (la frase con cui decide nei casi dubbi), **livello di autonomia** (bozza / proposta con approvazione / esecuzione controllata), **accessi** (quali fonti legge, cosa può scrivere).

## 4. Rilascio graduale dell'autonomia

Il rilascio graduale è la versione di team della scelta *Automation / Augmentation / Agency* (`fluency-4d-playbook.md` §2): la modalità non è fissa, si sposta con la fiducia.

| Livello | L'agente… | L'umano… | Quando passare al successivo |
|---|---|---|---|
| 1. Solo bozza | prepara, non invia né modifica nulla | rivede tutto | gli errori trovati sono rari e di tipo noto |
| 2. Proposta con approvazione | propone l'azione completa e aspetta il via | approva o corregge ogni azione | per N cicli di fila nessuna correzione sostanziale |
| 3. Esecuzione controllata | agisce entro confini scritti e riferisce | controlla a campione e le eccezioni | solo se i confini e il pre-controllo (§5) reggono |

Regole: una **soglia osservabile** per ogni passaggio (es. "tre settimane senza correzioni sostanziali"); azioni **irreversibili o esterne** (invii, pagamenti, pubblicazioni, cancellazioni) restano un livello più in basso del resto, a meno di decisione esplicita dell'umano.

## 5. Il pre-controllo prima che una persona veda il lavoro

Domanda del corso: il lavoro chiave dell'agente può essere verificato prima che arrivi a una persona? Una verifica strutturata a monte riduce il tempo di finalizzazione ed evita che gli umani diventino il collo di bottiglia. Tre forme, anche combinabili:

| Forma | Quando è la migliore | Esempio |
|---|---|---|
| **Rubrica** esplicita | qualità soggettiva ma descrivibile (tono, completezza) | 5 voci sì/no applicate dall'agente stesso prima di consegnare |
| **Test deterministico** | c'è una risposta verificabile (numeri, formato, link, codice) | script che controlla totali, campi obbligatori, link rotti |
| **Secondo agente revisore** | serve un controllo indipendente e il primo agente tende ad assecondarsi (*sycophancy*) | un revisore con istruzioni da avvocato del diavolo e senza il contesto del primo |

Nel prompt: chiedi all'agente di **eseguire il pre-controllo e di allegarne l'esito**, non solo di dichiarare "ho controllato". Il pre-controllo non sostituisce la verifica umana sulle parti ad alto rischio (fase 4: riga di fiducia calibrata): la sposta sui punti che contano.

## 6. Checklist di prontezza organizzativa (5 punti)

Prima di introdurre agenti nel lavoro quotidiano: valutare ogni affermazione da 1 (per niente d'accordo) a 5 (del tutto d'accordo).

1. **Aperto e ricercabile**: le informazioni che servono a persone e agenti sono aperte e ricercabili, non chiuse in documenti privati e messaggi diretti.
2. **Responsabili chiari, agenti compresi**: si può scrivere chi è responsabile di cosa, includendo gli agenti.
3. **Gli strumenti giusti per ogni compagno**: ogni membro, persona o agente, ha gli strumenti e gli accessi di cui ha bisogno.
4. **Un controllo prima che una persona veda il lavoro**: il lavoro chiave dell'agente è verificabile con rubrica, test o secondo agente.
5. **Una stella polare che tutti possono indicare**: esiste un obiettivo scritto di riferimento per tutto il team.

Come usarla: fai valutare i 5 punti (anche a voce, a numeri), individua i **più bassi** e partire da lì. Domande di riflessione: su quale punto il team sarebbe più in disaccordo? Quali informazioni oggi sono private "per abitudine" e potrebbero diventare aperte "per scelta"?

## 7. Partire piccoli: il piano di due settimane

Non rivoluzionare tutto: parti dal punto più debole della checklist e progetta un ciclo breve (ad esempio due settimane). Per ogni intervento:
- **(a) una sola modifica concreta** (es. "le decisioni del lunedì si scrivono nel canale di progetto");
- **(b) un responsabile** con nome;
- **(c) un criterio osservabile** per capire se ha funzionato (es. "l'agente non chiede più le date di consegna").

Chiudi con un solo **esperimento a basso rischio** e il segnale che lo valuta tra una o due settimane.

## 8. Come si innesta nelle 5 fasi

| Fase | Cosa aggiunge il livello team |
|---|---|
| 1 — *Delegation* | triage single/multiplayer (§1); chi sono le persone e gli agenti coinvolti, quali capacità ha l'agente (§2); ruoli e livello di autonomia (§3-§4) |
| 2 — Audit | più passaggi e più mani aumentano il rischio di *Working Memory* (contesto perso tra agenti) e di *sycophancy* tra agente e revisore: dichiaralo |
| 3 — *Description* | il prompt dell'agente porta ruolo, stella polare, accessi, livello di autonomia, cosa fare nei casi dubbi (`templates.md` §16) |
| 4 — *Discernment* | pre-controllo con rubrica, test o secondo agente (§5), poi la riga di fiducia calibrata sulle parti ad alto rischio |
| 5 — *Diligence* | permessi minimi, traccia del lavoro, chi risponde del risultato, cosa va reso aperto o resta riservato; piano di verifica (§7) |

Domande operative da porre (3-4 per turno, mai tutte): `question-bank.md` §9.

## 9. Un esempio reale: Claude Tag

[Claude Tag](https://claude.com/docs/claude-tag/users/getting-started) è Claude che lavora in uno spazio Slack: si assegna il lavoro con `@Claude` in un canale o in un thread e il risultato torna nel thread. Mostra come i principi diventano scelte di prodotto (dalla guida per gli utenti, riassunta):

| Principio o capacità | Come compare |
|---|---|
| Accessi minimi, decisi da una persona | l'amministratore stabilisce a cosa Claude può accedere in ogni canale; chi lo chiama in quel canale ottiene lo stesso accesso |
| Lavoro visibile (traccia) | tutto ciò che Claude fa nel thread è visibile a chi è nel canale, e chiunque può rispondere per orientarlo |
| Contesto condiviso | legge il thread e, se chiamato a metà, i messaggi precedenti; nei canali pubblici può cercare per parola chiave |
| Memoria condivisa | "ricorda per questo canale" salva un'istruzione valida per i thread di tutti |
| Controllo umano | verificare in proporzione alla posta in gioco (un risultato per un cliente o che cambia un sistema merita una lettura attenta) e chiedere all'agente di mostrare il lavoro nel thread; pulsante Stop per interrompere |

Cosa la guida **non** descrive: un flusso di approvazione per singolo task. Se ti serve il livello "proposta con approvazione" (§4), va scritto nel prompt o nelle istruzioni del canale, non dato per scontato. Per i dettagli e i limiti di file e accessi, rimanda alla pagina: può cambiare.
