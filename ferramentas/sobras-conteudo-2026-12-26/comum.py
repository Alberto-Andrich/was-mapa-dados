"""Texto de hoje de cada item = backup mais novo (tirado antes da gravação) + a fila gravada logo depois dele.
Uso: from comum import *; ATUAL[slug, lingua] = (id, colecao, fieldData)"""
import gzip, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
LING = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
LOC = {v: k for k, v in LING.items()}; LS = ['pt', 'en', 'es', 'fr']
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()  # igual ao confere_trava.py
fila = lambda n: json.load(open(f'{R}ferramentas/cms/fila/{n}.json'))
# slug: (fila gravada, hora do backup de antes da gravação). A última gravação de cada item nas filas do repo, procurada pelo id.
BASE = {'x-adventure-crossroads-academia-militar-agulhas-negras-aman-recebe-a-was-com-entusiasmo': ('historico-b-2026-12-26', '1951'),
        'marcos-palhares': ('aventureiros-e-2026-12-26', '1921'), 'niede-guidon-a-arqueologa-da-humanidade': ('w78-livros', '1955'),
        'una-isi-kayawa': ('hk-fora-livro', '1326'), 'o-povo-de-luzia': ('livro-povo-de-luzia-1', '2202'),
        'carstensz-pyramid': ('seg-ajustes-3', '1346'), 'ometepe': ('avisos-imp-2b-2026-12-26', '1352')}

def aplica_item(fd, it):
    fd = dict(fd); c = fd.get('corpo')
    for t in it.get('trocas') or []:
        assert c.count(t['antes']) == 1, (it['slug'], it['lingua'], c.count(t['antes']), t['antes'][:60]); c = c.replace(t['antes'], t['depois'])
    if it.get('trocas'): fd['corpo'] = c
    fd.update(it.get('fieldData') or {}); return fd

ATUAL = {}; ANTES = {}
for slug, (n, hora) in BASE.items():
    d = fila(n); its = {(i['id'], i['cmsLocaleId']): i for i in d['itens']}
    for x in json.load(gzip.open(f'{R}backup-webflow/cms-gravar/{n}-{hora}.json.gz', 'rt', encoding='utf-8')):
        if x['fieldData'].get('slug') != slug: continue
        k = x['id'], x['cmsLocaleId']; l = LING[k[1]]; ANTES[slug, l] = x['fieldData']
        ATUAL[slug, l] = (x['id'], d['colecao'], aplica_item(x['fieldData'], dict(its[k], slug=slug, lingua=l)))
    assert all((slug, l) in ATUAL for l in LS), slug

class Fila:
    def __init__(s, nome, aviso): s.nome, s.aviso, s.itens, s.col = 'conteudo-solto-' + nome, aviso, [], None
    def poe(s, slug, l, campos=None, trocas=()):
        i, col, fd = ATUAL[slug, l]; assert s.col in (None, col); s.col = col; campos = campos or {}
        for c, v in campos.items():
            assert fd.get(c) and fd[c] != v and 'fora da copia' not in str(fd[c]) and '@' not in v and 'EMAIL' not in v, (slug, l, c)
        soma = {c: h(fd[c]) for c in campos}; it = {'id': i, 'cmsLocaleId': LOC[l], 'slug': slug, 'lingua': l}
        if trocas: soma['corpo'] = h(fd['corpo']); it['trocas'] = [{'antes': a, 'depois': d} for a, d in trocas]
        s.itens.append(dict(it, antes_sha256=soma, fieldData=campos)); aplica_item(fd, s.itens[-1])
    def salva(s):
        s.itens.sort(key=lambda i: (i['slug'], LS.index(i['lingua'])))
        json.dump({'colecao': s.col, 'aviso': s.aviso + ' gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>; gravar só com PODE GRAVAR.', 'itens': s.itens}, open(f'{R}ferramentas/cms/fila/{s.nome}.json', 'w'), ensure_ascii=False, indent=1)
        print(s.nome, len(s.itens), 'itens', sum(len(i.get('trocas') or []) for i in s.itens), 'trocas')
