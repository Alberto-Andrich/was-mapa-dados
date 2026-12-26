"""Larkya La: 5.106 m com a divergência. Lê v1/ e grava só dentro desta pasta. Uso: python3 gera_altitudes.py"""
import json, os
AQ = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(AQ))
le = lambda p: open(os.path.join(R, p), encoding='utf8').read()
def grava(p, s):
    p = os.path.join(AQ, p); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf8').write(s)
def troca(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)
N = [
 'Passo Larkya La, no circuito do Manaslu: 5.106 m na maioria das fontes; alguns mapas e agências dão 5.135 ou 5.160 m. Noite em Dharamsala (cume: 8.163 m).',
 'Larkya La pass, on the Manaslu Circuit: 5,106 m in most sources; some maps and agencies give 5,135 or 5,160 m. Night in Dharamsala (summit: 8,163 m).',
 'Paso Larkya La, en el circuito del Manaslu: 5.106 m en la mayoría de las fuentes; algunos mapas y agencias dan 5.135 o 5.160 m. Noche en Dharamsala (cumbre: 8.163 m).',
 'Col du Larkya La, sur le tour du Manaslu : 5 106 m selon la plupart des sources ; certaines cartes et agences donnent 5 135 ou 5 160 m. Nuit à Dharamsala (sommet : 8 163 m).']
s = le('v1/saude/altitudes-2.json'); m = json.loads(s)['manaslu']
s = troca(s, '"manaslu":{"c":["np"],"m":5160,', '"manaslu":{"c":["np"],"m":5106,')
sep = '\u00a0' if '\u00a0' in m['n'][3] else ' '
for i in range(4):
    novo = N[i]
    if i == 3:   # mesmos espaços especiais do texto antigo
        import re
        novo = re.sub(r'(?<=\d) (?=\d{3})', '\u202f' if '\u202f' in m['n'][3] else sep, novo)
        novo = re.sub(r'(?<=\d) m\b| (?=[:;])', lambda x: x.group().replace(' ', '\u00a0'), novo)
    s = troca(s, json.dumps(m['n'][i], ensure_ascii=False), json.dumps(novo, ensure_ascii=False))
json.loads(s); grava('v1/saude/altitudes-3.json', s)
s = le('v1/destinos/servicos-destino-1.0.3.js')
s = '/* servicos-destino 1.0.4 (26/12/2026): = 1.0.3 + altitudes-3.json (Larkya La, no Manaslu: 5.106 m, com a divergência dita na caixa). Desfazer: 1.0.3. */\n' + troca(s, '/v1/saude/altitudes-2.json', '/v1/saude/altitudes-3.json')
grava('v1/destinos/servicos-destino-1.0.4.js', s)
s = le('v1/saude/saude-1.0.7.js')
s = '/* saude-1.0.8 (26/12/2026): = 1.0.7 + altitudes-3.json (Larkya La, no Manaslu: 5.106 m, com a divergência dita na nota). Desfazer: 1.0.7. */\n' + troca(s, "jget('altitudes-2')", "jget('altitudes-3')")
grava('v1/saude/saude-1.0.8.js', s)
# cópia corrigida da fonte (ferramentas/destinos/conta2/altitudes.json)
s = le('ferramentas/destinos/conta2/altitudes.json'); d = json.loads(s); k = d['manaslu']
n3 = json.loads(open(os.path.join(AQ, 'v1/saude/altitudes-3.json'), encoding='utf8').read())['manaslu']['n']
k['max_m'] = 5106; k['nota'] = dict(zip(['pt', 'en', 'es', 'fr'], n3)); k['conferido'] = '2026-12-25'
k['fontes'].insert(1, 'https://en.wikipedia.org/wiki/Larkya_La')
grava('ferramentas/destinos/conta2/altitudes.json', json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if s.endswith('\n') else ''))
