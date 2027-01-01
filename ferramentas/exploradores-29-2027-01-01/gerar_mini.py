"""PASSO ISOLADO: só para o mini-mapa em arquivo único. Se ele já tiver sido dividido em um arquivo por página, NÃO rodar: usar mapas-29.json (mapas_json.py). Os outros passos não dependem deste.
Mini-mapa novo = o de maior número em v1/mini + os mapas de mapas-29.json. Mais nada muda. Grava em saida/v1/mini (instalar.py copia, se existir).
Na raiz: python3 -B ferramentas/exploradores-29-2027-01-01/gerar_mini.py [A|B]. Se outro mini-mapa entrar antes, rodar de novo. gerar_mini.py tirar: apaga saida/v1/mini (se mudar de ideia)."""
import base64, glob, hashlib, json, os, re, shutil, subprocess, sys
import comum, mapas_json
V = comum.R + '/v1/mini'; D = comum.S + '/v1/mini'
if 'tirar' in sys.argv: shutil.rmtree(D, ignore_errors=True); raise SystemExit('saida/v1/mini apagada: o mini-mapa fica por conta de mapas-29.json')
os.makedirs(D, exist_ok=True); N = max(int(m[1]) for f in os.listdir(V) if (m := re.fullmatch(r'mini-mapa-v(\d+)\.js', f)))
[os.remove(f) for f in glob.glob(D + '/mini-mapa-v*.js')]; V0, V1 = f'{V}/mini-mapa-v{N}.js', f'{D}/mini-mapa-v{N + 1}.js'
J = mapas_json.J; s = open(V0, encoding='utf-8').read()
if 'const CFG=' not in s: raise SystemExit(f'mini-mapa-v{N}.js não tem mais a tabela CFG: já foi dividido. Usar mapas-29.json')
def partes(s): a = s.index('const CFG=') + 10; C, n = json.JSONDecoder().raw_decode(s[a:]); return a + n, C
fim, C = partes(s); assert s[fim - 1] == '}'
if not os.path.exists(mapas_json.ARQ): raise SystemExit('falta mapas-29.json: rodar mapas_json.py')
T = comum.J(mapas_json.ARQ); falta = [n for n in comum.nomes() if n not in T]
if falta: raise SystemExit('faltam em mapas-29.json: ' + ', '.join(falta) + '. Rodar mapas_json.py')
novos = {n: T[n] for n in comum.nomes()}
if len(C) < 300: raise SystemExit(f'a tabela de mini-mapa-v{N}.js só tem {len(C)} páginas: parece dividida. Usar mapas-29.json')
ja = set(C) & set(novos); assert not ja, ('já estão no mini-mapa de v1', ja)
CAB = f'/* mini-mapa-v{N + 1} ({comum.DATA}): = mini-mapa-v{N} + os mapas de {len(novos)} perfis novos ({", ".join(novos)}). Código e outros mapas iguais. Gerador e guia: ferramentas/exploradores-29-2027-01-01/ (gerar_mini.py, mapas.py, LEIA.md). Desfazer: voltar para mini-mapa-v{N}.js. */\n'
meio = ''.join(f',"{k}":' + J(v) for k, v in novos.items())
open(V1, 'w', encoding='utf-8', newline='').write(CAB + s[:fim - 1] + meio + s[fim - 1:])
t = open(V1, encoding='utf-8').read(); assert t.startswith(CAB) and t[len(CAB):].replace(meio, '', 1) == s, 'sobrou diferença'
_, C1 = partes(t); assert set(C1) - set(C) == set(novos) and all(C1[k] == C[k] for k in C)
r = subprocess.run(['node', '--check', V1], capture_output=True, text=True); assert r.returncode == 0, r.stderr
print(f'v{N + 1} = v{N} +', len(novos), 'mapas | páginas', len(C), '->', len(C1), '| node --check ok |', os.path.getsize(V1), 'bytes |', os.path.relpath(V1, comum.R)); print('sha384-' + base64.b64encode(hashlib.sha384(open(V1, 'rb').read()).digest()).decode())
