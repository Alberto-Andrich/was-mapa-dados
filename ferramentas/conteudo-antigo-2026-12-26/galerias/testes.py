"""Testes sem rede: monta um CMS de mentira com o texto da busca (v1/busca/indice.json), em 4 formatos de HTML. Uso: python3 testes.py"""
import json, os, re, sys, html, subprocess, gzip, tempfile
import monta as M
from trocas import IDS, LINGUAS, COLADAS, TROCAS
g = {x['p'].split('/')[-1]: x['l'] for x in json.load(open(M.RAIZ + '/v1/busca/indice.json'))['itens'] if x['p'].startswith('/galerias/')}
def corpo(t, jeito, lg, slug):
    ps = [p for p in t.split('\xa0')] if lg == 'pt' else [t]
    if jeito == 'paragrafos' and lg == 'pt': ps = [q for p in ps for q in re.split(r'(?<=[a-zà-ú][.!?])(?=[A-ZÀ-Ú])', p)]  # frase colada vira outro parágrafo
    if jeito == 'quebras' and lg == 'pt':  # a colagem pode ser só da descrição: no CMS haveria quebra de linha
        for a, b in COLADAS.get(slug, []): ps = [p.replace(a + b, a + '\n' + b) for p in ps]
    if jeito == 'escapado': ps = [html.escape(p) for p in ps]
    return ''.join(f'<p>{p}</p>' for p in ps)
def banco(jeito):
    b = []
    for s, i in IDS.items():
        for lg, loc in LINGUAS.items():
            c = corpo(g[s][lg][1], jeito, lg, s)
            b.append({'id': i or 'f' * 24, 'cmsLocaleId': loc, 'isDraft': False, 'fieldData': {'slug': s, 'descricao-rte': c, 'descricao-html': c}})
    return b
ruim = r'capturaras|expediçãoT|MikeO|tema oferecer|ajustara|testemunhara|oque |eo meio|daPat|de18|AdventureS|FotografiaE|haviam|vida descente|onça pintada|Matogro|entre eu |[a-zà-ú][.!?][A-ZÀ-Ú]'
for j in ('simples', 'paragrafos', 'quebras', 'escapado'):
    b = banco(j); itens, erros, avisos, rel = M.monta(b); assert not erros, erros
    assert len(IDS) == 18 and {(x['slug'], x['lingua']) for x in itens} >= set(TROCAS), 'faltou'
    velho = {(x['id'], x['cmsLocaleId']): x['fieldData'] for x in b}
    for x in itens:
        assert set(x['fieldData']) <= set(M.CAMPOS)
        for c, n in x['fieldData'].items():
            v = velho[(x['id'], x['cmsLocaleId'])][c]
            assert M.h(v) == x['antes_sha256'][c] and M.html_ok(n) and n.count('<p>') == v.count('<p>')
            if x['lingua'] == 'pt': assert not re.search(ruim, M.sem_espaco(n)), (x['slug'], re.search(ruim, M.sem_espaco(n)))
    # rodar outra vez sobre o texto novo não muda mais nada
    for x in itens: velho[(x['id'], x['cmsLocaleId'])].update(x['fieldData'])
    i2, e2, _, _ = M.monta(b); assert not e2 and not i2, (e2, len(i2))
    print(j, 'ok', len(itens), 'itens-língua')
b = banco('simples'); b[0]['fieldData']['descricao-rte'] = b[0]['fieldData']['descricao-rte'].replace('Acredito que conseguiu', 'Creio que conseguiu')
assert M.monta(b)[1]; print('texto mudado no CMS: recusa ok')
b = banco('simples'); b[0]['isDraft'] = True; assert M.monta(b)[1]; print('rascunho: recusa ok')
# trava da casa (confere_trava.py) com a fila montada
with tempfile.TemporaryDirectory() as d:
    b = banco('paragrafos'); json.dump(b, gzip.open(d + '/b.json.gz', 'wt', encoding='utf-8'))
    for a in ([sys.executable, 'monta.py', d + '/b.json.gz', d + '/f.json'], [sys.executable, M.RAIZ + '/ferramentas/uma-foto/confere_trava.py', d + '/f.json', d + '/b.json.gz']):
        r = subprocess.run(a, capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__))); assert r.returncode == 0, r.stdout + r.stderr; print(r.stdout.strip().splitlines()[-1][-60:])
