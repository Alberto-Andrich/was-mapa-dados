"""Busca no Wikimedia Commons as candidatas para o carrossel de fotos dos guias (24/12/2026). Não escolhe: só junta 25 a 40 por guia para escolher à mão.
Uso: python3 buscar_guias.py                 (faz tudo o que falta em consultas/lote-*.txt)
     python3 buscar_guias.py petra venice    (só estes guias)
Lê    consultas/lote-NN.txt (formato no topo do arquivo) e prioridade.json (foto atual, que nunca entra, e coordenada).
Grava resultados/lote-NN.json (fica no repositório: guarda autor e licença) e tmp/lote-NN/<slug>-1.jpg, -2, -3
      (folhas com miniaturas de 400 px, 12 por folha; a pasta tmp/ é apagada depois da escolha).
Só refaz o guia cuja consulta mudou. Se o tempo ou o espaço acabar, a próxima rodada continua de onde parou.
Só domínio público, CC0, CC BY e CC BY-SA; lado maior de 1600 px ou mais; panorâmica muito larga fica fora (não dá recorte 4:5).
Desfazer: apagar a pasta ferramentas/fotos-guias e o workflow fotos-guias-buscar.yml."""
import collections, glob, hashlib, html, io, json, math, os, re, sys, time, unicodedata, urllib.error, urllib.parse, urllib.request
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
API = 'https://commons.wikimedia.org/w/api.php'
UA = os.environ.get('COMMONS_UA') or 'WAS-fotos-capas/1.1 (https://github.com/Alberto-Andrich/was-mapa-dados; https://worldadventuresociety.org) python-urllib'
PAUSA_API = float(os.environ.get('PAUSA_API', '1.2')); PAUSA_MINI = float(os.environ.get('PAUSA_MINI', '0.7'))
LIMITE_MIN = float(os.environ.get('LIMITE_MIN', '95')); LIMITE_MB = float(os.environ.get('LIMITE_MB', '60'))
MAXIMO, MINIMO, LADO, MINI, POR_FOLHA, COLUNAS = 36, 25, 1600, 400, 12, 4
SELO = 'haswbstatement:P6731=Q63348049|P6731=Q63348069|P6731=Q63348040'  # Featured, Quality e Valued nos dados estruturados
FILTRO = ' filemime:image/jpeg fileres:>1100'
LIC = re.compile(r'^(public domain|pd([ -].*)?|cc0( 1\.0)?|cc[ -]by([ -]sa)?([ -][0-9.,-]+( [a-z]{2,3})?)?)$', re.I)
LIXO = re.compile(r'\b(maps?|mapa|karte|locator|diagram|logo|icon|coat of arms|drawing|oil painting|watercolou?r|engraving|lithograph|etching|sketch|stamps?|banknotes?|postcards?|scan|floor plan|satellite|landsat|sentinel-2|iss0\d\d|from space|screenshot|poster|book cover|manuscript|montage|collage|3d model|plaque|information board|signpost)s?\b', re.I)
class Bloqueio(Exception): pass

def pega(url, tent=6):
    """Baixa com calma: no 429/503 espera o que o Commons mandar (Retry-After); senão 10, 20, 40... até 180 s."""
    espera = 10
    for i in range(tent):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 403: raise Bloqueio('403 do Commons: ' + e.read(300).decode('utf8', 'replace'))
            if e.code not in (429, 500, 502, 503, 504): raise
            ra = e.headers.get('Retry-After') or ''
            t = min(max(int(ra) if ra.isdigit() else espera, 5), 180); espera = min(espera * 2, 180)
            print(f'  {e.code}, espero {t}s', flush=True); time.sleep(t)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            print('  rede:', e, flush=True); time.sleep(5 * (i + 1))
    raise Bloqueio('sem resposta depois de várias tentativas: ' + url[:120])

def api(**p):
    p.update(action='query', format='json', formatversion=2, maxlag=5)
    for _ in range(6):
        d = json.loads(pega(API + '?' + urllib.parse.urlencode(p))); time.sleep(PAUSA_API)
        if (d.get('error') or {}).get('code') in ('maxlag', 'ratelimited'): time.sleep(10); continue
        return d
    raise Bloqueio('Commons sobrecarregado (maxlag)')

def limpa(s, n):
    s = re.sub(r'<(style|script)[^>]*>.*?</\1>', ' ', str(s or ''), flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).strip()[:n]

def simples(s):
    return re.sub(r'[^\w]+', ' ', unicodedata.normalize('NFKD', s.replace('_', ' ')).encode('ascii', 'ignore').decode().lower()).strip()

def nome(t): return re.sub(r'\s+', ' ', re.sub(r'^File:', '', t).replace('_', ' ')).strip()

