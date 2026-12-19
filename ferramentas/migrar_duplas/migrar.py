"""Migra os links dos perfis conjuntos antigos de Grandes exploradores para os perfis separados (regra das duplas).
18/12/2026, chat WAS Inicial 21. Idempotente: rodar de novo não muda nada. Uso: python3 ferramentas/migrar_duplas/migrar.py
Só mexe em links /explorers/<antigo> (e nas listas de slugs da home); ids internos de rotas (pa-hillary-and-tenzing-0-0) ficam.
Regras:
 - objeto de link {"u":"/explorers/<antigo>","n":[...]} vira 1 ou 2 objetos: se o texto do fato (pt) cita só um dos dois
   (tirando a expressão conjunta "Lewis e Clark"), só ele; senão os dois. "Conheça X e Y" vira "Conheça X" / "Conheça Y".
 - rotas (rotas-indice.json e mapa-rotas.json): o link vai para o 1º nome de "ex" da rota (quem fez o trecho).
 - radar, foto da linha do tempo ("src"): o 1º da dupla.
 - home/destaques: o slug antigo vira os dois slugs novos.
 - neste-dia-fr.json (nomes em francês por URL): uma entrada por pessoa.
Desfazer: git revert do commit."""
import json, re, sys
D = {'hillary-and-tenzing': [('edmund-hillary', 'Edmund Hillary', 'Hillary'), ('tenzing-norgay', 'Tenzing Norgay', 'Tenzing')],
     'lewis-and-clark': [('meriwether-lewis', 'Meriwether Lewis', 'Lewis'), ('william-clark', 'William Clark', 'Clark')],
     'harper-and-stuck': [('walter-harper', 'Walter Harper', 'Harper'), ('hudson-stuck', 'Hudson Stuck', 'Stuck')],
     # 19/12/2026 (WAS Inicial 26): os dois perfis conjuntos antigos dos Heróis Invisíveis
     'nain-singh-and-kintup': [('nain-singh', 'Nain Singh', 'Nain Singh'), ('kintup', 'Kintup', 'Kintup')],
     'susi-and-chuma': [('james-chuma', 'James Chuma', 'Chuma'), ('abdullah-susi', 'Abdullah Susi', 'Susi')]}
PRE = ['Conheça ', 'Meet ', 'Conoce a ', 'Découvrez ']
CONJ = re.compile(r'(?<!Edmund )(?<!Meriwether )(?<!Walter )(Lewis|Hillary|Harper|Nain Singh|Susi) (e|and|y|et) (Clark|Tenzing|Stuck|Kintup|Chuma)')
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
def quem(antigo, ctx):
    t = CONJ.sub('', ctx)
    a, b = D[antigo]
    ta, tb = bool(re.search(r'\b' + a[2] + r'\b', t)), bool(re.search(r'\b' + b[2] + r'\b', t))
    return [a] if ta and not tb else [b] if tb and not ta else [a, b]
def objs(s):
    def rep(m):
        antigo, n = m.group(1), json.loads(m.group(2))
        i = s.rfind('"t":[', 0, m.start()); ctx = s[i:m.start()] if i >= 0 and m.start() - i < 3000 else ''
        ctx = json.loads(ctx[4:ctx.index(']') + 1])[0] if ctx.startswith('"t":[') and ']' in ctx else ''
        pref = n[0].startswith('Conheça ')
        out = []
        for slug, nome, _ in quem(antigo, ctx):
            out.append({'u': '/explorers/' + slug, 'n': [(PRE[k] + nome) if pref else nome for k in range(len(n))]})
        return ','.join(J(o) for o in out)
    return re.sub(r'\{"u":"/explorers/(' + '|'.join(D) + r')","n":(\[[^\]]*\])\}', rep, s)
def arq(p, f):
    s = open(p, encoding='utf8').read(); n = f(s)
    if n != s: open(p, 'w', encoding='utf8').write(n); print('mudou', p)
for p in ['v1/neste-dia/neste-dia-dados.json', 'v1/linha-do-tempo/linha-do-tempo-detalhes.json', 'v1/recordes/recordes-dados.json']:
    arq(p, objs)
def um(s):  # links soltos: o 1º da dupla
    for antigo, ((a, *_), _b) in D.items():
        s = s.replace('"u":"/explorers/' + antigo + '"', '"u":"/explorers/' + a + '"').replace('"src":"/explorers/' + antigo + '"', '"src":"/explorers/' + a + '"')
    return s
arq('v1/radar/radar-dados.json', um); arq('v1/linha-do-tempo/linha-do-tempo-detalhes.json', um)
# rotas
ri = json.load(open('v1/rotas-indice.json', encoding='utf8'))
porid = {}
def rotas_idx(s):
    def rep(m):
        o = json.loads('{' + m.group(0) + '}')
        ex = o.get('ex') or []
        antigo = o['link'].split('/')[-1]
        p = next((x for x in D[antigo] if ex and x[1] == ex[0]), D[antigo][0])
        o['link'] = '/explorers/' + p[0]; o['lk'] = {l: PRE[k] + p[1] for k, l in enumerate(['pt', 'en', 'es', 'fr'])}
        return J(o)[1:-1]
    return re.sub(r'"lk":\{[^}]*\},"link":"/explorers/(' + '|'.join(D) + r')","sec":\d+,"ano":\d+,"ex":\[[^\]]*\]', rep, s)
s0 = open('v1/rotas-indice.json', encoding='utf8').read()
# id da rota -> pessoa (para o mapa-rotas.json)
for m in re.finditer(r'\{"id":"([^"]+)"', s0):
    seg = s0[m.start():s0.find('"ex":', m.start()) + 300]
    k = re.search(r'"link":"/explorers/(' + '|'.join(D) + r')","sec":\d+,"ano":\d+,"ex":(\[[^\]]*\])', seg.split('{"id":')[1] if seg.count('{"id":') > 1 else seg)
    if k:
        ex = json.loads(k.group(2)); antigo = k.group(1)
        porid[m.group(1)] = next((x for x in D[antigo] if ex and x[1] == ex[0]), D[antigo][0])
arq('v1/rotas-indice.json', rotas_idx)
def mapa_rotas(s):
    def rep(m):
        i = s.rfind('{"id":"', 0, m.start()); rid = s[i + 7:s.index('"', i + 7)]
        p = porid.get(rid) or D[m.group(1)][0]
        return '"link":"/explorers/' + p[0] + '","lk":"Conheça ' + p[1] + '"'
    return re.sub(r'"link":"/explorers/(' + '|'.join(D) + r')","lk":"[^"]*"', rep, s)
arq('v1/mapa-rotas.json', mapa_rotas)
def destaques(s):
    for antigo, (a, b) in D.items(): s = s.replace('"' + antigo + '"', '"' + a[0] + '", "' + b[0] + '"')
    return s
arq('v1/home/destaques-1.0.0.json', destaques)
def fr(s):
    for antigo, (a, b) in D.items():
        s = re.sub(r'"/explorers/' + antigo + r'":"[^"]*"', '"/explorers/' + a[0] + '":"' + a[1] + '","/explorers/' + b[0] + '":"' + b[1] + '"', s)
    return s
arq('v1/neste-dia/neste-dia-fr.json', fr)
print('rotas:', {k: v[0] for k, v in porid.items()})
