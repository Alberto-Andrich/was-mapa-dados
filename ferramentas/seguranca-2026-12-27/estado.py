"""Texto de hoje (todos os campos, 4 línguas) dos itens das trocas de segurança, só com o que está no repositório. Não abre o CMS.
Vale a cópia mais nova do item (hora do cabeçalho do .gz); por cima entra a fila de mesmo nome, se a execução foi "gravar".
Uso: python3 -B estado.py [cópia-do-teste.json.gz ...] -> /tmp/w/estado.json (as cópias passadas contam como as mais novas)"""
import collections, glob, gzip, hashlib, json, os, re, subprocess, sys, time
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..')
sys.path.append(R + '/ferramentas/releitura-guias/avisos-2026-12-26')
from base import LING, LOC, LS, galeria, hora
DEST = '6b0837c81c01a8c7356ac72e'; RADAR = '6b0980a99af63138cccd2430'
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def alvo():
    S = {x['slug'] for x in json.load(open(R + '/ferramentas/conta2-c/seguranca/TROCAS.json'))}
    w = {i: s for i, s in json.load(open(R + '/ferramentas/guias/ids.json')).items() if s in S}
    w['6b0981a5bae6e2a2114dd9a1'] = 'travel-safely-in-tense-times'; return w
def modos():
    o = subprocess.run(['git', '-C', R, 'log', '--format=@%s', '--name-only', '--', 'backup-webflow/cms-gravar'], capture_output=True, text=True).stdout; m = ''; d = {}
    for l in o.split('\n'):
        if l[:1] == '@': m = 'gravar' if '(gravar)' in l else 'teste'
        elif l: d.setdefault(os.path.basename(l), m)
    return d
def main():
    W = alvo(); M = modos(); ev = collections.defaultdict(list); fil = {}
    for f in glob.glob(R + '/ferramentas/cms/fila/*.json'):
        d = json.load(open(f))
        if isinstance(d, dict) and d.get('colecao') in (DEST, RADAR):
            for x in d['itens']:
                if x['id'] in W: fil[os.path.basename(f)[:-5], x['id'], x['cmsLocaleId']] = x
    for f in glob.glob(R + '/backup-webflow/cms-gravar/*.gz') + sys.argv[1:]:
        for x in json.load(gzip.open(f)):
            if x['id'] in W and x.get('fieldData'): ev[x['id'], x['cmsLocaleId']].append((hora(f), 'cms', os.path.basename(f), x['fieldData']))
    for f in glob.glob(R + '/backup-webflow/fotos-guias/*.gz') + glob.glob(R + f'/backup-webflow/trafego-corpos-*/*.gz'):
        d = json.load(gzip.open(f))
        for x in d['itens'] if isinstance(d, dict) else d:
            if x['id'] in W and x.get('campo', 'corpo') == 'corpo':
                c = x.get('valor') or (x.get('fieldData') or {}).get('corpo')
                if c: ev[x['id'], x.get('cmsLocaleId') or x['loc']].append((hora(f), 'fotos' if 'fotos-guias' in f else 'traf', os.path.basename(f), {'corpo': c}))
    out = {}
    for i, s in sorted(W.items(), key=lambda z: z[1]):
        o = out[s] = {'id': i, 'colecao': RADAR if s.startswith('travel') else DEST, 'l': {}}; lote = None
        for l in LS:
            v = sorted(ev[i, LOC[l]], key=lambda z: z[0]); fd = {}; hist = []
            prev = None  # corpo previsto depois da última gravação: se a cópia seguinte não o confirma, avisa
            for t, k, n, d in v:
                if prev and k == 'cms' and d.get('corpo') != prev[1]: hist.append(f'{prev[0]} -> {n}')
                fd = {**fd, **d}; m = M.get(n, 'teste') if k == 'cms' else k; ap = ''; prev = None
                if k == 'cms':
                    q = fil.get((re.sub(r'-\d{4}\.json\.gz$', '', n), i, LOC[l]))
                    if m == 'teste': prev = (n, d.get('corpo'))
                    if q and m == 'gravar' and not q.get('reservadas'):
                        c = fd.get('corpo') or ''; bate = all(c.count(z['antes']) == 1 for z in q.get('trocas') or [])
                        if not bate and t == v[-1][0]: print('TROCA NÃO BATE', s, l, n)
                        for z in q.get('trocas') or []: c = c.replace(z['antes'], z['depois'])
                        fd = {**fd, **q['fieldData']}
                        if q.get('trocas'): fd['corpo'] = c
                        ap = '+fila'; prev = (n, fd['corpo'])
            t, k, n, d = v[-1]
            if k == 'fotos': lote = re.search(r'(gravar|teste)-lote-(\d\d)', n).groups()
            if hist: print('  mudou entre cópias', s, l, hist[-1])
            o['l'][l] = {'fd': fd, 'fonte': n + ap, 'hora': time.strftime('%d/%m %H:%M', time.gmtime(t - 10800)), 'comps': [x[2] for x in v if x[1] == 'cms'][-3:]}
        if lote and lote[0] == 'gravar':
            g, msg = galeria(lote[1], s, {l: [x for x in sorted(ev[i, LOC[l]], key=lambda z: z[0]) if x[1] == 'fotos'][-1][3]['corpo'] for l in LS}); print('galeria', s, msg)
            for l in LS:
                if g and 'lote' not in o['l'][l]['fonte']: print('  lida depois da galeria, igual à montada:', l, o['l'][l]['fd']['corpo'] == g[l]); continue
                if g: o['l'][l]['fd']['corpo'] = g[l]; o['l'][l]['fonte'] += '+galeria'
        print(s, sorted({(y['fonte'], y['hora']) for y in o['l'].values()}), [len(o['l'][l]['fd']['corpo']) for l in LS])
    os.makedirs('/tmp/w', exist_ok=True); json.dump(out, open('/tmp/w/estado.json', 'w'), ensure_ascii=False)
if __name__ == '__main__': main()
