"""Builder de corpo de destino (padrão dw-/ds-). Cópia do gerador do Caribe (19/12, chat 34) para a América do Sul (chat 35); África (19/12, chat 37): região África, continente d52c4bb953694d98fa3dccaf1a298af1 (o mesmo de Bwindi).
Uso: from build import corpo; corpo(D, lang) -> html
"""
import json, html as H

L = {
 'pt': dict(kick='Mapa da aventura', reg='África',
   nav=['O que fazer','Mapa','Quando ir','Como chegar','Custos','Segurança','Natureza','História'],
   h2=['O que fazer','Mapa da WAS','Quando ir','Como chegar','Custos','Segurança','Natureza','História','Fontes e créditos'],
   months=['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez'],
   key=('Melhor época','Possível','Mais chuva'),
   mapcap='Toque no mapa para mover e aproximar. Mapa: WAS, sobre Natural Earth e OpenStreetMap.',
   btnmap='Explore o Mapa da aventura', btnexp='Conheça grandes exploradores',
   cred_p='Informações práticas conferidas em 19 de dezembro de 2026. Horários, regras, preços e reservas mudam; confirme nos canais oficiais antes de ir. Se encontrar algo desatualizado, escreva para a WAS.',
   cred_s='Foto: Wikimedia Commons, com autor e licença na legenda. Mapa: World Adventure Society, sobre Natural Earth e OpenStreetMap.',
   photo='Foto', via='via', lang='pt-BR'),
 'en': dict(kick='Adventure Map', reg='Africa',
   nav=['What to do','Map','When to go','Getting there','Costs','Safety','Nature','History'],
   h2=['What to do','WAS Map','When to go','Getting there','Costs','Safety','Nature','History','Sources and credits'],
   months=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
   key=('Best time','Possible','Wettest'),
   mapcap='Tap the map to pan and zoom. Map: WAS, based on Natural Earth and OpenStreetMap.',
   btnmap='Explore the Adventure Map', btnexp='Meet great explorers',
   cred_p='Practical information checked on 19 December 2026. Schedules, rules, prices and bookings change; check official channels before you go. If you find something out of date, write to WAS.',
   cred_s='Photo: Wikimedia Commons, with author and licence in the caption. Map: World Adventure Society, based on Natural Earth and OpenStreetMap.',
   photo='Photo', via='via', lang='en'),
 'es': dict(kick='Mapa de la aventura', reg='África',
   nav=['Qué hacer','Mapa','Cuándo ir','Cómo llegar','Costos','Seguridad','Naturaleza','Historia'],
   h2=['Qué hacer','Mapa de la WAS','Cuándo ir','Cómo llegar','Costos','Seguridad','Naturaleza','Historia','Fuentes y créditos'],
   months=['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic'],
   key=('Mejor época','Posible','Más lluvia'),
   mapcap='Toque el mapa para moverlo y acercarlo. Mapa: WAS, sobre Natural Earth y OpenStreetMap.',
   btnmap='Explore el Mapa de la aventura', btnexp='Conozca a grandes exploradores',
   cred_p='Información práctica verificada el 19 de diciembre de 2026. Horarios, reglas, precios y reservas cambian; confírmelos en los canales oficiales antes de ir. Si encuentra algo desactualizado, escriba a la WAS.',
   cred_s='Foto: Wikimedia Commons, con autor y licencia en el pie. Mapa: World Adventure Society, sobre Natural Earth y OpenStreetMap.',
   photo='Foto', via='vía', lang='es'),
 'fr': dict(kick='Carte de l’aventure', reg='Afrique',
   nav=['Que faire','Carte','Quand partir','Comment s’y rendre','Coûts','Sécurité','Nature','Histoire'],
   h2=['Que faire','Carte de la WAS','Quand partir','Comment s’y rendre','Coûts','Sécurité','Nature','Histoire','Sources et crédits'],
   months=['Jan','Fév','Mar','Avr','Mai','Juin','Juil','Août','Sep','Oct','Nov','Déc'],
   key=('Meilleure période','Possible','Plus de pluie'),
   mapcap='Touchez la carte pour la déplacer et zoomer. Carte : WAS, d’après Natural Earth et OpenStreetMap.',
   btnmap='Explorez la Carte de l’aventura'.replace('aventura','aventure'), btnexp='Découvrez de grands explorateurs',
   cred_p='Informations pratiques vérifiées le 19 décembre 2026. Horaires, règles, prix et réservations changent ; vérifiez auprès des canaux officiels avant de partir. Si vous trouvez une information périmée, écrivez à la WAS.',
   cred_s='Photo : Wikimedia Commons, avec auteur et licence dans la légende. Carte : World Adventure Society, d’après Natural Earth et OpenStreetMap.',
   photo='Photo', via='via', lang='fr'),
}
IDS = ['o-que-fazer','mapa','quando-ir','como-chegar','custos','seguranca','natureza','historia']

