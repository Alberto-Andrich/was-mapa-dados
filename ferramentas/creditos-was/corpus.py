"""Junta, dos backups e filas do repo, o valor mais novo de cada campo de texto do CMS: {(coleção?, id, língua, campo): valor}.
Só leitura. Usado por levanta.py e pelos testes. A data vem do nome da pasta/arquivo (quando não há, vale a mais antiga)."""
import glob, gzip, json, os, re
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def _le(p):
    b = open(p, 'rb').read()
    return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)

def _data(p):
    d = re.findall(r'2026-(\d\d)-(\d\d)', p); h = re.findall(r'-(\d{4})(?=[./])', p.replace('2026-', '2026_'))
    if d: a = d[-1]
    elif 'cms-gravar' in p or 'cms/fila' in p: a = ('12', '21')
    else: a = ('00', '00')
    return a + ((h[-1] if h else '0000'),)

def _itens(j, col=None):
    if isinstance(j, dict):
        col = j.get('colecao') or j.get('collection_id') or col
        if isinstance(j.get('fieldData'), dict) and (j.get('id') or j.get('_id')):
            for l in ([j['cmsLocaleId']] if j.get('cmsLocaleId') else j.get('cmsLocaleIds') or ['?']):
                for c, v in j['fieldData'].items(): yield col, j.get('id'), l, c, v, j['fieldData'].get('slug')
            return
        if isinstance(j.get('valor'), str) and j.get('id') and j.get('campo'):
            yield col, j['id'], j.get('loc', '?'), j['campo'], j['valor'], None; return
        for v in j.values():
            if isinstance(v, (dict, list)): yield from _itens(v, col)
    elif isinstance(j, list):
        for v in j:
            if isinstance(v, (dict, list)): yield from _itens(v, col)

def corpus():
    """[(origem, coleção, id, língua, campo, valor, slug)], só o valor mais novo de cada campo."""
    arqs = [p for r in ('backup-webflow', 'ferramentas/cms/fila') for p in glob.glob(f'{RAIZ}/{r}/**/*.json*', recursive=True)]
    fim = {}; slug = {}; cole = {}
    for p in sorted(arqs, key=_data):
        try: j = _le(p)
        except Exception: continue
        m = re.match(r'([0-9a-f]{24})\.json', os.path.basename(p))
        for col, i, l, c, v, s in _itens(j, m and m.group(1)):
            if s: slug[i] = s
            if col: cole[i] = col
            if isinstance(v, (str, dict, list)): fim[(i, l, c)] = (os.path.relpath(p, RAIZ), v)
    return [(o, cole.get(i, '?'), i, l, c, v, slug.get(i, '?')) for (i, l, c), (o, v) in fim.items()]
