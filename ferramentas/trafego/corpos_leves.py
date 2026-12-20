"""Tráfego do Webflow (20/12/2026): troca, DENTRO dos corpos do CMS, o <img src> do original do Webflow
pela cópia leve do Worker (v1/leves/<chave>-960|1600.webp), guardando o original em data-orig.
Assim nem robôs (que não rodam JavaScript) nem visitantes baixam o original do CDN do Webflow.
O fallback já existe no site: ajustes-1.0.x (chk) volta ao data-orig se a cópia leve falhar.

Uso (GitHub Actions, segredo WEBFLOW_TOKEN_CMS com escopo CMS leitura e escrita):
  python3 corpos_leves.py teste   -> só calcula, grava o relatório e o backup, não muda nada
  python3 corpos_leves.py gravar  -> grava no CMS (itens ficam como rascunho alterado; publicar o espelho depois)
Variáveis: COLECOES (ids separados por vírgula; padrão: todas as do site), LIMITE (máx. de itens-língua a gravar).
Backup: backup-webflow/trafego-corpos-AAAA-MM-DD/<colecao>.json.gz (corpos antes)."""
import gzip, json, os, re, sys, time, urllib.parse, urllib.request
SITE = '5c8fb586e1e6032286bcf1ef'
TOK = os.environ.get('WEBFLOW_TOKEN_CMS', '')
MODO = sys.argv[1] if len(sys.argv) > 1 else 'teste'
LIMITE = int(os.environ.get('LIMITE', '100000'))
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/'
BIG = re.compile(r'gal|dw-img|dw-fig|hero|abertura|capa', re.I)
LEV = set(re.sub(r'-(480|960|1600)\.webp$', '', f) for f in os.listdir('v1/leves'))
HOJE = time.strftime('%Y-%m-%d')
BK = f'backup-webflow/trafego-corpos-{HOJE}'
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

SEM = set()  # URLs sem cópia leve (lista gravada em sem-leve.txt)
IMG = re.compile(r'<img\b[^>]*>', re.I)
SRC = re.compile(r'''\bsrc=(["'])(https://cdn\.prod\.website-files\.com/[^"']+\.(?:jpe?g|png|webp))\1''', re.I)
def troca(html, cont):
    def f(m):
        tag = m.group(0)
        s = SRC.search(tag)
        if not s or 'data-orig=' in tag or 'srcset=' in tag: return tag
        u = s.group(2); k = chave(u)
        if re.search(r'-p-\d+$', k) or k not in LEV: cont['sem'] += 1; SEM.add(u); return tag
        cls = re.search(r'''class=(["'])([^"']*)\1''', tag)
        w = 1600 if (cls and BIG.search(cls.group(2))) else 960
        q = s.group(1); cont['trocadas'] += 1
        return tag.replace(s.group(0), f'src={q}{W}{k}-{w}.webp{q} data-orig={q}{u}{q} onerror={q}this.onerror=null;this.src=this.dataset.orig{q}', 1)
    return IMG.sub(f, html)

def main():
    if not TOK: raise SystemExit('falta o segredo WEBFLOW_TOKEN_CMS')
    site = api('GET', f'/sites/{SITE}')
    locs = [site['locales']['primary']] + site['locales'].get('secondary', [])
    locs = [(l['cmsLocaleId'], l.get('tag') or l.get('displayName')) for l in locs if l.get('cmsLocaleId')]
    cols = os.environ.get('COLECOES') or ','.join(c['id'] for c in api('GET', f'/sites/{SITE}/collections')['collections'])
    os.makedirs(BK, exist_ok=True)
    rel = []; total = {'trocadas': 0, 'sem': 0, 'itens': 0}; gravados = 0
    for cid in cols.split(','):
        antes = []; mud = []
        for lid, tag in locs:
            off = 0
            while True:
                r = api('GET', f'/collections/{cid}/items?cmsLocaleId={lid}&limit=100&offset={off}')
                for it in r.get('items', []):
                    fd = it.get('fieldData', {}); novo = {}
                    cont = {'trocadas': 0, 'sem': 0}
                    for campo, v in fd.items():
                        if isinstance(v, str) and '<img' in v and 'website-files.com' in v:
                            n = troca(v, cont)
                            if n != v: novo[campo] = n; antes.append({'id': it['id'], 'loc': lid, 'campo': campo, 'valor': v})
                    total['sem'] += cont['sem']
                    if novo:
                        total['trocadas'] += cont['trocadas']; total['itens'] += 1
                        mud.append({'id': it['id'], 'cmsLocaleId': lid, 'fieldData': novo})
                        rel.append(f"{cid}\t{tag}\t{fd.get('slug')}\t{cont['trocadas']}")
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
    open(f'{BK}/sem-leve.txt', 'w').write('\n'.join(sorted(SEM)) + '\n')
    print('TOTAL', total, 'gravados', gravados, 'modo', MODO)

main()
