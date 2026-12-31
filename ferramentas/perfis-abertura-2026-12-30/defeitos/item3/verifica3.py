"""Confere as filas do item 3 e varre TODOS os publicados. So le. Precisa de bs4 e lxml.
Uso: python3 -B verifica3.py <pasta da copia particular>"""
import gzip, hashlib, json, os, re, sys, unicodedata
from urllib.parse import unquote
from bs4 import BeautifulSoup
A = os.path.dirname(os.path.abspath(__file__)) + '/'; P = sys.argv[1] + '/'
LG = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def n(s): return re.sub('[^a-z0-9 ]+', ' ', re.sub('[\u0300-\u036f]', '', unicodedata.normalize('NFD', s.lower())))
def destino(b):
    """Regra do wasancoras-1.0.0.js: [(id, texto, posicao da secao ou None, 'id' | 'adivinhado')], titulos."""
    d = BeautifulSoup(b, 'lxml'); tem = {e['id'] for e in d.select('[id]')}
    secs = [x for x in d.select('.dw-section,.dw-alt') if x.find('h2') and not x.select_one('.dw-nav')]
    if not secs: secs = [x for x in d.select('.dw-wrap') if x.find('h2') and not x.select_one('.dw-nav')]  # Darwin en e es: sem dw-section, o id vai na caixa interna
    sid = [x.get('id') for x in secs]; tit = [x.find('h2').get_text() for x in secs]; p = 0; out = []
    for a in d.select('.dw-nav a[href^="#"]'):
        i = unquote(a['href'][1:]); t = a.get_text()
        if i in tem or i in sid: out.append((i, t, sid.index(i) if i in sid else None, 'id' if i in tem else 'adivinhado')); continue
        ws = [w for w in n(t).split(' ') if len(w) >= 4]
        k = next((j for j in range(p, len(secs)) if any(w in n(tit[j]) for w in ws)), p)
        if k >= len(secs) or sid[k]: out.append((i, t, None, 'adivinhado')); continue
        sid[k] = i; p = k + 1; out.append((i, t, k, 'adivinhado'))
    return out, tit
corpos = {}; rasc = {}
for c, a in (('explorers', 'explorers'), ('aventureiros-e-exploradores', 'aventureiros')):
    its = json.load(gzip.open(P + a + '-itens-4-linguas.json.gz')); rasc[c] = {i['fieldData']['slug'] for i in its if i['isDraft']}
    for i in its:
        if not i['isDraft'] and not i['isArchived']: corpos[i['id'], i['cmsLocaleId']] = [c, i['fieldData']['slug'], LG[i['cmsLocaleId']], i['fieldData'].get('corpo') or '']
falhas = []
def ok(v, *m):
    if not v: falhas.append(m)
def aplica(arq):
    q = json.load(open(arq))
    for it in q['itens']:
        x = corpos[it['id'], it['cmsLocaleId']]; b = x[3]
        ok(h(b) == it['antes_sha256']['corpo'], arq, x[1:3], 'sha')
        for t in it['trocas']: ok(b.count(t['antes']) == 1, arq, x[1:3], t['antes'][:60]); b = b.replace(t['antes'], t['depois'])
        volta = b
        for t in reversed(it['trocas']):
            if t['depois'] and volta.count(t['depois']) == 1: volta = volta.replace(t['depois'], t['antes'])
        yield it, x, b, volta
novo = dict((k, v[3]) for k, v in corpos.items()); chaves = {}
for arq in ('perfis-item3-exploradores-1.json', 'perfis-item3-aventureiros-1.json'):
    ok(not re.search(r'[\w.+-]+@[\w-]+\.\w', open(A + arq).read()), arq, 'e-mail na fila')
    for it, x, b, volta in aplica(A + arq):
        k = it['id'], it['cmsLocaleId']; chaves[k] = x[1:3]; novo[k] = b
        ok(volta == x[3], x[1:3], 'nao desfaz')
        ok(BeautifulSoup(x[3], 'lxml').get_text() == BeautifulSoup(b, 'lxml').get_text(), x[1:3], 'texto mudou')
        if 'exploradores' in arq:
            ok(re.sub(r"(<div class='dw-(?:section|alt)') id='[^']+'", r'\1', b) == re.sub(r"(<div class='dw-(?:section|alt)') id='[^']+'", r'\1', x[3]), x[1:3], 'mudou mais que id')
            o, tit = destino(b); ok([y[2] for y in o] == list(range(7)) and all(y[3] == 'id' for y in o), x[1:3], o)
            i2 = re.findall(r"\sid='([^']+)'", b); ok(len(i2) == len(set(i2)), x[1:3], 'id repetido')
            if x[2] == 'pt': print(x[1], ' ; '.join(y[1] + ' -> ' + tit[y[2]] for y in o))
for n1 in ('exploradores', 'aventureiros'):
    for it, x, b, _ in aplica(A + '../fila-indice-%s.json' % n1):
        k = it['id'], it['cmsLocaleId']; ok(k not in chaves, 'NAS DUAS FILAS', x[1:3]); novo[k] = b if k not in chaves else novo[k]
print('itens nas filas do item 3:', len(chaves))
# varredura: com as 4 filas aplicadas, todo item do indice tem secao, em ordem, e as 4 linguas batem entre si
pos = {}
for k, (c, s, l, _) in corpos.items():
    if c != 'explorers': continue
    o, tit = destino(novo[k]); q = [y[2] for y in o]
    ok(None not in q and q == sorted(set(q)), s, l, 'fora de ordem ou sem secao', q); pos.setdefault(s, {})[l] = q
for s, v in pos.items(): ok(len(v) == 4 and len({tuple(q) for q in v.values()}) == 1, s, 'linguas diferentes', v)
print('exploradores varridos:', len(pos), 'perfis,', sum(map(len, pos.values())), 'itens')
sobra = {}
for k, (c, s, l, _) in corpos.items():
    for m in re.finditer(r"<a [^>]*href='[^']*/(explorers|aventureiros-e-exploradores)/([a-z0-9-]+)[^']*'[^>]*>", novo[k]):
        if m[2] in rasc[m[1]]: ok('ds-card' in m[0], s, l, 'link de texto para rascunho', m[2]); sobra.setdefault((s, m[2]), []).append(l)
print('cartoes que ainda levam a rascunho (fora da fila):', {k: len(v) for k, v in sobra.items()})
print('FALHAS', len(falhas)); [print(' ', *f) for f in falhas[:20]]; sys.exit(bool(falhas))
