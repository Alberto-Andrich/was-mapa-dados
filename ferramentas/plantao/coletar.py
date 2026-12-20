# Plantão WAS (20/12/2026, pedido do Alberto 20h06, chat "WAS Inicial 61"): lê os feeds RSS/Atom oficiais da lista do Alberto,
# filtra só o que é exploração, ciência de campo, oceanos/mergulho, espaço/observação da Terra e esportes de aventura,
# e grava ferramentas/plantao/candidatos.json (fila de curadoria; NÃO é lido pelo site).
# O site lê só v1/plantao/notas.json, que tem os resumos ORIGINAIS da WAS nas 4 línguas (feitos na curadoria, nunca cópia).
# Roda no GitHub Actions (.github/workflows/plantao.yml) a cada 2 horas. Só biblioteca padrão do Python.
# Se um feed falha, os candidatos dele da rodada anterior ficam (nunca some tudo por erro de rede).
import json, re, os, time, html, hashlib, datetime as dt, urllib.request, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAIDA = os.path.join(RAIZ, 'ferramentas/plantao/candidatos.json')
AGORA = dt.datetime.now(dt.timezone.utc)
UA = {'User-Agent': 'Mozilla/5.0 (compatible; WAS-Plantao/1.0; +https://github.com/Alberto-Andrich/was-mapa-dados)',
      'Accept': 'application/rss+xml, application/atom+xml, application/xml, text/xml, */*'}

# id, nome, url, categoria, licença (pd = domínio público, cc-by-nd, cc-by-sa-igo, com = comercial: só resumo original + link)
FEEDS = [
  ('sd-sci', 'ScienceDaily', 'https://www.sciencedaily.com/rss/top/science.xml', 'terra', 'com'),
  ('sd-env', 'ScienceDaily', 'https://www.sciencedaily.com/rss/top/environment.xml', 'terra', 'com'),
  ('conv', 'The Conversation', 'https://theconversation.com/au/environment/articles.atom', 'terra', 'cc-by-nd'),
  ('mongabay', 'Mongabay', 'https://news.mongabay.com/feed/', 'terra', 'cc-by-nd'),
  ('mongabay-br', 'Mongabay Brasil', 'https://brasil.mongabay.com/feed/', 'terra', 'cc-by-nd'),
  ('indepth', 'InDEPTH Magazine', 'https://indepthmag.com/feed/', 'oceanos', 'com'),
  ('deeperblue', 'DeeperBlue', 'https://www.deeperblue.com/feed/', 'oceanos', 'com'),
  ('divemag', 'DIVE Magazine', 'https://divemagazine.com/feed/', 'oceanos', 'com'),
  ('scubadiving', 'Scuba Diving', 'https://www.scubadiving.com/rss.xml', 'oceanos', 'com'),
  ('nasa-news', 'NASA', 'https://www.nasa.gov/news-release/feed/', 'espaco', 'pd'),
  ('nasa-sci', 'NASA Science', 'https://science.nasa.gov/feed/', 'espaco', 'pd'),
  ('nasa-iotd', 'NASA Image of the Day', 'https://www.nasa.gov/feeds/iotd-feed/', 'espaco', 'pd'),
  ('nasa-apod', 'NASA APOD', 'https://science.nasa.gov/feed/apod-basic/', 'espaco', 'pd'),
  ('esa-eo', 'ESA', 'https://www.esa.int/rss/earth-observation-programmes.rss', 'espaco', 'cc-by-sa-igo'),
  ('explorersweb', 'ExplorersWeb', 'https://explorersweb.com/feed/', 'aventura', 'com'),
  ('gripped', 'Gripped', 'https://gripped.com/feed/', 'aventura', 'com'),
  ('gearjunkie', 'GearJunkie', 'https://gearjunkie.com/climbing/feed/', 'aventura', 'com'),
]

# Escopo (regra 3 do Alberto): palavras que puxam para dentro e para fora.
DENTRO = r'expedi|explor|discover|cave|cavern|archaeolog|fossil|species|wildlife|biodivers|conserv|forest|rainforest|amazon|glacier|ice sheet|arctic|antarc|volcan|ocean|marine|reef|coral|deep.sea|whale|shark|dive|diving|freediv|scuba|wreck|submarin|satellite|orbit|planet|moon|mars|asteroid|comet|galax|telescope|astronaut|earth observ|climb|summit|everest|k2|himalaya|mountain|alpin|ski|trek|traverse|row|sail|kayak|desert|jungle|field|national park|unesco|descobert|caverna|arqueolog|espécie|floresta|oceano|mergulh|geleira|montanh'
FORA = r'election|senator|congress|parliament|trump|biden|lula|bolsonaro|stock|shares|investor|bitcoin|crypto|celebrit|gossip|iphone|smartphone|android|deal of|sale|discount|coupon|% off|buyer.s guide|best .* to buy|gift guide|review:|podcast'

