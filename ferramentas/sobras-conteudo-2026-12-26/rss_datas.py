"""Datas que faltam no RSS (14 filmes, "Uma foto, uma história", galerias, reportagens). NÃO grava em ferramentas/rss/: escreve rss-datas-proposta.json aqui.
Prova: o número do item no Webflow guarda a hora em que ele foi criado (8 primeiros algarismos); nas páginas fixas, o createdOn da cópia de 22/12.
Item criado antes de novembro de 2026 é do site antigo: fica sem data (d = null), porque a publicação verdadeira é outra. Uso: python3 -B rss_datas.py"""
import collections, datetime as D, glob, gzip, json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'; AQUI = os.path.dirname(os.path.abspath(__file__)) + '/'
COL = {'6b0837c81c01a8c7356ac72e': 'destinations', '6b0837c0a87db1ef502abe95': 'explorers', '64deae254b5dc28b318043cd': 'galerias', '6b0a4414927d38441aee179b': 'mishaps', '6b0aca1b35836e83e4c4dfc8': 'accidental-discoveries',
       '6b11bc15e113e6af2fe53f4d': 'films', '6b1914422cd4eee437582df2': 'historic-expeditions', '6b2dbfd092479ff5b0b93380': 'news-features'}
TIPOS = ['films', 'historias', 'galerias', 'world', 'news-features', 'historic-expeditions', 'mishaps', 'accidental-discoveries', 'survivors', 'unsolved-mysteries', 'court-of-history', 'explorers', 'destinations']
datas = json.load(open(R + 'ferramentas/rss/datas.json')); falta = [p for p, v in datas.items() if v['d'] is None and p.count('/') == 2 and p.split('/')[1] in TIPOS]
por = collections.defaultdict(list)
for p in datas:
    if p.count('/') == 2: por[p.split('/')[2]].append(p)
ids = collections.defaultdict(dict); pag = {}
def anda(o, col, arq):
    if isinstance(o, dict):
        col = o.get('colecao') or o.get('collectionId') or col; f = o.get('fieldData') if isinstance(o.get('fieldData'), dict) else {}
        s = f.get('slug') or o.get('slug'); i = str(o.get('id') or '')
        if s and re.fullmatch('[0-9a-f]{24}', i) and isinstance(s, str):
            if o.get('publishedPath') in datas and o.get('createdOn'): pag[o['publishedPath']] = o['createdOn']
            elif 'publishedPath' not in o:
                p = f'/{COL[col]}/{s}' if col in COL else (por[s][0] if len(por[s]) == 1 else None)
                if p in datas: ids[p][i] = arq
        for v in o.values(): anda(v, col, arq)
    elif isinstance(o, list):
        for v in o: anda(v, col, arq)
for a in sorted(glob.glob(R + 'backup-webflow/**/*.json*', recursive=True) + glob.glob(R + 'ferramentas/**/*.json*', recursive=True)):
    if a.startswith(AQUI): continue
    try: anda(json.loads(gzip.open(a).read() if a.endswith('.gz') else open(a, 'rb').read()), None, a[len(R):])
    except Exception: pass
NOVO = D.datetime(2026, 11, 1, tzinfo=D.timezone.utc); HOJE = D.datetime(2026, 12, 27, tzinfo=D.timezone.utc); prop, sem = {}, {}
for p in sorted(falta):
    if p in pag: t, de = D.datetime.fromisoformat(pag[p].replace('Z', '+00:00')), 'pagina'
    elif ids[p]:
        t = min(D.datetime.fromtimestamp(int(i[:8], 16), D.timezone.utc) for i in ids[p]); de = 'id'
        if len({i for i in ids[p]}) > 1: sem[p] = 'mais de um item: ' + ', '.join(ids[p]); continue
    else: sem[p] = 'sem id no repositório'; continue
    if t < NOVO: sem[p] = 'site antigo: criado em ' + t.strftime('%d/%m/%Y'); continue
    assert t < HOJE, p; prop[p] = {'d': t.strftime('%Y-%m-%dT%H:%M:%SZ'), 'de': de}
# prova: nas páginas que JÁ têm data, a criação bate com ela?
dif = []
for p, v in datas.items():
    if v['d'] and len(ids[p]) == 1 and p.split('/')[1] in TIPOS:
        t = D.datetime.fromtimestamp(int(next(iter(ids[p]))[:8], 16), D.timezone.utc); dif.append((abs((D.datetime.fromisoformat(v['d'].replace('Z', '+00:00')) - t).total_seconds()) / 86400, p))
c = lambda d: dict(collections.Counter(p.split('/')[1] for p in d))
print('faltam', c(falta)); print('proposta', c(prop)); print('sem', c(sem)); print('controle:', len(dif), 'páginas com data e id;', sum(x <= 1 for x, _ in dif), 'com até 1 dia de diferença;', sum(x > 2 for x, _ in dif), 'com mais de 2:', sorted(dif)[-6:])
json.dump({'proposta': prop, 'sem': sem}, open(AQUI + 'rss-datas-proposta.json', 'w'), ensure_ascii=False, indent=0, sort_keys=True)
