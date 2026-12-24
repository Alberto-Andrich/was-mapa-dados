#!/usr/bin/env python3
"""24/12/2026: waslegendas 1.0.25 + cópias dos arquivos de legenda com os nomes novos das páginas. Só cria arquivos; não toca nos publicados."""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
D = R + 'i18n/legendas/'
def h(s):
    s = re.sub(r'\s+', ' ', s).strip(); x = 2166136261
    for c in s: x = ((x ^ ord(c)) * 16777619) & 0xffffffff
    d = ''
    while x: d = '0123456789abcdefghijklmnopqrstuvwxyz'[x % 36] + d; x //= 36
    return d
t = open(R + 'v1/tema/tema-1.1.37.js', encoding='utf-8').read()
pares = re.findall(r"\['(/[^']+)','(/[^']+)'\]", t[t.index('var P=[['):t.index("]];", t.index('var P=[['))+3])
pag = [(n[1:].replace('/', '_'), a[1:].replace('/', '_')) for n, a in pares if n.count('/') > 1]
antigos = {f[:-5] for f in os.listdir(D) if f.endswith('.json')}; vistos = {a for _, a in pag}
PASTA = [(n[1:], a[1:]) for n, a in pares if n.count('/') == 1]
for a in sorted(antigos - vistos):
    for n, v in PASTA:
        if a.startswith(v + '_'): pag.append((n + a[len(v):], a)); break
criados = []
for n, a in pag:
    if a not in antigos or n == 'world_socotra' or n == a or 'national-park' in n or n == 'world_moremi-game-reserve': continue   # parques: páginas em rascunho
    if os.path.exists(D + n + '.json'): print('já existe', n); continue
    open(D + n + '.json', 'wb').write(open(D + a + '.json', 'rb').read()); criados.append(n)
print(len(criados), 'cópias:', ' '.join(criados))
# Socotra: legenda sem os voos. As chaves dos dois textos antigos também levam à legenda nova.
s = json.load(open(D + 'world_socotra.json', encoding='utf-8'))
v = json.load(open(D + 'mundo-was_socotra.json', encoding='utf-8'))
for k, x in v.items(): s.setdefault(k, x)
CR = ' Mapa feito pela World Adventure Society com base do Natural Earth (domínio público) e do OpenStreetMap (ODbL). '
PT = 'Socotra entre a Arábia e a África.' + CR + 'Distâncias aproximadas.'
LEG = ['Socotra between Arabia and Africa. Map by the World Adventure Society based on Natural Earth (public domain) and OpenStreetMap (ODbL). Distances are approximate.',
  'Socotra entre Arabia y África. Mapa elaborado por la World Adventure Society con base de Natural Earth (dominio público) y OpenStreetMap (ODbL). Distancias aproximadas.',
  'Socotra entre l’Arabie et l’Afrique. Carte de la World Adventure Society d’après Natural Earth (domaine public) et OpenStreetMap (ODbL). Distances approximatives.']
for x in (PT, 'Socotra entre a Arábia e a África. As linhas mostram a ligação com Jidá, por onde saíram os turistas retidos em janeiro de 2026.' + CR + 'Rotas e distâncias aproximadas.', 'Socotra entre a Arábia e a África, e a rota do voo de Jidá.' + CR + 'Rotas e distâncias aproximadas.'):
    print(h(x), 'já existia' if h(x) in s else 'nova'); s[h(x)] = LEG
s[h('Mapa da região de Socotra entre a Península Arábica e o Chifre da África, com a rota do voo de Jidá a Socotra e a volta com escala em Mukalla')] = s[h('Mapa da região de Socotra entre a Península Arábica e o Chifre da África')]
with open(D + 'world_socotra-2.json', 'x', encoding='utf-8') as f: json.dump(s, f, ensure_ascii=False, separators=(',', ':'))
j = open(R + 'v1/legendas/waslegendas-1.0.24.js', encoding='utf-8').read()
def troca(a, b):
    global j
    assert j.count(a) == 1, (j.count(a), a[:70]); j = j.replace(a, b)
troca("L={en:0,es:1,fr:2}[m[1]],p=location.pathname.slice(3).replace(/\\/$/,'')||'/',", "L={en:0,es:1,fr:2}[m[1]],p=location.pathname.slice(3).replace(/\\/$/,'')||'/',W=window.__wasPonte,q0=(W&&W.velho===location.pathname?W.novo:location.pathname).slice(3).replace(/\\/$/,'')||'/',")
B = "https://was-mapa-dados.albertoandrich.workers.dev/i18n/legendas/"
troca("var F=n.replace(/\\//g,'_')+'.json';fetch('" + B + "'+F).then(function(r){if(r.ok)return r.json();throw 0}).catch(",
 "var F=n.replace(/\\//g,'_')+'.json',V={'world_socotra':'world_socotra-2'},G=q0=='/'?'home':q0.slice(1).replace(/\\//g,'_');G=(V[G]||G)+'.json';"
 "function pg(f){return fetch('" + B + "'+f).then(function(r){if(r.ok)return r.json();throw 0})}"
 "pg(G).catch(function(){if(G==F)throw 0;return pg(F)}).catch(")
troca("(destinations|mundo-was)\\//.test(location.pathname)", "(destinations|mundo-was|world)\\//.test(location.pathname)")
j = "/* WASlegendas 1.0.25 (24/12/2026): = 1.0.24 + as legendas são procuradas primeiro pelo endereço novo da página (/world/..., arquivo world_<nome>.json) e só depois pelo antigo. Antes, a ponte do tema mostrava o endereço antigo na carga e a página lia mundo-was_<nome>.json (por isso a legenda nova do mapa de Socotra ficava em português). V = versão nova de um arquivo já publicado. Desfazer: registro waslegendas 1.0.24. */\n" + j
with open(R + 'v1/legendas/waslegendas-1.0.25.js', 'x', encoding='utf-8') as f: f.write(j)
