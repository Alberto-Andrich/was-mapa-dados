"""Monta a fila e o desfazer. Uso: python3 -B monta.py <leitura.json do CMS>  (leitura de 31/12, 12h49, só leitura)"""
import hashlib, html, json, os, sys
from PIL import Image
from textos import *
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(AQUI))
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'; P = 'galerias/marrakech/marrakech-'
LOC = dict(pt='64deae2f4b5dc28b318084c2', en='6b084c5316d65d07bf2c66dc', es='6b084c5316d65d07bf2c66dd', fr='6b0db0cbbd280a2da6c9d11f')
COL, ID, GUIA, SLUG = '64deae254b5dc28b318043cd', '64fa1b314b92ceca3b85d581', '6b2ce5128252e34827017d30', 'alberto-andrich-marrakech'
CRED = 'Alberto Andrich / WAS'
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
e = lambda s: html.escape(s, quote=True)
T = json.load(open(sys.argv[1])); atual = {i['cmsLocaleId']: i['fieldData'] for i in T[0]['result']['items'] if i['id'] == ID}
SOBRE = json.load(open(AQUI + '/sobre-o-autor.json'))
ida, volta = [], []
for n, l in enumerate(L):
    pre = '' if l == 'pt' else '/' + l; a = atual[LOC[l]]; figs, ld = [], []
    for arq, t, c, alt in FOTOS:
        w, hh = Image.open(f'{RAIZ}/v1/{P}{arq}-960.jpg').size
        figs.append(f"<figure data-g='{W}{P}{arq}-1600.jpg'><img src='{W}{P}{arq}-960.jpg' width='{w}' height='{hh}' loading='lazy' alt='{e(alt[n])}'><figcaption><strong>{e(t[n])}</strong> <span>{e(c[n])}</span> <small>{CRED}</small></figcaption></figure>")
        ld.append({'@type': 'ImageObject', 'contentUrl': f'{W}{P}{arq}-1600.jpg', 'name': t[n], 'creditText': CRED, 'creator': {'@type': 'Person', 'name': 'Alberto Andrich'}})
    perfil = pre + '/aventureiros-e-exploradores/al-andrich'
    dados = {'@context': 'https://schema.org', '@type': 'ImageGallery', 'name': 'Alberto Andrich – ' + TITULO[n], 'description': RESUMO[n], 'inLanguage': 'pt-BR' if l == 'pt' else l,
      'about': {'@type': 'Place', 'name': 'Marrakech'}, 'publisher': {'@id': 'https://www.worldadventuresociety.org/#organization'}, 'image': ld}
    rte = ("<div data-rt-embed-type='true'><style>.lpg-fonte{display:none}</style><noscript><style>.lpg-fonte{display:block!important}</style></noscript>"
      f"<div class='lpg' data-nome='Alberto Andrich' data-perfil='{perfil}' data-retrato='{W}leves/6b089e8a75a8121ef389584e_pnt-card-alberto-andrich-960.webp' data-sobre='{e(SOBRE[l])}' data-licenca='{e(LICENCA[n])}' data-direitos='{e(DIREITOS[n])}'>"
      + ''.join(f'<p>{e(p)}</p>' for p in TEXTO[n]) + "<div class='lpg-fonte'>" + ''.join(figs) + "</div></div><script type='application/ld+json'>" + json.dumps(dados, ensure_ascii=False, separators=(',', ':')) + '</script>'
      f"<script src='{W}site/galeria-corpo-1.1.0.js' integrity='sha384-3LYjhnC01meRr53RxF9jaPL7zvFApoLEiLqs8GroEneIZRMpa4I5R9F2UaaHj7oG' crossorigin='anonymous'></script></div>")
    novo = {'nome-da-galeria': TITULO[n], 'descricao-rte': rte, 'descricao-html': RESUMO[n], 'tags': TAGS[n], 'guia-do-lugar': GUIA}
    if a['slug'] != SLUG: novo['slug'] = SLUG
    velho = {k: a.get(k) for k in novo}; base = {'id': ID, 'cmsLocaleId': LOC[l], 'slug': SLUG, 'lingua': l}
    ida.append({**base, 'antes_sha256': {k: h(v) for k, v in velho.items()}, 'fieldData': novo})
    volta.append({**base, 'antes_sha256': {k: h(v) for k, v in novo.items()}, 'fieldData': velho})
def grava(nome, d): json.dump(d, open(f'{AQUI}/{nome}', 'w'), ensure_ascii=False, indent=1)
grava('galeria-marrakech-1.json', {'colecao': COL, 'aviso': 'PREPARADA em 31/12/2026, nada gravado. Só com o texto aprovado pelo Alberto e as fotos de v1/galerias/marrakech/ respondendo 200. gravar.py em teste; confere_trava.py; gravar só com PODE GRAVAR. ATENÇÃO: gravar tira o item do rascunho.', 'itens': ida})
grava('desfaz-1-galeria-marrakech-textos.json', {'colecao': COL, 'aviso': 'Devolve os textos de antes. Rodar ANTES do desfaz-2, porque gravar.py tira do rascunho.', 'itens': volta})
grava('desfaz-2-galeria-marrakech-rascunho.json', {'colecao': COL, 'tirar_do_ar': [ID]})
for n, l in enumerate(L): print(l, 'palavras:', sum(len(p.split()) for p in TEXTO[n]))
