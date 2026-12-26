"""Monta PERFIL-<L>.md, CAMPOS.json e os mapas do perfil de Leonardo Papini. python3 -B montar.py [pt en es fr]. Nada é enviado ao Webflow."""
import importlib, json, os, re, sys
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, os.path.join(AQ, '..', 'exploradores')]
from fontes_l import F
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
CDN = 'https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
PRE = {'pt': '', 'en': '/en', 'es': '/es', 'fr': '/fr'}; HL = {'pt': 'pt-BR', 'en': 'en', 'es': 'es', 'fr': 'fr'}
SITE = 'https://www.worldadventuresociety.org'; SLUG = 'leonardo-papini'; ITEM = '6b30335b3453bf532c4c3e2b'  # criado em 26/12/2026
GELO = '6b086b18632266b42ef2de38_rp-gelo'
FRASE = False  # a frase dele em destaque só entra depois do sim do Léo; CAMPOS-COM-FRASE.json já sai com ela
def inl(s, pre):
    s = s.replace('&', '&amp;').replace("'", '&#39;')
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s); s = re.sub(r'\*(.+?)\*', r'<em>\1</em>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://.+?)\)', lambda m: f"<a class='dw-link' href='{m[2]}' target='_blank' rel='noopener'>{m[1]}</a>", s)
    return re.sub(r'\[([^\]]+)\]\((/.+?)\)', lambda m: f"<a class='dw-link' href='{pre}{m[2]}'>{m[1]}</a>", s)
# O criador de links (xclinks2) pula o parágrafo inteiro que tem data-xc; marcar só o <em> não adianta. Evita link para o lugar dentro do título do livro ou da mostra.
def sem_auto(s): return " data-xc='0'" if re.search(r'\*[^*]*Passagem Noroeste[^*]*\*', s) else ''
def at(s): return s.replace('&', '&amp;').replace("'", '&#39;').replace('"', '&quot;')
def img(b, w, alt, cls, ext='jpg'): return f"<img src='{W}leves/{b}-{w}.webp' data-orig='{CDN}{b}.{ext}' onerror='this.onerror=null;this.src=this.dataset.orig' loading='lazy' alt='{at(alt)}' class='{cls}'>"
def corpo(T):
    L = T['lang']; pre = PRE[L]; i = lambda s: inl(s, pre); n = [0]
    def sec(id, h, miolo):
        n[0] += 1; c = 'dw-alt' if n[0] % 2 else 'dw-section'
        return f"<div class='{c}' id='{id}'><div class='dw-wrap'><h2 class='dw-h2'>{i(h)}</h2>{miolo}</div></div>"
    fig = lambda d: f"<figure class='dw-fig'>{img(d['img'], 1600, d['alt'], 'dw-img')}<figcaption class='dw-cap'>{i(d['cap'])}</figcaption></figure>"
    P = lambda ps: ''.join(fig(p) if isinstance(p, dict) else f"<p class='dw-p'{sem_auto(p)}>{i(p)}</p>" for p in ps)
    o = [f"<div data-rt-embed-type='true'><p class='av2-sub' data-subtitulo='1'>{i(T['sub'])}</p><style>.lp-abre img{{aspect-ratio:4/5;object-fit:cover;object-position:80% 50%;max-width:460px;width:100%}}#av2 .w-richtext #mundo .dw-fig-map,#av2 .w-richtext #mundo .dw-fig-map img{{max-width:1360px;width:100%}}</style>"]
    o.append(f"<div class='dw-section' id='inicio'><div class='dw-wrap'><div class='dw-kicker'>{i(T['kicker'])}</div><p class='dw-lead'>{i(T['lead'])}</p><div class='dw-grid2'><figure class='dw-fig lp-abre'>{img(GELO, 1600, T['abre_alt'], 'dw-img', 'webp')}<figcaption class='dw-cap'>{i(T['abre_cap'])}</figcaption></figure><div class='dw-facts'>" + ''.join(f"<div class='dw-fact-l'>{i(a)}</div><div class='dw-fact-v'>{i(b)}</div>" for a, b in T['fatos']) + "</div></div><div class='dw-nav'>" + ''.join(f"<a href='#{a}' class='dw-nav-a'>{i(b)}</a>" for a, b in T['nav']) + "</div></div></div>")
    for s in T['secoes']:
        m = P(s['p'])
        if s.get('q') and FRASE: m += f"<blockquote class='dw-quote'>“{i(s['q'][0])}”<div class='dw-quote-src'>{i(s['q'][1])}</div></blockquote>" if L in ('pt', 'en', 'es') else f"<blockquote class='dw-quote'>« {i(s['q'][0])} »<div class='dw-quote-src'>{i(s['q'][1])}</div></blockquote>"
        if s.get('aviso'): m += f"<p class='dw-small'>{i(s['aviso'])}</p>"
        o.append(sec(s['id'], s['h'], m))
    cards = ''.join(f"<a href='{pre}{u}' class='ds-card ds-card-link'>{img(b, 960, alt, 'ds-card-img')}<div class='ds-card-body'><div class='ds-meta'>{i(me)}</div><h3 class='dw-card-h'>{i(h)}</h3><p class='dw-card-p'>{i(p)}</p><div class='ds-more'>{i(mo)}</div></div></a>" for u, b, alt, me, h, p, mo in T['cards'])
    o.append(sec('na-was', T['was']['h'], P(T['was']['p']) + f"<div class='dw-cards'>{cards}</div>"))
    M = T['mapa']; o.append(sec('mundo', M['h'], P([M['p']]) + f"<figure class='dw-fig-map'><img src='{W}exploradores/mapas/{SLUG}-mapa-{L}.svg' loading='lazy' alt='{at(M['alt'])}' class='dw-img'><figcaption class='dw-cap'>{i(M['cap'])}</figcaption></figure>"))
    o.append(sec('linha-do-tempo', T['tl']['h'], "<div class='dw-tl'>" + ''.join(f"<div class='dw-tl-item'><div class='dw-tl-dot'></div><div class='dw-tl-y'>{y}</div><div class='dw-tl-t'{sem_auto(t)}>{i(t)}</div></div>" for y, t in T['tl']['i']) + '</div>'))
    C = T['cred']; fl = '; '.join(f"<a href='{u}' class='dw-link' target='_blank' rel='noopener'>{at(r)}</a>" for u, r in T.get('fontes', F))
    o.append(sec('creditos', C['h'], f"<p class='dw-small'>{i(C['fotos'])}</p><p class='dw-small'><strong>{C['fontes_l']}</strong> {fl}; {i(C['acervo'])}.</p><p class='dw-small'>{i(C['nota'])}</p>"))
    o.append("<script type='application/ld+json'>" + json.dumps(ld(T), ensure_ascii=False) + '</script></div>')
    return ''.join(o)