def card(meta, h, p):
    m = f'<div class="ds-meta">{meta}</div>' if meta else ''
    return f'<div class="ds-card"><div class="ds-card-body">{m}<h3 class="dw-card-h">{h}</h3><p class="dw-card-p">{p}</p></div></div>'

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
    out.append(f'<section id="inicio" class="dw-section"><div class="dw-wrap"><div class="dw-kicker">{s["kick"]} · {c["kick"]} · {s["reg"]}</div>'
               f'<p class="dw-lead">{c["lead"]}</p>'
               f'<figure class="ds-hero"><img src="{img_url}" alt="{H.escape(c["alt"], quote=True)}" class="ds-hero-img" loading="lazy"><figcaption class="dw-cap">{cap}</figcaption></figure>'
               f'<div class="dw-grid2"><div>{"".join(P(x) for x in c["intro"])}</div><div class="dw-facts">{facts}</div></div>'
               f'<div class="dw-stats">{stats}</div><div class="dw-nav">{nav}</div></div></section>')
    h = s['h2']
    out.append(f'<section id="o-que-fazer" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[0]}</h2>{P(c["todo_p"])}'
               f'<div class="dw-cards">{"".join(card(*x) for x in c["todo"])}</div></div></section>')
    mm = json.dumps(D['mm'], ensure_ascii=False, separators=(',', ':'))
    out.append(f'<section id="mapa" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[1]}</h2>{P(c["map_p"])}'
               f"<figure class=\"ds-fig-map\" data-mm='{mm}'><img src=\"{img_url}\" alt=\"{H.escape(c['map_alt'], quote=True)}\" class=\"dw-img\" loading=\"lazy\"><figcaption class=\"dw-cap\">{s['mapcap']}</figcaption></figure>"
               f'<div class="dw-btns"><a href="/mundo-was/mapa-da-aventura" class="dw-btn">{s["btnmap"]}</a></div></div></section>')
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
    out.append(f'<section id="creditos" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[8]}</h2>{P(s["cred_p"])}{src}<p class="dw-small">{s["cred_s"]}</p>'
               f'<div class="dw-btns"><a href="/mundo-was/mapa-da-aventura" class="dw-btn">{s["btnmap"]}</a><a href="/mundo-was/grandes-exploradores" class="dw-btn">{s["btnexp"]}</a></div></div></section>')
    lat, lon = D['geo']
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "TouristAttraction", "name": c['name'], "description": c['lead'],
         "geo": {"@type": "GeoCoordinates", "latitude": lat, "longitude": lon}, "image": img_url,
         "url": f"https://worldadventuresociety.org/destinations/{D['slug']}",
         "address": {"@type": "PostalAddress", "addressCountry": D['cc']},
         "sameAs": D['sameAs'], "alternateName": D['alt_names']},
        {"@type": "Article", "headline": c['headline'], "image": img_url, "inLanguage": s['lang'], "dateModified": "2026-12-19",
         "author": {"@type": "Organization", "name": "World Adventure Society"},
         "publisher": {"@type": "Organization", "name": "World Adventure Society", "url": "https://worldadventuresociety.org"}}]}
    out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script></div>')
    return ''.join(out)

def fielddata(D, lg, img, icon):
    c = D[lg]
    return {"name": c['name'], "slug": D['slug'], "resumo": c['resumo'], "titulo-seo": c['seo_t'], "descricao-seo": c['seo_d'],
            "foto-principal": img, "icone-do-cabecalho": icon, "categorias": c['cats'],
            "continente": D.get("continente","d52c4bb953694d98fa3dccaf1a298af1"), "publicado-em": "2026-12-19T17:30:00.000Z",
            "atualizado-em": "2026-12-19T17:30:00.000Z"}
