"""Ensaio completo numa CÓPIA, com ids fictícios, fotos de mentira para as que ainda não chegaram e OK fictício para quem ainda está em conferência. Nunca mexe no repositório de onde é chamado.
Na raiz: python3 -B ferramentas/exploradores-29-2027-01-01/ensaio.py /caminho/fora/do/repositorio      (a pasta não pode existir; apagar depois, alguns GB)"""
import glob, gzip, hashlib, json, os, re, shutil, subprocess, sys
import comum, commons, recortes29 as recortes
from PIL import Image, ImageDraw
LE = comum.R  # de onde copia (só leitura); as fotos de v1/leves-h ficam de fora, e só as dos 29 são copiadas
D = os.path.abspath(sys.argv[1]); assert not os.path.exists(D) and not D.startswith(LE + '/'), 'escolher uma pasta que não existe, fora do repositório'
REL = 'ferramentas/' + comum.PASTA; os.makedirs(D); FORA = {'.git', 'dev', 'dossies', 'hemeroteca', 'backup-webflow', 'leves-c', 'leves', 'leves-h'}
for x in os.listdir(LE):
    if x in FORA: continue
    o = f'{LE}/{x}'; shutil.copytree(o, f'{D}/{x}', symlinks=True, ignore=lambda d, n: [y for y in n if y in FORA or y == comum.PASTA]) if os.path.isdir(o) else shutil.copy2(o, f'{D}/{x}', follow_symlinks=False)
Q = f'{D}/{REL}'; shutil.copytree(comum.B, Q, ignore=shutil.ignore_patterns('saida', 'perfis', 'textos', '__pycache__')); T = D + '/_textos'; os.environ['WAS_TEXTOS'] = T
for n in comum.ORDEM:
    os.makedirs(f'{T}/{comum.DE[n]}', exist_ok=True); [shutil.copy2(p, f'{T}/{comum.DE[n]}/') for p in (comum.arq_texto(n), comum.arq_fontes(n), comum.arq_conf(n)) if os.path.exists(p)]
    if not comum.liberado(n): open(f'{T}/{comum.DE[n]}/conf-{n}.md', 'a', encoding='utf-8').write('\nOK PARA PUBLICAR\n'); print('OK fictício:', n)
Ps0 = comum.carrega(); falsas = recortes.falta(comum.ORDEM, Ps0); os.makedirs(D + '/v1/leves-h')
for f in sorted({c['arquivo'] for P in Ps0.values() for c in P['creditos']} | {x['alta'] for n in comum.ORDEM for x in recortes.C[n].values() if x.get('alta')}):
    for l in (1600, 800):
        k = f if f.endswith('-alta') else comum.chave(f); o = comum.acha(f'v1/leves-h/{k}-{l}.webp')
        if os.path.exists(o): shutil.copy2(o, f'{D}/v1/leves-h/')
for f in falsas:  # foto de mentira: cabeça, busto
    w, h = 1000, 1300; im = Image.new('RGB', (w, h), '#cbb58e'); d = ImageDraw.Draw(im); d.ellipse([300, 130, 700, 580], fill='#7a4a2a'); d.rectangle([150, 550, 850, h], fill='#35506b'); k = comum.chave(f); print('foto de mentira:', f)
    for l in (1600, 800): (im if w <= l else im.resize((l, round(h * l / w)))).save(f'{D}/v1/leves-h/{k}-{l}.webp', 'WEBP')
