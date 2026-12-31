"""Item 3 (30/12/2026): gera as duas filas. So le a copia particular; escreve so nesta pasta.
Uso: python3 -B gerar3.py <pasta da copia particular>"""
import gzip, hashlib, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)) + '/'; P = sys.argv[1] + '/'
LG = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
le = lambda a: json.load(gzip.open(P + a + '-itens-4-linguas.json.gz'))
SEM_FR = ('pt', 'en', 'es')
INDICE = {'bartolomeu-dias': SEM_FR, 'matthew-henson': tuple(LG.values()), 'robert-peary': tuple(LG.values())}
def ids(f, l):
    """Nestes 3 perfis o indice tem 7 itens e o corpo 7 secoes na mesma ordem (+ creditos): o id do item n vai para a secao n."""
    if l not in INDICE.get(f['slug'], ()): return
    b = f['corpo']; nav = re.findall(r"<a href='#([^']+)' class='dw-nav-a'>", b)
    s = re.findall(r"<div class='dw-(?:section|alt)'><div class='dw-wrap'><h2 class='dw-h2'>.*?</h2>", b)
    assert len(nav) == 7 and len(s) == 8, (f['slug'], l, len(nav), len(s))
    return [{'antes': x, 'depois': x.replace("'><div", "' id='%s'><div" % k, 1)} for x, k in zip(s, nav)]
av = le('aventureiros'); RASC = {i['fieldData']['slug'] for i in av if i['isDraft']}
def link(f, l):
    """Link de texto (nao cartao) para perfil em rascunho: fica so o nome."""
    r = [(m[0], m[2]) for m in re.finditer(r"<a [^>]*href='(?:/(?:en|es|fr))?/aventureiros-e-exploradores/([a-z0-9-]+)'[^>]*>([^<]*)</a>", f.get('corpo') or '') if m[1] in RASC]
    return [{'antes': a, 'depois': n} for a, n in r]
def fila(nome, itens, col, faz, aviso):
    its = []
    for it in itens:
        f = it['fieldData']; l = LG[it['cmsLocaleId']]
        if it['isDraft'] or it['isArchived']: continue
        t = faz(f, l)
        if not t: continue
        for x in t: assert f['corpo'].count(x['antes']) == 1, (f['slug'], l, x)
        its.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'slug': f['slug'], 'lingua': l, 'antes_sha256': {'corpo': h(f['corpo'])}, 'fieldData': {}, 'trocas': t})
    its.sort(key=lambda x: (x['slug'], ['pt', 'en', 'es', 'fr'].index(x['lingua'])))
    json.dump({'colecao': col, 'aviso': aviso, 'itens': its}, open(A + nome, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(nome, len(its), 'itens', sum(len(x['trocas']) for x in its), 'trocas')
fila('perfis-item3-exploradores-1.json', le('explorers'), '6b0837c0a87db1ef502abe95', ids, 'Perfis, item 3: poe id nas secoes que o indice chama (Bartolomeu Dias, pt en es; Matthew Henson e Robert Peary, 4 linguas). So atributo, nenhum texto. Rodar teste antes.')
fila('perfis-item3-aventureiros-1.json', av, '64deae254b5dc28b3180428d', link, 'Perfis, item 3: tira o link de texto para perfil em rascunho e deixa o nome (Vicente Albanez, 4 linguas). Rodar teste antes.')
