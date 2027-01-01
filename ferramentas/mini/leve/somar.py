"""Soma mapas novos ao mini-mapa dividido (v158 em diante). O motor só cresce uma linha curta do índice por página (uns 30 bytes).
python3 -B somar.py novos.json [--mini v1/mini] [--saida pasta] [--trocar] [--data AAAA-MM-DD] [--guia ferramentas/<lote>]
  novos.json  {"slug": config, ...}; config no formato de sempre (k, pts, lin, tx, bb...) ou lista com uma por figura. É o que mapas.monta(n, P) devolve nos lotes.
  --mini      pasta com o motor atual e dados-1/ (padrão: v1/mini, na raiz do repositório). Nunca é alterada, a não ser que --saida seja a mesma.
  --saida     onde gravar motor novo + arquivos de dados novos, com dados-1/ dentro (padrão: saida/v1/mini)
  --trocar    aceita slug que já existe: sai arquivo com versão nova; o velho fica, para quem ainda tem o motor anterior."""
import argparse, base64, datetime, glob, hashlib, json, os, re
from comum_mini import *
a = argparse.ArgumentParser(); a.add_argument('novos'); a.add_argument('--mini', default='v1/mini'); a.add_argument('--saida', default='saida/v1/mini')
a.add_argument('--trocar', action='store_true'); a.add_argument('--data', default=datetime.date.today().isoformat()); a.add_argument('--guia', default=''); a = a.parse_args()
nums = [int(m[1]) for f in os.listdir(a.mini) if (m := re.fullmatch(r'mini-mapa-v(\d+)\.js', f))]; N = max(nums)
V0 = f'{a.mini}/mini-mapa-v{N}.js'; s, t = le_motor(V0); IDX, CASCA, TXT = t['IDX'], t['CASCA'], t['TXT']

def repete(pares):
    d = dict(pares); assert len(d) == len(pares), 'chave repetida no JSON'; return d
novos = json.load(open(a.novos, encoding='utf-8'), object_pairs_hook=repete); assert isinstance(novos, dict) and novos, 'nada para somar'
CAMADAS = set(re.findall(r"(?:^|,)([A-Z]):\[", re.search(r'^const CAMF=\{(.*?)\};', s, re.M)[1]))
for k, v in novos.items():
    assert CHAVE.fullmatch(k), ('slug estranho', k); assert a.trocar or k not in IDX, (k, 'já tem mapa; use --trocar para mudar')
    its = v if isinstance(v, list) else [v]; assert its and any(isinstance(x, dict) for x in its), (k, 'sem mapa')
    for x in its:
        if x is None or x == 'oculta': continue
        assert isinstance(x, dict) and (x.get('k') in CAMADAS or x.get('k') == 'M'), (k, 'camada k desconhecida', x.get('k') if isinstance(x, dict) else x)
        for q in x.get('pts', []): assert -360 <= q[0] <= 360 and -90 <= q[1] <= 90, (k, 'ponto fora do mapa', q[:3])

# dados das páginas (só grava o que mudou)
muda = {k: J(v).encode() for k, v in novos.items()}; muda = {k: b for k, b in muda.items() if IDX.get(k) != h8(b)}
if not muda: raise SystemExit('nada mudou: os mapas já estão iguais no motor v%d' % N)
for k, b in muda.items():
    IDX[k] = h8(b); grava(a.saida, f'{D1}/{k}-{IDX[k]}.json', b); c = casca(novos[k])
    if c is None: CASCA.pop(k, None)
    else: CASCA[k] = c
# textos por língua: só os que ainda não estão na tabela, em arquivo pequeno à parte
for l, T in textos(novos[k] for k in muda).items():
    ja = set()
    for h in TXT[l]: ja |= set(json.load(open(f'{a.mini}/{D1}/textos-{l}-{h}.json', encoding='utf-8')))
    T = {x: y for x, y in T.items() if x not in ja}
    if T: b = J(T).encode(); TXT[l].append(h8(b)); grava(a.saida, f'{D1}/textos-{l}-{h8(b)}.json', b)

corpo = poe(s, IDX=IDX, CASCA=CASCA, TXT=TXT); corpo = corpo[corpo.index('(function(){'):]
CAB = (f'/* mini-mapa-v{N + 1} ({a.data}): = mini-mapa-v{N} + {len(muda)} mapas ({", ".join(muda)}). Só o índice muda; os mapas estão em v1/mini/{D1}/.'
       + (f' Guia: {a.guia}.' if a.guia else '') + f' Desfazer: voltar para mini-mapa-v{N}.js. */\n')
nome = f'mini-mapa-v{N + 1}.js'; p = os.path.join(a.saida, nome); grava(a.saida, nome, (CAB + corpo).encode()); node(p)

# conferência: fora das três linhas, o motor é o mesmo; todo arquivo do índice existe e bate com a versão
_, t1 = le_motor(p); fora = lambda x: re.sub(r'^const (IDX|CASCA|TXT)=.*$', '', x[x.index('(function(){'):], flags=re.M)
assert fora(open(p, encoding='utf-8', newline='').read()) == fora(s), 'o código mudou'
def acha(n): return next((q for q in (f'{a.saida}/{D1}/{n}', f'{a.mini}/{D1}/{n}') if os.path.exists(q)), None)
for n, h in [(f'{k}-{h}.json', h) for k, h in t1['IDX'].items()] + [(f'textos-{l}-{h}.json', h) for l in TXT for h in t1['TXT'][l]]:
    q = acha(n); assert q, 'falta ' + n; assert h8(open(q, 'rb').read()) == h, 'não bate ' + n
b = open(p, 'rb').read()
print(f'v{N + 1} = v{N} + {len(muda)} | páginas {len(t1["IDX"])} | motor {len(b)} bytes | node --check ok\nsha384-' + base64.b64encode(hashlib.sha384(b).digest()).decode())
