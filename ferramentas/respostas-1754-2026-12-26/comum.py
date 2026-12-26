"""Texto de hoje dos aventureiros = backup de 26/12 + trocas da fila do lote já gravado. Usado por monta.py (respostas das 17h54)."""
import gzip, hashlib, json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
AV = '64deae254b5dc28b3180428d'
LING = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
LOC = {v: k for k, v in LING.items()}
FONTES = [('a', '1722'), ('b', '1822'), ('c', '2056'), ('d', '1902'), ('e', '1921')]  # último backup de cada lote (o do modo gravar guarda o texto de ANTES)
h = lambda v: hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()

def atual():
    out = {}
    for lote, hora in FONTES:
        bk = {(x['id'], x['cmsLocaleId']): x['fieldData'] for x in json.load(gzip.open(f'{R}backup-webflow/cms-gravar/aventureiros-{lote}-2026-12-26-{hora}.json.gz', 'rt', encoding='utf-8'))}
        for it in json.load(open(f'{R}ferramentas/cms/fila/aventureiros-{lote}-2026-12-26.json'))['itens']:
            fd = dict(bk[it['id'], it['cmsLocaleId']]); c = fd['corpo']; fd.update(it['fieldData'])
            for t in it.get('trocas') or []:
                assert c.count(t['antes']) == 1, (it['slug'], it['lingua']); c = c.replace(t['antes'], t['depois'])
            if it.get('trocas'): fd['corpo'] = c
            out[it['slug'], it['lingua']] = (it['id'], fd)
    return out

def acha(txt, a, onde):  # aceita espaço comum ou fixo; tem de existir uma vez só
    m = re.findall('[ \u00a0\u202f]'.join(re.escape(p) for p in a.split(' ')), txt); assert len(m) == 1, (onde, len(m)); return m[0]

def aplica(corpo, pares, onde):
    novo, trocas = corpo, []
    for a, d in pares:
        a = acha(novo, a, onde)
        if '\u00a0' in a and '\u00a0' not in d: print('atenção, espaço fixo no trecho', onde)
        assert a != d and corpo.count(a) == 1 and a.count("'") == d.count("'") and not re.search('[—–]', d), onde
        novo = novo.replace(a, d); trocas.append({'antes': a, 'depois': d})
    marcas = lambda v: re.findall('<[^>]*>', v)
    assert marcas(corpo) == marcas(novo), onde
    for t in re.findall(r"ld\+json'>(.*?)</script>", novo, flags=re.S) + re.findall(r"data-mm='([^']*)'", novo): json.loads(t)
    return novo, trocas

def item(id_, slug, l, corpo, trocas): return {'id': id_, 'cmsLocaleId': LOC[l], 'slug': slug, 'lingua': l, 'antes_sha256': {'corpo': h(corpo)}, 'fieldData': {}, 'trocas': trocas}
