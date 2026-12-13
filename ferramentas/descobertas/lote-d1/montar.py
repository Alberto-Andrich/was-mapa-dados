#!/usr/bin/env python3
# Monta payloads JSON do lote D1 (Descobertas por Acaso). Uso: montar.py hero.json > saída em payloads/
# hero.json: {slug: {"url":..., "fileId":...}} (foto hospedada no Webflow). Sem ele, usa a URL do Worker.
import json, sys, os, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from dados import ITENS, L
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'
PRE = {'pt': '', 'en': '/en', 'es': '/es', 'fr': '/fr'}
SEC = {'pt': 'Descobertas por Acaso', 'en': 'Accidental Discoveries', 'es': 'Descubrimientos por Casualidad', 'fr': 'Découvertes par hasard'}
FOTO = {'pt': 'Foto', 'en': 'Photo', 'es': 'Foto', 'fr': 'Photo'}
VIA = {'pt': 'via', 'en': 'via', 'es': 'vía', 'fr': 'via'}
FONTES = {'pt': 'Fontes:', 'en': 'Sources:', 'es': 'Fuentes:', 'fr': 'Sources :'}
PROX = {'pt': 'Próxima descoberta →', 'en': 'Next discovery →', 'es': 'Próximo descubrimiento →', 'fr': 'Découverte suivante →'}
TODAS = {'pt': 'Todas as descobertas', 'en': 'All discoveries', 'es': 'Todos los descubrimientos', 'fr': 'Toutes les découvertes'}
LENDA = {'pt': 'O que é fato, o que é lenda', 'en': 'What is fact, what is legend', 'es': 'Qué es hecho, qué es leyenda', 'fr': 'Ce qui est fait, ce qui est légende'}
sep = {'pt': ': ', 'en': ': ', 'es': ': ', 'fr': ' : '}
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

def credito(it, l):
    return f"{FOTO[l]}{sep[l]}{it['autor']}, {it['lic'][l]}, {VIA[l]} Wikimedia Commons"

def corpo(it, l, nxt, hero):
    pag = 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(it['foto'].replace(' ', '_'))
    k = f"{SEC[l]} · {it['ano']} · {it['lugar'][l]}"
    h = ['<div data-rt-embed-type="true"><section id="inicio" class="dw-section"><div class="dw-wrap">',
         f'<figure class="dw-fig rd-abertura"><img src="{hero}" alt="{esc(it["alt"][l])}" class="dw-img" loading="lazy">'
         f'<figcaption class="dw-cap">{esc(it["cap"][l])} {FOTO[l]}{sep[l]}{esc(it["autor"])}, {it["lic"][l]}, {VIA[l]} '
         f'<a href="{pag}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>',
         f'<div class="dw-kicker">{esc(k)}</div>', f'<p class="dw-lead">{esc(it["lead"][l])}</p>',
         f'<div class="ds-note">{esc(it["pa"][l])}</div>']
    for p in it['ps'][l]:
        h.append(f'<p class="dw-p">{esc(p)}</p>')
    if it.get('lenda'):
        h.append(f'<div class="ds-note"><strong>{LENDA[l]}.</strong> {esc(it["lenda"][l])}</div>')
    fs = ' · '.join(f'<a href="{u}" class="dw-link" target="_blank" rel="noopener">{esc(t)}</a>' for t, u in it['fontes'])
    h.append(f'<p class="dw-small">{FONTES[l]} {fs}</p>')
    h.append(f'<div class="dw-btns"><a href="{PRE[l]}/accidental-discoveries/{nxt}" class="dw-btn">{PROX[l]}</a>'
             f'<a href="{PRE[l]}/accidental-discoveries" class="dw-btn">{TODAS[l]}</a></div>')
    h.append('</div></section></div>')
    return ''.join(h)

def campos(it, l, nxt, hero):
    fd = {'name': it['nome'][l], 'slug': it['slug'], 'chapeu': f"{SEC[l]} · {it['ano']} · {it['lugar'][l]}",
          'resumo': it['resumo'][l], 'procuravam-acharam': it['pa'][l], 'titulo-seo': it['seo'][l],
          'descricao-seo': it['dseo'][l], 'credito-da-foto-principal': credito(it, l), 'quando': it['ano'],
          'publicado-em': '2026-12-13T12:00:00.000Z',
          'icone-do-cabecalho': {'fileId': '6b0c6afd3e4266c4b615748e', 'url': 'https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6afd3e4266c4b615748e_6b0c68c0a39f7805db17b4cf_perereca-descobertas.svg'}}
    if hero:
        fd['foto-principal'] = {**hero, 'alt': it['alt'][l]}
        fd['corpo'] = corpo(it, l, nxt, hero['url'])
    return fd

if __name__ == '__main__':
    heros = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
    os.makedirs(os.path.join(os.path.dirname(__file__), 'payloads'), exist_ok=True)
    for i, it in enumerate(ITENS):
        nxt = ITENS[(i + 1) % len(ITENS)]['slug']
        for l in L:
            fd = campos(it, l, nxt, heros.get(it['slug']))
            json.dump(fd, open(os.path.join(os.path.dirname(__file__), 'payloads', f"{it['slug']}-{l}.json"), 'w'), ensure_ascii=False)
    print('ok', len(ITENS) * 4)
