"""Otimização dos corpos do CMS (21/12/2026, chat 71, missão tráfego/SEO). Mesma estrutura do corpos_leves.py.
1) links internos antigos viram o endereço final em inglês (sem passar pelo 301); 2) foto principal (ds-hero-img) sem lazy, com prioridade e srcset.
Uso: python3 otimiza_corpos.py teste|gravar  (COLECOES, LIMITE no ambiente). Backup: backup-webflow/trafego-corpos-otimiza-<data>/. Desfazer: regravar os valores do backup."""
import gzip, json, os, re, sys, time, urllib.parse, urllib.request
SITE = '5c8fb586e1e6032286bcf1ef'
TOK = os.environ.get('WEBFLOW_TOKEN_CMS', '')
MODO = sys.argv[1] if len(sys.argv) > 1 else 'teste'
LIMITE = int(os.environ.get('LIMITE', '100000'))
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/'
BIG = re.compile(r'gal|dw-img|dw-fig|hero|abertura|capa', re.I)
LEV = set(re.sub(r'-(480|960|1600)\.webp$', '', f) for f in os.listdir('v1/leves'))
HOJE = time.strftime('%Y-%m-%d')
BK = f'backup-webflow/trafego-corpos-otimiza-{HOJE}'
if os.path.exists(BK): BK += time.strftime('-%H%M')  # 20/12: não sobrescrever o backup de uma rodada anterior do mesmo dia

def api(metodo, caminho, corpo=None):
    for t in range(6):
        q = urllib.request.Request('https://api.webflow.com/v2' + caminho, method=metodo,
            data=json.dumps(corpo).encode() if corpo is not None else None,
            headers={'Authorization': 'Bearer ' + TOK, 'accept': 'application/json', 'content-type': 'application/json'})
        try:
            with urllib.request.urlopen(q, timeout=120) as r: return json.loads(r.read() or b'{}')
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500: time.sleep(10 * (t + 1)); continue
            raise SystemExit(f'{metodo} {caminho}: HTTP {e.code} {e.read()[:400]}')
    raise SystemExit('muitas tentativas: ' + caminho)

def chave(u):
    b = urllib.parse.unquote(u.split('?')[0].rsplit('/', 1)[-1])
    return re.sub(r'[^A-Za-z0-9_-]', '_', re.sub(r'\.[A-Za-z0-9]+$', '', b))

# --- otimização (21/12/2026, chat 71, missão tráfego/SEO) ---
# 1) links internos antigos -> endereço final (menos 301 para robôs e gente); 2) foto principal sem lazy, com prioridade e srcset 960/1600 (e 800 em leves-h).
import csv, glob
RED = {}
for f in sorted(glob.glob('backup-webflow/slugs-ingles-2026-12-20/redirects-*.csv')) + ['redirects-WAS-limpo.csv']:
    if 'antes' in f: continue
    for r in csv.reader(open(f, encoding='utf-8')):
        if len(r) >= 2 and r[0].startswith('/') and r[1].startswith('/') and not re.search(r'[%()*]', r[0] + r[1]): RED[r[0].rstrip('/')] = r[1]
def final(p):
    v = set(); q = p.rstrip('/')
    while q in RED and q not in v: v.add(q); q = RED[q].rstrip('/')
    return q if v else None