def ld(T):
    L = T['lang']
    return {'@context': 'https://schema.org', '@type': 'ProfilePage', 'inLanguage': HL[L], 'url': f"{SITE}{PRE[L]}/aventureiros-e-exploradores/{SLUG}", 'name': T['titulo_ld'], 'description': T['descricao'],
      'publisher': {'@type': 'Organization', 'name': 'World Adventure Society (WAS)', 'url': SITE + '/'},
      'mainEntity': {'@type': 'Person', 'name': 'Leonardo Papini', 'alternateName': 'Léo Papini', 'jobTitle': T['oficio_ld'], 'description': T['resumo'],
        'knowsAbout': ['Expedition photography', 'Ocean sailing', 'Northwest Passage', 'Arctic', 'Antarctica', 'Drone photography'],
        'affiliation': {'@type': 'Organization', 'name': 'World Adventure Society (WAS)'}}}
def md(T):
    o = [f"# {T['nome']}", f"*{T['sub']}*", f"**{T['kicker']}**", T['lead'], f"> Imagem de abertura (não é foto dele; sai quando ele mandar o retrato): {T['abre_cap']}", '\n'.join(f'- **{a}:** {b}' for a, b in T['fatos'])]
    for s in T['secoes']:
        o += [f"## {s['h']}"] + [f"> Foto: {p['cap']}" if isinstance(p, dict) else p for p in s['p']]
        if s.get('q') and FRASE: o.append(f"> “{s['q'][0]}”\n>\n> {s['q'][1]}")
        if s.get('aviso'): o.append(s['aviso'])
    o += [f"## {T['was']['h']}"] + T['was']['p'] + ['\n'.join(f"- **{c[4]}** ({c[3]}): {c[5]} [{c[6]}]({PRE[T['lang']]}{c[0]})" for c in T['cards'])]
    o += [f"## {T['mapa']['h']}", T['mapa']['p'], T['mapa']['cap'], f"## {T['tl']['h']}", '\n'.join(f'- **{y}:** {t}' for y, t in T['tl']['i'])]
    C = T['cred']; o += [f"## {C['h']}", C['fotos'], f"**{C['fontes_l']}** " + '; '.join(f'[{r}]({u})' for u, r in T.get('fontes', F)) + f"; {C['acervo']}.", C['nota']]
    return '\n\n'.join(o) + '\n'
