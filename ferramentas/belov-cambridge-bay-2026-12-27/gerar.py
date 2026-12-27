"""Acerta a rota belov-2022 no mapa, no globo, na linha do tempo e na ficha do explorador (27/12/2026).
Uso, na raiz: python3 -B ferramentas/belov-cambridge-bay-2026-12-27/gerar.py [mostrar|aplicar|desfazer]
aplicar: arquivos versionados ganham versão nova (nunca por cima de outro conteúdo); os de nome fixo mudam no lugar. desfazer: volta só os de nome fixo.
O mini-mapa do perfil (v150) sai de ferramentas/exploradores-16-2026-12-27/gerar_mini.py, com os mesmos textos."""
import base64, hashlib, json, os, subprocess, sys
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); from textos import *
R = os.path.abspath(B + '/../..') + '/'; MODO = sys.argv[1] if len(sys.argv) > 1 else 'mostrar'; assert MODO in ('mostrar', 'aplicar', 'desfazer')
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')); le = lambda p: open(R + p, encoding='utf-8', newline='').read()
def troca(s, a, b, n=1): assert s.count(a) == n, (s.count(a), n, a[:120]); return s.replace(a, b)
def fnv(t):  # chave do francês na linha do tempo: FNV-1a dos bytes UTF-8 da frase em português
    h = 0x811c9dc5
    for c in t.encode(): h = ((h ^ c) * 16777619) & 0xffffffff
    return '%08x' % h
novos, lugar = {}, {}
# 1. versões novas
r = next(x for x in json.loads(le('v1/mapa-rotas-v4.json'))['rotas'] if x['id'] == 'belov-2022'); TV = r['txt']; TN = troca(TV, *MEIO[0])
novos['v1/mapa-rotas-v5.json'] = troca(le('v1/mapa-rotas-v4.json'), J(TV), J(TN))
PV, PN = J(DATA_V) + ',' + J(PT_V2), J(DATA_N) + ',' + J(PT_N)
novos['v1/mapa-paradas-v4.json'] = troca(le('v1/mapa-paradas-v3.json'), PV, PN)
for i, l in enumerate(LG[1:], 1):  # dicionário: frase nova entra, a antiga fica (mapas antigos ainda usam)
    s = le(f'v1/i18n/dados-v9-{l}.json'); v = json.loads(s)[TV]; velha = J(TV) + ':' + J(v)
    novos[f'v1/i18n/dados-v10-{l}.json'] = troca(s, velha, J(TN) + ':' + J(troca(v, *MEIO[i])) + ',' + velha)
s = le('v1/mapa-aventura/mapa-aventura-v113.js')
for a, b in (("GHB+'mapa-rotas-v4.json'", "GHB+'mapa-rotas-v5.json'"), ("pegaJ(GHB+'mapa-paradas-v3.json')", "pegaJ(GHB+'mapa-paradas-v4.json')"), ("i18n/dados-v9-'+LDAD", "i18n/dados-v10-'+LDAD")): s = troca(s, a, b)
novos['v1/mapa-aventura/mapa-aventura-v114.js'] = '/* mapa-aventura-v114 (27/12/2026): = mapa-aventura-v113 + mapa-rotas-v5, mapa-paradas-v4 e dados-v10 (Aleixo Belov em Cambridge Bay: agosto de 2022; os dez dias no gelo foram antes, no norte do Alasca). Código igual. Gerador e guia: ferramentas/belov-cambridge-bay-2026-12-27/. Desfazer: voltar para mapa-aventura-v113.js. */\n' + s
# 2. nome fixo, no lugar
lugar['v1/rotas-paradas.json'] = [(PV, PN, 1)]
for p in ('v1/rotas-indice.json', 'v1/rotas-indice-v2.json', 'v1/globo-tempo/globo-tempo-dados.json'): lugar[p] = [(a, b, 1) for a, b in MEIO]
lugar['v1/linha-do-tempo/linha-do-tempo-detalhes.json'] = [(a, b, 1) for a, b in MEIO[:3] + LONGO]
F = json.loads(le('v1/i18n/dados-v9-fr.json'))[TV]; kv, kn = fnv(TV), fnv(TN); velha = f'"{kv}":' + J(F); lugar['v1/linha-do-tempo/linha-do-tempo-fr.json'] = [(velha, f'"{kn}":' + J(troca(F, *MEIO[3])) + ',' + velha, 1)]
bl = lambda k, d, i: ''.join(f'\n     "{l}": {json.dumps(d[l], ensure_ascii=False)}' + (',' if l != 'fr' else '') for l in LG)
vj = 'ferramentas/mapa-exploradores/fichas/vida.json'; s = le(vj); x = json.loads(s)['aleixo-belov'][4]; assert x['nome']['pt'] == 'Cambridge Bay'
lugar[vj] = [(json.dumps(DATA_V[l], ensure_ascii=False), json.dumps(DATA_N[l], ensure_ascii=False), 'data', l) for l in LG] + [(PT_V[l], PT_N[l], 1) for l in LG]
def aplica(p, s, volta=False):
    for t in lugar[p]:
        if len(t) == 4:  # "set. 2022" existe em outras fichas: troca só dentro do bloco de Cambridge Bay do Belov
            i = s.index('"aleixo-belov"'); i = s.index('"Cambridge Bay"', i); f = s.index('"texto"', i); a, b = (t[1], t[0]) if volta else t[:2]
            c = f'"{t[3]}": '; m = s[i:f]; assert m.count(c + a) == 1, (p, t); s = s[:i] + m.replace(c + a, c + b) + s[f:]
        else:
            a, b = (t[1], t[0]) if volta else t[:2]; s = troca(s, a, b, t[2])
    json.loads(s); return s
def feito(p, s):
    try: return aplica(p, aplica(p, s, True)) == s
    except AssertionError: return False
somas = {}
for p, s in novos.items():
    if p.endswith('.json'): json.loads(s)
    d = s.encode(); somas[p] = 'sha384-' + base64.b64encode(hashlib.sha384(d).digest()).decode()
    if MODO == 'aplicar':
        if os.path.exists(R + p) and open(R + p, 'rb').read() != d: sys.exit('já existe, diferente: ' + p)
        open(R + p, 'wb').write(d)
        if p.endswith('.js'): q = subprocess.run(['node', '--check', R + p], capture_output=True, text=True); assert q.returncode == 0, q.stderr
    print('versão nova', p, len(d), 'bytes')
for p in lugar:
    s = le(p); ja = feito(p, s)
    if MODO == 'desfazer': n = aplica(p, s, True) if ja else s
    else: n = s if ja else aplica(p, s)
    print('no lugar', p, '(já trocado)' if ja and MODO != 'desfazer' else '')
    if MODO != 'mostrar' and n != s: open(R + p, 'w', encoding='utf-8', newline='').write(n)
print('chave do francês na linha do tempo:', kv, '->', kn); print(J(somas).replace(',', ',\n'))
