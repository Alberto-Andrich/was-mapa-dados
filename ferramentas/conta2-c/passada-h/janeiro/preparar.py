"""Correções de janeiro nos dados dos mapas: deriva do Polaris e datas de Zhang Qian.
Conta 2 H, 29/12/2026. NUNCA escreve em v1/.
  python3 -B preparar.py               só confere: cada troca existe na contagem esperada, e o resultado abre
  python3 -B preparar.py /tmp/saida    também escreve os arquivos prontos nessa pasta (fora de v1/)
Arquivo com versão no nome sai com o número seguinte; os outros saem com o mesmo nome.
Os textos vêm de ../../passada-final/ERROS-TROCAS.json (itens de arquivo)."""
import json, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(AQUI + '/../../../..')
SAIDA = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else None
if SAIDA and (SAIDA + '/').startswith(R + '/v1/'): sys.exit('Recuso: a saída não pode ser v1/')
T = [t for t in json.load(open(AQUI + '/../../passada-final/ERROS-TROCAS.json')) if t['tipo'] == 'arquivo']
L = ('pt', 'en', 'es', 'fr')
# (arquivo, tema): contagem por língua. Os marcados NOVO não estavam em ERROS-TROCAS.json
CURTA = next(t for t in T if 'derivaram cerca' in t['antes']['pt'])
PLANO = {}
for t in T:
    for f in t['onde']: PLANO.setdefault(f, []).append((t, t['contagem'][f]))
NOVO = {'v1/mapa-rotas.json': dict(pt=1, en=0, es=0, fr=0),      # fonte do globo e do índice: sem ela o erro volta
        'v1/i18n/dados-v10-en.json': dict(pt=1, en=1, es=0, fr=0),  # textos do Mapa da aventura nas outras línguas
        'v1/i18n/dados-v10-es.json': dict(pt=1, en=0, es=1, fr=0),
        'v1/i18n/dados-v10-fr.json': dict(pt=1, en=0, es=0, fr=1)}
for f, c in NOVO.items(): PLANO.setdefault(f, []).append((CURTA, c))
def proximo(f):
    m = re.search(r'-v(\d+)(-(?:en|es|fr))?\.(js|json)$', f)
    if m: return f[:m.start(1)] + str(int(m[1]) + 1) + f[m.end(1):]
    m = re.search(r'-(\d+)\.(\d+)\.(\d+)\.js$', f)
    if m: return f[:m.start(3)] + str(int(m[3]) + 1) + '.js'
    return f
ruim = 0
for f, trocas in sorted(PLANO.items()):
    s = open(f'{R}/{f}', encoding='utf8', newline='').read(); feitas = 0
    for t, c in trocas:
        for l in L:
            a, d = t['antes'][l], t['depois'][l]; n = s.count(a)
            if n != c[l]: ruim += 1; print('CONTAGEM', f, l, 'esperava', c[l], 'achei', n, '|', a[:60]); continue
            s = s.replace(a, d); feitas += n
            if n and a in s: ruim += 1; print('SOBROU', f, l)
    nome = proximo(f)
    if nome != f and os.path.exists(f'{R}/{nome}'): ruim += 1; print('JÁ EXISTE versão mais nova:', nome)
    if f.endswith('.json'):
        try: json.loads(s)
        except ValueError as e: ruim += 1; print('JSON QUEBRADO', f, e)
    else:
        p = subprocess.run(['node', '--check', '-'], input=s, text=True, capture_output=True)
        if p.returncode: ruim += 1; print('JS QUEBRADO', f, p.stderr[:200])
    print(f'{feitas:2} trocas  {f}  ->  {nome}')
    if SAIDA:
        os.makedirs(os.path.dirname(f'{SAIDA}/{nome}'), exist_ok=True)
        open(f'{SAIDA}/{nome}', 'w', encoding='utf8', newline='').write(s)
print('RUINS:', ruim); sys.exit(bool(ruim))
