"""Europa (20/12, chat 56): região Europa, continente 8c4a3d02468585a110b74708155c59ae (o mesmo de Svalbard). Builder de corpo de destino (padrão dw-/ds-). Cópia do gerador do Caribe (19/12, chat 34) para a América do Sul (chat 35); África (19/12, chat 37): região África, continente d52c4bb953694d98fa3dccaf1a298af1 (o mesmo de Bwindi).
Uso: from build import corpo; corpo(D, lang) -> html
"""
import json, os, datetime, html as H
try:
    from zoneinfo import ZoneInfo
    _HOJE = datetime.datetime.now(ZoneInfo('America/Sao_Paulo')).date().isoformat()
except Exception:
    _HOJE = datetime.date.today().isoformat()
# B7 (chat 48): data da conferência e do dateModified = WAS_DATA (AAAA-MM-DD), ou D['data'], ou hoje em Brasília. Antes era fixa (2026-12-19).
HOJE = os.environ.get('WAS_DATA') or _HOJE
_MES = {'pt':['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'],
        'en':['January','February','March','April','May','June','July','August','September','October','November','December'],
        'es':['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],
        'fr':['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']}
def data_iso(D): return (D.get('data') or HOJE)[:10]
def data_txt(D, lg):
    a, m, d = [int(x) for x in data_iso(D).split('-')]
    n = _MES[lg][m-1]
    if lg == 'en': return f'{d} {n} {a}'
    if lg == 'fr': return f'{"1er" if d == 1 else d} {n} {a}'
    return f'{d} de {n} de {a}'

L = {
 'pt': dict(kick='Mapa da aventura', reg='Europa',
   nav=['O que fazer','Mapa','Quando ir','Como chegar','Custos','Segurança','Natureza','História'],
   h2=['O que fazer','Mapa da WAS','Quando ir','Como chegar','Custos','Segurança','Natureza','História','Fontes e créditos'],
   months=['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez'],
   key=('Melhor época','Possível','Mais chuva'),
   mapcap='Toque no mapa para mover e aproximar. Mapa: WAS, sobre Natural Earth e OpenStreetMap.',
   btnmap='Explore o Mapa da aventura', btnexp='Conheça grandes exploradores',
   cred_p='Informações práticas conferidas em {DATA}. Horários, regras, preços e reservas mudam; confirme nos canais oficiais antes de ir. Se encontrar algo desatualizado, escreva para a WAS.',
   cred_s='Foto: Wikimedia Commons, com autor e licença na legenda. Mapa: World Adventure Society, sobre Natural Earth e OpenStreetMap.',
   photo='Foto', via='via', lang='pt-BR'),
 'en': dict(kick='Adventure Map', reg='Europe',
   nav=['What to do','Map','When to go','Getting there','Costs','Safety','Nature','History'],
   h2=['What to do','WAS Map','When to go','Getting there','Costs','Safety','Nature','History','Sources and credits'],
   months=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
   key=('Best time','Possible','Wettest'),
   mapcap='Tap the map to pan and zoom. Map: WAS, based on Natural Earth and OpenStreetMap.',
   btnmap='Explore the Adventure Map', btnexp='Meet great explorers',
   cred_p='Practical information checked on {DATA}. Schedules, rules, prices and bookings change; check official channels before you go. If you find something out of date, write to WAS.',
   cred_s='Photo: Wikimedia Commons, with author and licence in the caption. Map: World Adventure Society, based on Natural Earth and OpenStreetMap.',
   photo='Photo', via='via', lang='en'),
 'es': dict(kick='Mapa de la aventura', reg='Europa',
   nav=['Qué hacer','Mapa','Cuándo ir','Cómo llegar','Costos','Seguridad','Naturaleza','Historia'],
   h2=['Qué hacer','Mapa de la WAS','Cuándo ir','Cómo llegar','Costos','Seguridad','Naturaleza','Historia','Fuentes y créditos'],
   months=['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic'],
   key=('Mejor época','Posible','Más lluvia'),
   mapcap='Toque el mapa para moverlo y acercarlo. Mapa: WAS, sobre Natural Earth y OpenStreetMap.',
   btnmap='Explore el Mapa de la aventura', btnexp='Conozca a grandes exploradores',
   cred_p='Información práctica verificada el {DATA}. Horarios, reglas, precios y reservas cambian; confírmelos en los canales oficiales antes de ir. Si encuentra algo desactualizado, escriba a la WAS.',
   cred_s='Foto: Wikimedia Commons, con autor y licencia en el pie. Mapa: World Adventure Society, sobre Natural Earth y OpenStreetMap.',
   photo='Foto', via='vía', lang='es'),
 'fr': dict(kick='Carte de l’aventure', reg='Europe',
   nav=['Que faire','Carte','Quand partir','Comment s’y rendre','Coûts','Sécurité','Nature','Histoire'],
   h2=['Que faire','Carte de la WAS','Quand partir','Comment s’y rendre','Coûts','Sécurité','Nature','Histoire','Sources et crédits'],
   months=['Jan','Fév','Mar','Avr','Mai','Juin','Juil','Août','Sep','Oct','Nov','Déc'],
   key=('Meilleure période','Possible','Plus de pluie'),
   mapcap='Touchez la carte pour la déplacer et zoomer. Carte : WAS, d’après Natural Earth et OpenStreetMap.',
   btnmap='Explorez la Carte de l’aventura'.replace('aventura','aventure'), btnexp='Découvrez de grands explorateurs',
   cred_p='Informations pratiques vérifiées le {DATA}. Horaires, règles, prix et réservations changent ; vérifiez auprès des canaux officiels avant de partir. Si vous trouvez une information périmée, écrivez à la WAS.',
   cred_s='Photo : Wikimedia Commons, avec auteur et licence dans la légende. Carte : World Adventure Society, d’après Natural Earth et OpenStreetMap.',
   photo='Photo', via='via', lang='fr'),
}
IDS = ['o-que-fazer','mapa','quando-ir','como-chegar','custos','seguranca','natureza','historia']

def card(meta, h, p):
    m = f'<div class="ds-meta">{meta}</div>' if meta else ''
    return f'<div class="ds-card"><div class="ds-card-body">{m}<h3 class="dw-card-h">{h}</h3><p class="dw-card-p">{p}</p></div></div>'

# 21/12 (chat 71, missão tráfego/SEO): foto principal com prioridade e versão de 800 px para o celular (quando existe -800.webp no Worker);
# figura do mapa usa a de 800; dados estruturados com o endereço da página na língua e trilha de navegação (BreadcrumbList).
_REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
def _tem800(u):
    f = u.split('/v1/leves-h/')[-1].replace('-1600.webp', '-800.webp')
    return u.endswith('-1600.webp') and os.path.exists(os.path.join(_REPO, 'v1', 'leves-h', f))
def u800(u): return u.replace('-1600.webp', '-800.webp') if _tem800(u) else u
def hero(u, alt):
    ss = f' srcset="{u800(u)} 800w, {u} 1600w" sizes="(max-width: 1440px) 96vw, 1380px"' if _tem800(u) else ''
    return f'<img src="{u}"{ss} alt="{H.escape(alt, quote=True)}" class="ds-hero-img" fetchpriority="high" decoding="async">'
ASIA='0a3cdd631394d6dfc8e90c02ad27061a'; OCEANIA='001e999a9102628208e64ba8dbaa8d37'
REG = {'f4da0caf1f775c104b6fbc06bc609dd1':{'pt': 'América do Sul', 'en': 'South America', 'es': 'América del Sur', 'fr': 'Amérique du Sud'}, '238e0940e5cb58e657aef7cd81ef2c80':{'pt': 'América do Norte', 'en': 'North America', 'es': 'América del Norte', 'fr': 'Amérique du Nord'}, 'd52c4bb953694d98fa3dccaf1a298af1':{'pt': 'África', 'en': 'Africa', 'es': 'África', 'fr': 'Afrique'}, 'b1781d39465414bac2f2d14da0d8927e':{'pt': 'América Central e Caribe', 'en': 'Central America and the Caribbean', 'es': 'América Central y el Caribe', 'fr': 'Amérique centrale et Caraïbes'}, ASIA:{'pt':'Ásia','en':'Asia','es':'Asia','fr':'Asie'}, OCEANIA:{'pt':'Oceania','en':'Oceania','es':'Oceanía','fr':'Océanie'}}
SITE = 'https://worldadventuresociety.org'
def url_lg(D, lg): return f"{SITE}{'' if lg == 'pt' else '/' + lg}/destinations/{D['slug']}"
_BC = {'pt': 'Mapa da aventura', 'en': 'Adventure Map', 'es': 'Mapa de la aventura', 'fr': 'Carte de l’aventure'}
def trilha(D, lg):
    pre = SITE + ('' if lg == 'pt' else '/' + lg)
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "WAS", "item": pre or SITE},
        {"@type": "ListItem", "position": 2, "name": _BC[lg], "item": pre + '/world/adventure-map'},
        {"@type": "ListItem", "position": 3, "name": D[lg]['name'].split(' — ')[0]}]}

