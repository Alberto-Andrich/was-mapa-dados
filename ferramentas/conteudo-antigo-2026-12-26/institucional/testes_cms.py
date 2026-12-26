"""Testes sem rede: CMS de mentira com os textos REAIS que o repositório tem. Uso: python3 -B testes_cms.py [pasta para guardar o resultado]
Reais: 3 itens nas 4 línguas; os outros 6 em francês (25/12) e em português (principal: cópia de 22/12; html: o português que está no francês).
De mentira: inglês e espanhol desses 6 (só uma frase); dos autores, só o texto do índice da busca."""
import copy, gzip, json, os, re, subprocess, sys, tempfile
import monta_cms as M
from trocas_cms import *
R = M.RAIZ + '/'
gz = lambda f: json.load(gzip.open(R + 'backup-webflow/cms-gravar/' + f, 'rt'))
seo, fr = gz('seo-descricoes-historico-2026-12-26-1032.json.gz'), gz('historico-resumo-fr-1-1703.json.gz')
ix = {x['p']: x['l'] for x in json.load(open(R + 'v1/busca/indice.json'))['itens']}
def antigo(s):
    t = gzip.open(R + f'backup-webflow/oficial-antigo-2026-12-22/historico-de-atividades_{s}.gz', 'rt').read()
    i = t.index('w-richtext"'); i = t.index('>', i) + 1; p, j = 1, i
    for m in re.finditer(r'<(/?)div\b[^>]*>', t[i:]):
        p += -1 if m.group(1) else 1
        if not p: j = i + m.start(); break
    return t[i:j]
def historico():
    b = [copy.deepcopy(x) for x in seo if x['id'] in HIST.values()]; tem = {(x['id'], x['cmsLocaleId']) for x in b}
    f = {x['id']: x for x in fr}
    for s, i in HIST.items():
        for lg, loc in LINGUAS.items():
            if (i, loc) in tem: continue
            l = ix['/historico-de-atividades/' + s][lg]
            if lg == 'fr': b.append(copy.deepcopy(f[i])); continue
            fd = {'slug': s, 'name': l[2], 'subtitulo': l[1], P: antigo(s) if lg == 'pt' else '<p>Text.</p>', H: f[i]['fieldData'][H] if lg == 'pt' else 'Text.'}
            b.append({'id': i, 'cmsLocaleId': loc, 'isDraft': False, 'fieldData': fd})
    for x in b:  # como no CMS de hoje: resumo gravado em 26/12
        if not x['fieldData'].get('subtitulo'): x['fieldData']['subtitulo'] = ix['/historico-de-atividades/' + {v: k for k, v in HIST.items()}[x['id']]][{v: k for k, v in LINGUAS.items()}[x['cmsLocaleId']]][1]
    return b
def autores():
    return [{'id': f'{n:024d}', 'cmsLocaleId': loc, 'isDraft': False, 'fieldData': {'slug': s, 'name': ix['/autores/' + s][lg][0].split(' | ')[0], 'sobre-o-autor': ix['/autores/' + s][lg][1]}} for n, s in enumerate(AUTORES, 1) for lg, loc in LINGUAS.items()]
RUIM = r'cientifico|Himala[iy]as|pode sentir|Patagonia,|lago baikal|previnir|Cingapura|Kathmandu|sétimo e oitavo|antes iniciar|mediática|tendo, formado|Em 2002 ,|as ilhas a vida|catamaran\b|onça pintada|\S[a-zà-ú][.!?][A-ZÀ-Ú][a-zà-ú]'
PEDE = r'(?i)sua contribuição|faça uma contrib|your contribution|make a contrib|su aporte|haga su|votre contribution|faites une|busca apoio|seeks support|busca apoyo|cherche des soutiens|ApoieA|SuporteM|#Support|#Apoy|Soutenez|SoutienM|você|usted|vous pourrez'
for parte, faz in (('historico', historico), ('autores', autores)):
    b = faz(); itens, prop, erros, rel, ler = M.monta(parte, b); assert not erros, erros
    velho = {(x['id'], x['cmsLocaleId']): x['fieldData'] for x in b}
    for x in itens + prop:
        for c, n in x['fieldData'].items():
            assert n != velho[(x['id'], x['cmsLocaleId'])][c] and x['antes_sha256'][c] == M.h(velho[(x['id'], x['cmsLocaleId'])][c])
            if x['lingua'] == 'pt' and c != 'tags': assert not re.search(RUIM, M.simples(n)), (x['slug'], c, re.search(RUIM, M.simples(n)))
            if x['lingua'] == 'fr' and c == H: assert not M.portugues(n), x['slug']
    feitos = {(x['slug'], x['lingua']) for x in itens}; quer = {k for k in TROCAS if (k[0] in AUTORES) == (parte == 'autores')}; assert feitos >= quer, quer - feitos
    assert all(x['slug'] != SET for x in itens) and (parte == 'autores' or len(prop) == 4)
    for x in prop:
        assert set(x['fieldData']) == {'name', 'subtitulo', 'tags', P, H}
        for c, n in x['fieldData'].items(): assert not re.search(PEDE, M.simples(n)), (x['lingua'], c, re.search(PEDE, M.simples(n)))
    print(parte, 'ok:', len(itens), 'itens-língua na fila;', len(prop), 'na proposta')
    b2 = copy.deepcopy(b)
    for x in b2:
        for y in itens + prop:
            if (y['id'], y['cmsLocaleId']) == (x['id'], x['cmsLocaleId']): x['fieldData'].update(y['fieldData'])
    i2, p2, e2, _, _ = M.monta(parte, b2); e2 = [e for e in e2 if '#' not in e]  # apagar etiqueta não deixa rastro do "depois"
    assert not e2 and not i2 and not p2, (e2, len(i2), len(p2)); print('  rodar de novo não muda nada: ok')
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
