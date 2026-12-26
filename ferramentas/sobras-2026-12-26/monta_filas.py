"""Filas do CMS (nada grava aqui). Uso: python3 -B monta_filas.py. Ordem para gravar: gravar.py teste, confere_trava.py, e só com PODE GRAVAR."""
import gzip, hashlib, json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
LING = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
LIV = '64deae254b5dc28b318043cb'; h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
le = lambda f: json.load(gzip.open(R + 'backup-webflow/' + f, 'rt', encoding='utf-8'))
def salva(nome, itens, aviso):
    itens.sort(key=lambda i: (i['slug'], list(LING.values()).index(i['lingua']))); assert len({(i['id'], i['cmsLocaleId']) for i in itens}) == len(itens)
    json.dump({'colecao': LIV, 'aviso': aviso + ' gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>; gravar só com PODE GRAVAR.', 'itens': itens}, open(f'{R}ferramentas/cms/fila/{nome}.json', 'w'), ensure_ascii=False, indent=1); print(nome, len(itens))
def item(i, loc, slug, a, b): assert a != b; return {'id': i, 'cmsLocaleId': loc, 'slug': slug, 'lingua': LING[loc], 'antes_sha256': {'analise': h(a)}, 'fieldData': {'analise': b}}
# 1. O Mundo ao Lado: sai o parágrafo do aviso (a foto não está na página). Parte do texto que a fila livros-trilhos gravou.
velha = json.load(open(R + 'ferramentas/cms/fila/livros-trilhos-2026-12-26.json')); orig = {(x['id'], x['cmsLocaleId']): x['fieldData']['analise'] for x in le('cms-gravar/livros-trilhos-2026-12-26-2207.json.gz')}
it = []
for x in velha['itens']:
    a = x['fieldData']['analise']; b, n = re.subn(r'<p><strong>[^<]*WAS[^<]*</strong>[^<]*</p>$', '', a); assert n == 1 and b == orig[x['id'], x['cmsLocaleId']]
    it.append(item(x['id'], x['cmsLocaleId'], x['slug'], a, b))
salva('livros-trilhos-2-2026-12-26', it, 'Volta ao texto de antes da fila livros-trilhos.')
# 2. Dois livros do Mundo por Terra: 301 mil vira 302 mil km. Texto da cópia de 22/12 + a troca de endereço gravada logo depois dela.
SL = {'6b08f258d77963cbf4c77145': 'mundo-por-terra-cada-canto-do-mundo', '6b08f258d77963cbf4c77141': 'mundo-por-terra-onde-terminam-as-estradas'}; it = []
for x in le('trafego-corpos-otimiza-2026-12-22-0144/64deae254b5dc28b318043cb.json.gz'):
    if x['id'] in SL and x['campo'] == 'analise':
        assert x['valor'].count('/mundo-was/mundo-por-terra"') == 1; a = x['valor'].replace('/mundo-was/mundo-por-terra"', '/world/world-by-land"')
        b, n = re.subn(r'301([.,\s\u00a0\u202f])000', r'302\g<1>000', a); assert n == 1, (x['id'], x['loc'], n)
        it.append(item(x['id'], x['loc'], SL[x['id']], a, b)); print(LING[x['loc']], re.search(r'.{70}302.000.{50}', b).group(0))
salva('livros-302-mil-2026-12-26', it, 'Cópia de 22/12: se alguém mexeu na análise depois, a trava recusa.')