def P(t): return f'<p class="dw-p">{t}</p>'
def LI(t): return f'<li class="ds-li">{t}</li>'

def corpo(D, lg, img_url):
    c = D[lg]; s = L[lg]
    cap = (f'{c["cap"]} {s["photo"]}{" :" if lg=="fr" else ":"} {D["photo_author"]}, {D["photo_lic"][lg] if isinstance(D["photo_lic"],dict) else D["photo_lic"]}, {s["via"]} '
           f'<a href="{D["photo_page"]}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.')
    facts = ''.join(f'<div class="dw-fact-l">{a}</div><div class="dw-fact-v">{b}</div>' for a, b in c['facts'])
    stats = ''.join(f'<div class="dw-stat"><div class="dw-stat-n">{a}</div><div class="dw-stat-t">{b}</div></div>' for a, b in c['stats'])
    nav = ''.join(f'<a href="#{i}" class="dw-nav-a">{n}</a>' for i, n in zip(IDS, s['nav']))
    out = ['<div data-rt-embed-type="true">']
    out.append(f'<section id="inicio" class="dw-section"><div class="dw-wrap"><div class="dw-kicker">{s["kick"]} · {c["kick"]} · {REG.get(D.get("continente"),{}).get(lg) or s["reg"]}</div>'
               f'<p class="dw-lead">{c["lead"]}</p>'
               f'<figure class="ds-hero">{hero(img_url, c["alt"])}<figcaption class="dw-cap">{cap}</figcaption></figure>'
               f'<div class="dw-grid2"><div>{"".join(P(x) for x in c["intro"])}</div><div class="dw-facts">{facts}</div></div>'
               f'<div class="dw-stats">{stats}</div><div class="dw-nav">{nav}</div></div></section>')
    h = s['h2']
    out.append(f'<section id="o-que-fazer" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[0]}</h2>{P(c["todo_p"])}'
               f'<div class="dw-cards">{"".join(card(*x) for x in c["todo"])}</div></div></section>')
    mm = json.dumps(D['mm'], ensure_ascii=False, separators=(',', ':'))
    out.append(f'<section id="mapa" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[1]}</h2>{P(c["map_p"])}'
               f"<figure class=\"ds-fig-map\" data-mm='{mm}'><img src=\"{u800(img_url)}\" alt=\"{H.escape(c['map_alt'], quote=True)}\" class=\"dw-img\" loading=\"lazy\"><figcaption class=\"dw-cap\">{s['mapcap']}</figcaption></figure>"
               f'<div class="dw-btns"><a href="/world/adventure-map" class="dw-btn">{s["btnmap"]}</a></div></div></section>')
    months = ''.join(f'<div class="ds-m-{k}">{m}</div>' for k, m in zip(D['months'], s['months']))
    k = D.get('legend', {}).get(lg, s['key'])
    out.append(f'<section id="quando-ir" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[2]}</h2>{"".join(P(x) for x in c["when"])}'
               f'<div class="ds-months">{months}</div><p class="dw-small"><span class="ds-key-hi">■</span> {k[0]}  ·  <span class="ds-key-mid">■</span> {k[1]}  ·  <span class="ds-key-lo">■</span> {k[2]}</p></div></section>')
    out.append(f'<section id="como-chegar" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[3]}</h2>{P(c["get_p"])}'
               f'<div class="dw-cards">{"".join(card("", a, b) for a, b in c["get"])}</div></div></section>')
    out.append(f'<section id="custos" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[4]}</h2>{"".join(P(x) for x in c["cost"])}</div></section>')
    out.append(f'<section id="seguranca" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[5]}</h2><ul class="ds-list">{"".join(LI(x) for x in c["safe"])}</ul></div></section>')
    out.append(f'<section id="natureza" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[6]}</h2>{"".join(P(x) for x in c["nature"])}</div></section>')
    tl = ''.join(f'<div class="dw-tl-item"><div class="dw-tl-dot"></div><div class="dw-tl-y">{a}</div><div class="dw-tl-t">{b}</div></div>' for a, b in c['tl'])
    hist = "".join(P(x) for x in c["hist"])
    for t, href in D.get('xl', {}).get(lg, []):
        assert t in hist, (lg, t)
        hist = hist.replace(t, f'<a href="{href}" class="dw-link">{t}</a>', 1)
    out.append(f'<section id="historia" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[7]}</h2>{hist}<div class="dw-tl">{tl}</div></div></section>')
    src = ''.join(f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{t}</a></p>' for u, t in c['src'])
    out.append(f'<section id="creditos" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[8]}</h2>{P(s["cred_p"].replace("{DATA}", data_txt(D, lg)))}{src}<p class="dw-small">{s["cred_s"]}</p>'
               f'<div class="dw-btns"><a href="/world/adventure-map" class="dw-btn">{s["btnmap"]}</a><a href="/world/great-explorers" class="dw-btn">{s["btnexp"]}</a></div></div></section>')
    lat, lon = D['geo']
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "TouristAttraction", "name": c['name'], "description": c['lead'],
         "geo": {"@type": "GeoCoordinates", "latitude": lat, "longitude": lon}, "image": img_url,
         "url": url_lg(D, lg),
         "address": {"@type": "PostalAddress", "addressCountry": D['cc']},
         "sameAs": D['sameAs'], "alternateName": D['alt_names']},
        {"@type": "Article", "headline": c['headline'], "mainEntityOfPage": url_lg(D, lg), "datePublished": data_iso(D), "image": img_url, "inLanguage": s['lang'], "dateModified": data_iso(D),
         "author": {"@type": "Organization", "name": "World Adventure Society"},
         "publisher": {"@type": "Organization", "name": "World Adventure Society", "url": "https://worldadventuresociety.org"}}, trilha(D, lg)]}
    out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script></div>')
    return ''.join(out)

