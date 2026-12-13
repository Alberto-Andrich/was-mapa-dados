# Gera o corpo (HTML) dos destinos do Caribe nos 4 idiomas, no mesmo padrão de Tikal/Copán.
# Uso: python3 gerar.py  -> escreve <slug>-<lang>.json (fieldData sem foto) nesta pasta.
import json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from conteudo import DEST

UI = {
 'pt': dict(prefix='', nav=['O que fazer','Mapa','Quando ir','Como chegar','Custos','Segurança','Natureza','História'],
   h2=['O que fazer','Mapa da WAS','Quando ir','Como chegar','Custos','Segurança','Natureza','História','Fontes e créditos'],
   months=['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez'],
   key='<span class="ds-key-hi">■</span> Melhor época  ·  <span class="ds-key-mid">■</span> Possível  ·  <span class="ds-key-lo">■</span> Evitar',
   maptap='Toque no mapa para mover e aproximar. Mapa: WAS, sobre Natural Earth e OpenStreetMap.',
   btnmap='Explore o Mapa da aventura', btnexp='Conheça grandes exploradores',
   checked='Informações práticas conferidas em 13 de dezembro de 2026. Horários, regras, preços e reservas mudam; confirme nos canais oficiais antes de ir. Se encontrar algo desatualizado, escreva para a WAS.',
   photos='Fotos: Wikimedia Commons, com autor e licença na legenda. Mapa: World Adventure Society, sobre Natural Earth e OpenStreetMap.',
   via='via', inlang='pt-BR', region='América Central e Caribe', kicker0='Mapa da aventura'),
 'en': dict(prefix='/en', nav=['What to do','Map','When to go','Getting there','Costs','Safety','Nature','History'],
   h2=['What to do','WAS map','When to go','Getting there','Costs','Safety','Nature','History','Sources and credits'],
   months=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
   key='<span class="ds-key-hi">■</span> Best time  ·  <span class="ds-key-mid">■</span> Possible  ·  <span class="ds-key-lo">■</span> Avoid',
   maptap='Tap the map to move and zoom. Map: WAS, based on Natural Earth and OpenStreetMap.',
   btnmap='Explore the Adventure Map', btnexp='Meet great explorers',
   checked='Practical information checked on 13 December 2026. Opening times, rules, prices and bookings change; check the official channels before you go. If you find something out of date, write to the WAS.',
   photos='Photos: Wikimedia Commons, with author and licence in the caption. Map: World Adventure Society, based on Natural Earth and OpenStreetMap.',
   via='via', inlang='en', region='Central America & the Caribbean', kicker0='Adventure Map'),
 'es': dict(prefix='/es', nav=['Qué hacer','Mapa','Cuándo ir','Cómo llegar','Costos','Seguridad','Naturaleza','Historia'],
   h2=['Qué hacer','Mapa de la WAS','Cuándo ir','Cómo llegar','Costos','Seguridad','Naturaleza','Historia','Fuentes y créditos'],
   months=['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic'],
   key='<span class="ds-key-hi">■</span> Mejor época  ·  <span class="ds-key-mid">■</span> Posible  ·  <span class="ds-key-lo">■</span> Evitar',
   maptap='Toque el mapa para moverlo y acercarlo. Mapa: WAS, sobre Natural Earth y OpenStreetMap.',
   btnmap='Explore el Mapa de la aventura', btnexp='Conozca a grandes exploradores',
   checked='Información práctica verificada el 13 de diciembre de 2026. Horarios, reglas, precios y reservas cambian; confirme en los canales oficiales antes de ir. Si encuentra algo desactualizado, escriba a la WAS.',
   photos='Fotos: Wikimedia Commons, con autor y licencia en el pie de foto. Mapa: World Adventure Society, sobre Natural Earth y OpenStreetMap.',
   via='vía', inlang='es', region='Centroamérica y el Caribe', kicker0='Mapa de la aventura'),
 'fr': dict(prefix='/fr', nav=['Que faire','Carte','Quand partir','Comment y aller','Coûts','Sécurité','Nature','Histoire'],
   h2=['Que faire','Carte de la WAS','Quand partir','Comment y aller','Coûts','Sécurité','Nature','Histoire','Sources et crédits'],
   months=['Janv.','Févr.','Mars','Avr.','Mai','Juin','Juil.','Août','Sept.','Oct.','Nov.','Déc.'],
   key='<span class="ds-key-hi">■</span> Meilleure période  ·  <span class="ds-key-mid">■</span> Possible  ·  <span class="ds-key-lo">■</span> À éviter',
   maptap='Touchez la carte pour la déplacer et zoomer. Carte : WAS, d’après Natural Earth et OpenStreetMap.',
   btnmap='Explorez la Carte de l’aventure', btnexp='Découvrez de grands explorateurs',
   checked='Informations pratiques vérifiées le 13 décembre 2026. Horaires, règles, prix et réservations changent ; vérifiez auprès des canaux officiels avant de partir. Si vous trouvez une information périmée, écrivez à la WAS.',
   photos='Photos : Wikimedia Commons, avec auteur et licence dans la légende. Carte : World Adventure Society, d’après Natural Earth et OpenStreetMap.',
   via='via', inlang='fr', region='Amérique centrale et Caraïbes', kicker0='Carte de l’aventure'),
}
IDS = ['o-que-fazer','mapa','quando-ir','como-chegar','custos','seguranca','natureza','historia']

