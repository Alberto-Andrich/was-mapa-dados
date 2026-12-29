"""Mini-mapa novo = o de maior número em v1/mini + os mapas dos 22 (mapas.py). Mais nada muda. Grava em saida/v1/mini (instalar.py copia).
Na raiz: python3 -B ferramentas/integra-perfis-2026-12-29/gerar_mini.py [letras]. Sem letra: os 22, porque mapa de página fora do ar não aparece. Se outro mini-mapa entrar antes, rodar de novo."""
import base64, glob, hashlib, json, os, re, subprocess, sys
import comum, mapas
V = comum.R + '/v1/mini'; D = comum.S + '/v1/mini'; os.makedirs(D, exist_ok=True); N = max(int(m[1]) for f in os.listdir(V) if (m := re.fullmatch(r'mini-mapa-v(\d+)\.js', f)))
[os.remove(f) for f in glob.glob(D + '/mini-mapa-v*.js')]; V0, V1 = f'{V}/mini-mapa-v{N}.js', f'{D}/mini-mapa-v{N + 1}.js'
J = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':'))
def partes(s): a = s.index('const CFG=') + 10; C, n = json.JSONDecoder().raw_decode(s[a:]); return a + n, C
Ps = comum.carrega(comum.nomes(next((a for a in sys.argv[1:] if set(a) <= set("PLH")), "PLH"))); s = open(V0, encoding='utf-8').read(); fim, C = partes(s); assert s[fim - 1] == '}'
novos = {P['slug']: mapas.monta(n, P) for n, P in Ps.items()}; ja = set(C) & set(novos); assert not ja, ('já estão no mini-mapa de v1', ja)
CAB = f'/* mini-mapa-v{N + 1} ({comum.DATA}): = mini-mapa-v{N} + os mapas de {len(novos)} perfis novos ({", ".join(novos)}). Código e outros mapas iguais. Gerador e guia: ferramentas/integra-perfis-2026-12-29/ (gerar_mini.py, mapas.py, APLICAR.md). Desfazer: voltar para mini-mapa-v{N}.js. */\n'
meio = ''.join(f',"{k}":' + J(v) for k, v in novos.items())
open(V1, 'w', encoding='utf-8', newline='').write(CAB + s[:fim - 1] + meio + s[fim - 1:])
t = open(V1, encoding='utf-8').read(); assert t.startswith(CAB) and t[len(CAB):].replace(meio, '', 1) == s, 'sobrou diferença'
_, C1 = partes(t); assert set(C1) - set(C) == set(novos) and all(C1[k] == C[k] for k in C)
for k, e in novos.items():
    for q in e['pts']: assert all(set(q[i]) == set(comum.LG) and all(q[i].values()) for i in (2, 4, 5)), (k, q[2]); assert -180 <= q[0] <= 180 and -90 <= q[1] <= 90
    assert not re.search("—|  |'", J([e['pts'], e.get('lin', []), e['cap'], e['kt']])), k
    for q in e['pts']:  # os números têm de ser os mesmos nas 4 línguas
        nu = [sorted(re.findall(r'\d+', re.sub(r'(?<=\d)[.,\u00a0 ](?=\d{3}(?!\d))', '', q[5][l] + ' ' + q[4][l]))) for l in comum.LG]
        if len({tuple(x) for x in nu}) > 1: print('  números diferentes', k, q[2]['pt'], nu)
        for l in comum.LG:
            if len(q[5][l]) > 190: print('  texto comprido', k, q[2]['pt'], l, len(q[5][l]))
r = subprocess.run(['node', '--check', V1], capture_output=True, text=True); assert r.returncode == 0, r.stderr
print(f'v{N + 1} = v{N} +', len(novos), 'mapas | páginas', len(C), '->', len(C1), '| node --check ok |', os.path.getsize(V1), 'bytes |', os.path.relpath(V1, comum.R)); print('sha384-' + base64.b64encode(hashlib.sha384(open(V1, 'rb').read()).digest()).decode())
