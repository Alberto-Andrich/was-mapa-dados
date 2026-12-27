"""Corpo de hoje, nas 4 línguas, dos 77 guias de AVISOS-PENDENTES.md (só leitura do repositório).
A hora de cada cópia sai do cabeçalho do .gz. Vale a cópia mais nova do item; por cima dela entra o que foi gravado logo depois: a fila de mesmo nome (cms-gravar) ou a galeria do lote (fotos-guias).
Uso: python3 -B base.py [cópia.json.gz do gravar.py, para refazer sobre o texto real do CMS] -> base.json"""
import collections, glob, gzip, hashlib, json, os, re, struct, subprocess, sys, tempfile, time
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..')
COL = '6b0837c81c01a8c7356ac72e'; LS = ['pt', 'en', 'es', 'fr']
LING = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}; LOC = {v: k for k, v in LING.items()}
def guias(): return re.findall(r'^\|.*?\(`([a-z0-9-]+)`\)', open(R + '/ferramentas/sobras-conteudo-2026-12-26/AVISOS-PENDENTES.md').read(), re.M)
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()  # igual ao confere_trava.py
def hora(f):
    with open(f, 'rb') as x: return struct.unpack('<I', x.read(8)[4:])[0]
def galeria(n, g, cs):
    with tempfile.TemporaryDirectory() as d:
        json.dump({g: cs}, open(d + '/e.json', 'w'))
        o = subprocess.run([sys.executable, '-B', R + '/ferramentas/fotos-guias/galeria.py', 'teste', n, '--local', d + '/e.json', d + '/s.json'], env={**os.environ, 'GUIAS': g}, capture_output=True, text=True)
        s = json.load(open(d + '/s.json')) if os.path.exists(d + '/s.json') else {}
        return s.get(g), o.stdout.strip().split('\n')[0]
def main():
    G = guias(); ids = {s: i for i, s in json.load(open(R + '/ferramentas/guias/ids.json')).items()}; quero = {ids[g] for g in G}
    ev = collections.defaultdict(list); filas = collections.defaultdict(dict)
    for f in glob.glob(R + '/ferramentas/cms/fila/*.json'):
        n = os.path.basename(f)[:-5]; d = json.load(open(f))
        if n.startswith('avisos-lugar-certo') or not isinstance(d, dict) or d.get('colecao') != COL: continue
        for x in d['itens']:
            if x['id'] in quero: filas[x['id'], LING[x['cmsLocaleId']]][n] = x
    for p in ['cms-gravar/*.gz', 'fotos-guias/*.gz', f'trafego-corpos-*/{COL}.json.gz']:
        for f in glob.glob(R + '/backup-webflow/' + p) + (sys.argv[1:] if p[0] == 'c' else []):
            d = json.load(gzip.open(f))
            for x in d['itens'] if isinstance(d, dict) else d:
                if x['id'] in quero and x.get('campo', 'corpo') == 'corpo':
                    ev[x['id'], LING[x.get('cmsLocaleId') or x['loc']]].append((hora(f), p[0], re.sub(r'\.json\.gz$', '', '/'.join(f.split('/')[-2:])), x.get('valor') or (x.get('fieldData') or {}).get('corpo'), (x.get('fieldData') or {}).get('atualizado-em')))
    out = {}
    for g in G:
        i = ids[g]; o = out[g] = {'id': i, 'l': {}}; lote = None
        for l in LS:
            v = sorted(ev[i, l], key=lambda z: z[0]); t, tipo, n, c, at = v[-1]; ap = ''
            at = next((z[4] for z in reversed(v) if z[4]), None); vistas = {re.sub(r'-\d{4}$', '', z[2].split('/')[-1]) for z in v if z[1] == 'c'}
            if tipo == 'c':
                q = filas[i, l].get(re.sub(r'-\d{4}$', '', n.split('/')[-1]))
                if q:
                    a = (q.get('fieldData') or {}).get('corpo') or c
                    for z in q.get('trocas') or []:
                        if a.count(z['antes']) == 1 and z['depois'] not in a: a = a.replace(z['antes'], z['depois'])
                        elif z['depois'] not in a: print('TROCA NÃO BATE', g, l, n)
                    ap = '+fila' if a != c else ''; c = a; at = (q.get('fieldData') or {}).get('atualizado-em', at)
            elif tipo == 'f': lote = re.search(r'(gravar|teste)-lote-(\d\d)', n).groups()
            assert c, (g, l, n)
            o['l'][l] = {'corpo': c, 'fonte': n + ap, 'hora': time.strftime('%d/%m %H:%M', time.gmtime(t - 10800)), 'at': at, 'filas_sem_copia': sorted(k for k in filas[i, l] if k not in vistas)}
        if lote and lote[0] == 'gravar':
            s, m = galeria(lote[1], g, {l: o['l'][l]['corpo'] for l in LS})
            for l in LS:
                if s: o['l'][l]['corpo'] = s[l]
                o['l'][l]['fonte'] += ' +galeria' if s else ' (' + m + ')'
    json.dump(out, open(A + '/base.json', 'w'), ensure_ascii=False)
    for g in out:
        x = out[g]['l']; print(g, sorted({(y['fonte'], y['hora']) for y in x.values()}), sorted({k for y in x.values() for k in y['filas_sem_copia']}), [len(x[l]['corpo']) for l in LS], {y['at'] for y in x.values()})
    print(len(G), 'guias')
if __name__ == '__main__': main()
