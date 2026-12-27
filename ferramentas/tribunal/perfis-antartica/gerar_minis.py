"""Mini-mapas novos: só o ponto de Bellingshausen no gelo da Antártica muda (27/12/2026).
Uso: python3 -B gerar_minis.py [conferir]   (sem argumento, grava; não escreve por cima de arquivo que existe)"""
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
def cab(a, b, so): return f'/* {b} (27/12/2026): {so}= {a} + só o ponto de Bellingshausen no gelo da Antártica: 27 jan. 1820, "à vista do continente", de acordo com o caso do Tribunal da História. O resto idêntico. Gerador: ferramentas/tribunal/perfis-antartica/gerar_minis.py. Desfazer: voltar para {a}.js. */\n'
def cfg(s): return json.JSONDecoder().raw_decode(s[s.index('const CFG=') + 10:])[0]
for a, b, so in PARES:
    v = le(a); assert v.count(J(A)) == 1
    if 'conferir' not in sys.argv:
        assert not os.path.exists(M + b + '.js'), b + ' já existe'
        open(M + b + '.js', 'w', encoding='utf-8', newline='').write(cab(a, b, so) + v.replace(J(A), J(B)))
    n = le(b); assert n.startswith(cab(a, b, so)) and n.count(J(B)) == 1 and n[len(cab(a, b, so)):].replace(J(B), J(A)).encode() == open(M + a + '.js', 'rb').read()
    x, y = cfg(v), cfg(n); assert list(x) == list(y) and [k for k in x if x[k] != y[k]] == ['fabian-von-bellingshausen']
    r = subprocess.run(['node', '--check', M + b + '.js'], capture_output=True, text=True); assert r.returncode == 0, r.stderr
    print(b + '.js | páginas', len(y), '| mudou só fabian-von-bellingshausen | resto byte a byte igual | node --check ok |', os.path.getsize(M + b + '.js'), 'bytes'); print('  sha384-' + base64.b64encode(hashlib.sha384(open(M + b + '.js', 'rb').read()).digest()).decode())
