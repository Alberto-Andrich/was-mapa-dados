"""Ensaio completo numa CÓPIA, com ids fictícios, fotos de mentira para as que ainda não chegaram e OK fictício para quem ainda está em conferência. Nunca mexe no repositório de onde é chamado.
Na raiz: python3 -B ferramentas/exploradores-30b-2027-01-01/ensaio.py /caminho/fora/do/repositorio      (a pasta não pode existir; apagar depois, alguns GB)"""
import glob, gzip, hashlib, json, os, re, shutil, subprocess, sys
import comum, commons, recortes30 as recortes
from PIL import Image, ImageDraw
LE = comum.R  # de onde copia (só leitura); as fotos de v1/leves-h ficam de fora, e só as deste lote são copiadas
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
z_ = json.load(open(Q + '/lote.json', encoding='utf-8')); z_['padrao'] = 'ABCDE'; json.dump(z_, open(Q + '/lote.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)  # o ensaio leva os cinco lotes
F_ = json.load(open(comum.B + '/anesia/anesia.json', encoding='utf-8'))['anesia-pinheiro-machado']['categoria aviacao (cat-N nova)']['f'].split('/')[-1]; Image.new('RGB', (800, 533), '#777').save(f'{D}/v1/leves-h/{F_}', 'WEBP')  # cartão de mentira da Anésia
json.dump({n: {'id': hashlib.md5(n.encode()).hexdigest()[:24]} for n in comum.ORDEM}, open(Q + '/ids.json', 'w')); c_ = json.load(open(Q + '/caixas.json', encoding='utf-8'))
for n in comum.ORDEM: c_[n]['card'].update(visto=False, visto_alta=False)  # para provar que o montar recusa
json.dump(c_, open(Q + '/caixas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
SOMAR = ('../mini/leve/somar.py', f'{REL}/mapas-30.json', '--mini', 'v1/mini', '--saida', f'{REL}/saida/v1/mini', '--guia', REL)
def r(*a, ok=True):
    if a[0] == SOMAR[0]: shutil.rmtree(Q + '/saida/v1/mini', ignore_errors=True)
    p = subprocess.run([sys.executable, '-B', f'{REL}/{a[0]}', *a[1:]], cwd=D, capture_output=True, text=True); bom = (p.returncode == 0) == ok
    print(('ok  ' if bom else 'RUIM'), ' '.join(a), '|', (p.stdout.strip().splitlines() or [''])[-1][:150])
    if not bom: print(p.stdout[-3000:], p.stderr[-3000:]); raise SystemExit(1)
    return p.stdout
MUDAM = ['v1/linha-do-tempo/linha-do-tempo-dados.json', 'v1/linha-do-tempo/linha-do-tempo-detalhes.json', 'v1/linha-do-tempo/linha-do-tempo-fr.json', 'v1/neste-dia/neste-dia-dados.json', 'v1/neste-dia/neste-dia-fr.json', 'v1/globo-tempo/lugares-fatos.json', 'v1/links/grupos.json',
         'ferramentas/mapa-exploradores/nascimentos.json', 'ferramentas/mapa-exploradores/fichas/fichas.json', 'ferramentas/mapa-exploradores/fichas/vida.json']
le = lambda: {f: open(f'{D}/{f}', encoding='utf-8').read() for f in MUDAM}; antes = le()
r('recortes30.py', 'atualizar'); r('recortes30.py', 'fazer'); r('montar.py', 'ids', ok=False); print('    (recusou, como deve, com recortes por olhar)')
for n in comum.ORDEM: r('recortes30.py', 'visto', n)
r('montar.py', 'ids'); r('categorias.py'); r('mapas_json.py'); r('eventos.py'); r('conferir.py'); r(*SOMAR); r('conferir.py'); r('instalar.py', 'ver'); r('instalar.py', 'copiar'); r('instalar.py', 'copiar')
L = json.load(open(f'{Q}/saida/ferramentas/cms/fila/exploradores-30b-abcde-lugares-ler.json'))['itens']; os.makedirs(D + '/backup-webflow/cms-gravar')
json.dump([{'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'isDraft': False, 'fieldData': {'exploradores-que-passaram-por-aqui': ['f' * 24]}} for i in L], gzip.open(D + '/backup-webflow/cms-gravar/exploradores-30b-abcde-lugares-ler-ensaio.json.gz', 'wt'))
r('montar.py', 'lugares'); G = json.load(open(f'{Q}/saida/ferramentas/cms/fila/exploradores-30b-abcde-lugares.json'))['itens']; assert all(i['fieldData']['exploradores-que-passaram-por-aqui'][0] == 'f' * 24 and len(i['fieldData']['exploradores-que-passaram-por-aqui']) > 1 for i in G); print('    guias:', len(G) // 4, '; ninguém saiu de nenhum')
for s in ('aplicar-eventos.py', 'mapa_exploradores.py', 'variantes.py'): r(s, 'aplicar'); um = le(); r(s, 'aplicar'); assert le() == um, s + ' duplicou'
d = le()
for s in ('aplicar-eventos.py', 'mapa_exploradores.py', 'variantes.py'): r(s, 'desfazer')
fim = le()
for f in MUDAM:
    if fim[f] == antes[f]: print('    volta ao que era:', f)
    else:
        a, b = json.loads(antes[f]), json.loads(fim[f]); print('    volta com o mesmo conteúdo:' if a == b else '    DIFERENTE:', f, '' if a == b else {k: len(b[k]) - len(a[k]) for k in a if hasattr(a[k], '__len__') and a[k] != b[k]})
print('--- só o lote A, numa cópia sem nada instalado e sem os textos de B e C')
for x in ('v1/mini', 'v1/exploradores', 'ferramentas/exploradores/categorias'): shutil.rmtree(f'{D}/{x}'); shutil.copytree(f'{LE}/{x}', f'{D}/{x}')
shutil.rmtree(Q + '/saida'); shutil.rmtree(Q + '/perfis'); shutil.move(T + '/lote11', D + '/_l11'); shutil.move(T + '/lote12', D + '/_l12'); os.remove(Q + '/eventos.json'); os.remove(Q + '/mapas-30.json')
def volta(q):
    r('recortes30.py', 'fazer', q); r('montar.py', 'ids', q); r('categorias.py', q); r('mapas_json.py', q); r(*SOMAR); r('eventos.py', q); r('conferir.py', q); r('instalar.py', 'copiar')
    for s in ('aplicar-eventos.py', 'mapa_exploradores.py', 'variantes.py'): r(s, 'aplicar', q); um = le(); r(s, 'aplicar', q); assert le() == um, s + ' duplicou'
volta('A')
print('--- depois B, C, D e E, com o A já instalado'); shutil.move(D + '/_l11', T + '/lote11'); shutil.move(D + '/_l12', T + '/lote12'); volta('BCDE')
a_, b_ = ({k: json.loads(v) for k, v in x.items()} for x in (le(), d)); assert a_ == b_, 'A e depois BCD não deu o mesmo que todos juntos: ' + str([k for k in a_ if a_[k] != b_[k]]); print('    dá o mesmo resultado de todos juntos')
print('ENSAIO COMPLETO em', D)
