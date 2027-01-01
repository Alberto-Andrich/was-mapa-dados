"""Ensaio completo numa CÓPIA, com ids fictícios, fotos de mentira (retângulos nas medidas do Commons) e OK fictício para quem ainda está em conferência. Nunca mexe no repositório de onde é chamado.
Na raiz: python3 -B ferramentas/exploradores-10-2027-01-01/ensaio.py /caminho/fora/do/repositorio      (a pasta não pode existir; apagar depois, uns 4 GB)"""
import filecmp, gzip, hashlib, json, os, shutil, subprocess, sys
import comum, commons, recortes10 as recortes
from PIL import Image, ImageDraw
D = os.path.abspath(sys.argv[1]); assert not os.path.exists(D) and not D.startswith(comum.R), 'escolher uma pasta que não existe, fora do repositório'
REL = 'ferramentas/' + comum.PASTA; os.makedirs(D)
for x in os.listdir(comum.R):
    if x in ('.git', 'dev', 'dossies', 'hemeroteca', 'backup-webflow'): continue
    o = f'{comum.R}/{x}'; shutil.copytree(o, f'{D}/{x}', symlinks=True) if os.path.isdir(o) else shutil.copy2(o, f'{D}/{x}', follow_symlinks=False)
Q = f'{D}/{REL}'; T = D + '/_textos'; shutil.copytree(comum.TXT, T, ignore=shutil.ignore_patterns('__pycache__')); os.environ['WAS_TEXTOS'] = T
for n in comum.ORDEM:
    if not comum.liberado(n): open(f'{T}/conf-{n}.md', 'a', encoding='utf-8').write('\nOK PARA PUBLICAR\n'); print('OK fictício:', n)
MED = {'Admiralty': (8098, 6090), 'Catalan': (5715, 4266), 'René': (1792, 2479), 'Illustrations': (1235, 1024), 'Ludwig Leichhardt by': (2103, 2627), 'Ludwig Leichhardt6': (3789, 3102), 'Rio de': (6584, 4960), 'Spix': (1400, 1400), 'Mesoprion': (3748, 2551), 'Busto': (3000, 4000), 'Gomphrena': (2231, 3120),
       'Bildnis': (3537, 4189), 'Haddsch': (1326, 1878), 'MU Wa': (3936, 2568), 'Alexandrine': (2767, 3752), 'Gondokoro2': (5632, 4625), 'Pythéas': (1964, 3146), 'Thule': (1456, 900)}
for f in recortes.falta(comum.ORDEM, comum.carrega()):
    w, h = next((v for k, v in MED.items() if f.startswith(k)), (2000, 2600)); e = min(1, 1600 / w); w, h = round(w * e), round(h * e); im = Image.new('RGB', (w, h), '#cbb58e'); d = ImageDraw.Draw(im)
    d.ellipse([w * .3, h * .1, w * .7, h * .1 + w * .45], fill='#7a4a2a'); d.rectangle([w * .15, h * .1 + w * .42, w * .85, h], fill='#35506b'); d.rectangle([0, h - h // 12, w // 12, h], fill='red')  # cabeça, busto e o canto inferior esquerdo em vermelho
    for l in (1600, 800): (im if w <= l else im.resize((l, round(h * l / w)))).save(f'{D}/v1/leves-h/{commons.chave(f)}-{l}.webp', 'WEBP')
json.dump({n: {'id': hashlib.md5(n.encode()).hexdigest()[:24]} for n in comum.ORDEM}, open(Q + '/ids.json', 'w')); shutil.rmtree(Q + '/saida', ignore_errors=True)
def r(*a, ok=True):
    p = subprocess.run([sys.executable, '-B', f'{REL}/{a[0]}', *a[1:]], cwd=D, capture_output=True, text=True); bom = (p.returncode == 0) == ok
    print(('ok  ' if bom else 'RUIM'), ' '.join(a), '|', (p.stdout.strip().splitlines() or [''])[-1][:150])
    if not bom: print(p.stdout[-3000:], p.stderr[-3000:]); raise SystemExit(1)
    return p.stdout
MUDAM = ['v1/linha-do-tempo/linha-do-tempo-dados.json', 'v1/linha-do-tempo/linha-do-tempo-detalhes.json', 'v1/linha-do-tempo/linha-do-tempo-fr.json', 'v1/neste-dia/neste-dia-dados.json', 'v1/neste-dia/neste-dia-fr.json', 'v1/globo-tempo/lugares-fatos.json', 'v1/links/grupos.json',
         'ferramentas/mapa-exploradores/nascimentos.json', 'ferramentas/mapa-exploradores/fichas/fichas.json', 'ferramentas/mapa-exploradores/fichas/vida.json']
le = lambda: {f: open(f'{D}/{f}', encoding='utf-8').read() for f in MUDAM}; antes = le()
r('recortes10.py', 'atualizar'); r('recortes10.py', 'fazer'); r('montar.py', 'ids', ok=bool(not recortes.nao_vistos(comum.ORDEM))); print('    (recusou, como deve, com recortes por olhar)')
for n in comum.ORDEM: r('recortes10.py', 'visto', n)
r('montar.py', 'ids'); r('categorias.py'); r('gerar_mini.py'); r('eventos.py'); r('conferir.py'); r('instalar.py', 'ver'); r('instalar.py', 'copiar'); r('instalar.py', 'copiar')
L = json.load(open(f'{Q}/saida/ferramentas/cms/fila/exploradores-10ab-lugares-ler.json'))['itens']; os.makedirs(D + '/backup-webflow/cms-gravar')
json.dump([{'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'isDraft': False, 'fieldData': {'exploradores-que-passaram-por-aqui': ['f' * 24]}} for i in L], gzip.open(D + '/backup-webflow/cms-gravar/exploradores-10ab-lugares-ler-ensaio.json.gz', 'wt'))
r('montar.py', 'lugares'); G = json.load(open(f'{Q}/saida/ferramentas/cms/fila/exploradores-10ab-lugares.json'))['itens']; assert all(i['fieldData']['exploradores-que-passaram-por-aqui'][0] == 'f' * 24 and len(i['fieldData']['exploradores-que-passaram-por-aqui']) > 1 for i in G); print('    guias:', len(G) // 4, '; ninguém saiu de nenhum')
for s in ('aplicar-eventos.py', 'mapa_exploradores.py', 'variantes.py'): r(s, 'aplicar'); um = le(); r(s, 'aplicar'); assert le() == um, s + ' duplicou'
d = le()
for s in ('aplicar-eventos.py', 'mapa_exploradores.py', 'variantes.py'): r(s, 'desfazer')
fim = le()
for f in MUDAM:
    if fim[f] == antes[f]: print('    volta ao que era:', f)
    else:
        a, b = json.loads(antes[f]), json.loads(fim[f]); print('    volta com o mesmo conteúdo:' if a == b else '    DIFERENTE:', f, '' if a == b else {k: len(b[k]) - len(a[k]) for k in a if hasattr(a[k], '__len__') and a[k] != b[k]})
print('ENSAIO COMPLETO em', D)
