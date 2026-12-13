# Monta os payloads (corpo HTML + campos) dos perrengues do lote 1, nas 4 línguas.
import json, sys, urllib.parse, importlib
sys.path.insert(0, 'ferramentas/perrengues/lote1')
from dados1 import ITENS1
from dados2 import ITENS2
ITENS = ITENS1 + ITENS2
for i, it in enumerate(ITENS):
    it['next'] = ITENS[i+1]['slug'] if i+1 < len(ITENS) else 'andree-balloon-photos'
L = ['pt', 'en', 'es', 'fr']
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
KICK = {'pt': 'Perrengues da Aventura', 'en': 'Adventure Mishaps', 'es': 'Percances de la Aventura', 'fr': 'Galères de l’aventure'}
NEXT = {'pt': 'Próximo perrengue →', 'en': 'Next mishap →', 'es': 'Próximo percance →', 'fr': 'Galère suivante →'}
ALL = {'pt': 'Todos os perrengues', 'en': 'All mishaps', 'es': 'Todos los percances', 'fr': 'Toutes les galères'}
FDT = {'pt': 'O que é fato, o que é dúvida', 'en': 'What is fact, what is doubt', 'es': 'Qué es hecho, qué es duda', 'fr': 'Ce qui est sûr, ce qui reste discuté'}
VIA = {'pt': 'via', 'en': 'via', 'es': 'vía', 'fr': 'via'}
PFX = {'pt': '', 'en': '', 'es': '', 'fr': '/fr'}
ICONE = {'fileId': '6b0c6ab15e8ff86f0c3891a5', 'url': 'https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6ab15e8ff86f0c3891a5_6b0c68cd01bb4a25ba90f273_perereca-perrengues.svg'}
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'

def Q(it, l): return it['quem'][l] if isinstance(it['quem'], dict) else it['quem']
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')
def commons(f): return 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(f.replace(' ', '_'))
def fig(img, l, ab, url):
    cls = 'dw-fig rd-abertura' if ab else 'dw-fig'
    return (f'<figure class="{cls}"><img src="{url}" alt="{esc(img["alt"][l])}" class="dw-img" loading="lazy">'
            f'<figcaption class="dw-cap">{esc(img["cap"][l])} {esc(img["cred"][l])}, {VIA[l]} '
            f'<a href="{commons(img["file"])}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>')

def corpo(it, l, urls):
    h = '<div data-rt-embed-type="true"><section id="inicio" class="dw-section"><div class="dw-wrap">'
    h += fig(it['img'][0], l, True, urls[0])
    h += f'<div class="dw-kicker">{KICK[l]} · {esc(Q(it,l))}</div><p class="dw-lead">{esc(it["lead"][l])}</p>'
    ps = it['ps'][l]
    for i, p in enumerate(ps):
        h += f'<p class="dw-p">{p}</p>'
        if i == 1 and len(it['img']) > 1:
            h += fig(it['img'][1], l, False, urls[1])
    if it.get('fato'):
        h += f'<h2 class="dw-h2">{FDT[l]}</h2><p class="dw-p">{it["fato"][l]}</p>'
    links = ' · '.join(f'<a href="{u}" class="dw-link" target="_blank" rel="noopener">{esc(t)}</a>' for t, u in it['fontes'])
    h += f'<p class="dw-small">{esc(it["fontes_txt"][l])} {links}</p>'
    h += f'<div class="dw-btns"><a href="{PFX[l]}/mishaps/{it["next"]}" class="dw-btn">{NEXT[l]}</a><a href="{PFX[l]}/mishaps" class="dw-btn">{ALL[l]}</a></div>'
    h += '</div></section></div>'
    return h

def payload(it, l, urls, hosted=None):
    fd = {'name': it['name'][l], 'slug': it['slug'], 'chapeu': f'{KICK[l]} · {Q(it,l)}', 'resumo': it['resumo'][l],
          'titulo-seo': it['seo_t'][l], 'descricao-seo': it['seo_d'][l], 'quando': it['quando'],
          'credito-da-foto-principal': f'{it["img"][0]["cred"][l]}, {VIA[l]} Wikimedia Commons',
          'icone-do-cabecalho': ICONE, 'corpo': corpo(it, l, urls),
          'publicado-em': '2026-12-13T12:00:00.000Z', 'atualizado-em': '2026-12-13T12:00:00.000Z'}
    return fd
