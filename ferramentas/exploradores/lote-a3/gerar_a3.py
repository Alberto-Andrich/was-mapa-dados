"""Lote A3 (13/12/2026): gera o corpo (HTML) dos perfis de Grandes exploradores no padrão de Daniel Boone (06/12/2026).
Sem mapa próprio (pendência anotada no LEIA). Inclui a seção 'Fato e debate' (confirmado / não confirmado / debate)."""
import html, json

W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'

L = {
  'pt': dict(gx='Grandes exploradores', feitos='Os maiores feitos de {n}', tl='Linha do tempo', legado='O legado de {n}',
             porque='Por que ele é um grande explorador para a WAS', cred='Créditos das imagens e fontes', inlang='pt-BR', pref='',
             commons='Ver no Commons', nav_f='Feitos', nav_tl='Linha do tempo', nav_l='Legado', nav_d='Fato e debate'),
  'en': dict(gx='Great explorers', feitos="{n}'s greatest achievements", tl='Timeline', legado='The legacy of {n}',
             porque='Why he is a great explorer for WAS', cred='Image credits and sources', inlang='en', pref='/en',
             commons='View on Commons', nav_f='Achievements', nav_tl='Timeline', nav_l='Legacy', nav_d='Fact and debate'),
  'es': dict(gx='Grandes exploradores', feitos='Las mayores hazañas de {n}', tl='Línea de tiempo', legado='El legado de {n}',
             porque='Por qué es un gran explorador para la WAS', cred='Créditos de las imágenes y fuentes', inlang='es', pref='/es',
             commons='Ver en Commons', nav_f='Hazañas', nav_tl='Línea de tiempo', nav_l='Legado', nav_d='Hecho y debate'),
  'fr': dict(gx='Grands explorateurs', feitos='Les plus grands exploits de {n}', tl='Chronologie', legado="L’héritage de {n}",
             porque='Pourquoi c’est un grand explorateur pour la WAS', cred='Crédits des images et sources', inlang='fr', pref='/fr',
             commons='Voir sur Commons', nav_f='Exploits', nav_tl='Chronologie', nav_l='Héritage', nav_d='Faits et débats'),
}

def e(s):
    return html.escape(s, quote=True).replace('&#x27;', '’')

def fig(f, cls='dw-fig'):
    return (f"<figure class='{cls}'><img src='{f['src']}' loading='lazy' alt='{e(f['alt'])}' class='dw-img'>"
            f"<figcaption class='dw-cap dw-cap'>{e(f['cap'])}</figcaption></figure>")