def fielddata(D, lg, img, icon):
    c = D[lg]
    return {"name": c['name'], "slug": D['slug'], "resumo": c['resumo'], "titulo-seo": c['seo_t'], "descricao-seo": c['seo_d'],
            "foto-principal": img, "icone-do-cabecalho": icon, "categorias": c['cats'],
            "continente": D.get("continente","8c4a3d02468585a110b74708155c59ae"), "publicado-em": data_iso(D) + "T17:30:00.000Z",
            "atualizado-em": data_iso(D) + "T17:30:00.000Z"}

# ---------------------------------------------------------------------------
# Modo "guerra" (chat 41, 19/12): países em guerra ou com alerta alto, no modelo
# do Iêmen (item 6b09ad1a2d054efe41b1ec0e; estrutura no fim do LEIA da África).
# Sem "Quando ir", "Como chegar", "Custos" e "Segurança": no lugar, "Situação atual"
# e "Alternativas seguras". Uso: D['modo']='guerra'; mk.py escolhe corpo_guerra.
# Variação do modelo: as alternativas são cards-link para destinos da WAS que já
# existem (sem fotos novas no corpo); galeria só se D['gal'] existir.
# ---------------------------------------------------------------------------
G = {
 'pt': dict(nav=['Situação atual','Alternativas','O que ver','Mapa','Natureza','História','Parecidos no mundo'],
   h2=['Situação atual','{alt_h}','O que ver quando for possível','Mapa da WAS','Natureza','História','Lugares parecidos no mundo','Galeria','Fontes e créditos'],
   more='Conheça o destino ›',
   cred_p='A situação de segurança muda rápido: antes de qualquer plano, consulte o aviso de viagem do seu país. Avisos conferidos pela WAS em {DATA}. Se encontrar algo desatualizado, escreva para a WAS.'),
 'en': dict(nav=['Current situation','Alternatives','What to see','Map','Nature','History','Similar places'],
   h2=['Current situation','{alt_h}','What to see when it becomes possible','WAS Map','Nature','History','Similar places around the world','Gallery','Sources and credits'],
   more='See the destination ›',
   cred_p='The security situation changes fast: before making any plans, check your own government’s travel advice. Advisories checked by WAS on {DATA}. If you find something out of date, write to WAS.'),
 'es': dict(nav=['Situación actual','Alternativas','Qué ver','Mapa','Naturaleza','Historia','Parecidos en el mundo'],
   h2=['Situación actual','{alt_h}','Qué ver cuando sea posible','Mapa de la WAS','Naturaleza','Historia','Lugares parecidos en el mundo','Galería','Fuentes y créditos'],
   more='Conozca el destino ›',
   cred_p='La situación de seguridad cambia rápido: antes de cualquier plan, consulte el aviso de viaje de su país. Avisos verificados por la WAS el {DATA}. Si encuentra algo desactualizado, escriba a la WAS.'),
 'fr': dict(nav=['Situation actuelle','Alternatives','Que voir','Carte','Nature','Histoire','Lieux semblables'],
   h2=['Situation actuelle','{alt_h}','Que voir quand ce sera possible','Carte de la WAS','Nature','Histoire','Lieux semblables dans le monde','Galerie','Sources et crédits'],
   more='Découvrir la destination ›',
   cred_p='La situation sécuritaire change vite : avant tout projet, consultez les conseils aux voyageurs de votre pays. Avis vérifiés par la WAS le {DATA}. Si vous trouvez une information périmée, écrivez à la WAS.'),
}
GIDS = ['aviso','alternativas','o-que-fazer','mapa','natureza','historia','no-mundo','galeria']

