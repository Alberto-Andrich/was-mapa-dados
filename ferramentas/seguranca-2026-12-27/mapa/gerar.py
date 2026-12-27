"""Ficha do Kīlauea no Mapa da aventura com o aviso da borda fechada e do gás (27/12/2026). Texto: troca 97 do TROCAS.json (USGS 26/12/2026; NPS).
Uso, de qualquer pasta: python3 -B gerar.py           grava v1-novos/: vulcões v5, dicionários v9 e mapa v113
                        python3 -B gerar.py --minis   grava também os 4 mini-mapas novos (uns 9,5 MB): mini-mapa, destinos, reportagens e expedições, sempre a mais nova de v1/ + 1
Não mexe em v1/. Se já houver versão mais nova em v1/, para e avisa."""
import base64, glob, hashlib, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); V = R + '/v1/'; S = A + '/v1-novos/'
T = json.load(open(R + '/ferramentas/conta2-c/seguranca/TROCAS.json')); T = next(t for t in T if t['slug'] == 'MAPA-vulcoes:Kīlauea')
somas = {}
def le(p): return open(V + p, encoding='utf-8').read()
def grava(p, s):
    os.makedirs(os.path.dirname(S + p), exist_ok=True); open(S + p, 'w', encoding='utf-8').write(s); somas[p] = 'sha384-' + base64.b64encode(hashlib.sha384(s.encode()).digest()).decode()
def livre(p):
    if os.path.exists(V + p): sys.exit(f'v1/{p} já existe: suba os números neste gerador')
def um(s, a, b, n=1): assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)
J = lambda d: json.dumps(d, ensure_ascii=False, separators=(',', ':'))
livre('mapa-aventura/mapa-vulcoes-v5.json'); grava('mapa-aventura/mapa-vulcoes-v5.json', um(le('mapa-aventura/mapa-vulcoes-v4.json'), J(T['antes']['pt']), J(T['depois']['pt'])))
for l in ('en', 'es', 'fr'):
    livre(f'i18n/dados-v9-{l}.json'); d = json.loads(le(f'i18n/dados-v8-{l}.json')); assert d[T['antes']['pt']] == T['antes'][l]
    for v in ('v7', 'v6'):  # frases que a v8 tirou e que os mini-mapas (hoje na v6) ainda podem pedir
        for k, x in json.loads(le(f'i18n/dados-{v}-{l}.json')).items(): d.setdefault(k, x)
    d[T['depois']['pt']] = T['depois'][l]; grava(f'i18n/dados-v9-{l}.json', J(d))  # a frase antiga fica: os mapas que ainda leem vulcões v4 precisam dela
def script(velho, novo, dic):
    livre(novo); s = le(velho); nv, nn = (os.path.basename(x)[:-3] for x in (velho, novo))
    s = um(s, 'v1/mapa-aventura/mapa-vulcoes-v4.json', 'v1/mapa-aventura/mapa-vulcoes-v5.json'); s = um(s, f'v1/i18n/dados-{dic}-', 'v1/i18n/dados-v9-')
    grava(novo, f'/* {nn} (27/12/2026): = {nv} + mapa-vulcoes-v5 e dados-v9 (ficha do Kīlauea: borda da cratera fechada e gás). Código igual. Gerador e guia: ferramentas/seguranca-2026-12-27/mapa/. Desfazer: voltar para {nv}.js. */\n' + s)
def sobe(fam, dic):
    """a versão mais nova de v1/ + 1 (outra frente também cria mini-mapas: rodar de novo depois que a dela entrar em v1/)"""
    n = max(int(m[1]) for f in glob.glob(V + fam + '-v*.js') if (m := re.fullmatch(re.escape(os.path.basename(fam)) + r'-v(\d+)\.js', os.path.basename(f)))); script(f'{fam}-v{n}.js', f'{fam}-v{n + 1}.js', dic)
sobe('mapa-aventura/mapa-aventura', 'v8')
if '--minis' in sys.argv:
    for f in ('mini-mapa', 'mini-mapa-destinos', 'mini-mapa-reportagens', 'mini-mapa-expedicoes'): sobe('mini/' + f, 'v6')
json.dump(somas, open(A + '/somas.json', 'w'), indent=1); print(*(f'{k} {v}' for k, v in somas.items()), sep='\n')
