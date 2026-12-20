# Plantão WAS (20/12/2026, chat "WAS Inicial 62", pedido do Alberto 20h44: "sinto falta de mais imagens").
# Para as notas sem imagem própria livre, procura no Wikimedia Commons uma imagem ILUSTRATIVA do assunto
# (só domínio público, CC0, CC BY ou CC BY-SA), grava img_src, img_credito (autor, Wikimedia Commons, licença) e img_ilustr no notas.json.
# A página mostra "Imagem ilustrativa: ..." (plantao-1.0.3.js). Candidatas e escolha em ferramentas/plantao/ilustracoes.json.
# Escolha manual: TERMOS[id] = 'File:Nome exato.jpg' usa aquele arquivo. Roda pelo workflow plantao-ilustrar.yml (o ambiente do Claude não alcança o Commons).
import json, os, re, html, urllib.request, urllib.parse
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTAS = os.path.join(RAIZ, 'v1/plantao/notas.json')
SAIDA = os.path.join(RAIZ, 'ferramentas/plantao/ilustracoes.json')
UA = {'User-Agent': 'WAS-Plantao/1.0 (https://github.com/Alberto-Andrich/was-mapa-dados)'}
TERMOS = json.load(open(os.path.join(RAIZ, 'ferramentas/plantao/ilustrar-termos.json')))
OK = re.compile(r'^(public domain|no restrictions|pd|cc0|cc by(-sa)? \d(\.\d)?( [a-z]+)?)$', re.I)
def api(p):
    p.update({'format': 'json', 'action': 'query', 'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size', 'iiurlwidth': '1600'})
    u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p)
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r: return json.load(r)
RUINS = {}
FORA = re.compile(r'\b(figure|fig\.|chart|diagram|map|graph|boarding|painting|mural|scheme|schematic|zookeys|doi|plate|stamp|logo)\b', re.I)
def limpa(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x or ''))).strip()
def cands(termo):
    if termo.startswith('File:'): d = api({'titles': termo})
    else: d = api({'generator': 'search', 'gsrsearch': termo + ' filetype:bitmap', 'gsrnamespace': '6', 'gsrlimit': '20'})
    pg = sorted((d.get('query') or {}).get('pages', {}).values(), key=lambda p: p.get('index', 0))
    out = []; ruins = []
    for p in pg:
        ii = (p.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata') or {}
        lic = limpa((m.get('LicenseShortName') or {}).get('value'))
        if not OK.match(lic): ruins.append((p['title'], 'licença ' + lic)); continue
        if ii.get('width', 0) < 1000: ruins.append((p['title'], 'largura %s' % ii.get('width'))); continue
        if not termo.startswith('File:') and FORA.search(p['title'] + ' ' + limpa((m.get('ImageDescription') or {}).get('value'))[:300]): ruins.append((p['title'], 'figura/mapa/pintura')); continue
        autor = limpa((m.get('Artist') or {}).get('value'))[:80] or 'autor desconhecido'
        out.append({'titulo': p['title'], 'thumb': ii.get('thumburl') or ii['url'], 'pagina': ii.get('descriptionurl'), 'lic': lic, 'autor': autor, 'w': ii.get('width'), 'h': ii.get('height')})
    RUINS[termo] = ruins[:12]
    return out
dados = json.load(open(NOTAS)); rel = {}
for n in dados['notas']:
    t = TERMOS.get(n['id'])
    if not t or (n.get('img') and not n.get('img_ilustr')): continue
    try: c = cands(t)
    except Exception as e: rel[n['id']] = {'termo': t, 'erro': repr(e)[:200]}; print('erro', n['id'], e); continue
    rel[n['id']] = {'termo': t, 'candidatas': c[:4], 'recusadas': RUINS.get(t, [])}
    if not c:
        if n.get('img_ilustr'):
            for k in ('img', 'img_src', 'img_credito', 'img_ilustr'): n.pop(k, None)
            for w in (480, 960):
                f = os.path.join(RAIZ, 'v1/plantao/img/%s-%d.webp' % (n['id'], w))
                if os.path.exists(f): os.remove(f)
        print('nada', n['id'], t); continue
    e = c[0]
    if n.get('img_src') != e['thumb']:
        for w in (480, 960):
            f = os.path.join(RAIZ, 'v1/plantao/img/%s-%d.webp' % (n['id'], w))
            if os.path.exists(f): os.remove(f)
    n['img'] = n['id']; n['img_src'] = e['thumb']; n['img_ilustr'] = True
    n['img_credito'] = '%s, Wikimedia Commons, %s' % (e['autor'], e['lic'])
    print('ok', n['id'], e['titulo'], e['lic'])
json.dump(dados, open(NOTAS, 'w'), ensure_ascii=False, indent=1)
json.dump(rel, open(SAIDA, 'w'), ensure_ascii=False, indent=1)
