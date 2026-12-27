"""Texto de hoje do CMS, pelas cópias do repositório na ordem dos commits (hora UTC), só com as filas gravadas de verdade (as de teste não contam). Só leitura."""
import copy, glob, json, os, re, subprocess, sys
sys.dont_write_bytecode = True
R = '/home/claude/was-mapa-dados/'
sys.path[:0] = [R + 'ferramentas/credito-was-ultimo-2026-12-26', R + 'ferramentas/respostas-1944-2026-12-26']
import comum
from comum import *
QUANDO, MODO = {}, {}
log = subprocess.run(['git', '-C', R, 'log', '--no-merges', '--reverse', '--date=format-local:%d|%H%M', '--format=@%ad|%s', '--name-only', '--diff-filter=AM', '--', 'backup-webflow/cms-gravar'], capture_output=True, text=True, env=dict(os.environ, TZ='UTC')).stdout
t = None
for x in log.split('\n'):
    if x.startswith('@'): d, hm, s = x[1:].split('|', 2); t = (int(d), hm); m = re.search(r'\((teste|gravar)\)', s); modo = m[1] if m else None
    elif x: b = os.path.basename(x); QUANDO.setdefault(b, t); MODO.setdefault(b, modo)
comum.quando = lambda p: QUANDO.get(os.path.basename(p))
_ult = {}
def monta():
    for x in (ATUAL, ONDE, COL, SLUG, QUEBRAS, SEM_DIA): x.clear()
    ev = []
    for p in glob.glob(BK + 'trafego-corpos-otimiza-2026-12-22-0144/*.json.gz'): ev.append(((22, '0144'), 'corpos', p))
    for p in glob.glob(BK + 'creditos-was-2026-12-2*/*.json.gz'):
        m = re.search(r'12-(\d\d)-(\d{4})/', p); ev.append(((int(m[1]), m[2]), 'corpos', p))
    for p in glob.glob(BK + 'cms-gravar/*.json.gz'):
        q = comum.quando(p)
        if q: ev.append((q, 'gravar', p))
        else: SEM_DIA.add(os.path.basename(p))
    ev.sort(); ultima = {}; nome = lambda p: re.sub(r'-\d{4}\.json\.gz$', '', os.path.basename(p))
    for q, tt, p in ev:
        if tt == 'gravar': ultima[nome(p)] = p
    for q, tt, p in ev:
        d = abre(p); n = nome(p); curto = p.replace(BK, '')
        if tt == 'corpos':
            for x in d:
                if 'valor' in x: poe(x['id'], LING.get(x.get('loc') or x.get('cmsLocaleId')), x['campo'], x['valor'], curto); COL[x['id']] = os.path.basename(p).split('.')[0]
            continue
        f = json.load(open(FI + n + '.json')) if os.path.exists(FI + n + '.json') else None
        its = {(i['id'], i['cmsLocaleId']): i for i in f['itens']} if f else {}
        for x in d:
            if x.get('novo') or 'fieldData' not in x: continue
            i, loc = x['id'], x['cmsLocaleId']; l = LING.get(loc); fd = x['fieldData']
            if f: COL[i] = f['colecao']
            if fd.get('slug'): SLUG[i] = fd['slug']
            for c, v in fd.items():
                if isinstance(v, str) and ('fora da copia' in v or reservada.MARCA in v): continue
                a = ATUAL.get((i, l), {}).get(c)
                if isinstance(v, str) and a is not None and a != v: QUEBRAS.append((curto, SLUG.get(i, i), l, c, ONDE[i, l, c]))
                poe(i, l, c, v, curto)
            b = os.path.basename(p); md = MODO.get(b)
            if (i, loc) not in its or not (md == 'gravar' or (md is None and p == ultima[n])): continue
            aplica(n, its[i, loc])
def aplica(n, it):
    i, l = it['id'], LING[it['cmsLocaleId']]; dep = 'depois de ' + n
    fd = ATUAL.get((i, l))
    if fd is None: QUEBRAS.append((n, i, l, 'sem texto')); return
    if it.get('reservadas'):
        it = copy.deepcopy(it); ruins = reservada.aplica([it], [{'fieldData': fd}])
        if ruins: QUEBRAS.append((n, SLUG.get(i), l, 'reservada não bate')); return
    if it.get('trocas'):
        c = fd.get('corpo') or ''
        for tr in it['trocas']:
            if c.count(tr['antes']) != 1: QUEBRAS.append((n, SLUG.get(i), l, 'troca não achada')); return
            c = c.replace(tr['antes'], tr['depois'])
        poe(i, l, 'corpo', c, dep)
    for c, v in (it.get('fieldData') or {}).items():
        if isinstance(v, str) and '{{EMAIL_ATUAL}}' in v: continue
        poe(i, l, c, v, dep)
monta()
def feitas(): return {re.sub(r'-\d{4}\.json\.gz$', '', b) for b, m in MODO.items() if m == 'gravar'}
