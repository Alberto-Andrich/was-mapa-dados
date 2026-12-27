"""Texto de hoje do CMS = todas as cópias de 22 a 26/12, na ordem do relógio (UTC), com cada fila gravada aplicada por cima. Usado por monta.py e testes.py.
ATUAL[id, lingua][campo] = texto; ONDE[id, lingua, campo] = de que cópia ele vem. QUEBRAS = cópia que não bate com o que a simulação esperava (alguém mexeu no meio).
A fila reservada das 17h54 é aplicada com o próprio reservada.py: não precisa de nada de fora do repositório."""
import copy, glob, gzip, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
sys.path.insert(0, R + 'ferramentas/cms')
import reservada
LING = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
LOC = {v: k for k, v in LING.items()}; LS = ['pt', 'en', 'es', 'fr']; N = '\u00a0'; FINO = '\u202f'
AV, GAL, LIV, HIS, EXP, DEST = '64deae254b5dc28b3180428d', '64deae254b5dc28b318043cd', '64deae254b5dc28b318043cb', '64deae254b5dc28b31804211', '6b0837c0a87db1ef502abe95', '6b0837c81c01a8c7356ac72e'
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()  # igual ao confere_trava.py
abre = lambda p: json.load(gzip.open(p, 'rt', encoding='utf-8') if p.endswith('.gz') else open(p, encoding='utf-8'))
BK = R + 'backup-webflow/'; FI = R + 'ferramentas/cms/fila/'

# dia das cópias sem data no nome que importam aqui (as outras não tocam nos itens desta tarefa; a data vem dos dossiês)
DIA = [('perfil-al-andrich-2212', 22), ('perfil-al-andrich-2312', 23), ('respostas-1754', 26), ('perfil-leonardo-papini', 26), ('uma-foto', 25), ('seg-', 25), ('exploradores-lote', 24), ('historico-resumo', 24), ('flavio', 23), ('w78', 25), ('livros-', 24)]
def quando(p):
    n = os.path.basename(p); m = re.search(r'-(\d{4})\.json\.gz$', n)
    d = re.search(r'2026-12-(\d\d)', n)
    dia = int(d.group(1)) if d else next((x for k, x in DIA if n.startswith(k)), None)
    return (dia, m.group(1)) if dia and m else None

ATUAL, ONDE, COL, SLUG, QUEBRAS, SEM_DIA = {}, {}, {}, {}, [], set()
def poe(i, l, campo, v, onde):
    ATUAL.setdefault((i, l), {})[campo] = v; ONDE[i, l, campo] = onde

def monta():
    ev = []
    for p in glob.glob(BK + 'trafego-corpos-otimiza-2026-12-22-0144/*.json.gz'): ev.append(((22, '0144'), 'corpos', p))
    for p in glob.glob(BK + 'creditos-was-2026-12-2*/*.json.gz'):
        m = re.search(r'12-(\d\d)-(\d{4})/', p); ev.append(((int(m.group(1)), m.group(2)), 'corpos', p))
    for p in glob.glob(BK + 'cms-gravar/*.json.gz'):
        q = quando(p)
        if q: ev.append((q, 'gravar', p))
        else: SEM_DIA.add(os.path.basename(p))
    ev.sort(); ultima = {}
    for q, t, p in ev:
        if t == 'gravar': ultima[re.sub(r'-\d{4}\.json\.gz$', '', os.path.basename(p))] = p
    for q, t, p in ev:
        d = abre(p); n = re.sub(r'-\d{4}\.json\.gz$', '', os.path.basename(p)); curto = p.replace(BK, '')
        if t == 'corpos':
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
            if p != ultima[n] or (i, loc) not in its: continue  # só a última cópia de cada fila é a da gravação
            it = its[i, loc]; dep = 'depois de ' + n
            if it.get('reservadas'):
                it = copy.deepcopy(it); ruins = reservada.aplica([it], [{'fieldData': ATUAL[i, l]}])
                if ruins: QUEBRAS.append((n, SLUG.get(i), l, 'reservada não bate')); continue
            for c, v in (it.get('fieldData') or {}).items(): poe(i, l, c, v, dep)
            if it.get('trocas'):
                c = ATUAL[i, l]['corpo']
                for tr in it['trocas']:
                    if c.count(tr['antes']) != 1: QUEBRAS.append((n, SLUG.get(i), l, 'troca não achada')); break
                    c = c.replace(tr['antes'], tr['depois'])
                else: poe(i, l, 'corpo', c, dep)
monta()