def km(a, b, c, d):
    r = math.radians; h = math.sin(r(c - a) / 2) ** 2 + math.cos(r(a)) * math.cos(r(c)) * math.sin(r(d - b) / 2) ** 2
    return round(12742 * math.asin(min(1, math.sqrt(h))), 1)

def imagens(aviso, **p):
    """Uma consulta com gerador; devolve as páginas na ordem do Commons. Categoria grande demais só gera aviso."""
    base = dict(prop='imageinfo|coordinates', colimit='max', iiprop='extmetadata|size|url|mime', iiurlwidth=500, iiextmetadatalanguage='en',
            iiextmetadatafilter='LicenseShortName|LicenseUrl|Artist|ImageDescription|Categories|Assessments|DateTimeOriginal|Restrictions|GPSLatitude|GPSLongitude', **p)
    d = api(**base)
    pag = {}
    for volta in range(5):  # o Commons às vezes entrega os dados das imagens em partes ("continue")
        if 'error' in d: aviso.append(limpa(d['error'].get('info'), 160)); break
        for w in (d.get('warnings') or {}).values(): aviso.append(limpa(w.get('warnings') if isinstance(w, dict) else w, 160))
        for x in (d.get('query') or {}).get('pages', []): pag.setdefault(x['title'], {}).update(x)
        c = d.get('continue') or {}
        if not ({'iistart', 'iicontinue', 'cocontinue'} & set(c)) or volta == 4: break
        d = api(**{**base, **c})
    return sorted(pag.values(), key=lambda x: x.get('index', 0))

def busca(txt, aviso, n=50):
    return imagens(aviso, generator='search', gsrnamespace=6, gsrsearch=txt + FILTRO, gsrlimit=n)

