"""20/12/2026 23h55 (chat WAS Inicial 62): busca fotos livres no Wikimedia Commons para escolher à mão.
Lê consultas.txt (1 busca por linha), grava resultados.json (título, licença, tamanho, autor) e miniaturas 480 px em mini/.
Só guarda licenças livres (domínio público, CC0, CC BY, CC BY-SA). Desfazer: apagar esta pasta e o workflow buscar-commons.yml."""
import json, os, re, urllib.error, urllib.parse, urllib.request, hashlib, time
UA = 'WAS-buscar-commons/1.0 (https://github.com/Alberto-Andrich/was-mapa-dados; https://worldadventuresociety.org) python-urllib'
D = os.path.dirname(os.path.abspath(__file__))
OK = re.compile(r'(public domain|^pd|cc0|cc by(-sa)?( igo)? [0-9.]+( igo)?$|cc by(-sa)?$|no restrictions)', re.I)
def get(u):
    # 23/12/2026: o Commons devolve 429 quando há muitos pedidos seguidos; espera e tenta de novo
    for n in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or n == 4: raise
            time.sleep(min(60, int(e.headers.get('Retry-After') or 0) or 10 * (n + 1)))
res = []; os.makedirs(os.path.join(D, 'mini'), exist_ok=True)
for q in [l.strip() for l in open(os.path.join(D, 'consultas.txt'), encoding='utf8') if l.strip()]:
    u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'generator': 'search', 'gsrnamespace': 6, 'gsrsearch': q + ' filetype:bitmap', 'gsrlimit': 8, 'prop': 'imageinfo', 'iiprop': 'extmetadata|size|url', 'iiurlwidth': 480, 'iiextmetadatafilter': 'LicenseShortName|Artist|ImageDescription', 'format': 'json'})
    # 28/12/2026: linha que começa com "Category:" lista a categoria (não depende da busca, que às vezes sai do ar)
    # 29/12/2026: linha "File:nome exato" traz a ficha daquele arquivo, livre ou não (campo livre), para conferir a licença
    if q.startswith('File:'): u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'titles': q, 'prop': 'imageinfo', 'iiprop': 'extmetadata|size|url', 'iiurlwidth': 480, 'format': 'json'})
    if q.startswith('Category:'): u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'generator': 'categorymembers', 'gcmtype': 'file', 'gcmtitle': q, 'gcmlimit': 14, 'prop': 'imageinfo', 'iiprop': 'extmetadata|size|url', 'iiurlwidth': 480, 'iiextmetadatafilter': 'LicenseShortName|Artist|ImageDescription', 'format': 'json'})
    try:
        for n in range(3): # 28/12/2026: a busca do Commons às vezes responde "ocupada" em vez de dar erro; espera e tenta de novo
            d = json.loads(get(u))
            if 'error' not in d: break
            print('ocupado', q, str(d['error'])[:120]); time.sleep(8 * (n + 1))
    except Exception as e: print('erro', q, e); continue
    time.sleep(2)
    for p in (d.get('query', {}).get('pages', {}) or {}).values():
        ii = (p.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata', {})
        lic = (m.get('LicenseShortName') or {}).get('value', '')
        livre = bool(OK.search(lic.strip()))
        if not q.startswith('File:') and (not livre or ii.get('width', 0) < 1200): print('fora:', p['title'], '|', lic, '|', ii.get('width'), 'x', ii.get('height'), '|', re.sub('<[^>]+>', '', (m.get('Artist') or {}).get('value', ''))[:60]); continue
        k = hashlib.md5(p['title'].encode()).hexdigest()[:10]
        if 'thumburl' not in ii: res.append({'q': q, 't': p['title'], 'livre': False, 'lic': 'arquivo não existe'}); continue
        try: open(os.path.join(D, 'mini', k + '.jpg'), 'wb').write(get(ii['thumburl'])); time.sleep(1)
        except Exception as e: print('mini', e); continue
        res.append({'q': q, 'k': k, 't': p['title'], 'lic': lic, 'livre': livre, 'w': ii.get('width'), 'h': ii.get('height'), 'autor': re.sub('<[^>]+>', '', (m.get('Artist') or {}).get('value', ''))[:120], 'desc': re.sub('<[^>]+>', '', (m.get('ImageDescription') or {}).get('value', ''))[:200]})
json.dump(res, open(os.path.join(D, 'resultados.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(res), 'resultados')