def mapa(T):
    import mapa as mp
    g = json.load(open(os.path.join(AQ, 'mapas', 'rota-2022.json')))
    n = T['mapa']['pts']
    P = [(-38.5, -13.0, 'l'), (-79.5, 9.0, 'rd'), (-155.1, 19.7, 'r'), (-166.5, 53.9, 'rd'), (-165.4, 64.5, 'r'), (-101.4, 68.7, 'cd'), (-51.7, 64.2, 'rd'), (-28.6, 38.5, 'l')]
    s = mp.svg(dict(proj='merc', bbox=(-185, -5, -24, 78), W=1360, rotas=[g], pts=[(a, b, n[k], c) for k, (a, b, c) in enumerate(P)], titulo=T['mapa']['alt'].replace('"', '')))
    open(os.path.join(AQ, 'mapas', f"{SLUG}-mapa-{T['lang']}.svg"), 'w').write(s)
FOTO = {'fileId': '6b086b18632266b42ef2de38', 'url': CDN + GELO + '.webp'}
ICO = {'fileId': '6b0c6a4b67f0b8c243a7eedd', 'url': 'https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6a4b67f0b8c243a7eedd_6b0c68bd77d6d4459f508167_perereca-camera.svg', 'alt': None}
def campos(T):
    return {'name': T['nome'], 'slug': SLUG, 'publicar': True, 'tem-definicao-de-aventura': False,
      **{f'foto-{k}-carregada': False for k in range(1, 11)},
      'foto': dict(FOTO, alt=T['abre_alt']), 'icone-do-cabecalho': ICO,
      'elementos': ['64deae254b5dc28b3180446b', '64deae254b5dc28b3180446a'],
      'especialidades': ['64deae254b5dc28b3180428e', '64deae264b5dc28b31804664', '64deae264b5dc28b3180455a'],  # pelos perfis que as usam: fotografia, regiões polares, vela (conferir os nomes no CMS)
      'resumo': T['resumo'], 'titulo-seo': T['titulo_seo'], 'descricao-seo': T['descricao'], 'corpo': corpo(T)}
if __name__ == '__main__':
    ls = sys.argv[1:] or ['pt', 'en', 'es', 'fr']; itens = []; com = []
    for L in ls:
        T = importlib.import_module('texto_' + L).T
        open(os.path.join(AQ, f'PERFIL-{L.upper()}.md'), 'w').write(md(T)); mapa(T); f = campos(T)
        FRASE = True; com.append({'id': ITEM, 'lingua': L, 'slug': SLUG, 'cmsLocaleId': LOC[L], 'fieldData': campos(T)}); FRASE = False
        itens.append({'id': ITEM, 'lingua': L, 'slug': SLUG, 'cmsLocaleId': LOC[L], 'fieldData': f})
        print(L, 'corpo', len(f['corpo']), 'título', len(f['titulo-seo']), 'descrição', len(f['descricao-seo']), 'resumo', len(f['resumo']))
    if len(ls) == 4: saida = {'_como_criar': ['1. Copiar mapas/*.svg para v1/exploradores/mapas/ e esperar o Worker.',
      '2. MCP create_collection_items na coleção, isDraft true, cmsLocaleIds com as 4 línguas de uma vez, fieldData só com name e slug (chave criar). NUNCA criar língua por POST com id.',
      '0. O ITEM JÁ EXISTE (6b30335b3453bf532c4c3e2b, 26/12/2026): não criar de novo. Correções vão por fila com trocas (fila_correcao.py).',
      '3. Copiar este arquivo para ferramentas/cms/fila/perfil-leonardo-papini.json.',
      '4. gravar.py modo teste e depois gravar. A gravação TIRA do rascunho: a próxima publicação do site leva a página.',
      '5. Conferir os ids de especialidades pelo nome antes de gravar (deduzidos dos outros perfis: 28e fotografia, 664 regiões polares, 55a vela; o repositório só tem os ids). Se algum nome não bater, tirar.',
      '6. Este arquivo vai SEM a frase em destaque. Depois do sim do Léo: CAMPOS-COM-FRASE.json, igual em todo o resto.'],
      'colecao': '64deae254b5dc28b3180428d', 'criar': {'isDraft': True, 'cmsLocaleIds': list(LOC.values()), 'fieldData': {'name': 'Leonardo Papini', 'slug': SLUG}}, 'itens': itens}
    if len(ls) == 4:
        json.dump(saida, open(os.path.join(AQ, 'CAMPOS.json'), 'w'), ensure_ascii=False, indent=1)
        json.dump(dict(saida, itens=com), open(os.path.join(AQ, 'CAMPOS-COM-FRASE.json'), 'w'), ensure_ascii=False, indent=1)
