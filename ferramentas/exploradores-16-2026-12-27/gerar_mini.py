"""Mini-mapa novo = o de maior número em v1/mini + os mapas dos 16 perfis (mapas.py). Fora isso, só mudam os 2 endereços de TROCAS.
  python3 -B ferramentas/exploradores-16-2026-12-27/gerar_mini.py             grava em saida/v1/mini/ (proposta) e confere
  python3 -B ferramentas/exploradores-16-2026-12-27/gerar_mini.py instalar    grava em v1/mini/ (nunca escreve por cima; com "instalar refazer" sim, só antes de publicar)
Se outro mini-mapa entrar antes, rodar de novo: parte sempre do mais novo."""
import base64, hashlib, json, os, re, subprocess, sys
import comum, mapas
V = comum.R + '/v1/mini'; MEU = 'os mapas de 16 perfis novos'  # marca no cabeçalho: refazer nunca parte de um arquivo deste mesmo lote
N = max(int(m[1]) for f in os.listdir(V) if (m := re.fullmatch(r'mini-mapa-v(\d+)\.js', f)) and MEU not in open(f'{V}/{f}', encoding='utf-8').readline())
INST = 'instalar' in sys.argv; REF = 'refazer' in sys.argv; D = V if INST else comum.B + '/saida/v1/mini'; os.makedirs(D, exist_ok=True); V0, V1 = f'{V}/mini-mapa-v{N}.js', f'{D}/mini-mapa-v{N + 1}.js'
J = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':'))
def partes(s): a = s.index('const CFG=') + 10; C, n = json.JSONDecoder().raw_decode(s[a:]); return a + n, C
# 27/12, aviso da conversa principal: ficha nova do Kīlauea. A dados-v9 tem tudo o que a v6 tinha (conferido, sem tradução diferente) e mais 5 frases
TROCAS = [('mapa-aventura/mapa-vulcoes-v4.json', 'mapa-aventura/mapa-vulcoes-v5.json'), ('i18n/dados-v6-', 'i18n/dados-v9-')]
# 27/12: perfil do Aleixo Belov. Cambridge Bay foi em agosto de 2022 e o gelo foi antes, no norte do Alasca (textos em ferramentas/belov-cambridge-bay-2026-12-27)
sys.path.insert(0, comum.R + '/ferramentas/belov-cambridge-bay-2026-12-27'); import textos as T
BELOV = [(J(T.DATA_V) + ',' + J(T.PT_V), J(T.DATA_N) + ',' + J(T.PT_N))] + T.MEIO[:2] + [(T.MEIO[2][0] + ' por el Atlántico, con escala en las Azores."', T.MEIO[2][1] + ' por el Atlántico, con escala en las Azores.","fr":"En 2022, le Fraternidade quitte Salvador, passe par le canal de Panama, remonte le Pacifique jusqu’à Dutch Harbor, dans les Aléoutiennes, franchit le détroit de Béring et ' + T.MEIO[3][1] + ' par l’Atlantique, avec une escale aux Açores."')]
def belov(s, volta=False):
    for a, b in BELOV:
        if volta: a, b = b, a
        assert s.count(a) == 1, (a[:90], s.count(a)); s = s.replace(a, b)
    return s
def troca(s, volta=False):
    for a, b in TROCAS:
        if volta: a, b = b, a
        assert s.count(a) == 1, (a, s.count(a), 'a base mudou: rever TROCAS'); s = s.replace(a, b)
    return s
for f in ('mapa-aventura/mapa-vulcoes-v5.json', 'i18n/dados-v9-en.json', 'i18n/dados-v9-es.json', 'i18n/dados-v9-fr.json'): json.load(open(comum.R + '/v1/' + f, encoding='utf-8'))
Ps = comum.carrega(); novos = {P['slug']: mapas.monta(n, P) for n, P in Ps.items()}
s = open(V0, encoding='utf-8').read(); fim, C = partes(s); assert not set(C) & set(novos), 'algum dos 16 já está no mini-mapa'; assert s[fim - 1] == '}'
CAB = f'/* mini-mapa-v{N + 1} ({comum.CFG["data"]}): = mini-mapa-v{N} + os mapas de 16 perfis novos ({", ".join(novos)}). Código e outros mapas iguais, menos o do Aleixo Belov (Cambridge Bay em agosto de 2022; o gelo foi antes, no norte do Alasca); vulcões v5 e dicionários dados-v9 (ficha do Kīlauea). Gerador e guia: ferramentas/exploradores-16-2026-12-27/ (gerar_mini.py, mapas.py, LEIA.md). Desfazer: voltar para mini-mapa-v{N}.js. */\n'
meio = ''.join(f',"{k}":' + J(v) for k, v in novos.items())
if INST and os.path.exists(V1) and not REF: raise SystemExit(V1 + ' já existe')
open(V1, 'w', encoding='utf-8', newline='').write(CAB + belov(s[:fim - 1]) + meio + troca(s[fim - 1:]))
t = open(V1, encoding='utf-8').read(); assert t.startswith(CAB) and belov(troca(t[len(CAB):].replace(meio, '', 1), True), True) == s, 'sobrou diferença'
_, C1 = partes(t); assert set(C1) - set(C) == set(novos) and [k for k in C if C1[k] != C[k]] == ['aleixo-belov']
for k, e in novos.items():
    for q in e['pts']: assert all(set(q[i]) == set(comum.LG) and all(q[i].values()) for i in (2, 4, 5)), (k, q[2]); assert -180 <= q[0] <= 180 and -90 <= q[1] <= 90
    assert not re.search("—|  |'", J([e['pts'], e.get('lin', []), e['cap'], e['kt']])), k
    for q in e['pts']:  # os números têm de ser os mesmos nas 4 línguas
        nu = [sorted(re.findall(r'\d+', re.sub(r'(?<=\d)[.,\u00a0 ](?=\d{3}(?!\d))', '', q[5][l] + ' ' + q[4][l]))) for l in comum.LG]
        if len({tuple(x) for x in nu}) > 1: print('  números diferentes', k, q[2]['pt'], nu)
r = subprocess.run(['node', '--check', V1], capture_output=True, text=True); assert r.returncode == 0, r.stderr
print(f'v{N + 1} = v{N} +', len(novos), 'mapas | páginas', len(C), '->', len(C1), '| node --check ok |', os.path.getsize(V1), 'bytes |', os.path.relpath(V1, comum.R)); print('sha384-' + base64.b64encode(hashlib.sha384(open(V1, 'rb').read()).digest()).decode())
