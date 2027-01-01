"""Ensaio completo numa CÓPIA, com ids fictícios, fotos de mentira para as que ainda não chegaram e OK fictício para quem ainda está em conferência. Nunca mexe no repositório de onde é chamado.
Na raiz: python3 -B ferramentas/exploradores-23-2027-01-01/ensaio.py /caminho/fora/do/repositorio      (a pasta não pode existir; apagar depois, alguns GB)"""
import gzip, hashlib, json, os, re, shutil, subprocess, sys
import comum, commons, recortes23 as recortes
from PIL import Image, ImageDraw
LE = next(p for p in (comum.R, '/home/claude/was-mapa-dados') if os.path.isdir(p + '/worker'))  # de onde copia: o repositório inteiro (só leitura)
D = os.path.abspath(sys.argv[1]); assert not os.path.exists(D) and not D.startswith((comum.R + '/', LE + '/')), 'escolher uma pasta que não existe, fora do repositório'
REL = 'ferramentas/' + comum.PASTA; os.makedirs(D); FORA = {'.git', 'dev', 'dossies', 'hemeroteca', 'backup-webflow', 'leves-c', 'leves'}
for x in os.listdir(LE):
    if x in FORA: continue
    o = f'{LE}/{x}'; shutil.copytree(o, f'{D}/{x}', symlinks=True, ignore=lambda d, n: [y for y in n if y in FORA or y == comum.PASTA]) if os.path.isdir(o) else shutil.copy2(o, f'{D}/{x}', follow_symlinks=False)
Q = f'{D}/{REL}'; shutil.copytree(comum.B, Q, ignore=shutil.ignore_patterns('saida', 'perfis', 'textos', '__pycache__')); T = D + '/_textos'; os.environ['WAS_TEXTOS'] = T
for n in comum.ORDEM:
    os.makedirs(f'{T}/{comum.DE[n][0]}', exist_ok=True); [shutil.copy2(p, f'{T}/{comum.DE[n][0]}/') for p in (comum.arq_texto(n), comum.arq_fontes(n), comum.arq_conf(n)) if os.path.exists(p)]
    if not comum.liberado(n): open(f'{T}/{comum.DE[n][0]}/{comum.DE[n][1].format(n)}', 'a', encoding='utf-8').write('\nOK PARA PUBLICAR\n'); print('OK fictício:', n)
Ps0 = comum.carrega()
for f in recortes.falta(comum.ORDEM, Ps0):  # foto de mentira: cabeça, busto
    w, h = 1000, 1300; im = Image.new('RGB', (w, h), '#cbb58e'); d = ImageDraw.Draw(im); d.ellipse([300, 130, 700, 580], fill='#7a4a2a'); d.rectangle([150, 550, 850, h], fill='#35506b'); k = f if re.search(r'-busto|rijksmuseum', f) else commons.chave(f); print('foto de mentira:', f)
    for l in (1600, 800): (im if w <= l else im.resize((l, round(h * l / w)))).save(f'{D}/v1/leves-h/{k}-{l}.webp', 'WEBP')
json.dump({n: {'id': hashlib.md5(n.encode()).hexdigest()[:24]} for n in comum.ORDEM}, open(Q + '/ids.json', 'w')); c_ = json.load(open(Q + '/caixas.json', encoding='utf-8'))
for n in comum.ORDEM: c_[n]['card']['visto'] = False  # para provar que o montar recusa
json.dump(c_, open(Q + '/caixas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def r(*a, ok=True):
    p = subprocess.run([sys.executable, '-B', f'{REL}/{a[0]}', *a[1:]], cwd=D, capture_output=True, text=True); bom = (p.returncode == 0) == ok
    print(('ok  ' if bom else 'RUIM'), ' '.join(a), '|', (p.stdout.strip().splitlines() or [''])[-1][:150])
    if not bom: print(p.stdout[-3000:], p.stderr[-3000:]); raise SystemExit(1)
    return p.stdout
MUDAM = ['v1/linha-do-tempo/linha-do-tempo-dados.json', 'v1/linha-do-tempo/linha-do-tempo-detalhes.json', 'v1/linha-do-tempo/linha-do-tempo-fr.json', 'v1/neste-dia/neste-dia-dados.json', 'v1/neste-dia/neste-dia-fr.json', 'v1/globo-tempo/lugares-fatos.json', 'v1/links/grupos.json',
         'ferramentas/mapa-exploradores/nascimentos.json', 'ferramentas/mapa-exploradores/fichas/fichas.json', 'ferramentas/mapa-exploradores/fichas/vida.json']
le = lambda: {f: open(f'{D}/{f}', encoding='utf-8').read() for f in MUDAM}; antes = le()
r('recortes23.py', 'atualizar'); r('recortes23.py', 'fazer'); r('montar.py', 'ids', ok=False); print('    (recusou, como deve, com recortes por olhar)')
for n in comum.ORDEM: r('recortes23.py', 'visto', n)
r('montar.py', 'ids'); r('categorias.py'); r('gerar_mini.py'); r('eventos.py'); r('conferir.py'); r('instalar.py', 'ver'); r('instalar.py', 'copiar'); r('instalar.py', 'copiar')
L = json.load(open(f'{Q}/saida/ferramentas/cms/fila/exploradores-23jan-ab-lugares-ler.json'))['itens']; os.makedirs(D + '/backup-webflow/cms-gravar')
json.dump([{'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'isDraft': False, 'fieldData': {'exploradores-que-passaram-por-aqui': ['f' * 24]}} for i in L], gzip.open(D + '/backup-webflow/cms-gravar/exploradores-23jan-ab-lugares-ler-ensaio.json.gz', 'wt'))
r('montar.py', 'lugares'); G = json.load(open(f'{Q}/saida/ferramentas/cms/fila/exploradores-23jan-ab-lugares.json'))['itens']; assert all(i['fieldData']['exploradores-que-passaram-por-aqui'][0] == 'f' * 24 and len(i['fieldData']['exploradores-que-passaram-por-aqui']) > 1 for i in G); print('    guias:', len(G) // 4, '; ninguém saiu de nenhum')
for s in ('aplicar-eventos.py', 'mapa_exploradores.py', 'variantes.py'): r(s, 'aplicar'); um = le(); r(s, 'aplicar'); assert le() == um, s + ' duplicou'
d = le()
for s in ('aplicar-eventos.py', 'mapa_exploradores.py', 'variantes.py'): r(s, 'desfazer')
fim = le()
for f in MUDAM:
    if fim[f] == antes[f]: print('    volta ao que era:', f)
    else:
        a, b = json.loads(antes[f]), json.loads(fim[f]); print('    volta com o mesmo conteúdo:' if a == b else '    DIFERENTE:', f, '' if a == b else {k: len(b[k]) - len(a[k]) for k in a if hasattr(a[k], '__len__') and a[k] != b[k]})
for q in 'AB':  # um lote só: gera e confere de novo, sem instalar
    r('recortes23.py', 'fazer', q); r('montar.py', 'ids', q)
print('    só A ou só B: textos e filas saem; categorias e mini-mapa de um lote só precisam ser gerados antes de instalar o outro')
print('ENSAIO COMPLETO em', D)
