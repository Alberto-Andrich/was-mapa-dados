"""Soma mapas novos ao mini-mapa dividido dos guias de destino (v94 em diante) ou dos aventureiros (v10 em diante). O motor só cresce uma linha curta do índice por página (uns 30 bytes).
python3 -B somar.py novos.json --serie destinos|aventureiros [--mini v1/mini] [--saida pasta] [--trocar] [--dx dic.json] [--data AAAA-MM-DD] [--guia ferramentas/<lote>]
  novos.json  {"slug": config, ...}; config no formato de sempre (k, pts, lin, tx, bb...) ou lista com uma por figura.
  --serie     qual motor e qual pasta de dados. As séries não se misturam, nem com a dos perfis (ferramentas/mini/leve/somar.py).
  --mini      pasta com o motor atual e os dados (padrão: v1/mini, na raiz do repositório). Nunca é alterada, a não ser que --saida seja a mesma.
  --saida     onde gravar motor novo + arquivos de dados novos (padrão: saida/v1/mini)
  --trocar    aceita slug que já existe: sai arquivo com versão nova; o velho fica, para quem ainda tem o motor anterior.
  --dx        só destinos: {"texto em português": [en, es, fr]}, 0 = igual ao português; entra no dicionário DX do motor. Pode vir com novos.json = {}.
GUIA NOVO NORMALMENTE NÃO PASSA POR AQUI: o mapa dele vai no data-mm da figura, no CMS, e vence o motor. Só entra aqui o mapa que precisa de rota ou texto longo; se a figura tiver data-mm, pôr "px":1 na config (é o que o faz vencer)."""
import argparse, base64, datetime, glob, hashlib, json, os, re
from comum_series import *
a = argparse.ArgumentParser(); a.add_argument('novos'); a.add_argument('--serie', required=True, choices=list(SERIES)); a.add_argument('--dx'); a.add_argument('--mini', default='v1/mini'); a.add_argument('--saida', default='saida/v1/mini')
a.add_argument('--trocar', action='store_true'); a.add_argument('--data', default=datetime.date.today().isoformat()); a.add_argument('--guia', default=''); a = a.parse_args(); X = SERIES[a.serie]; D1 = X['d']; PRE = f'mini-mapa-{a.serie}-v'
nums = [int(m[1]) for f in os.listdir(a.mini) if (m := re.fullmatch(PRE + r'(\d+)\.js', f))]; N = max(nums)
V0 = f'{a.mini}/{PRE}{N}.js'; s, t = le_motor(V0); IDX, CASCA, TXT = t['IDX'], t['CASCA'], t['TXT']

def repete(pares):
    d = dict(pares); assert len(d) == len(pares), 'chave repetida no JSON'; return d
novos = json.load(open(a.novos, encoding='utf-8'), object_pairs_hook=repete); assert isinstance(novos, dict) and (novos or a.dx), 'nada para somar'
CAMADAS = set(re.findall(r"(?:^|,)([A-Z]):\[", re.search(r'^const CAMF=\{(.*?)\};', s, re.M)[1]))
for k, v in novos.items():
    assert CHAVE.fullmatch(k), ('slug estranho', k); assert a.trocar or k not in IDX, (k, 'já tem mapa; use --trocar para mudar')
    its = v if isinstance(v, list) else [v]; assert its and any(isinstance(x, dict) for x in its), (k, 'sem mapa')
    for x in its:
        if x is None or x == 'oculta': continue
        assert isinstance(x, dict) and (x.get('k') in CAMADAS or x.get('k') == 'M'), (k, 'camada k desconhecida', x.get('k') if isinstance(x, dict) else x)
        for q in x.get('pts', []): assert -360 <= q[0] <= 360 and -90 <= q[1] <= 90, (k, 'ponto fora do mapa', q[:3])

# dicionário DX dos destinos
dx_n = 0
if a.dx:
    assert a.serie == 'destinos', 'só o motor dos destinos tem dicionário'; RX = re.compile(r'^const DX=(\{.*\});$', re.M); DX = json.loads(RX.search(s)[1])
    for k, v in json.load(open(a.dx, encoding='utf-8'), object_pairs_hook=repete).items():
        assert k == k.strip() and isinstance(v, list) and len(v) == 3 and all(x == 0 or isinstance(x, str) and x for x in v), ('dx: precisa de [en, es, fr]', k); assert k not in DX or DX[k] == v or a.trocar, ('já está no dicionário com outro texto', k); dx_n += DX.get(k) != v; DX[k] = v
    s = RX.sub(lambda _: f'const DX={J(DX)};', s)
for k, v in novos.items():
    if a.serie == 'destinos' and not any(isinstance(x, dict) and x.get('px') for x in (v if isinstance(v, list) else [v])): print(f'ATENÇÃO {k}: sem "px":1. Se a figura do guia tiver data-mm no CMS, é o data-mm que aparece, não este mapa.')
    if a.serie == 'aventureiros': assert 'px' not in J(v), (k, 'o motor dos aventureiros não lê px: se a figura tiver data-mm, mudar no CMS')

# dados das páginas (só grava o que mudou)
muda = {k: J(v).encode() for k, v in novos.items()}; muda = {k: b for k, b in muda.items() if IDX.get(k) != h8(b)}
if not muda and not dx_n: raise SystemExit('nada mudou: os mapas já estão iguais no motor %s%d' % (PRE, N))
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
CAB = (f'/* {PRE}{N + 1} ({a.data}): SÓ para o {X["onde"]}. = {PRE}{N} + {len(muda)} mapas ({", ".join(muda)})' + (f' + {dx_n} textos no dicionário DX' if dx_n else '') + f'. Os mapas estão em v1/mini/{D1}/; o código é igual.'
       + (f' Guia: {a.guia}.' if a.guia else '') + f' Desfazer: voltar para {PRE}{N}.js. */\n')
nome = f'{PRE}{N + 1}.js'; p = os.path.join(a.saida, nome); grava(a.saida, nome, (CAB + corpo).encode()); node(p)

# conferência: fora das linhas de dados, o motor é o mesmo; todo arquivo do índice existe e bate com a versão
_, t1 = le_motor(p); fora = lambda x: re.sub(r'^const (IDX|CASCA|TXT|DX)=.*$', '', x[x.index('(function(){'):], flags=re.M)
assert fora(open(p, encoding='utf-8', newline='').read()) == fora(s), 'o código mudou'
def acha(n): return next((q for q in (f'{a.saida}/{D1}/{n}', f'{a.mini}/{D1}/{n}') if os.path.exists(q)), None)
for n, h in [(f'{k}-{h}.json', h) for k, h in t1['IDX'].items()] + [(f'textos-{l}-{h}.json', h) for l in TXT for h in t1['TXT'][l]]:
    q = acha(n); assert q, 'falta ' + n; assert h8(open(q, 'rb').read()) == h, 'não bate ' + n
b = open(p, 'rb').read()
print(f'{PRE}{N + 1} = v{N} + {len(muda)} | páginas {len(t1["IDX"])} | motor {len(b)} bytes | node --check ok\nsha384-' + base64.b64encode(hashlib.sha384(b).digest()).decode())
