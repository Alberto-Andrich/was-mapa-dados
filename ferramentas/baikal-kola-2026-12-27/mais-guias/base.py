"""Texto de hoje dos 6 guias: a cópia mais nova do CMS no repositório mais, quando houve gravação, as trocas daquela fila."""
import gzip, json, os
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); LS = ('pt', 'en', 'es', 'fr')
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
# slug: (id, cópia, fila gravada logo depois da cópia). O português do lena-delta foi lido de novo às 14h47 e é igual ao montado
G = {'franz-josef-land': ('6b30b6bdf320c61ed94d0a9d', 'fjl-exploradores-1-1549', 'fjl-exploradores-1'), 'yamal-peninsula': ('6b30b6bdf320c61ed94d0aa7', 'icones-frios-1-1501', 'icones-frios-1'),
     'lena-delta': ('6b30b6bdf320c61ed94d0aac', 'destinos-russia-norte-3-0756', 'destinos-russia-norte-3'), 'manpupuner': ('6b30b6bdf320c61ed94d0aa2', 'manpupuner-sagrado-1-1506', 'manpupuner-sagrado-1'),
     'lena-pillars': ('6b29d081b40bf9bb8cece77f', 'seguranca-A-2-2031', 'seguranca-A-2'), 'bering-strait': ('6b09b77c43430a9928f77a63', 'icones-frios-1-1501', 'icones-frios-1')}
def base():
    B = {}
    for s, (i, copia, fila) in G.items():
        its = json.load(gzip.open(f'{R}/backup-webflow/cms-gravar/{copia}.json.gz')); q = json.load(open(f'{R}/ferramentas/cms/fila/{fila}.json'))['itens'] if fila else []; B[s] = {}
        for l in LS:
            fd = dict(next(x for x in its if x['id'] == i and x['cmsLocaleId'] == LOC[l])['fieldData'])
            for x in q:
                if (x['id'], x['cmsLocaleId']) != (i, LOC[l]): continue
                for t in x.get('trocas') or []:
                    assert fd['corpo'].count(t['antes']) == 1, (s, l, t['antes'][:80]); fd['corpo'] = fd['corpo'].replace(t['antes'], t['depois'])
                fd.update(x['fieldData'])
            B[s][l] = fd
    return B
