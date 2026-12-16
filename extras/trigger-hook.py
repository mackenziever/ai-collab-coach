"""Hook UserPromptSubmit facoltativo: fa invocare ai-collab-coach quando il messaggio lo richiede.

Serve quando l'elenco delle skill supera il budget di Claude Code e questa skill compare con il solo nome
(vedi README). Uso: registrarlo in settings.json  |  python trigger-hook.py --selftest
"""
import json
import re
import sys

ASK = re.compile(
    r"(scriv\w*|prepar\w*|miglior\w*|rifin\w*|ottimizz\w*|sistem\w*|correggi\w*|valut\w*|riscriv\w*|dammi|fammi|crea\w*|genera\w*|adatt\w*|scompon\w*|semplific\w*|divid\w*|spezz\w*|rielabor\w*|riformul\w*|trasform\w*)\W+(?:\w+\W+){0,5}prompt"
    r"|system\s+prompt|istruzioni\s+(per|a|di)\s+(un\s+|il\s+|lo\s+|una\s+|mio\s+)?(agente|sotto-?agente|subagent|assistente|chatbot|bot|gpt\w*|modello|claude|chatgpt)"
    r"|prompt\W+(?:\w+\W+){0,3}(miglior\w*|efficac\w*|solid\w*)"
    r"|workflow\s+con\s+(l'|la\s+)?(ai|ia)"
    r"|(team|squadra)\s+uomo-?agente|human-agent\s+team|multiplayer\s+(ai|agent)|agent\w*\s+(?:\w+\s+){0,3}(nel|per il|del)\s+(mio\s+)?(team|gruppo di lavoro|azienda|studio)|(team|squadra|gruppo di lavoro)\W+(?:\w+\W+){0,6}agent\w*\s+(ai|ia)"
    r"|dati\s+(sensibili|riservat\w*|clinic\w*|personali)\W+(?:\w+\W+){0,6}(ai|ia|chatgpt|claude)|(senza|non)\s+(condivider\w*|caricar\w*)\W+(?:\w+\W+){0,3}dati"
    r"|(csv|file|tabella|cartell\w+|dati)\W+(?:\w+\W+){0,6}(clinic\w*|pazient\w*|riservat\w*)"
    r"|(costru\w*|crea\w*|scriv\w*)\W+(?:\w+\W+){0,3}(eval|benchmark)\b|(trasform\w*|fai\w*|crea\w*|farne)\W+(?:\w+\W+){0,6}skill|nuovo\s+modello.{0,40}conviene|conviene.{0,40}nuovo\s+modello"
    r"|(analy[sz]e|build|create)\W+(?:\w+\W+){0,3}(sensitive data|pass/?fail eval|personal benchmark)|(turn|make)\W+(?:\w+\W+){0,4}reusable\s+skill"
    r"|(craft|write|improve|refine|fix|adapt|split|simplify|decompile|break\s+down|rewrite|reword|polish)\w*\W+(?:\w+\W+){0,4}prompt"
    r"|(turn|convert|rewrite)\W+(?:\w+\W+){0,5}into\W+(?:\w+\W+){0,2}prompt"
    r"|why\s+did\s+(the\s+)?(ai|model|chatgpt|claude)\s+(get|make)", re.I)
AI_NAMED = re.compile(r"\b(chatgpt|gpt-?\w*|claude|gemini|copilot|llm|l'ai|l'ia|un'ai|all'ai|all'ia|intelligenza artificiale|the ai|the model)\b", re.I)
AI_FAIL_OR_ASK = re.compile(
    r"(sbagliat\w*|inventat\w*|allucin\w*|non esist\w*|ha capito male|fuori tema"
    r"|ignorat\w*|ha saltato|ha dimenticato|non ha (considerato|letto|visto|tenuto conto|rispettato)"
    r"|come\s+(lo|la|glielo|gliela|gli|le)\s+(chied\w*|dic\w*|scriv\w*|spieg\w*)"
    r"|got (it|this) wrong|made (it|this) up|hallucinat\w*|how (do|should) i ask)", re.I)


def wanted(prompt: str) -> bool:
    if prompt.lstrip().startswith('/'):
        return False  # comando esplicito: l'utente ha gia' scelto
    return bool(ASK.search(prompt) or (AI_NAMED.search(prompt) and AI_FAIL_OR_ASK.search(prompt)))


def main():
    try:
        prompt = str(json.load(sys.stdin).get('prompt', ''))
    except ValueError:
        return
    if wanted(prompt):
        ctx = ("Primo passo: invoca lo strumento Skill con 'ai-collab-coach', anche se la richiesta sembra semplice "
               "(la skill gestisce da se' i casi rapidi). Non invocarla solo se la richiesta chiaramente non c'entra.")
        print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': ctx}}))


def selftest():
    yes = ["aiutami a scrivere un prompt per analizzare un contratto", 'migliora questo prompt',
           'ho chiesto a ChatGPT dei bandi e mi ha dato bandi che non esistono, perché ha sbagliato?',
           "imposta il workflow con l'AI", 'help me craft a prompt', 'why did the AI get this wrong?',
           "l'AI ha ignorato la clausola a pagina 23, perché?", 'scrivi le istruzioni per un sotto-agente',
           'dammi solo il prompt per 5 nomi di cocktail', 'scrivimi il system prompt del chatbot',
           "voglio inserire un agente AI nel mio team di 5 persone", 'how do we build a human-agent team?', "analizza questo CSV di dati clinici senza condividerli con l'AI",
           'costruisci un eval pass/fail per la mia skill', 'crea una skill riutilizzabile da questo lavoro',
           'conviene passare al nuovo modello per i miei task?', 'turn this into a reusable skill', 'ho un CSV con le cartelle cliniche di 300 pazienti: analizzalo',
           'voglio farne una skill che lo faccia da sola', 'il mio team di 6 persone vuole usare un agente AI nel canale condiviso',
           'adatta questo prompt per o3 e per Cursor', 'scomponi e adatta questo prompt per Midjourney',
           'help me adapt this prompt for Cursor', 'split and simplify this prompt',
           'decompile this prompt', 'break down this long prompt',
           'rielabora questa idea in un prompt per Cursor', 'trasforma questo appunto in un prompt',
           'rewrite this rough idea into a prompt for Claude Code']
    no = ['traduci in inglese: buongiorno', 'scrivi una funzione che somma due numeri',
          'il prompt dei comandi di Windows non si apre', '/ai-collab-coach migliora questo prompt',
          "il cliente ha sbagliato l'ordine, scrivigli una mail"]
    assert all(wanted(p) for p in yes), [p for p in yes if not wanted(p)]
    assert not any(wanted(p) for p in no), [p for p in no if wanted(p)]
    print('selftest OK')


if __name__ == '__main__':
    selftest() if '--selftest' in sys.argv else main()
