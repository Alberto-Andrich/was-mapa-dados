"""Versões novas dos cartões "Continue a aventura" (perfis) e "Exploradores que passaram por aqui" (destinos). Escreve em v1-novos/, nunca em v1/. Uso: python3 -B monta_v1.py"""
import base64, hashlib, json, os
AQUI = os.path.dirname(os.path.abspath(__file__)) + '/'; V = AQUI + '../../v1/'
le = lambda f: open(V + f, encoding='utf8', newline='').read()
SETE = ['arthur-simoes', 'celso-cavallini', 'marcos-palhares', 'max-fercondini', 'mike-oshea', 'sanner-moraes', 'silvio-martins']
VEL = ['Aventureiro da WAS', 'WAS adventurer', 'Aventurero de la WAS', 'Aventurier de la WAS']; UM = ['Explorador WAS', 'WAS Explorer', 'Explorador WAS', 'Explorateur WAS']
def troca(s, a, b): assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
def dados(f, ausentes):
    d = json.loads(le(f)); assert [k for k in SETE if k not in d['P']] == ausentes
    for k in SETE:
        if k in d['P']:
            assert [t[0] for t in d['P'][k][3]] == VEL, k
            for t, n in zip(d['P'][k][3], UM): t[0] = n
    return json.dumps(d, ensure_ascii=False, separators=(',', ':'))
def grava(f, s):
    assert not os.path.exists(V + f) or le(f) == s, f + ' já existe em v1/ e é diferente: usar outro número'
    p = AQUI + 'v1-novos/' + f; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf8', newline='').write(s)
    print(f, len(s.encode()), 'sha384-' + base64.b64encode(hashlib.sha384(s.encode()).digest()).decode())
G = 'Gerador e guia: ferramentas/exploradores-2200-2026-12-26/. '
grava('sugestoes/wassugestoes06.json', dados('sugestoes/wassugestoes05.json', []))
grava('sugestoes/wascontinue-1.1.7.js', '/* WAS wascontinue 1.1.7 (26/12/2026): = 1.1.6, com os dados em wassugestoes06 (mais 7 Exploradores WAS: Arthur, Celso, Marcos, Max, Mike, Sanner e Silvio). ' + G + 'Desfazer: 1.1.6. */\n' + troca(le('sugestoes/wascontinue-1.1.6.js'), "/v1/sugestoes/wassugestoes05.json'", "/v1/sugestoes/wassugestoes06.json'"))
grava('destinos/wasdestav-dados-5.json', dados('destinos/wasdestav-dados-4.json', ['celso-cavallini', 'marcos-palhares', 'silvio-martins']))
grava('destinos/wasdestav-1.0.5.js', '/* WAS wasdestav 1.0.5 (26/12/2026): = 1.0.4 com os dados-5 (Arthur, Max, Mike e Sanner como Exploradores WAS). ' + G + 'Desfazer: 1.0.4. */\n' + troca(le('destinos/wasdestav-1.0.4.js'), "wasdestav-dados-4.json'", "wasdestav-dados-5.json'"))