def corpo(nome, d, lg, slug):
    t = L[lg]
    alt = True
    out = ["<div data-rt-embed-type='true'>"]
    facts = ''.join(f"<div class='dw-fact-l'>{e(a)}</div><div class='dw-fact-v'>{e(b)}</div>" for a, b in d['facts'])
    nav = ''.join(f"<a href='#{s['id']}' class='dw-nav-a'>{e(s['nav'])}</a>" for s in d['secoes'])
    nav += (f"<a href='#fato-e-debate' class='dw-nav-a'>{t['nav_d']}</a><a href='#feitos' class='dw-nav-a'>{t['nav_f']}</a>"
            f"<a href='#linha-do-tempo' class='dw-nav-a'>{t['nav_tl']}</a><a href='#legado' class='dw-nav-a'>{t['nav_l']}</a>")
    out.append(f"<div class='dw-section'><div class='dw-wrap'><div class='dw-kicker'>{e(t['gx'])} · {e(d['cat'])}</div>"
               f"<p class='dw-lead'>{e(d['lead'])}</p><div class='dw-grid2'>{fig(d['retrato'], 'dw-fig-sm')}"
               f"<div class='dw-facts'>{facts}<div class='dw-nav'>{nav}</div></div></div></div></div>")
    for i, s in enumerate(d['secoes']):
        cls = 'dw-alt' if alt else 'dw-section'; alt = not alt
        body = ''.join(f"<p class='dw-p'>{e(p)}</p>" for p in s['ps'])
        if i == 2 and d.get('stats'):
            body += "<div class='dw-stats'>" + ''.join(
                f"<div class='dw-stat'><div class='dw-stat-n'>{e(n)}</div><div class='dw-stat-t'>{e(x)}</div></div>" for n, x in d['stats']) + "</div>"
        if s.get('fig'):
            body += fig(s['fig'])
        out.append(f"<div class='{cls}' id='{s['id']}'><div class='dw-wrap'><h2 class='dw-h2'>{e(s['h2'])}</h2>{body}</div></div>")
    cls = 'dw-alt' if alt else 'dw-section'; alt = not alt
    itens = ''.join(f"<div class='dw-card'><h3 class='dw-card-h'>{e(a)}</h3><p class='dw-card-p'>{e(b)}</p></div>" for a, b in d['debate']['itens'])
    out.append(f"<div class='{cls}' id='fato-e-debate'><div class='dw-wrap'><h2 class='dw-h2'>{e(d['debate']['h2'])}</h2>"
               f"<p class='dw-p'>{e(d['debate']['intro'])}</p><div class='dw-cards'>{itens}</div></div></div>")
    cls = 'dw-alt' if alt else 'dw-section'; alt = not alt
    cards = ''.join(f"<div class='dw-card'><h3 class='dw-card-h'>{e(a)}</h3><p class='dw-card-p'>{e(b)}</p></div>" for a, b in d['cards'])
    out.append(f"<div class='{cls}' id='feitos'><div class='dw-wrap'><h2 class='dw-h2'>{e(t['feitos'].format(n=nome))}</h2><div class='dw-cards'>{cards}</div></div></div>")
    cls = 'dw-alt' if alt else 'dw-section'; alt = not alt
    tl = ''.join(f"<div class='dw-tl-item'><div class='dw-tl-dot'></div><div class='dw-tl-y'>{e(a)}</div><div class='dw-tl-t'>{e(b)}</div></div>" for a, b in d['tl'])
    out.append(f"<div class='{cls}' id='linha-do-tempo'><div class='dw-wrap'><h2 class='dw-h2'>{t['tl']}</h2><div class='dw-tl'>{tl}</div></div></div>")
    cls = 'dw-alt' if alt else 'dw-section'; alt = not alt
    leg = ''.join(f"<p class='dw-p'>{e(p)}</p>" for p in d['legado'])
    btns = ''.join(f"<a href='{t['pref']}{h}' class='dw-btn'>{e(x)}</a>" for x, h in d['btns'])
    out.append(f"<div class='{cls}' id='legado'><div class='dw-wrap'><h2 class='dw-h2'>{e(t['legado'].format(n=nome))}</h2>{leg}"
               f"<h3 class='dw-h3'>{t['porque']}</h3><p class='dw-p'>{e(d['porque'])}</p><div class='dw-btns'>{btns}</div></div></div>")
    cls = 'dw-alt' if alt else 'dw-section'
    smalls = ''.join(f"<p class='dw-small'>{e(x)} <a href='{u}' class='dw-link'>{t['commons']}</a></p>" for x, u in d['smalls'])
    out.append(f"<div class='{cls}' id='creditos'><div class='dw-wrap'><h2 class='dw-h2'>{t['cred']}</h2><p class='dw-p'>{e(d['creditos_p'])}</p>{smalls}</div></div>")
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": d['headline'], "description": d['desc_seo'],
          "image": d['retrato']['src'], "inLanguage": t['inlang'],
          "about": {"@type": "Person", "name": nome, "jobTitle": d['job'], "nationality": d['nac'],
                    "birthDate": d['birth'], "deathDate": d['death'], "sameAs": [d['wiki']]},
          "isPartOf": {"@type": "CollectionPage", "name": t['gx'], "url": f"https://www.worldadventuresociety.org{t['pref']}/mundo-was/grandes-exploradores"},
          "publisher": {"@type": "Organization", "name": "World Adventure Society (WAS)", "url": "https://www.worldadventuresociety.org/"},
          "url": f"https://www.worldadventuresociety.org{t['pref']}/explorers/{slug}"}
    if not d['birth']: del ld['about']['birthDate']
    out.append("<script type='application/ld+json'>" + json.dumps(ld, ensure_ascii=False).replace("'", '’') + "</script></div>")
    return ''.join(out)
