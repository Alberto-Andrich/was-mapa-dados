"""Testes sem rede com a leitura REAL do CMS de 26/12 (12h27 e 12h30). Uso: python3 -B testes_cms.py"""
import copy, gzip, json, os, re, subprocess, sys, tempfile
import monta_cms as M
from trocas_cms import *
R = M.RAIZ + '/'
gz = lambda f: lambda: json.load(gzip.open(R + 'backup-webflow/cms-gravar/' + f, 'rt'))
historico, autores = gz('historico-a-leitura-2026-12-26-1227.json.gz'), gz('autores-leitura-2026-12-26-1230.json.gz')
RUIM = r'cientifico|Himala[iy]as|pode sentir|Patagonia,|lago baikal|previnir|Cingapura|Kathmandu|sétimo e oitavo|antes iniciar|mediática|tendo, formado|Em 2002 ,|as ilhas a vida|catamaran\b|onça pintada|\S[a-zà-ú][.!?][A-ZÀ-Ú][a-zà-ú]'
PEDE = r'(?i)sua contribuição|faça uma contrib|your contribution|make a contrib|su aporte|haga su|votre contribution|faites une|busca apoio|seeks support|busca apoyo|cherche des soutiens|ApoieA|SuporteM|#Support|#Apoy|Soutenez|SoutienM|você|usted|vous pourrez'
for parte, faz in (('historico', historico), ('autores', autores)):
    b = faz(); itens, prop, erros, rel, ler, ep = M.monta(parte, b); assert not erros and not ep, (erros, ep)
    velho = {(x['id'], x['cmsLocaleId']): x['fieldData'] for x in b}
    for x in itens + prop:
        for c, n in x['fieldData'].items():
            assert n != velho[(x['id'], x['cmsLocaleId'])][c] and x['antes_sha256'][c] == M.h(velho[(x['id'], x['cmsLocaleId'])][c])
            if x['lingua'] == 'pt' and c != 'tags': assert not re.search(RUIM, M.simples(n)), (x['slug'], c, re.search(RUIM, M.simples(n)))
            if x['lingua'] == 'fr' and c == H: assert not M.portugues(n), x['slug']
    feitos = {(x['slug'], x['lingua']) for x in itens}; quer = {k for k in TROCAS if (k[0] in AUTORES) == (parte == 'autores')}; assert feitos >= quer, quer - feitos
    assert all(x['slug'] != SET for x in itens) and (parte == 'autores' or len(prop) == 4)
    for x in prop:
        assert set(x['fieldData']) == {'name', 'tags', P, H}
        for c, n in x['fieldData'].items(): assert not re.search(PEDE, M.simples(n)), (x['lingua'], c, re.search(PEDE, M.simples(n)))
    print(parte, 'ok:', len(itens), 'itens-língua na fila;', len(prop), 'na proposta')
    b2 = copy.deepcopy(b)
    for x in b2:
        for y in itens + prop:
            if (y['id'], y['cmsLocaleId']) == (x['id'], x['cmsLocaleId']): x['fieldData'].update(y['fieldData'])
    i2, p2, e2, _, _, _ = M.monta(parte, b2)
    assert not e2 and not i2 and not p2, (e2, len(i2), len(p2)); print('  rodar de novo não muda nada: ok')
    if parte == 'historico':
        b4 = copy.deepcopy(b)
        for x in b4:
            if x['id'] == HIST[SET]: x['fieldData']['name'] = 'mudou'
        r4 = M.monta(parte, b4); assert not r4[2] and len(r4[0]) == len(itens) and not r4[1] and r4[5]; print('  proposta com erro não trava a fila principal: ok')
    b3 = copy.deepcopy(b); k = next(iter(x for x in TROCAS if (x[0] in AUTORES) == (parte == 'autores') and x[1] == 'pt'))
    for x in b3:
        if x['fieldData']['slug'] == k[0]:
            for c in x['fieldData']:
                if isinstance(x['fieldData'][c], str) and c != 'slug': x['fieldData'][c] = 'outro texto'
    assert M.monta(parte, b3)[2]; b3 = copy.deepcopy(b); b3[0]['isDraft'] = True; assert M.monta(parte, b3)[2]; assert M.monta(parte, b[1:])[2]
    print('  recusa texto mudado, rascunho e item que falta: ok')
    with tempfile.TemporaryDirectory() as d:
        d = sys.argv[1] if len(sys.argv) > 1 else d; bk = d + f'/{parte}.json.gz'; json.dump(b, gzip.open(bk, 'wt', encoding='utf-8'))
        r = subprocess.run([sys.executable, '-B', M.AQUI + '/monta_cms.py', parte, bk, d], capture_output=True, text=True); assert r.returncode == 0, r.stdout + r.stderr
        for f in [f'{parte}-a-revisao-2026-12-26.json'] + (['PROPOSTA-sete-cumes.json'] if prop else []):
            t = subprocess.run([sys.executable, '-B', R + 'ferramentas/uma-foto/confere_trava.py', f'{d}/{f}', bk], capture_output=True, text=True); assert t.returncode == 0, t.stdout; print('  trava da casa:', t.stdout.strip())