json.dump({n: {'id': hashlib.md5(n.encode()).hexdigest()[:24]} for n in comum.ORDEM}, open(Q + '/ids.json', 'w')); c_ = json.load(open(Q + '/caixas.json', encoding='utf-8'))
for n in comum.ORDEM: c_[n]['card'].update(visto=False, visto_alta=False)  # para provar que o montar recusa
json.dump(c_, open(Q + '/caixas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def r(*a, ok=True):
    p = subprocess.run([sys.executable, '-B', f'{REL}/{a[0]}', *a[1:]], cwd=D, capture_output=True, text=True); bom = (p.returncode == 0) == ok
    print(('ok  ' if bom else 'RUIM'), ' '.join(a), '|', (p.stdout.strip().splitlines() or [''])[-1][:150])
    if not bom: print(p.stdout[-3000:], p.stderr[-3000:]); raise SystemExit(1)
    return p.stdout
MUDAM = ['v1/linha-do-tempo/linha-do-tempo-dados.json', 'v1/linha-do-tempo/linha-do-tempo-detalhes.json', 'v1/linha-do-tempo/linha-do-tempo-fr.json', 'v1/neste-dia/neste-dia-dados.json', 'v1/neste-dia/neste-dia-fr.json', 'v1/globo-tempo/lugares-fatos.json', 'v1/links/grupos.json',
         'ferramentas/mapa-exploradores/nascimentos.json', 'ferramentas/mapa-exploradores/fichas/fichas.json', 'ferramentas/mapa-exploradores/fichas/vida.json']
le = lambda: {f: open(f'{D}/{f}', encoding='utf-8').read() for f in MUDAM}; antes = le()
r('recortes29.py', 'atualizar'); r('recortes29.py', 'fazer'); r('montar.py', 'ids', ok=False); print('    (recusou, como deve, com recortes por olhar)')
for n in comum.ORDEM: r('recortes29.py', 'visto', n)
r('montar.py', 'ids'); r('categorias.py'); r('mapas_json.py'); r('eventos.py'); r('conferir.py'); r('instalar.py', 'ver'); print('    (sem mini-mapa único: tudo passa só com mapas-29.json)'); r('gerar_mini.py'); r('conferir.py'); r('instalar.py', 'ver'); r('instalar.py', 'copiar'); r('instalar.py', 'copiar')
L = json.load(open(f'{Q}/saida/ferramentas/cms/fila/exploradores-29jan-ab-lugares-ler.json'))['itens']; os.makedirs(D + '/backup-webflow/cms-gravar')
json.dump([{'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'isDraft': False, 'fieldData': {'exploradores-que-passaram-por-aqui': ['f' * 24]}} for i in L], gzip.open(D + '/backup-webflow/cms-gravar/exploradores-29jan-ab-lugares-ler-ensaio.json.gz', 'wt'))
r('montar.py', 'lugares'); G = json.load(open(f'{Q}/saida/ferramentas/cms/fila/exploradores-29jan-ab-lugares.json'))['itens']; assert all(i['fieldData']['exploradores-que-passaram-por-aqui'][0] == 'f' * 24 and len(i['fieldData']['exploradores-que-passaram-por-aqui']) > 1 for i in G); print('    guias:', len(G) // 4, '; ninguém saiu de nenhum')
r('pares.py', 'mostrar'); r('pares.py', 'ler'); r('pares.py', 'gravar', ok=False); print('    (recusou, como deve, sem a cópia do que está no ar)')
Z = [x for f in glob.glob(D + '/ferramentas/cms/fila/exploradores-26jan-ab-[0-9].json') for x in json.load(open(f))['itens']]
def copia(itens): json.dump([dict(x, isDraft=False) for x in itens], gzip.open(D + '/backup-webflow/cms-gravar/exploradores-29jan-pares-ler-ensaio.json.gz', 'wt'))
copia(Z); r('pares.py', 'gravar'); pq = f'{Q}/saida/ferramentas/cms/fila/exploradores-29jan-pares.json'; um = open(pq).read(); copia([dict(x, fieldData=dict(x['fieldData'], corpo={(y['id'], y['cmsLocaleId']): y for y in json.loads(um)['itens']}.get((x['id'], x['cmsLocaleId']), x)['fieldData']['corpo'])) for x in Z]); r('pares.py', 'gravar'); assert open(pq).read() == um, 'pares duplicou'; assert len(json.loads(um)['itens']) == 8
for s in ('aplicar-eventos.py', 'mapa_exploradores.py', 'variantes.py'): r(s, 'aplicar'); um = le(); r(s, 'aplicar'); assert le() == um, s + ' duplicou'
d = le()
for s in ('aplicar-eventos.py', 'mapa_exploradores.py', 'variantes.py'): r(s, 'desfazer')
fim = le()
for f in MUDAM:
    if fim[f] == antes[f]: print('    volta ao que era:', f)
    else:
        a, b = json.loads(antes[f]), json.loads(fim[f]); print('    volta com o mesmo conteúdo:' if a == b else '    DIFERENTE:', f, '' if a == b else {k: len(b[k]) - len(a[k]) for k in a if hasattr(a[k], '__len__') and a[k] != b[k]})
print('--- só o lote A, numa cópia sem nada instalado e sem os textos do lote9')
for x in ('v1/mini', 'v1/exploradores', 'ferramentas/exploradores/categorias'): shutil.rmtree(f'{D}/{x}'); shutil.copytree(f'{LE}/{x}', f'{D}/{x}')
shutil.rmtree(Q + '/saida'); shutil.rmtree(Q + '/perfis'); shutil.rmtree(T + '/lote9'); os.remove(Q + '/eventos.json'); os.remove(Q + '/mapas-29.json')
r('recortes29.py', 'fazer', 'A'); r('montar.py', 'ids', 'A'); r('categorias.py', 'A'); r('mapas_json.py', 'A'); r('gerar_mini.py', 'A'); r('eventos.py', 'A'); r('conferir.py', 'A'); r('instalar.py', 'copiar')
for s in ('aplicar-eventos.py', 'mapa_exploradores.py', 'variantes.py'): r(s, 'aplicar', 'A'); um = le(); r(s, 'aplicar', 'A'); assert le() == um, s + ' duplicou'
print('--- depois o lote B, com o A já instalado')
for n in comum.nomes(['B', 'C']):
    os.makedirs(f'{T}/lote9', exist_ok=True); [shutil.copy2(p, f'{T}/lote9/') for p in (comum.arq_texto(n), comum.arq_fontes(n), comum.arq_conf(n)) if os.path.exists(p)]
    if not comum.liberado(n): open(f'{T}/lote9/conf-{n}.md', 'a', encoding='utf-8').write('\nOK PARA PUBLICAR\n')
r('recortes29.py', 'fazer', 'B'); r('montar.py', 'ids', 'B'); r('categorias.py', 'B'); r('mapas_json.py', 'B'); r('gerar_mini.py', 'B'); r('eventos.py'); r('conferir.py', 'B'); r('instalar.py', 'copiar')
for s in ('aplicar-eventos.py', 'mapa_exploradores.py', 'variantes.py'): r(s, 'aplicar', 'B'); um = le(); r(s, 'aplicar', 'B'); assert le() == um, s + ' duplicou'
assert {k: json.loads(v) for k, v in le().items()} == {k: json.loads(v) for k, v in d.items()}, 'A e depois B não deu o mesmo que os dois juntos'; print('    A e depois B dá o mesmo resultado dos dois juntos')
print('--- depois o lote C (Patyegarang), com OK fictício')
r('recortes29.py', 'fazer', 'C'); r('montar.py', 'ids', 'C'); r('categorias.py', 'C'); r('mapas_json.py'); r('gerar_mini.py', 'C'); r('conferir.py', 'C'); r('instalar.py', 'copiar')
for s in ('mapa_exploradores.py', 'variantes.py'): r(s, 'aplicar', 'C'); um = le(); r(s, 'aplicar', 'C'); assert le() == um, s + ' duplicou'
print('--- chega um recorte em alta: tem de pedir o olho de novo')
Image.new('RGB', (1400, 1400), '#777').save(D + '/v1/leves-h/cecilia-payne-busto-alta-1600.webp', 'WEBP'); Image.new('RGB', (800, 800), '#777').save(D + '/v1/leves-h/cecilia-payne-busto-alta-800.webp', 'WEBP')
r('montar.py', 'ids', 'A', ok=False); r('recortes29.py', 'visto', 'cecilia-payne', 'main'); r('montar.py', 'ids', 'A'); assert 'cecilia-payne-busto-alta-1600.webp' in ''.join(open(f).read() for f in glob.glob(f'{Q}/saida/ferramentas/cms/fila/exploradores-29jan-a-[0-9].json')), 'o recorte em alta não foi usado'
print('ENSAIO COMPLETO em', D)
