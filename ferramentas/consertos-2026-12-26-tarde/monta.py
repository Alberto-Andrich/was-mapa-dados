#!/usr/bin/env python3
"""Refaz os arquivos desta pasta a partir de v1/ e do backup do CMS (26/12/2026, tarde). Só lê v1/. Uso, na raiz: python3 -B ferramentas/consertos-2026-12-26-tarde/monta.py"""
import base64, gzip, hashlib, json, os, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..'); LG = ('pt', 'en', 'es', 'fr')
sys.path.insert(0, R + '/ferramentas/fotos-guias'); sys.dont_write_bytecode = True
import base as B
le = lambda p: open(f'{R}/{p}', encoding='utf-8').read()
def uma(t, a, d): assert t.count(a) == 1, (a[:80], t.count(a)); return t.replace(a, d)
SRI = {}
def grava(p, t):
    open(f'{A}/{p}', 'w', encoding='utf-8').write(t); SRI[p] = 'sha384-' + base64.b64encode(hashlib.sha384(t.encode()).digest()).decode()
js = lambda l: '[' + ','.join("'" + x.replace("'", "\\'") + "'" for x in l) + ']'

# ---------- 1. Filmoteca 1.4.1: só textos ----------
t = le('v1/filmes/filmoteca-1.4.0.js')
t = uma(t, '/* WAS filmoteca interface 1.4.0 (26/12/2026)', '/* WAS filmoteca interface 1.4.1 (26/12/2026) = 1.4.0 com os textos que prometiam exibição trocados por textos que valem com ou sem filme tocando. Desfazer: voltar para filmoteca-1.4.0.js. */\n/* WAS filmoteca interface 1.4.0 (26/12/2026)')
TXT = [  # chave, antes, depois
 ('st4', ['para assistir, sempre', 'to watch, always', 'para ver, siempre', 'pour regarder, toujours'], ['para consultar, sempre', 'to explore, always', 'para consultar, siempre', 'à consulter, toujours']),
 ('f1x', ['Catálogo gratuito, com player, ficha técnica e contexto.', 'A free catalogue with player, credits and context.', 'Catálogo gratuito, con reproductor, ficha técnica y contexto.', 'Un catalogue gratuit, avec lecteur, fiche technique et contexte.'],
  ['Catálogo gratuito, com ficha técnica, sinopse e contexto.', 'A free catalogue with credits, synopsis and context.', 'Catálogo gratuito, con ficha técnica, sinopsis y contexto.', 'Un catalogue gratuit, avec fiche technique, synopsis et contexte.']),
 ('crdx', ['Direitos desta versão em verificação. Exibição em breve.', 'Rights for this version are being checked. Screening soon.', 'Derechos de esta versión en verificación. Exhibición pronto.', 'Droits de cette version en cours de vérification. Projection bientôt.'],
  ['Direitos desta versão em verificação. Por enquanto, o filme não é exibido aqui.', 'Rights for this version are being checked. For now, the film is not screened here.', 'Derechos de esta versión en verificación. Por ahora, la película no se exhibe aquí.', 'Droits de cette version en cours de vérification. Pour l’instant, le film n’est pas projeté ici.']),
 ('tlx', ['Meio século de aventura filmada. Toque num ponto para abrir o filme.', 'Half a century of filmed adventure. Tap a dot to open the film.', 'Medio siglo de aventura filmada. Toca un punto para abrir la película.', 'Un demi-siècle d’aventure filmée. Touchez un point pour ouvrir le film.'],
  ['Meio século de aventura filmada. Toque num ponto para abrir a ficha do filme.', 'Half a century of filmed adventure. Tap a dot to open the film’s record.', 'Medio siglo de aventura filmada. Toca un punto para abrir la ficha de la película.', 'Un demi-siècle d’aventure filmée. Touchez un point pour ouvrir la fiche du film.']),
 ('dst', ['Em destaque', 'Featured', 'Destacado', 'À l’affiche'], ['Em destaque', 'Featured', 'Destacado', 'À la une']),
]
for k, a, d in TXT: t = uma(t, k + ':' + js(a), k + ':' + js(d))
grava('v1/filmes/filmoteca-1.4.1.js', t)

# ---------- 2. Capa dos filmes 1.0.2: altura do recorte por filme ----------
POS = json.load(open(A + '/posicoes-filmes.json'))
t = le('v1/filmes/filmes-capa-1.0.1.js')
t = '/* WAS · filmes-capa 1.0.2 · 26/12/2026 = 1.0.1 + altura do recorte por filme: a faixa larga do computador cortava cabeças (Kon-Tiki, Grass, Nanook, Byrd...). Onde a foto cabe inteira nada muda. Trocou a imagem de um filme? Rever a posição. Desfazer: voltar para filmes-capa-1.0.1.js. Nunca editar: fazer versão nova. */\n' + t
t = uma(t, 'function go(){\n', 'var P=' + json.dumps(POS, separators=(',', ':')) + ';\nfunction go(){\n')
t = uma(t, 'fetchpriority="high" decoding="async">', '\'+(P[s]!=null?\'style="object-position:50% \'+P[s]+\'%" \':\'\')+\'fetchpriority="high" decoding="async">')
grava('v1/filmes/filmes-capa-1.0.2.js', t)