def ficha(p, fonte, atual, g):
    """Página do Commons -> candidata, ou None quando não serve."""
    ii = (p.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata') or {}; v = lambda k: (m.get(k) or {}).get('value', '')
    t = nome(p['title']); w, h = ii.get('width', 0), ii.get('height', 0); lic = limpa(v('LicenseShortName'), 60)
    if ii.get('mime') != 'image/jpeg' or max(w, h) < LADO or min(w, h) < 800 or w > 2.4 * h or h > 2.4 * w: return None
    if not LIC.match(lic) or t == atual or not ii.get('thumburl'): return None
    cats = [c.replace('_', ' ') for c in limpa(v('Categories'), 6000).split('|') if c]
    if LIXO.search(t) or 'black and white' in ' '.join(cats).lower(): return None
    tudo = ' '.join(cats).lower(); av = v('Assessments').lower(); selo = []
    if 'featured' in av or 'featured pictures on wikimedia commons' in tudo: selo.append('FP')
    if 'quality' in av or re.search(r'(^| )quality images($| (?!cand))', tudo): selo.append('QI')
    if 'valued' in av or 'valued images' in tudo: selo.append('VI')
    lat = lon = None
    if p.get('coordinates'): lat, lon = p['coordinates'][0]['lat'], p['coordinates'][0]['lon']
    else:
        try: lat, lon = float(v('GPSLatitude')), float(v('GPSLongitude'))
        except (TypeError, ValueError): pass
    data = limpa(v('DateTimeOriginal'), 40); ano = re.search(r'\b(18|19|20)\d\d\b', data)
    c45 = [min(w, round(h * .8)), min(h, round(w * 1.25))]  # tamanho do recorte em pé 4:5
    nota = 6 * ('FP' in selo) + 5 * ('QI' in selo) + 3 * ('VI' in selo) + (h > w) + (c45[0] >= 1200) - 2 * (c45[0] < 800) - (3 if ano and int(ano.group()) < 2004 else 0)
    escondida = re.compile(r'(images|pictures|photographs|files|media|pages|uploads?|self-published|flickr|license|cc-|pd |valued|taken with|taken on|uses? of|wiki loves|creator)', re.I)
    c = {'t': t, 'selo': selo, 'lic': lic, 'lic_url': v('LicenseUrl') or None, 'autor': limpa(v('Artist'), 120), 'w': w, 'h': h, 'c45': c45, 'data': data or None,
         'desc': limpa(v('ImageDescription'), 350), 'cats': [x for x in cats if not escondida.search(x)][:12], 'fontes': [fonte], 'nota': nota, 'thumb': ii['thumburl'].split('?')[0]}
    if limpa(v('Restrictions'), 80): c['restricoes'] = limpa(v('Restrictions'), 80)
    if lat is not None: c['lat'], c['lon'], c['km'] = round(lat, 5), round(lon, 5), km(g['lat'], g['lon'], lat, lon)
    return c

def categorias(nomes, aviso):
    """Confere se as categorias existem e têm arquivos; a que não existe é trocada pela mais parecida."""
    if not nomes: return []
    d = api(prop='categoryinfo', titles='|'.join('Category:' + n for n in nomes))
    q = d.get('query') or {}; norma = {x['from']: x['to'] for x in q.get('normalized', [])}
    info = {p['title']: p.get('categoryinfo') or {} for p in q.get('pages', []) if not p.get('missing')}; ok = []
    for n in nomes:
        i = info.get(norma.get('Category:' + n, 'Category:' + n), {})
        if i.get('files', 0) + i.get('subcats', 0) > 0: ok.append(n); continue
        r = api(list='search', srnamespace=14, srsearch=re.sub(r'[()|",:]', ' ', n), srlimit=8, srprop='')
        achadas = [x['title'][9:] for x in (r.get('query') or {}).get('search', [])]; alvo = set(simples(n).split())
        boa = next((a for a in sorted(achadas, key=len) if alvo and alvo <= set(simples(a).split())), None)
        aviso.append(f'categoria "{n}" não existe ou está vazia; ' + (f'usei "{boa}"' if boa else 'parecidas: ' + ', '.join(achadas[:4])))
        if boa and boa not in ok: ok.append(boa)
    return ok

def escolhe(c):
    """Até MAXIMO, em rodízio entre as fontes (para não virem 36 fotos da mesma vista), as de nota maior primeiro."""
    por_fonte = collections.OrderedDict()
    for x in c.values():
        for f in x['fontes']: por_fonte.setdefault(f, []).append(x)
    for l in por_fonte.values(): l.sort(key=lambda x: -x['nota'])
    sai, vistos = [], set()
    for max_autor, max_igual in ((6, 2), (12, 4)):
        autor = collections.Counter(x['autor'] for x in sai); igual = collections.Counter(serie(x) for x in sai); andou = True
        while andou and len(sai) < MAXIMO:
            andou = False
            for l in por_fonte.values():
                for x in l:
                    if x['t'] in vistos or autor[x['autor']] >= max_autor or igual[serie(x)] >= max_igual: continue
                    sai.append(x); vistos.add(x['t']); autor[x['autor']] += 1; igual[serie(x)] += 1; andou = True; break
                if len(sai) >= MAXIMO: break
        if len(sai) >= MINIMO: break
    return sai

def serie(x): return x['autor'] + '|' + re.sub(r'\d+', '', simples(x['t']))

def folhas(slug, sel, pasta):
    """Baixa as miniaturas (largura padrão de 500 px do Commons, reduzida para caber em 400) e monta folhas de 12."""
    prontas = []; erros = 0
    for x in sel:
        try:
            im = Image.open(io.BytesIO(pega(x['thumb'], 4))); im.load(); im = im.convert('RGB'); im.thumbnail((MINI, MINI), Image.LANCZOS); prontas.append((x, im)); erros = 0
        except Bloqueio: raise
        except Exception as e:
            print('  miniatura', x['t'], e, flush=True); erros += 1
            if erros >= 5: raise Bloqueio('5 miniaturas seguidas falharam')
        time.sleep(PAUSA_MINI)
    prontas.sort(key=lambda p: (p[1].height > p[1].width, -p[0]['nota']))  # deitadas primeiro: a folha fica mais baixa
    os.makedirs(pasta, exist_ok=True); fonte = ImageFont.load_default(size=17); feitas = []
    for a in glob.glob(os.path.join(pasta, slug + '-[0-9].jpg')): os.remove(a)
    for f in range(0, len(prontas), POR_FOLHA):
        parte = prontas[f:f + POR_FOLHA]; linhas = [parte[i:i + COLUNAS] for i in range(0, len(parte), COLUNAS)]
        alt = [max(im.height for _, im in l) + 26 for l in linhas]
        folha = Image.new('RGB', (COLUNAS * (MINI + 8), sum(alt)), 'white'); dr = ImageDraw.Draw(folha); y = 0; arq = f'{slug}-{f // POR_FOLHA + 1}.jpg'
        for k, (l, a) in enumerate(zip(linhas, alt)):
            for i, (x, im) in enumerate(l):
                x['n'] = f + k * COLUNAS + i + 1; x['folha'] = arq; x['caixa'] = [i * (MINI + 8), y + 24, im.width, im.height]
                dr.text((i * (MINI + 8) + 3, y + 2), f"{x['n']}  {'+'.join(x['selo']) or '-'}  {x['w']}x{x['h']}", fill='black', font=fonte); folha.paste(im, (i * (MINI + 8), y + 24))
            y += a
        folha.save(os.path.join(pasta, arq), quality=74, optimize=True); feitas.append(arq)
    return [x for x, _ in prontas], feitas

def le_consultas(arq):
    q = collections.OrderedDict(); s = None
    for l in open(arq, encoding='utf8'):
        l = l.strip()
        if not l or l.startswith('#'): continue
        if l[:2] in ('C:', 'B:'):
            if s is None: raise SystemExit(f'{arq}: linha sem guia antes: {l}')
            q[s][l[0]] = [p.strip() for p in l[2:].split('|') if p.strip()]
        else: s = l; q[s] = {'C': [], 'B': []}
    return q

def guia(slug, q, g, pasta):
    aviso = []; c = collections.OrderedDict()
    def junta(paginas, fonte):
        for p in paginas:
            x = ficha(p, fonte, nome(g['foto_atual']), g)
            if not x: continue
            if x['t'] in c:
                if fonte not in c[x['t']]['fontes']: c[x['t']]['fontes'].append(fonte)
            else: c[x['t']] = x
        return len(paginas)
    cats = categorias(q['C'], aviso)
    for i, n in enumerate(cats):
        aspas = '"' + n.replace('"', '') + '"'
        if not junta(busca(f'deepcat:{aspas} {SELO}', aviso), 'C:' + n):  # deepcat = com subcategorias; se a árvore for grande demais, só a categoria
            junta(busca(f'incategory:{aspas} {SELO}', aviso), 'C:' + n)
        if i < 2: junta(busca(f'incategory:{aspas}', aviso), 'C:' + n)
    for i, b in enumerate(q['B']):
        junta(busca(f'{b} {SELO}', aviso, 30), 'B:' + b)
        if i < 3: junta(busca(b, aviso, 30), 'B:' + b)
    if len(c) < MINIMO:
        for n in cats[:3]: junta(busca('deepcat:"' + n.replace('"', '') + '"', aviso), 'C:' + n)
    if len(c) < MINIMO:
        junta(imagens(aviso, generator='geosearch', ggscoord=f"{g['lat']}|{g['lon']}", ggsradius=10000, ggsnamespace=6, ggslimit=50), 'perto')
    achadas = len(c); sel, fl = folhas(slug, escolhe(c), pasta)
    for x in sel: x.pop('thumb', None)
    return {'nome': g['nome'], 'pais': g['pais'], 'foto_atual': g['foto_atual'], 'achadas': achadas, 'com_selo': sum(bool(x['selo']) for x in sel), 'folhas': fl, 'avisos': sorted(set(aviso)), 'fotos': sel}

def main(so):
    t0 = time.time(); P = {x['slug']: x for x in json.load(open(os.path.join(D, 'prioridade.json'), encoding='utf8'))['guias']}
    os.makedirs(os.path.join(D, 'resultados'), exist_ok=True); fez = 0
    mb = lambda: sum(os.path.getsize(f) for f in glob.glob(os.path.join(D, 'tmp', '*', '*.jpg'))) / 1e6
    for arq in sorted(glob.glob(os.path.join(D, 'consultas', 'lote-*.txt'))):
        lote = os.path.basename(arq)[:-4]; saida = os.path.join(D, 'resultados', lote + '.json')
        R = json.load(open(saida, encoding='utf8')) if os.path.exists(saida) else {}
        for slug, q in le_consultas(arq).items():
            if slug not in P: print('AVISO: não está em prioridade.json:', slug, flush=True); continue
            marca = hashlib.md5(json.dumps(q, ensure_ascii=False).encode()).hexdigest()[:8]
            if (so and slug not in so) or (not so and (R.get(slug) or {}).get('consulta') == marca): continue
            if time.time() - t0 > LIMITE_MIN * 60 or mb() > LIMITE_MB: print(f'PAREI por tempo ou espaço ({mb():.1f} MB em tmp/); rodar de novo continua daqui', flush=True); return 0
            try: r = guia(slug, q, P[slug], os.path.join(D, 'tmp', lote))
            except Bloqueio as e: print('PAREI:', slug, e, flush=True); return 1
            except Exception as e: print('ERRO', slug, repr(e), flush=True); continue
            if r['fotos']: r['consulta'] = marca  # sem nenhuma foto, tenta de novo na próxima
            R[slug] = r; fez += 1
            json.dump(R, open(saida + '.novo', 'w', encoding='utf8'), ensure_ascii=False, indent=1); os.replace(saida + '.novo', saida)
            print(f"{slug}: {len(r['fotos'])} de {r['achadas']} ({r['com_selo']} com selo){'  POUCAS' if len(r['fotos']) < MINIMO else ''}  [{(time.time() - t0) / 60:.0f} min, {mb():.1f} MB]", flush=True)
            for a in r['avisos']: print('   -', a, flush=True)
    print('guias feitos agora:', fez, flush=True); return 0

if __name__ == '__main__': sys.exit(main(set(sys.argv[1:])))
