# Contribuire

Segnalazioni e proposte sono benvenute; rispondo quando ho tempo, senza una cadenza garantita.

## Cosa è utile

- **Un caso in cui la skill sbaglia**: apri una issue con la richiesta esatta, la risposta ottenuta, il modello usato e cosa ti aspettavi. Un caso reale vale più di un'opinione.
- **Una frase che non attiva la skill**: indica la frase e se hai usato `extras/trigger-hook.py`.
- **Un caso di prova nuovo**: aggiungilo a `CASES` in `tests/run_suite.py` con i suoi controlli, e allega l'esito.
- **Correzioni a testi e link** nei file di `references/`.

## Prima di aprire una pull request

1. Se tocchi l'hook: `python extras/trigger-hook.py --selftest` deve passare.
2. Se tocchi `SKILL.md` o `references/`: rilancia `python tests/run_suite.py` e riporta il totale nella descrizione. Se un controllo fallisce, spiega perché (skill o controllo troppo stretto).
3. Scrivi con parole tue: non incollare testo dei corsi Claude Academy, solo concetti e termini con il rimando al corso.
4. Una modifica per pull request, con il motivo nella descrizione.

## Licenza dei contributi

Il progetto è sotto [CC BY-NC-SA 4.0](LICENSE). Inviando una pull request accetti che il tuo contributo sia rilasciato con la stessa licenza.
