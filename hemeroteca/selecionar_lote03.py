# 19/12/2026 07h58 (Brasília): escolhe candidatos do lote 03 (Piccard 1931, Earhart 1937, Everest 1953)
# a partir de hemeroteca/busca/ e enfileira os textos (tx-nl-*, tx-no-*, lic-de-*; LOC no ocr-pedidos.json).
# Saída: hemeroteca/selecao-lote-03.json. Textos da DDB saem direto da busca (campo plainpagefulltext) para busca/ddbtx-*.txt.
# Direitos (regras do lote 02): KB/Delpher imagem só até 1955 (mais de 70 anos); Everest 1953 fica SEM imagem (fotos de agência);
# DDB imagem só com licença livre; NB sem imagem; LOC de 1931 e 1937 SEM imagem (depois de 1928).
import json, re, os
A = os.path.dirname(os.path.abspath(__file__)); B = A + '/busca/'
def body(f):
    p = B + f
    return open(p, encoding='utf-8', errors='replace').read().partition('\n')[2] if os.path.exists(p) else ''
MOM = {
 'piccard': ('piccard1931', r'Piccard', {'nl': 3, 'no': 2, 'de': 3, 'us': 2}),
 'earhart': ('earhart1937', r'Earhart', {'nl': 3, 'no': 2, 'de': 3, 'us': 3}),
 'everest': ('everest1953', r'Everest|Hillary', {'nl': 3, 'no': 2, 'de': 3, 'us': 0}),
}
EVITA_DE = re.compile(r'NSDAP|Nationalsozialist|NS-|Gauorgan|amtliches Organ des Gaues', re.I)
def docs_ddb(s):
    dec = json.JSONDecoder(); out = []
    for m in re.finditer(r'\{\s*"id":"', s):
        try: o, _ = dec.raw_decode(s, m.start()); out.append(o)
        except Exception: pass
    return out
sel, busca, ocr = {}, json.load(open(A + '/busca-pedidos.json')), json.load(open(A + '/ocr-pedidos.json'))
for m, (b, rx, q) in MOM.items():
    out = []; vistos = set()
    def add(ac, chave, o):
        if sum(1 for x in out if x['ac'] == ac) >= q.get(ac, 0) or chave in vistos: return False
        vistos.add(chave); o['ac'] = ac; out.append(o); return True
    s = body('delpher-' + b + '.txt')
    recs = re.findall(r'<srw:recordData>(.*?)</srw:recordData>', s, re.S)
    recs.sort(key=lambda r: 0 if '>Landelijk<' in r else (2 if 'Indië' in r else 1))
    for rec in recs:
        g = lambda t: (re.search(r'<' + t + r'[^>]*>(.*?)</' + t, rec, re.S) or [None, ''])[1]
        if 'Indië' in g('ddd:spatial'): continue
        if not re.search(rx, g('dc:title'), re.I): continue
        pg = g('ddd:page'); pg = int(pg) if pg.isdigit() else int(re.sub(r'\D', '', g('ddd:pageurl').split(':p')[-1]) or 1)
        add('nl', 'nl' + g('ddd:papertitle'), {'j': g('ddd:papertitle'), 'd': g('dc:date')[:10].replace('/', '-'), 'tit': g('dc:title'),
            'urn': g('dc:identifier').split('urn=')[-1], 'c': g('ddd:spatialCreation'), 'pageurl': g('ddd:pageurl'), 'pg': pg})
    try:
        for it in json.loads(body('nb-' + b + '.txt'))['_embedded']['items']:
            md = it['metadata']; t = md.get('title', '').split(':')[0].strip()
            add('no', 'no' + t, {'j': t, 'd': md['originInfo']['issued'], 'id': it['id'], 'urn': (md.get('identifiers') or {}).get('urn', ''),
                'c': (md.get('geographic') or {}).get('city', '') if isinstance(md.get('geographic'), dict) else ''})
    except Exception as e: print(m, 'nb', e)
    if q.get('us'):
        try:
            for r in json.loads(body('loc-' + b + '.txt'))['results']:
                lccn = r['number_lccn'][0]; seg = r['image_url'][0].split('/iiif/')[1].split('/full/')[0]
                add('us', 'us' + lccn, {'tt': r['title'], 'j': r['title'], 'd': r['date'], 'lccn': lccn, 'pg': int(r['id'].split('sp=')[1].split('&')[0]), 'seg': seg})
        except Exception as e: print(m, 'loc', e)
    for d in docs_ddb(body('ddb-' + b + '.txt')):
        t = d.get('paper_title', '')
        if EVITA_DE.search(t): continue
        txt = d.get('plainpagefulltext', '')
        txt = ' '.join(txt) if isinstance(txt, list) else txt
        if not re.search(rx, txt): continue
        iss = d['id'].split('-')[0]
        if add('de', 'de' + t[:30], {'j': t, 'id': d['id'], 'prov': d.get('provider', ''), 'd': d['publication_date'][:10],
               'c': (d.get('place_of_distribution') or [''])[0], 'pg': int(d.get('pagenumber') or 1), 'thumb': d.get('thumbnail', '')}):
            jan = [txt[max(0, x.start() - 700): x.start() + 1200] for x in re.finditer(rx, txt)][:3]
            open(B + 'ddbtx-' + m + '-' + iss + '.txt', 'w').write('HTTP 200 texto\n' + '\n----\n'.join(jan))
            busca['lic-de-' + iss] = 'https://api.deutsche-digitale-bibliothek.de/2/items/' + iss
    sel[m] = {'rx': rx, 'it': out}
    for o in out:
        if o['ac'] == 'nl': busca['tx-nl-' + o['urn'].replace(':', '_')] = 'http://resolver.kb.nl/resolve?urn=' + o['urn']
        if o['ac'] == 'no': busca['tx-no-' + o['id']] = f"https://api.nb.no/catalog/v1/items/{o['id']}/contentfragments?q={rx.split('|')[0]}&fragSize=600&fragments=6"
        if o['ac'] == 'us':
            p = o['seg'].split(':'); ocr[f"{o['lccn']}-{o['d']}-{o['pg']}"] = {'u': 'https://tile.loc.gov/storage-services/' + '/'.join(p) + '.xml', 't': 'alto'}
    print(m, {k: sum(1 for x in out if x['ac'] == k) for k in q}, [x['j'][:28] for x in out])
json.dump(sel, open(A + '/selecao-lote-03.json', 'w'), ensure_ascii=False, indent=1)
json.dump(busca, open(A + '/busca-pedidos.json', 'w'), indent=1)
json.dump(ocr, open(A + '/ocr-pedidos.json', 'w'), indent=1)