def esc(s): return html.escape(s, quote=True)

def P(t): return f'<p class="dw-p">{t}</p>'

def link(L, path, text):
    return f'<a href="{UI[L]["prefix"]}{path}" class="dw-link">{text}</a>'

def build(slug, L, d, g):
    u = UI[L]; pre = u['prefix']
    # textos podem conter {L:/explorers/x|texto} -> link local
    import re
    def lk(t):
        return re.sub(r'\{L:([^|}]+)\|([^}]+)\}', lambda m: link(L, m.group(1), m.group(2)), t)
    o = ['<div data-rt-embed-type="true">']
    o.append(f'<section id="inicio" class="dw-section"><div class="dw-wrap"><div class="dw-kicker">{u["kicker0"]} · {d["kicker"]} · {u["region"]}</div>')
    o.append(f'<p class="dw-lead">{lk(d["lead"])}</p>')
    o.append(f'<figure class="ds-hero"><img src="{{{{IMG_HERO}}}}" alt="{esc(d["alt"])}" class="ds-hero-img" loading="lazy"><figcaption class="dw-cap">{d["cap"]} {d["credit"]}, {u["via"]} <a href="https://commons.wikimedia.org/wiki/File:{g["file"].replace(" ","_")}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>')
    o.append('<div class="dw-grid2"><div>' + ''.join(P(lk(x)) for x in d['intro']) + '</div><div class="dw-facts">' + ''.join(f'<div class="dw-fact-l">{a}</div><div class="dw-fact-v">{b}</div>' for a,b in d['facts']) + '</div></div>')
    o.append('<div class="dw-stats">' + ''.join(f'<div class="dw-stat"><div class="dw-stat-n">{a}</div><div class="dw-stat-t">{b}</div></div>' for a,b in d['stats']) + '</div>')
    o.append('<div class="dw-nav">' + ''.join(f'<a href="#{i}" class="dw-nav-a">{n}</a>' for i,n in zip(IDS,u['nav'])) + '</div></div></section>')
    h = u['h2']
    # o que fazer
    o.append(f'<section id="o-que-fazer" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[0]}</h2>{P(lk(d["todo_intro"]))}<div class="dw-cards">' + ''.join(f'<div class="ds-card"><div class="ds-card-body"><div class="ds-meta">{m}</div><h3 class="dw-card-h">{t}</h3><p class="dw-card-p">{lk(p)}</p></div></div>' for m,t,p in d['todo']) + '</div></div></section>')
    # mapa
    mm = json.dumps(g['mm'], ensure_ascii=False, separators=(',',':'))
    o.append(f'<section id="mapa" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[1]}</h2>{P(d["map"])}<figure class="ds-fig-map" data-mm=\'{mm}\'><img src="{{{{IMG_HERO}}}}" alt="{esc(d["mapalt"])}" class="dw-img" loading="lazy"><figcaption class="dw-cap">{u["maptap"]}</figcaption></figure><div class="dw-btns"><a href="{pre}/mundo-was/mapa-da-aventura" class="dw-btn">{u["btnmap"]}</a></div></div></section>')
    # quando ir
    mo = ''.join(f'<div class="ds-m-{c}">{m}</div>' for c,m in zip(g['months'], u['months']))
    o.append(f'<section id="quando-ir" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[2]}</h2>' + ''.join(P(x) for x in d['when']) + f'<div class="ds-months">{mo}</div><p class="dw-small">{u["key"]}</p></div></section>')
    # como chegar
    o.append(f'<section id="como-chegar" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[3]}</h2>' + ''.join(P(x) for x in d['get']) + '<div class="dw-cards">' + ''.join(f'<div class="ds-card"><div class="ds-card-body"><h3 class="dw-card-h">{t}</h3><p class="dw-card-p">{p}</p></div></div>' for t,p in d['getcards']) + '</div></div></section>')
    o.append(f'<section id="custos" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[4]}</h2>' + ''.join(P(x) for x in d['cost']) + '</div></section>')
    o.append(f'<section id="seguranca" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[5]}</h2><ul class="ds-list">' + ''.join(f'<li class="ds-li">{x}</li>' for x in d['safe']) + '</ul></div></section>')
    o.append(f'<section id="natureza" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[6]}</h2>' + ''.join(P(lk(x)) for x in d['nature']) + '</div></section>')
    o.append(f'<section id="historia" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{h[7]}</h2>' + ''.join(P(lk(x)) for x in d['hist']) + '<div class="dw-tl">' + ''.join(f'<div class="dw-tl-item"><div class="dw-tl-dot"></div><div class="dw-tl-y">{y}</div><div class="dw-tl-t">{t}</div></div>' for y,t in d['tl']) + '</div></div></section>')
    o.append(f'<section id="creditos" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{h[8]}</h2>{P(u["checked"])}' + ''.join(f'<p class="dw-small"><a href="{a}" class="dw-link" target="_blank" rel="noopener">{b}</a></p>' for a,b in d['sources']) + f'<p class="dw-small">{u["photos"]}</p><div class="dw-btns"><a href="{pre}/mundo-was/mapa-da-aventura" class="dw-btn">{u["btnmap"]}</a><a href="{pre}/mundo-was/grandes-exploradores" class="dw-btn">{u["btnexp"]}</a></div></div></section>')
    plain = re.sub(r'\{L:[^|}]+\|([^}]+)\}', r'\1', d['lead'])
    ld = {"@context":"https://schema.org","@graph":[{"@type":"TouristAttraction","name":d['name'],"description":plain,
          "geo":{"@type":"GeoCoordinates","latitude":g['geo'][0],"longitude":g['geo'][1]},"image":"{{IMG_HERO}}",
          "url":f"https://worldadventuresociety.org{pre}/destinations/{slug}","address":{"@type":"PostalAddress","addressCountry":g['country']},
          "sameAs":[d['wiki']],"alternateName":d['altnames']},
         {"@type":"Article","headline":d['headline'],"image":"{{IMG_HERO}}","inLanguage":u['inlang'],"dateModified":"2026-12-13",
          "author":{"@type":"Organization","name":"World Adventure Society"},"publisher":{"@type":"Organization","name":"World Adventure Society","url":"https://worldadventuresociety.org"}}]}
    o.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',',':')) + '</script></div>')
    return ''.join(o)

if __name__ == '__main__':
    out = os.path.dirname(os.path.abspath(__file__))
    for slug, D in DEST.items():
        g = D['g']
        for L in ['pt','en','es','fr']:
            d = D[L]
            fd = {'name': d['name'], 'slug': slug, 'resumo': d['resumo'], 'titulo-seo': d['seo_t'], 'descricao-seo': d['seo_d'],
                  'categorias': d['cats'], 'continente': 'b1781d39465414bac2f2d14da0d8927e',
                  'icone-do-cabecalho': g['icon'], 'exploradores-que-passaram-por-aqui': g['exp'],
                  'publicado-em': '2026-12-13T12:00:00.000Z', 'atualizado-em': '2026-12-13T12:00:00.000Z',
                  'corpo': build(slug, L, d, g), '_alt': d['alt']}
            for k,v in [('seo_t',d['seo_t']),('seo_d',d['seo_d']),('resumo',d['resumo'])]:
                pass
            json.dump(fd, open(f'{out}/{slug}-{L}.json','w'), ensure_ascii=False, indent=1)
            print(slug, L, len(fd['corpo']), len(d['seo_t']), len(d['seo_d']))
