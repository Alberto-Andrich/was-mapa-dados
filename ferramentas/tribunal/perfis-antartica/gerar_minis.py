"""Mini-mapas novos: o ponto de Bellingshausen no gelo da Antártica e o resgate da expedição do Tegetthoff no cabo Britvin (27/12/2026).
Uso: python3 -B gerar_minis.py [conferir|refazer]   (sem argumento, grava; não escreve por cima de arquivo que existe; refazer: só antes de publicar)"""
import base64, hashlib, json, os, subprocess, sys
M = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/v1/mini/'
PARES = [('mini-mapa-v147', 'mini-mapa-v148', ''), ('mini-mapa-destinos-v91', 'mini-mapa-destinos-v92', 'SÓ para o modelo Destinos. '), ('mini-mapa-aventureiros-v7', 'mini-mapa-aventureiros-v8', 'SÓ para o modelo Aventureiros. ')]
LG = ('pt', 'en', 'es', 'fr'); J = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':')); T = lambda *v: dict(zip(LG, v))
A = [-2.3, -69.4, T('primeira vista do continente', 'first sight of the continent', 'primera vista del continente', 'première vue du continent'), 'cid', T('28 jan. 1820', '28 Jan. 1820', '28 ene. 1820', '28 janv. 1820'),
 T('Em 28 de janeiro de 1820 os russos avistaram uma barreira de gelo sólido no que hoje é a plataforma Fimbul. É considerada uma das primeiras vistas do continente antártico.',
   'On 28 January 1820 the Russians sighted a wall of solid ice at what is now the Fimbul Ice Shelf. It is regarded as one of the first sightings of the Antarctic continent.',
   'El 28 de enero de 1820 los rusos avistaron una barrera de hielo sólido en lo que hoy es la plataforma Fimbul. Se considera uno de los primeros avistamientos del continente antártico.',
   'Le 28 janvier 1820, les Russes aperçurent une barrière de glace compacte à l’emplacement de l’actuelle plate-forme Fimbul. C’est considéré comme l’une des premières observations du continent antarctique.')]
B = [-2.3, -69.4, T('à vista do continente', 'within sight of the continent', 'a la vista del continente', 'en vue du continent'), 'cid', T('27 jan. 1820', '27 Jan. 1820', '27 ene. 1820', '27 janv. 1820'),
 T('Em 27 de janeiro de 1820 (28, na data comemorada na Rússia) os russos avistaram muito gelo no que hoje é a plataforma Fimbul. É considerada uma das primeiras vistas do continente antártico.',
   'On 27 January 1820 (the 28th, the date marked in Russia) the Russians sighted a great deal of ice at what is now the Fimbul Ice Shelf. It is regarded as one of the first sightings of the Antarctic continent.',
   'El 27 de enero de 1820 (el 28, en la fecha que celebra Rusia) los rusos avistaron mucho hielo en lo que hoy es la plataforma Fimbul. Se considera uno de los primeros avistamientos del continente antártico.',
   'Le 27 janvier 1820 (le 28, à la date que retient la Russie), les Russes aperçurent beaucoup de glace à l’emplacement de l’actuelle plate-forme Fimbul. C’est considéré comme l’une des premières observations du continent antarctique.')]
le = lambda n: open(M + n + '.js', encoding='utf-8', newline='').read()
# resgate do Tegetthoff: 52,6 E 73,3 N -> cabo Britvin, 52,4 E 72,71 N. O lugar antigo fica como ponto de passagem da linha. (trecho antigo, trecho novo, páginas)
MEIO = '[52.556,73.279],[52.499,73.26],[52.429,73.244],[52.347,73.229],[52.258,73.215],[52.162,73.202],[51.866,73.164],[51.77,73.151],[51.676,73.137],[51.495,73.109],[51.232,73.066],[45.67,72.115],[45.413,72.072],'
RESG = [('[52.6,73.3,{"pt":"Pescadores russos"', '[52.4,72.71,{"pt":"Pescadores russos"', ['julius-payer']), ('[52.2,74.2],[52.6,73.3],[45,72.0]', '[52.2,74.2],[52.6,73.3],[52.5,73.0],[52.4,72.71],[45,72.0]', ['julius-payer']),
 ('[52.6,73.3,{"pt":"Resgate em Nova Zembla"', '[52.4,72.71,{"pt":"Resgate em Nova Zembla"', ['karl-weyprecht', 'franz-josef-land']), ('[52.6,73.3],' + MEIO + '[45.243,72.043]', '[52.6,73.3],[52.5,73.0],[52.4,72.71],[45.243,72.043]', ['karl-weyprecht', 'franz-josef-land'])]
def cab(a, b, so): return f'/* {b} (27/12/2026): {so}= {a} + dois pontos: Bellingshausen no gelo da Antártica (27 jan. 1820, "à vista do continente", de acordo com o caso do Tribunal da História) e o resgate da expedição do Tegetthoff no cabo Britvin, em Nova Zembla (parada e linha da volta). O resto idêntico. Gerador: ferramentas/tribunal/perfis-antartica/gerar_minis.py. Desfazer: voltar para {a}.js. */\n'
def cfg(s): return json.JSONDecoder().raw_decode(s[s.index('const CFG=') + 10:])[0]
def volta(n):
    n = n.replace(J(B), J(A))
    for x, y, _ in RESG: n = n.replace(y, x)
    return n
for a, b, so in PARES:
    v = le(a); assert v.count(J(A)) == 1
    if 'conferir' not in sys.argv:
        assert 'refazer' in sys.argv or not os.path.exists(M + b + '.js'), b + ' já existe'
        n = v.replace(J(A), J(B))
        for x, y, pg in RESG: q = [p for p in pg if p in cfg(v)]; assert n.count(x) == len(q) and y not in n, (b, n.count(x), q); n = n.replace(x, y)
        open(M + b + '.js', 'w', encoding='utf-8', newline='').write(cab(a, b, so) + n)
    n = le(b); assert n.startswith(cab(a, b, so)) and n.count(J(B)) == 1 and volta(n[len(cab(a, b, so)):]).encode() == open(M + a + '.js', 'rb').read()
    x, y = cfg(v), cfg(n); mud = [k for k in x if x[k] != y[k]]; assert list(x) == list(y) and sorted(mud) == sorted(k for k in ('fabian-von-bellingshausen', 'julius-payer', 'karl-weyprecht', 'franz-josef-land') if k in x)
    r = subprocess.run(['node', '--check', M + b + '.js'], capture_output=True, text=True); assert r.returncode == 0, r.stderr
    print(b + '.js | páginas', len(y), '| mudou só', ', '.join(mud), '| resto byte a byte igual | node --check ok |', os.path.getsize(M + b + '.js'), 'bytes'); print('  sha384-' + base64.b64encode(hashlib.sha384(open(M + b + '.js', 'rb').read()).digest()).decode())
