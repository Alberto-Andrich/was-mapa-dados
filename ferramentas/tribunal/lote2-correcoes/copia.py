"""Junta a cópia local mais recente do CMS para o ensaio de gerar.py (27/12/2026). Só lê o repositório; nenhuma rede.
Uso: python3 -B copia.py /tmp/copia-lote2.json
Base: backup-webflow/trafego-corpos-otimiza-2026-12-22-0144 (só o corpo). O que nasceu ou mudou depois vem das cópias de ferramentas/cms
(texto de antes da gravação) e, por cima, da própria fila gravada. Saída no formato das cópias: [{id, cmsLocaleId, fieldData}]."""
import glob, gzip, json, os, re, sys
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/'
PAG = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/paginas.json'))
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
def gz(p): return json.load(gzip.open(p, 'rt', encoding='utf-8'))
def monta():
    ids = {p['id']: s for s, p in PAG.items()}; o = {}
    def fd(i, l): return o.setdefault((i, l), {})
    for f in ['trafego-corpos-2026-12-20/6b0aca1b35836e83e4c4dfc8.json.gz'] + sorted(os.path.relpath(x, R + 'backup-webflow') for x in glob.glob(R + 'backup-webflow/trafego-corpos-otimiza-2026-12-22-0144/*.gz')):
        for r in gz(R + 'backup-webflow/' + f):
            if r['id'] in ids: fd(r['id'], r['loc'])[r['campo']] = r['valor']
    for s, p in PAG.items():  # "depois": nomes em ordem de tempo; .gz = cópia do CMS, .json = fila gravada
        for f in p.get('depois', []):
            if f.endswith('.gz'):
                for a in gz(R + 'backup-webflow/cms-gravar/' + f):
                    if a['id'] == p['id'] and a.get('fieldData'): fd(a['id'], a['cmsLocaleId']).update(a['fieldData'])
            else:
                for it in json.load(open(R + 'ferramentas/cms/fila/' + f))['itens']:
                    if it['id'] != p['id']: continue
                    x = fd(it['id'], it['cmsLocaleId']); x.update(it['fieldData'])
                    for t in it.get('trocas', []): assert x['corpo'].count(t['antes']) == 1, (s, f); x['corpo'] = x['corpo'].replace(t['antes'], t['depois'])
    # Campos curtos que as cópias de corpo não têm: descrição de busca (v1/busca/indice.json) e resumo (base dos perfis de 26/12)
    busca = {x['p']: x['l'] for x in json.load(open(R + 'v1/busca/indice.json'))['itens']}
    base = json.load(open(R + 'ferramentas/perfis-anos-2026-12-26/saida/base-2026-12-26-anos.json'))
    for (i, l), v in o.items():
        c = [k for k, x in LOC.items() if x == l][0]; b = busca.get('/explorers/' + ids[i], {}).get(c)
        if b and 'descricao-seo' not in v: v['descricao-seo'] = b[1]
        if i in base and c in base[i]['L']: v.setdefault('resumo', base[i]['L'][c]['r'])
        v.setdefault('slug', ids[i])
    return [{'id': i, 'cmsLocaleId': l, 'fieldData': v} for (i, l), v in o.items()]
if __name__ == '__main__':
    c = monta(); json.dump(c, open(sys.argv[1], 'w'), ensure_ascii=False); print('páginas-língua', len(c))