def cardlink(href, meta, h, p, more):
    return (f'<a href="{href}" class="ds-card ds-card-link"><div class="ds-card-body"><div class="ds-meta">{meta}</div>'
            f'<h3 class="dw-card-h">{h}</h3><p class="dw-card-p">{p}</p><div class="ds-more">{more}</div></div></a>')

def facts_html(fs): return ''.join(f'<div class="dw-fact-l">{a}</div><div class="dw-fact-v">{b}</div>' for a, b in fs)

def corpo_guerra(D, lg, img_url):
    c = D[lg]; s = L[lg]; g = G[lg]
    cap = (f'{c["cap"]} {s["photo"]}{" :" if lg=="fr" else ":"} {D["photo_author"]}, {D["photo_lic"][lg] if isinstance(D["photo_lic"],dict) else D["photo_lic"]}, {s["via"]} '
           f'<a href="{D["photo_page"]}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.')
    stats = ''.join(f'<div class="dw-stat"><div class="dw-stat-n">{a}</div><div class="dw-stat-t">{b}</div></div>' for a, b in c['stats'])
    ids = GIDS if D.get('gal') else GIDS[:-1]
    navn = g['nav'] + ([g['h2'][7]] if D.get('gal') else [])
    nav = ''.join(f'<a href="#{i}" class="dw-nav-a">{n}</a>' for i, n in zip(ids, navn))
    h = [x.replace('{alt_h}', c['alt_h']) for x in g['h2']]
    out = ['<div data-rt-embed-type="true">']
    out.append(f'<section id="inicio" class="dw-section"><div class="dw-wrap"><div class="dw-kicker">{s["kick"]} · {c["kick"]}</div>'
               f'<p class="dw-lead">{c["lead"]}</p>'
               f'<figure class="ds-hero">{hero(img_url, c["alt"])}<figcaption class="dw-cap">{cap}</figcaption></figure>'
               f'<div class="dw-grid2"><div>{"".join(P(x) for x in c["intro"])}</div><div class="dw-facts">{facts_html(c["facts"])}</div></div>'
               f'<div class="dw-stats">{stats}</div><div class="dw-nav">{nav}</div></div></section>')
    out.append(f'<section id="aviso" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[0]}</h2><div class="ds-note">{c["note"]}</div>'
               f'<div class="dw-grid2"><div>{"".join(P(x) for x in c["aviso_p"])}</div><div class="dw-facts">{facts_html(c["aviso_f"])}</div></div></div></section>')
    out.append(f'<section id="alternativas" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[1]}</h2>{P(c["alt_p"])}'
               f'<div class="dw-cards">{"".join(cardlink(*x, g["more"]) for x in c["alts"])}</div></div></section>')
    out.append(f'<section id="o-que-fazer" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[2]}</h2>{P(c["todo_p"])}'
               f'<div class="dw-cards">{"".join(card(*x) for x in c["todo"])}</div></div></section>')
    mm = json.dumps(D['mm'], ensure_ascii=False, separators=(',', ':'))
    out.append(f'<section id="mapa" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[3]}</h2>{P(c["map_p"])}'
               f"<figure class=\"ds-fig-map\" data-mm='{mm}'><img src=\"{u800(img_url)}\" alt=\"{H.escape(c['map_alt'], quote=True)}\" class=\"dw-img\" loading=\"lazy\"><figcaption class=\"dw-cap\">{s['mapcap']}</figcaption></figure>"
               f'<div class="dw-btns"><a href="/world/adventure-map" class="dw-btn">{s["btnmap"]}</a></div></div></section>')
    out.append(f'<section id="natureza" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[4]}</h2>{"".join(P(x) for x in c["nature"])}</div></section>')
    tl = ''.join(f'<div class="dw-tl-item"><div class="dw-tl-dot"></div><div class="dw-tl-y">{a}</div><div class="dw-tl-t">{b}</div></div>' for a, b in c['tl'])
    hist = "".join(P(x) for x in c["hist"])
    for t, href in D.get('xl', {}).get(lg, []):
        assert t in hist, (lg, t)
        hist = hist.replace(t, f'<a href="{href}" class="dw-link">{t}</a>', 1)
    out.append(f'<section id="historia" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[5]}</h2>{hist}<div class="dw-tl">{tl}</div>'
               f'<div class="dw-btns"><a href="/world/great-explorers" class="dw-btn">{s["btnexp"]}</a></div></div></section>')
    world = ''.join(cardlink(x[0], *x[1:], g['more']) if x[0] else card(*x[1:]) for x in c['world'])
    out.append(f'<section id="no-mundo" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[6]}</h2>{P(c["world_p"])}<div class="dw-cards">{world}</div></div></section>')
    bg = 'dw-section'
    if D.get('gal'):
        figs = ''.join(f'<figure class="ds-gal-fig"><img src="{u}" alt="{H.escape(a, quote=True)}" class="ds-gal-img" loading="lazy"><figcaption class="dw-cap">{t}</figcaption></figure>' for u, a, t in D['gal'][lg])
        out.append(f'<section id="galeria" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[7]}</h2><div class="ds-gal">{figs}</div></div></section>')
        bg = 'ds-sec-alt'
    src = ''.join(f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{t}</a></p>' for u, t in c['src'])
    out.append(f'<section id="creditos" class="{bg}"><div class="dw-wrap"><h2 class="dw-h2">{h[8]}</h2>{P(g["cred_p"].replace("{DATA}", data_txt(D, lg)))}{src}<p class="dw-small">{s["cred_s"]}</p>'
               f'<div class="dw-btns"><a href="/world/adventure-map" class="dw-btn">{s["btnmap"]}</a><a href="/world/great-explorers" class="dw-btn">{s["btnexp"]}</a></div></div></section>')
    lat, lon = D['geo']
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Place", "name": c['name'], "description": c['lead'],
         "geo": {"@type": "GeoCoordinates", "latitude": lat, "longitude": lon}, "image": img_url,
         "url": url_lg(D, lg),
         "address": {"@type": "PostalAddress", "addressCountry": D['cc']},
         "sameAs": D['sameAs'], "alternateName": D['alt_names']},
        {"@type": "Article", "headline": c['headline'], "mainEntityOfPage": url_lg(D, lg), "datePublished": data_iso(D), "image": img_url, "inLanguage": s['lang'], "dateModified": data_iso(D),
         "author": {"@type": "Organization", "name": "World Adventure Society"},
         "publisher": {"@type": "Organization", "name": "World Adventure Society", "url": "https://worldadventuresociety.org"}}, trilha(D, lg)]}
    out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script></div>')
    return ''.join(out)
