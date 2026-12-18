# 18/12/2026 17h20: escolhe candidatos do lote 02 (mundo) a partir de hemeroteca/busca/ e enfileira os textos.
# Saída: hemeroteca/selecao-lote-02.json; pedidos novos em busca-pedidos.json (tx-*) e ocr-pedidos.json (LOC).
import json, re, os
A = os.path.dirname(os.path.abspath(__file__)); B = A + '/busca/'
def body(f):
    p = B + f
    return open(p, encoding='utf-8', errors='replace').read().partition('\n')[2] if os.path.exists(p) else ''
MOM = {  # momento: (buscas, regex, quotas {acervo: n})
 'polo-sul': (['amundsen-1912'], r'Amundsen', {'nl': 3, 'no': 3, 'de': 3}),
 'scott': (['scott1913'], r'Scott', {'nl': 3, 'no': 3, 'de': 3, 'us': 2}),
 'endurance-vivo': (['shackleton1916'], r'Shackleton', {'nl': 3, 'no': 2, 'de': 2}),
 'polo-norte': (['peary1909', 'cook1909'], r'Peary|Cook', {'us': 4, 'nl': 3, 'no': 3, 'de': 3}),
 'bleriot': (['bleriot1909'], r'Bl[eéè]riot', {'us': 2, 'nl': 2, 'no': 2, 'de': 2}),
 'santos-dumont': (['santosdumont1906'], r'Santos', {'us': 3, 'nl': 2, 'no': 2, 'de': 1}),
 'lindbergh': (['lindbergh1927'], r'Lindbergh', {'us': 4, 'nl': 3, 'no': 3, 'de': 3}),
 'italia': (['nobile1928', 'amundsen1928'], r'Nobile|Amundsen', {'us': 3, 'nl': 3, 'no': 4, 'de': 3}),
}
JA = set(re.findall(r"loc\('[^']*', '[^']*', '(sn\w+)', '([\d-]+)'", open(A + '/gerar_jornais.py').read()))
sel, busca, ocr = {}, json.load(open(A + '/busca-pedidos.json')), json.load(open(A + '/ocr-pedidos.json'))
for m, (bs, rx, q) in MOM.items():
    out = []; vistos = set()
    def add(ac, chave, o):
        if sum(1 for x in out if x['ac'] == ac) >= q.get(ac, 0) or chave in vistos: return
        vistos.add(chave); o['ac'] = ac; out.append(o)
    for b in bs:
        s = body('delpher-' + b + '.txt')
        for rec in re.findall(r'<srw:recordData>(.*?)</srw:recordData>', s, re.S):
            g = lambda t: (re.search(r'<' + t + r'[^>]*>(.*?)</' + t, rec, re.S) or [None, ''])[1]
            if g('ddd:spatial') != 'Landelijk': continue
            urn = g('dc:identifier').split('urn=')[-1]
            add('nl', 'nl' + g('ddd:papertitle'), {'j': g('ddd:papertitle'), 'd': g('dc:date')[:10].replace('/', '-'), 'tit': g('dc:title'), 'urn': urn})
        try:
            for it in json.loads(body('nb-' + b + '.txt'))['_embedded']['items']:
                md = it['metadata']; t = md.get('title', '').split(':')[0].strip()
                add('no', 'no' + t, {'j': t, 'd': md['originInfo']['issued'], 'id': it['id'], 'urn': (md.get('identifiers') or {}).get('urn', ''), 'lk': it['_links'].get('presentation', {}).get('href', '')})
        except Exception: pass
        try:
            for r in json.loads(body('loc-' + b + '.txt'))['results']:
                lccn = r['number_lccn'][0]; d = r['date']
                if (lccn, d) in JA: continue
                seg = r['image_url'][0].split('/iiif/')[1].split('/full/')[0]
                add('us', 'us' + lccn, {'j': r['title'].split(' of ', 1)[1].split(', ')[0] if ' of ' in r['title'] else r['title'], 'tt': r['title'], 'd': d, 'lccn': lccn, 'pg': int(r['id'].split('sp=')[1]), 'seg': seg, 'img': r['image_url'][0]})
        except Exception: pass
        s = body('ddb-' + b + '.txt')
        for mm in re.finditer(r'\{\s*"id":"([^"]+)".*?"paper_title":"((?:[^"\\]|\\.)*)".*?"provider":"([^"]*)".*?"publication_date":"([^"]+)".*?"place_of_distribution":\["([^"]*)"', s, re.S):
            add('de', 'de' + mm.group(2)[:30], {'j': mm.group(2), 'id': mm.group(1), 'prov': mm.group(3), 'd': mm.group(4)[:10], 'c': mm.group(5)})
    sel[m] = {'rx': rx, 'it': out}
    for o in out:
        if o['ac'] == 'nl': busca['tx-nl-' + o['urn'].replace(':', '_')] = 'http://resolver.kb.nl/resolve?urn=' + o['urn']
        if o['ac'] == 'no': busca['tx-no-' + o['id']] = f"https://api.nb.no/catalog/v1/items/{o['id']}/contentfragments?q={rx.split('|')[0].replace('[eéè]','e')}&fragSize=600&fragments=6"
        if o['ac'] == 'us':
            p = o['seg'].split(':'); ocr[f"{o['lccn']}-{o['d']}-{o['pg']}"] = {'u': 'https://tile.loc.gov/storage-services/' + '/'.join(p) + '.xml', 't': 'alto'}
    print(m, {k: sum(1 for x in out if x['ac'] == k) for k in q})
json.dump(sel, open(A + '/selecao-lote-02.json', 'w'), ensure_ascii=False, indent=1)
json.dump(busca, open(A + '/busca-pedidos.json', 'w'), indent=1)
json.dump(ocr, open(A + '/ocr-pedidos.json', 'w'), indent=1)