def baixar(url, tent=3):
    for i in range(tent):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return r.read()
        except Exception as e:
            print('  falhou', i + 1, url[:80], repr(e)[:120], flush=True); time.sleep(4 * (i + 1))
    raise RuntimeError('sem resposta: ' + url)

def limpa(s, n=420):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))
    s = re.sub(r'\s+', ' ', s).strip()
    return s[:n]

def data(s):
    if not s: return None
    try: d = parsedate_to_datetime(s)
    except Exception:
        try: d = dt.datetime.fromisoformat(s.strip().replace('Z', '+00:00'))
        except Exception: return None
    if d.tzinfo is None: d = d.replace(tzinfo=dt.timezone.utc)
    return d.astimezone(dt.timezone.utc)

def loc(e): return e.tag.split('}')[-1]

def conserta(xmlb):
    s = xmlb.decode('utf-8', 'replace')
    for fim in ('</rss>', '</feed>', '</rdf:RDF>'):
        k = s.rfind(fim)
        if k > 0: s = s[:k + len(fim)]; break
    s = re.sub(r'&(?!(?:[a-zA-Z][a-zA-Z0-9]*|#[0-9]+|#x[0-9a-fA-F]+);)', '&amp;', s)
    s = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', s)
    return s.encode('utf-8')

def itens(xmlb):
    try: raiz = ET.fromstring(xmlb)
    except ET.ParseError: raiz = ET.fromstring(conserta(xmlb))
    out = []
    for e in raiz.iter():
        t = loc(e)
        if t not in ('item', 'entry'): continue
        d = {'titulo': '', 'link': '', 'data': None, 'desc': '', 'img': ''}
        for c in e:
            ct = loc(c)
            if ct == 'title': d['titulo'] = limpa(c.text, 240)
            elif ct == 'link':
                h = c.get('href')
                if h and (c.get('rel') in (None, 'alternate')): d['link'] = h
                elif c.text and not d['link']: d['link'] = c.text.strip()
            elif ct in ('pubDate', 'published', 'updated', 'date') and not d['data']: d['data'] = data(c.text)
            elif ct in ('description', 'summary') and not d['desc']: d['desc'] = c.text or ''
            elif ct == 'encoded' and not d['desc']: d['desc'] = c.text or ''
            elif ct in ('enclosure', 'content', 'thumbnail') and not d['img']:
                u = c.get('url') or ''
                if re.search(r'\.(jpe?g|png|webp)(\?|$)', u, re.I) or (c.get('type') or '').startswith('image'): d['img'] = u
        if not d['img']:
            m = re.search(r'<img[^>]+src="([^"]+\.(?:jpe?g|png|webp)[^"]*)"', d['desc'] or '', re.I)
            if m: d['img'] = html.unescape(m.group(1))
        d['desc'] = limpa(d['desc'])
        out.append(d)
    return out

def main():
    velho = {}
    if os.path.exists(SAIDA):
        try: velho = json.load(open(SAIDA))
        except Exception: velho = {}
    por_feed = {}
    for c in velho.get('itens', []): por_feed.setdefault(c['feed'], []).append(c)
    novos, status = [], {}
    for fid, nome, url, cat, lic in FEEDS:
        try:
            its = itens(baixar(url))
        except Exception as e:
            status[fid] = 'falhou: ' + repr(e)[:100]; novos += por_feed.get(fid, []); continue
        n = 0
        for d in its:
            if not d['titulo'] or not d['link']: continue
            if d['data'] and (AGORA - d['data']).days > 10: continue
            txt = (d['titulo'] + ' ' + d['desc']).lower()
            if re.search(FORA, txt): continue
            if lic != 'pd' and fid not in ('explorersweb', 'indepth', 'deeperblue', 'gripped') and not re.search(DENTRO, txt): continue
            novos.append({'id': hashlib.sha1(d['link'].encode()).hexdigest()[:10], 'feed': fid, 'fonte': nome, 'cat': cat, 'lic': lic,
                          'titulo': d['titulo'], 'link': d['link'], 'data': d['data'].isoformat() if d['data'] else '',
                          'desc': d['desc'], 'img': d['img'] if lic in ('pd', 'cc-by-sa-igo') else ''})
            n += 1
        status[fid] = 'ok %d de %d' % (n, len(its))
        print(fid, status[fid], flush=True)
    vistos, fim = set(), []
    for c in sorted(novos, key=lambda x: x['data'], reverse=True):
        if c['link'] in vistos: continue
        vistos.add(c['link']); fim.append(c)
    json.dump({'gerado': AGORA.isoformat(timespec='minutes'), 'status': status, 'itens': fim[:240]},
              open(SAIDA, 'w'), ensure_ascii=False, indent=1)
    print('total', len(fim))

if __name__ == '__main__': main()