# ---------- 3. Upside Down: fila do CMS ----------
sha = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
bk = json.load(gzip.open(R + '/backup-webflow/cms-gravar/seo-descricoes-historias-2026-12-26-1029.json.gz', 'rt', encoding='utf-8'))
LOC = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
TROCA = {'pt': [('na volta do Kilauea National Park', 'na volta do vulcão Kīlauea'), ('esporte, Kilauea National Park, Volta', 'esporte, Vulcão Kīlauea, Volta')],
 'en': [('from Kilauea National Park', 'from Kīlauea volcano')], 'es': [('a la vuelta del Kilauea National Park', 'a la vuelta del volcán Kīlauea')], 'fr': [('au retour du Kilauea National Park', 'au retour du volcan Kīlauea')]}
itens = []
for x in bk:
    if x['id'] != '64deae264b5dc28b318046f9': continue
    l = LOC[x['cmsLocaleId']]; f = x['fieldData']; novo = {}
    for c in ('historia', 'historia-html', 'keywords'):
        v = f[c]
        for a, d in TROCA[l]: v = v.replace(a, d)
        if v != f[c]: assert sum(f[c].count(a) for a, _ in TROCA[l]) == 1; novo[c] = v
    assert 'National Park' not in json.dumps({**f, **novo}) and set(novo) == ({'historia', 'historia-html', 'keywords'} if l == 'pt' else {'historia', 'historia-html'}), (l, list(novo))
    itens.append({'id': x['id'], 'cmsLocaleId': x['cmsLocaleId'], 'slug': 'sol-sob-a-agua', 'lingua': l, 'antes_esperado': {c: f[c] for c in novo}, 'antes_sha256': {c: sha(f[c]) for c in novo}, 'fieldData': novo})
assert [i['lingua'] for i in itens] == list(LG)
json.dump({'colecao': '64deae254b5dc28b318043ce', 'aviso': 'gravar.py em modo teste; depois ferramentas/uma-foto/confere_trava.py com esta fila e o backup do teste; gravar só com PODE GRAVAR.', 'itens': itens}, open(R + '/ferramentas/cms/fila/upside-down-kilauea-2026-12-26.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- 4. Capas de Éfeso (1.0.5) e Éfeso + Lisboa (1.0.6) ----------
base = le('v1/capas/capa-foco-1.0.4.js')
def entrada(arquivo, autor, lic, leg, alt):
    k = B.chave(arquivo); o = [f"src:W+'{k}-1600.webp',m:W+'{k}-800.webp',link:CM+'{B.pagina(arquivo)[5:]}'"]
    for l in LG: o.append(l + ':' + js([alt[l], f"{leg[l]} {B.FOTO[l]}{autor}, {lic}, {B.VIA[l]} "]))
    return '{' + ',\n'.join(o) + '}'
E = {'alt': {}, 'leg': {}}
for l in LG:
    z = next(x for x in json.loads(le(f'v1/mapa-aventura/guias/fotos/{l}-13.json'))['ephesus'] if 'Turkey-2805' in x[0]); E['leg'][l] = z[2].replace("'", '’'); E['alt'][l] = z[5].replace("'", '’')
EF = entrada('Turkey-2805_(2216380259).jpg', 'Dennis G. Jarvis', 'CC BY-SA 2.0', E['leg'], E['alt'])
LX = json.load(open(A + '/fotos/lisboa.json')); LI = entrada(LX['arquivo'], LX['autor'], LX['licenca'], LX['legenda'], LX['alt'])
def capa(v, ant, texto, pos, ent):
    t = f'/* WAS capa-foco {v} (26/12/2026) = {texto} Desfazer: voltar para capa-foco-{ant}.js. Nunca editar: fazer versão nova. */\n' + base
    t = uma(t, "'knossos-minoan-crete':'50% 24%'};", "'knossos-minoan-crete':'50% 24%'" + ''.join(f",'{s}':'{p}'" for s, p in pos) + '};')
    t = uma(t, "\n};\nfunction go()", ''.join(f",\n'{s}':{e}" for s, e in ent) + "\n};\nfunction go()")
    # cópia de 800 no celular (só nas entradas que têm m); as antigas ficam iguais
    return uma(t, "i.removeAttribute('srcset');", "if(!c.m)i.removeAttribute('srcset');else{var q=c.m+' 800w, '+c.src+' 1600w';if(i.getAttribute('srcset')!==q)i.setAttribute('srcset',q)}")
PE, PL = ('ephesus', '50% 60%'), ('belem-lisbon-and-sagres', LX['posicao'])
grava('v1/capas/capa-foco-1.0.5.js', capa('1.0.5', '1.0.4', '1.0.4 + Éfeso: abertura com o Grande Teatro no lugar da Biblioteca de Celso, que a faixa larga do computador cortava.', [PE], [('ephesus', EF)]))
grava('v1/capas/capa-foco-1.0.6.js', capa('1.0.6', '1.0.5', '1.0.5 + Lisboa dos navegadores: Torre de Belém vista de longe. SÓ LIGAR depois que as 2 cópias da foto existirem em v1/leves-h.', [PE, PL], [('ephesus', EF), ('belem-lisbon-and-sagres', LI)]))
k = B.chave(LX['arquivo'])
json.dump({'belem-lisbon-and-sagres': [{'t': LX['arquivo'], 'autor': LX['autor'], 'lic': LX['licenca'], 'lic_url': LX['licenca_url'], 'w': LX['w'], 'h': LX['h'], 'n': 9, 'foco': [.5, .4], 'alt': LX['alt'], 'motivo': 'torre inteira, de longe; capa do guia'}]}, open(A + '/fotos/lote-04.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('foto de Lisboa:', k)
for p, s in SRI.items(): print(p, s)