HREF = re.compile(r"""href=(["'])(?:https://(?:www\.)?worldadventuresociety\.org)?(/[^"'#?]+)([#?][^"']*)?\1""")
HERO = re.compile(r'<img\b[^>]*\bds-hero-img\b[^>]*>')
LH = set(os.listdir('v1/leves-h'))
def troca(html, cont):
    def l(m):
        f = final(m.group(2))
        if not f or '#' in f and m.group(3): return m.group(0)
        cont['links'] += 1
        return f'href={m.group(1)}{f}{m.group(3) or ""}{m.group(1)}'
    html = HREF.sub(l, html)
    def h(m):
        t = m.group(0)
        if 'fetchpriority' in t: return t
        n = re.sub(r'\s+loading="lazy"', '', t); extra = ' fetchpriority="high" decoding="async"'
        s = re.search(r'\bsrc="(https://was-mapa-dados[^"]+?/(leves|leves-h)/([^"/]+?)-(?:960|1600)\.webp)"', n)
        if s and 'srcset=' not in n:
            base = s.group(1).rsplit('/', 1)[0] + '/' + s.group(3); w = None
            if s.group(2) == 'leves' and s.group(3) in LEV16: w = (960, 1600)
            if s.group(2) == 'leves-h' and s.group(3) + '-800.webp' in LH: w = (800, 1600)
            if w:
                extra += f' srcset="{base}-{w[0]}.webp {w[0]}w, {base}-{w[1]}.webp {w[1]}w" sizes="(max-width: 1440px) 96vw, 1380px"'
                n = n.replace("this.onerror=null;", "this.onerror=null;this.removeAttribute('srcset');") if 'onerror="' in n else n
        cont['hero'] += 1
        return n.replace('<img', '<img' + extra, 1)
    return HERO.sub(h, html, count=1)
_f = os.listdir('v1/leves'); LEV16 = {x[:-10] for x in _f if x.endswith('-1600.webp')} & {x[:-9] for x in _f if x.endswith('-960.webp')}

def main():
    if not TOK: raise SystemExit('falta o segredo WEBFLOW_TOKEN_CMS')
    site = api('GET', f'/sites/{SITE}')
    locs = [site['locales']['primary']] + site['locales'].get('secondary', [])
    locs = [(l['cmsLocaleId'], l.get('tag') or l.get('displayName')) for l in locs if l.get('cmsLocaleId')]
    cols = os.environ.get('COLECOES') or ','.join(c['id'] for c in api('GET', f'/sites/{SITE}/collections')['collections'])
    os.makedirs(BK, exist_ok=True)
    rel = []; total = {'links': 0, 'hero': 0, 'itens': 0}; gravados = 0
    for cid in cols.split(','):
        antes = []; mud = []
        for lid, tag in locs:
            off = 0
            while True:
                r = api('GET', f'/collections/{cid}/items?cmsLocaleId={lid}&limit=100&offset={off}')
                for it in r.get('items', []):
                    fd = it.get('fieldData', {}); novo = {}
                    cont = {'links': 0, 'hero': 0}
                    for campo, v in fd.items():
                        if isinstance(v, str) and '<' in v and ('href=' in v or 'ds-hero-img' in v):
                            n = troca(v, cont)
                            if n != v: novo[campo] = n; antes.append({'id': it['id'], 'loc': lid, 'campo': campo, 'valor': v})
                    if novo:
                        total['links'] += cont['links']; total['hero'] += cont['hero']; total['itens'] += 1
                        mud.append({'id': it['id'], 'cmsLocaleId': lid, 'fieldData': novo})
                        rel.append(f"{cid}\t{tag}\t{fd.get('slug')}\t{cont['links']}\t{cont['hero']}")
                off += 100
                if off >= r.get('pagination', {}).get('total', 0): break
                time.sleep(1.1)
        if antes:
            with gzip.open(f'{BK}/{cid}.json.gz', 'wt', encoding='utf-8') as g: json.dump(antes, g, ensure_ascii=False)
        if MODO == 'gravar':
            for i in range(0, len(mud), 50):
                if gravados >= LIMITE: break
                lote = mud[i:i + 50][:LIMITE - gravados]
                api('PATCH', f'/collections/{cid}/items', {'items': lote}); gravados += len(lote); time.sleep(1.5)
        print(cid, 'itens-língua com troca:', len(mud), flush=True)
    open(f'{BK}/relatorio-{MODO}.tsv', 'w').write('\n'.join(rel) + '\n')
    print('TOTAL', total, 'gravados', gravados, 'modo', MODO)

main()
