"""Testes sem rede, sobre o HTML real lido do CMS em 26/12 às 12h16. Uso: python3 testes.py"""
import copy, gzip, json, os, re, subprocess, sys
import monta as M
from trocas import CAMPOS, IDS, LINGUAS
BK = M.RAIZ + '/backup-webflow/cms-gravar/galerias-leitura-2026-12-26-1216.json.gz'
b = json.load(gzip.open(BK, 'rt', encoding='utf-8')); fila = json.load(open(M.SAIDA)); LG = {v: k for k, v in LINGUAS.items()}
itens, erros, avisos, rel = M.monta(b); assert not erros and not avisos, (erros, avisos)
assert itens == fila['itens'] and fila['colecao'] == M.COL; print('fila em dia:', len(itens), 'itens-língua,', len({x['slug'] for x in itens}), 'galerias')
velho = {(x['id'], x['cmsLocaleId']): x['fieldData'] for x in b}; assert len(b) == 72 and len(IDS) == 18
novo = copy.deepcopy(b); nd = {(x['id'], x['cmsLocaleId']): x['fieldData'] for x in novo}
for x in itens:
    assert x['fieldData'] and set(x['fieldData']) <= set(CAMPOS)  # nenhuma imagem, título ou crédito
    for c, n in x['fieldData'].items():
        v = velho[(x['id'], x['cmsLocaleId'])][c]
        assert M.h(v) == x['antes_sha256'][c] and M.html_ok(n) and M.pars(n) == M.pars(v) and re.findall('<[^>]+>', n) == re.findall('<[^>]+>', v)
    nd[(x['id'], x['cmsLocaleId'])].update(x['fieldData'])
print('HTML inteiro, mesmas etiquetas e parágrafos: ok')
i2, e2, a2, _ = M.monta(novo); assert not i2 and not e2 and not a2; print('rodar de novo não muda nada: ok')
RUIM = r'capturaras|expediçãoT|MikeO|tema oferecer|ajustara|testemunhara|\boque\b|\beo meio|daPat|de18|AdventureS|FotografiaE|haviam|vida descente|onça pintada|Matogro|entre eu |[a-zà-ú][.!?][A-ZÀ-Ú]'
por = {}
for x in novo:
    f, l = x['fieldData'], LG[x['cmsLocaleId']]
    for c in CAMPOS:
        for t in re.split(r'<[^>]+>', f[c]): assert not re.search(RUIM, t), (f['slug'], l, c, re.search(RUIM, t))
    por.setdefault(f['slug'], set()).add(M.pars(f['descricao-rte']))
    r = M.sem_espaco(re.sub(r'</?(em|a)\b[^>]*>', '', f['descricao-rte'])); h = M.sem_espaco(f['descricao-html'])
    if f['slug'].startswith('arthur'): h = h[h.index(r[:40]):]; r = r[:len(h)]  # html tem uma frase a mais no começo; rte, o link no fim
    assert r == h, (f['slug'], l, 'os dois campos diferem')
assert all(len(v) == 1 for v in por.values()); print('4 línguas com os mesmos parágrafos; os dois campos dizem o mesmo: ok')
ruim = copy.deepcopy(b); k = next(x for x in ruim if x['fieldData']['slug'] == 'jalapao' and LG[x['cmsLocaleId']] == 'pt')
k['fieldData']['descricao-rte'] = k['fieldData']['descricao-rte'].replace('simples registros', 'meros registros'); assert M.monta(ruim)[1]; print('texto mudado no CMS: recusa ok')
r = subprocess.run([sys.executable, M.RAIZ + '/ferramentas/uma-foto/confere_trava.py', M.SAIDA, BK], capture_output=True, text=True); assert r.returncode == 0, r.stdout; print(r.stdout.strip())
