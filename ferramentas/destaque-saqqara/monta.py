"""Destaque do Plantão (Saqqara), guia de Saqqara e correção de Gizé (24/12/2026, chat 75). Passo a passo: APLICAR.md, nesta pasta.
  python3 -B ferramentas/destaque-saqqara/monta.py gerar          -> filas com marcadores __ID_...__, o item em v1/plantao/destaques-1.json, criar-itens.json, fotos.txt, consultas-fotos.txt
  python3 -B ferramentas/destaque-saqqara/monta.py ids ids.json   -> troca os marcadores pelos ids (para se faltar foto ou id)
  python3 -B ferramentas/destaque-saqqara/monta.py registros ids.json -> alerta, atlas e cópia do guia no gerador (igual ao lote 11)
Não grava no Webflow, não publica, não usa git. O texto-base do Destaque é o de conta2/plantao-destaques; aqui entram os links, o crédito e as correções."""
import copy, hashlib, html, json, os, re, sys
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..'); F = R + '/ferramentas/cms/fila/'
sys.path[:0] = [R + '/ferramentas/destinos/conta2/plantao-destaques', R + '/ferramentas/destinos/lote11', R + '/ferramentas/fotos-leves', A]
import commons, lote11, corrige_visto as V
from destaque_saqqara_khaemwaset import D as BASE
LG = ('pt', 'en', 'es', 'fr'); LOC = lote11.LOC; COL = lote11.COL
DATA_PUB = '2026-12-24'            # trocar pelo dia em que for ao ar e rodar "gerar" de novo
HORA_PUB = DATA_PUB + 'T12:00:00-03:00'
SLUG, PASTA = 'saqqara-khaemwaset', '/news-features'
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'; SITE = 'https://www.worldadventuresociety.org'
REVISOR = 'Alberto Andrich'
REVISOR_LD = ('pt',)               # línguas em que os dados estruturados dizem reviewedBy: só as que ele leu de fato. Ele viu a prévia em português.
ID_D, ID_G, ID_GIZE = '__ID_destaque__', '__ID_saqqara__', '6b2c4dae8539b8d1e1763fdd'
L = lambda pt, en, es, fr: dict(pt=pt, en=en, es=es, fr=fr)
pre = lambda l: '' if l == 'pt' else '/' + l
J = lambda p: json.load(open(p, encoding='utf8'))
def grava(p, d): json.dump(d, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('ok', os.path.relpath(p, R))
fr = lambda l, x: lote11.frances(x) if l == 'fr' else x

# --- fontes: endereços abertos um a um em 24/12/2026 (CONFERENCIA-LINKS.md)
v = [x[1] for x in BASE['verificacao']]; u = lambda t: next(x for x in v if t in x)
AP, HD, ES_, SA, LS = u('abcnews.com'), u('heritagedaily'), u('egyptianstreets'), u('newly-discovered-burial-shaft'), u('3-200-old-tomb')
YA = L(' (no Yahoo)', ' (on Yahoo)', ' (en Yahoo)', ' (sur Yahoo)'); AR = L(' (em árabe)', ' (in Arabic)', ' (en árabe)', ' (en arabe)'); X = L('', '', '', '')
FONTES = [('Ahram Online', L(', o anúncio', ', the announcement', ', el anuncio', ', l’annonce'), u('586390')), ('Ahram Online', L(', o príncipe e a rainha', ', the prince and the queen', ', el príncipe y la reina', ', le prince et la reine'), u('586449')),
 ('Associated Press', L(' (na ABC News)', ' (on ABC News)', ' (en ABC News)', ' (sur ABC News)'), AP), ('CBS News', X, u('cbsnews')), ('Youm7, 21/12', AR, u('7664005')), ('Youm7, 22/12', AR, u('7664824')),
 ('Scientific American', YA, SA), ('Live Science', YA, LS), ('Smithsonian Magazine', X, u('smithsonianmag')), ('Egyptian Streets', X, ES_), ('HeritageDaily', X, HD), ('The Past', X, u('the-past.com')),
 ('Bab Misr', AR, u('babmsr')), ('Archaeology Wiki', X, u('archaeology.wiki')), (L('Museu Britânico', 'British Museum', 'Museo Británico', 'British Museum'), X, u('britishmuseum')),
 ('Campbell Price', L(', revista Heritage (2022)', ', Heritage journal (2022)', ', revista Heritage (2022)', ', revue Heritage (2022)'), u('mdpi.com'))]

# --- correção: a AP atualizou a notícia (três sarcófagos na câmara e OUTRO sob a rampa). Os nomes dos veículos viram link.
k = lambda n, url: f'[[{n}|{url}]]'
TROCA = {'pt': [('A Associated Press cita ainda um sarcófago e “restos” em outro setor, sob a rampa. HeritageDaily e Egyptian Streets dizem que são humanos, sem indicar quem os identificou. Também não fica claro se é uma quarta peça ou uma das três.',
   f'A {k("Associated Press", AP)} cita ainda outro sarcófago e “restos” em outro setor, sob a rampa. {k("HeritageDaily", HD)} e {k("Egyptian Streets", ES_)} dizem que são humanos, sem indicar quem os identificou. O governo anunciou três sarcófagos, e não fica claro se esse é um quarto.')],
 'en': [('The Associated Press also mentions a sarcophagus and “remains” in another section, under the ramp. HeritageDaily and Egyptian Streets say they are human, without saying who identified them. Nor is it clear whether this is a fourth piece or one of the three.',
   f'The {k("Associated Press", AP)} also mentions another sarcophagus and “remains” in another section, under the ramp. {k("HeritageDaily", HD)} and {k("Egyptian Streets", ES_)} say they are human, without saying who identified them. The government announced three sarcophagi, and it is not clear whether this is a fourth.')],
 'es': [('Associated Press menciona además un sarcófago y “restos” en otro sector, bajo la rampa. HeritageDaily y Egyptian Streets dicen que son humanos, sin indicar quién los identificó. Tampoco queda claro si es una cuarta pieza o una de las tres.',
   f'{k("Associated Press", AP)} menciona además otro sarcófago y “restos” en otro sector, bajo la rampa. {k("HeritageDaily", HD)} y {k("Egyptian Streets", ES_)} dicen que son humanos, sin indicar quién los identificó. El Gobierno anunció tres sarcófagos, y no queda claro si este es un cuarto.')],
 'fr': [('L’Associated Press signale aussi un sarcophage et des « restes » dans un autre secteur, sous la rampe. HeritageDaily et Egyptian Streets les disent humains, sans préciser qui les a identifiés. On ne sait pas non plus s’il s’agit d’une quatrième pièce ou de l’une des trois.',
   f'L’{k("Associated Press", AP)} signale aussi un autre sarcophage et des « restes » dans un autre secteur, sous la rampe. {k("HeritageDaily", HD)} et {k("Egyptian Streets", ES_)} les disent humains, sans préciser qui les a identifiés. Le gouvernement a annoncé trois sarcophages, et on ne sait pas si celui-ci est un quatrième.')]}
# nome aprovado pelo Alberto em 24/12/2026, 20h53. Em cada língua, o nome que o site já dá ao Plantão (WAS Newswire, Fil WAS). O mesmo texto está em v1/plantao/plantao-1.0.24.js (T.dp)
NOME = L('Destaque do Plantão', 'Newswire Feature', 'Destacado del Plantão', 'À la une du Fil WAS')
VOLTA = L('Voltar ao Plantão WAS', 'Back to the WAS Newswire', 'Volver al Plantão WAS', 'Retour au Fil WAS')
CATS = ['terra', 'historia']       # filtros do Plantão em que o destaque continua no alto; o 1º dá a cor e o ícone
FOCO = '50% 45%'
GUIA = L('Saqqara: guia de viagem', 'Saqqara: travel guide', 'Saqqara: guía de viaje', 'Saqqarah : guide de voyage')
T = dict(revisado=L('Revisado por', 'Reviewed by', 'Revisado por', 'Relu par'), ia=L('Escrito com IA, com fontes citadas', 'Written with AI, with sources cited', 'Escrito con IA, con fuentes citadas', 'Écrit avec l’IA, sources citées'),
 tl=L('Linha do tempo', 'Timeline', 'Cronología', 'Chronologie'), antes=L('Antes de ir', 'Before you go', 'Antes de ir', 'Avant de partir'), leia=L('Leia também', 'Read also', 'Lee también', 'À lire aussi'),
 fontes=L('Fontes e créditos', 'Sources and credits', 'Fuentes y créditos', 'Sources et crédits'), cons=L('Fontes consultadas em 24 de dezembro de 2026.', 'Sources consulted on 24 December 2026.', 'Fuentes consultadas el 24 de diciembre de 2026.', 'Sources consultées le 24 décembre 2026.'),
 foto=L('Foto: ', 'Photo: ', 'Foto: ', 'Photo : '), via=L('via', 'via', 'vía', 'via'), plantao=L('Plantão WAS', 'WAS Newswire', 'Plantão WAS', 'Fil WAS'), trilha=L('Você está em', 'You are here', 'Está en', 'Vous êtes ici'))
MES = L('dezembro', 'December', 'diciembre', 'décembre')
def data(l): a, m, d = DATA_PUB.split('-'); assert m == '12', 'traduzir o mês'; return {'pt': f'{int(d)} de {MES[l]} de {a}', 'es': f'{int(d)} de {MES[l]} de {a}'}.get(l, f'{int(d)} {MES[l]} {a}')

def texto(s, l):
    s = html.escape(fr(l, s), quote=False)
    def lk(m):
        if m[2].startswith('http'): return f'<a href="{m[2]}" class="dw-link" target="_blank" rel="noopener">{m[1]}</a>'
        return f'<a href="{pre(l)}{m[2]}" class="dw-link">{m[1]}</a>'
    s = re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', lk, s); return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
P = lambda s, l, c='dw-p': f'<p class="{c}">{texto(s, l)}</p>'
foto = lambda i, t=1600: f'{W}leves-h/{commons.chave(i["arquivo"])}-{t}.webp'

def figura(i, l, capa=False, alta=False):
    a = html.escape(fr(l, i['alt'][l]), quote=True); g, m = foto(i), foto(i, 800)
    im = (f'<img src="{m}" width="800" height="2133" alt="{a}" class="dw-img" loading="lazy" decoding="async">' if alta else
          f'<img src="{g}" srcset="{m} 800w, {g} 1600w" sizes="(max-width:820px) 100vw, 820px" alt="{a}" class="dw-img" ' + ('fetchpriority="high" style="object-position:' + FOCO + '">' if capa else 'loading="lazy" decoding="async">'))
    cred = f'{T["foto"][l]}{i["autor"]}, {"CC0" if "CC0" in i["licenca"] else i["licenca"]}, {T["via"][l]} <a href="{i["pagina"]}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.'
    return f'<figure class="dw-fig{" rd-abertura" if capa else ""}" style="max-width:{300 if alta else 820}px;margin-left:auto;margin-right:auto">{im}<figcaption class="dw-cap">{texto(i["legenda"][l], l)} {fr(l, cred)}</figcaption></figure>'

def base():
    D = copy.deepcopy(BASE)
    for l in LG:
        for a, b in TROCA[l]:
            n = 0
            for s in D['secoes']:
                for i, p in enumerate(s['ps'][l]):
                    if a in p: s['ps'][l][i] = p.replace(a, b); n += 1
            assert n == 1, (l, a[:40])
        c = [i for i, x in enumerate(D['box']['itens'][l]) if 'Scientific American' in x]; assert len(c) == 1
        D['box']['itens'][l][c[0]] = D['box']['itens'][l][c[0]].replace('Scientific American', k('Scientific American', SA), 1)
        nome = 'Saqqarah' if l == 'fr' else 'Saqqara'; assert D['aviso'][l].count(nome) == 1
        D['aviso'][l] = D['aviso'][l].replace(nome, k(nome, '/destinations/saqqara'))
    D['leia_tambem'].insert(0, ('/destinations/saqqara', GUIA)); D['etiqueta'] = NOME; return D

def corpo_destaque(D, l):
    im = D['imagens']; h2 = lambda t: f'<h2 class="dw-h2">{texto(t, l)}</h2>'; n3 = L('3.200', '3,200', '3.200', '3\u00a0200')[l]
    o = ['<div data-rt-embed-type="true"><section id="inicio" class="dw-section"><div class="dw-wrap">', f'<nav aria-label="{T["trilha"][l]}"><p class="dw-small"><a href="{pre(l)}/news-now" class="dw-link">{T["plantao"][l]}</a> <span aria-hidden="true">›</span> {NOME[l]}</p></nav>', figura(im[0], l, capa=True),
         f'<div class="dw-kicker">{texto(D["etiqueta"][l] + " · " + D["assunto"][l], l)}</div>', P(D['linha_fina'][l], l, 'dw-lead'),
         f'<p class="dw-small">{data(l)} · {T["ia"][l]} · {T["revisado"][l]} {REVISOR}</p>'] + [P(p, l) for p in D['abertura'][l]]
    o.append('<div class="dw-stats" style="grid-template-columns:repeat(auto-fit,minmax(200px,1fr));max-width:820px;margin-left:auto;margin-right:auto">' + ''.join(f'<div class="dw-stat"><div class="dw-stat-n">{n3 if a == "3200" else fr(l, a)}</div><div class="dw-stat-t">{texto(b[l], l)}</div></div>' for a, b in D['numeros']) + '</div>')
    for s in D['secoes']:
        o.append(f'<div id="{s["id"]}" style="margin-top:44px">' + h2(s['h2'][l]) + '</div>')
        f = {'principe': (im[1], True), 'duvidas': (im[2], False)}.get(s['id'])
        if f: o.append(figura(f[0], l, alta=f[1]))
        o += [P(p, l) for p in s['ps'][l]]
    o.append(f'</div></section><section id="falta-confirmar" class="ds-sec-alt"><style>html[data-tema=claro] #falta-confirmar#falta-confirmar#falta-confirmar .ds-li{{color:#3f4752!important}}</style><div class="dw-wrap">{h2(D["box"]["h2"][l])}<ul class="ds-list">' + ''.join(f'<li class="ds-li">{texto(x, l)}</li>' for x in D['box']['itens'][l]) + '</ul></div></section>')
    o.append(f'<section id="linha-do-tempo" class="dw-section"><div class="dw-wrap">{h2(T["tl"][l])}<div class="dw-tl">' + ''.join(f'<div class="dw-tl-item"><div class="dw-tl-dot"></div><div class="dw-tl-y">{texto(a[l], l)}</div><div class="dw-tl-t">{texto(b[l], l)}</div></div>' for a, b, _ in D['linha_do_tempo']) + '</div></div></section>')
    o.append(f'<section id="creditos" class="ds-sec-alt"><div class="dw-wrap"><div class="ds-note" style="max-width:820px;margin-left:auto;margin-right:auto;box-sizing:border-box"><strong>{T["antes"][l]}.</strong> {texto(D["aviso"][l], l)}</div>{h2(T["leia"][l])}<ul class="ds-list">' + ''.join(f'<li class="ds-li"><a href="{pre(l)}{u_}" class="dw-link">{texto(n[l], l)}</a></li>' for u_, n in D['leia_tambem']) + f'</ul><div class="dw-btns" style="margin-bottom:44px"><a href="{pre(l)}/news-now" class="dw-btn">{VOLTA[l]}</a></div>')
    o.append(h2(T['fontes'][l]) + '<p class="dw-small">' + ' · '.join(f'<a href="{html.escape(e)}" class="dw-link" target="_blank" rel="noopener">{n[l] if isinstance(n, dict) else n}</a>{fr(l, x[l])}' for n, x, e in FONTES) + f'</p><p class="dw-small">{T["cons"][l]}</p></div></section>')
    url = f'{SITE}{pre(l)}{PASTA}/{SLUG}'; org = {'@type': 'Organization', 'name': 'World Adventure Society', 'url': SITE}; lang = 'pt-BR' if l == 'pt' else l
    pag = {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': D['seo_t'][l], 'inLanguage': lang}
    if l in REVISOR_LD: pag.update(reviewedBy={'@type': 'Person', 'name': REVISOR}, lastReviewed='2026-12-24')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'NewsArticle', '@id': url + '#article', 'headline': D['titulo'][l], 'description': D['seo_d'][l], 'image': [foto(im[0])], 'datePublished': HORA_PUB, 'dateModified': HORA_PUB, 'inLanguage': lang, 'articleSection': NOME[l],
         'author': org, 'publisher': org, 'mainEntityOfPage': {'@id': url + '#webpage'}, 'citation': [e for _, _, e in FONTES],
         'about': [{'@type': 'Person', 'name': 'Khâemouaset' if l == 'fr' else 'Khaemwaset', 'sameAs': 'https://en.wikipedia.org/wiki/Khaemweset'}],
         'contentLocation': {'@type': 'Place', 'name': D['coord']['rotulo'][l], 'geo': {'@type': 'GeoCoordinates', 'latitude': D['coord']['lat'], 'longitude': D['coord']['lon']}}},
        pag, {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'WAS', 'item': SITE + pre(l)}, {'@type': 'ListItem', 'position': 2, 'name': T['plantao'][l], 'item': f'{SITE}{pre(l)}/news-now'}, {'@type': 'ListItem', 'position': 3, 'name': D['titulo'][l]}]}]}
    return ''.join(o) + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script></div>'

def troca(c, ts):
    for t in ts: assert c.count(t['antes']) == 1, (c.count(t['antes']), t['antes'][:80]); c = c.replace(t['antes'], t['depois'])
    return c
def item(id_, l, slug, antes, ts, b, extra=None):
    return {'id': id_, 'cmsLocaleId': LOC[l], 'slug': slug, 'lingua': l, 'base': b, 'antes_sha256': hashlib.sha256(antes.encode()).hexdigest(), 'trocas': ts, 'fieldData': {'corpo': troca(antes, ts), **(extra or {})}}
AGORA = '2026-12-24T23:30:00.000Z'
MAR = 'Auguste Mariette'
def liga_mariette(c, l): return [{'antes': (x := re.search(r'[^<>]{0,40}' + MAR, c)[0]), 'depois': x.replace(MAR, f'<a href="{pre(l)}/explorers/auguste-mariette" class="dw-link">{MAR}</a>')}]

def guia():
    import importlib; build, _ = lote11.dados(); D = dict(importlib.import_module('e308').D); D['key'] = commons.chave(D['photo_file']); IC = lote11.icones()
    D['fr'] = {a: ([(x, lote11.frances(t)) for x, t in b] if a == 'src' else lote11.frances(b)) for a, b in D['fr'].items()}; D['legend'] = dict(D['legend'], fr=lote11.frances(D['legend']['fr']))
    img = lote11.W % D['key']; ic = {'fileId': IC[D['icon']][0], 'url': IC[D['icon']][1]}; out = {}
    GAL = L('Galeria', 'Gallery', 'Galería', 'Galerie')
    for l in LG:
        c = D[l]; assert len(c['seo_t']) <= 60 and len(c['seo_d']) <= 155, (l, len(c['seo_t']), len(c['seo_d']))
        fd = build.fielddata(D, l, None, ic); fd.pop('slug'); fd.pop('foto-principal'); b = build.corpo(D, l, img).replace(' Photo : ', ' Photo\u00a0: ')
        figs = ''
        for i in (BASE['imagens'][0], BASE['imagens'][2]):
            g, m = foto(i), foto(i, 800); cred = fr(l, f'{T["foto"][l]}{i["autor"]}, {"CC0" if "CC0" in i["licenca"] else i["licenca"]}, {T["via"][l]} <a href="{i["pagina"]}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.')
            figs += f'<figure class="ds-gal-fig"><img src="{g}" srcset="{m} 800w, {g} 1600w" sizes="(max-width:767px) 100vw, 1200px" alt="{html.escape(fr(l, i["alt"][l]), quote=True)}" class="ds-gal-img" loading="lazy" decoding="async"><figcaption class="dw-cap">{texto(i["legenda"][l], l)} {cred}</figcaption></figure>'
        cr = '<section id="creditos" class="ds-sec-alt">'; assert b.count(cr) == 1   # a história já é dw-section: a galeria continua nela, e os créditos ficam na cor alternada
        b = b.replace(cr, f'<section id="galeria" class="dw-section"><style>html[data-tema=claro] #galeria#galeria#galeria .dw-cap{{color:#545d68!important}}</style><div class="dw-wrap"><h2 class="dw-h2">{GAL[l]}</h2><div class="ds-gal">{figs}</div></div></section>' + cr)
        fd['corpo'] = b; fd['foto-de-compartilhamento-worker'] = img; assert 'PENDENTE' not in b and all(fd.values()); out[l] = fd
    return D, out

def plantao(D):
    """Põe (ou atualiza, no mesmo lugar) este destaque no arquivo que o alto do Plantão lê. Item novo entra em primeiro."""
    p = R + '/v1/plantao/destaques-1.json'; d = J(p) if os.path.exists(p) else {'destaques': []}; i = D['imagens'][0]
    novo = {'slug': SLUG, 'data': HORA_PUB, 'cats': CATS, 'foto': foto(i)[:-len('-1600.webp')], 'foco': FOCO, 'revisor': REVISOR,
        't': {l: {'assunto': D['assunto'][l], 'titulo': fr(l, D['titulo'][l]), 'resumo': fr(l, D['linha_fina'][l]), 'alt': fr(l, i['alt'][l]), 'credito': fr(l, f'{T["foto"][l]}{i["autor"]}, CC0, {T["via"][l]} Wikimedia Commons')} for l in LG}}
    x = [a for a, b in enumerate(d['destaques']) if b['slug'] == SLUG]
    if x: d['destaques'][x[0]] = {**{k_: v_ for k_, v_ in d['destaques'][x[0]].items() if k_ in ('topo', 'noAr')}, **novo}
    else: d['destaques'].insert(0, novo)
    grava(p, d)

def gerar():
    D = base(); itens = []; cd = {}
    for l in LG:
        cd[l] = corpo_destaque(D, l); im = foto(D['imagens'][0]); assert len(D['seo_t'][l]) <= 60 and len(D['seo_d'][l]) <= 155 and '—' not in cd[l]
        itens.append({'id': ID_D, 'cmsLocaleId': LOC[l], 'fieldData': {'name': D['titulo'][l], 'chapeu': fr(l, D['etiqueta'][l] + ' · ' + D['assunto'][l]), 'resumo': fr(l, D['linha_fina'][l]), 'titulo-seo': fr(l, D['seo_t'][l]), 'descricao-seo': fr(l, D['seo_d'][l]), 'corpo': cd[l],
            'revisado-por': f'{T["revisado"][l]} {REVISOR}', 'icone-do-worker': W + 'icones-cabecalho/piramide-1.svg', 'foto-do-worker': im, 'foto-de-compartilhamento-worker': im, 'publicado-em': HORA_PUB[:10] + 'T15:00:00.000Z', 'atualizado-em': HORA_PUB[:10] + 'T15:00:00.000Z'}})
    grava(F + 'destaque-saqqara-1.json', {'colecao': '__ID_colecao__', 'itens': itens})
    plantao(D); G, gd = guia(); grava(F + 'guia-saqqara-1.json', {'colecao': COL, 'itens': [{'id': ID_G, 'cmsLocaleId': LOC[l], 'fieldData': gd[l]} for l in LG]})
    # Gizé: parte do texto que está no Webflow (e214-pyramids-of-giza.json); junta o aviso do Reino Unido, que nunca foi gravado, o visto, a febre amarela e as fontes
    velho = J(F + 'e214-pyramids-of-giza.json')['itens']; UK = J(A + '/gize-reino-unido-trocas.json'); import importlib; src = dict; S = {x: t for x, t in importlib.import_module('e214').SRC}; gz = {}; its = []
    for it in velho:
        l = next(a for a, b in LOC.items() if b == it['cmsLocaleId']); c = it['fieldData']['corpo']
        par = next(p for p in re.findall(r'<p class="dw-p">(.*?)</p>', c[c.index('id="custos"'):]) if V.FEBRE[l][0] in p)
        novo = next(p for p in importlib.import_module('e214').D[l]['cost'] if V.NOVO[l] in p); assert V.FEBRE[l][1] in novo
        cita = lambda e: f'<p class="dw-small"><a href="{e}" class="dw-link" target="_blank" rel="noopener">{fr(l, S[e][l])}</a></p>'
        wiki = '<p class="dw-small"><a href="https://en.wikipedia.org/wiki/Visa_policy_of_Egypt"'
        novas = [e for e in S if any(z in e for z in ('eVisa/FAQ', 'exteriores.gob.es', 'entree-sejour', 'visasnews')) and e not in c]; assert len(novas) == 4, novas
        ts = [{'antes': UK[l]['antes'], 'depois': fr(l, UK[l]['depois'])}, {'antes': par, 'depois': fr(l, novo)}, {'antes': wiki, 'depois': ''.join(map(cita, novas)) + wiki}, {'antes': '"dateModified":"2026-12-23"', 'depois': '"dateModified":"2026-12-24"'}]
        x = item(ID_GIZE, l, 'pyramids-of-giza', c, ts, 'e214-pyramids-of-giza.json', {'atualizado-em': AGORA}); its.append(x); gz[l] = x['fieldData']['corpo']
    grava(F + 'e214-gize-reino-unido-1.json', {'colecao': COL, 'itens': its})
    # ligações: só com a página de destino no Webflow
    its = []
    import e308
    for l in LG:
        r = e308._REP[l]; ts = [{'antes': fr(l, r['sem']), 'depois': fr(l, r['com']).replace(r['link'], f'<a href="{pre(l)}{PASTA}/{SLUG}" class="dw-link">{r["link"]}</a>', 1)}]
        its.append(item(ID_G, l, 'saqqara', gd[l]['corpo'], ts, 'guia-saqqara-1.json'))
        a = re.search(r'<p class="dw-card-p">Saqqarah? ', gz[l])[0]; n = a[len('<p class="dw-card-p">'):-1]
        its.append(item(ID_GIZE, l, 'pyramids-of-giza', gz[l], [{'antes': a, 'depois': f'<p class="dw-card-p"><a href="{pre(l)}/destinations/saqqara" class="dw-link">{n}</a> '}], 'e214-gize-reino-unido-1.json'))
    grava(F + 'saqqara-liga-guias-2.json', {'colecao': COL, 'itens': its}); g2 = {i['lingua']: i['fieldData']['corpo'] for i in its if i['id'] == ID_G}
    grava(F + 'saqqara-liga-mariette-destaque-3.json', {'colecao': '__ID_colecao__', 'itens': [item(ID_D, l, SLUG, cd[l], liga_mariette(cd[l], l), 'destaque-saqqara-1.json') for l in LG]})
    grava(F + 'saqqara-liga-mariette-guia-3.json', {'colecao': COL, 'itens': [item(ID_G, l, 'saqqara', g2[l], liga_mariette(g2[l], l), 'saqqara-liga-guias-2.json') for l in LG]})
    cat = [dict(i) for i in J(F + 'destinos-peruacu-lund-categorias.json')['itens'] if J(R + '/ferramentas/guias/categorias-ids.json')[i['id']] == 'patrimonio-mundial']; assert len(cat) == 4
    for i in cat: g = i['fieldData']['guias'] + [ID_G]; l = next(a for a, b in LOC.items() if b == i['cmsLocaleId']); i['fieldData'] = {'guias': g, 'contagem': f'{len(g)} {lote11.PAL[l]}'}
    grava(F + 'guia-saqqara-2-categoria.json', {'colecao': lote11.COLCAT, 'itens': cat})
    novo = lambda n, s: {'allCmsLocales': True, 'isDraft': True, 'fieldData': {'name': n, 'slug': s}}
    grava(A + '/criar-itens.json', {'destaque': {'collection_id': '<COL_D>', 'request': {'items': [novo(D['titulo']['pt'], SLUG)]}}, 'guia': {'collection_id': COL, 'request': {'items': [novo(G['pt']['name'], 'saqqara')]}}})
    grava(A + '/ids-vazio.json', {'colecao': '', 'destaque': '', 'saqqara': ''})
    fs = [i['arquivo'] for i in D['imagens']] + [G['photo_file']]
    open(A + '/fotos.txt', 'w').write('\n'.join(fs) + '\n'); open(A + '/consultas-fotos.txt', 'w').write('\n'.join('intitle:"' + re.sub(r'\.[A-Za-z]+$', '', f) + '"' for f in fs) + '\n')
    for f in fs: print('foto', commons.chave(f), 'JÁ EXISTE' if os.path.exists(f'{R}/v1/leves-h/{commons.chave(f)}-1600.webp') else 'falta')

FILAS = ['destaque-saqqara-1', 'guia-saqqara-1', 'guia-saqqara-2-categoria', 'saqqara-liga-guias-2', 'saqqara-liga-mariette-destaque-3', 'saqqara-liga-mariette-guia-3']
def ids(arq):
    d = J(arq); assert set(d) == {'colecao', 'destaque', 'saqqara'}; assert all(re.fullmatch('[0-9a-f]{24}', x) for x in d.values()) and len(set(d.values())) == 3, 'id vazio, errado ou repetido'
    for f in open(A + '/fotos.txt').read().split('\n'):
        for t in ('800', '1600'): assert not f or os.path.exists(f'{R}/v1/leves-h/{commons.chave(f)}-{t}.webp'), 'falta a foto: ' + f
    for n in FILAS:
        s = open(F + n + '.json', encoding='utf8').read()
        for a, b in d.items(): s = s.replace(f'__ID_{a}__', b)
        assert '__ID_' not in s; json.loads(s); open(F + n + '.json', 'w', encoding='utf8').write(s); print('fila pronta', n)
def registros(arq):
    import importlib; D = dict(importlib.import_module('e308').D); D['key'] = commons.chave(D['photo_file']); lote11.registros({'saqqara': J(arq)['saqqara']}, {308: D})
if __name__ == '__main__':
    c = sys.argv[1:]; gerar() if c == ['gerar'] else ids(c[1]) if c[:1] == ['ids'] and len(c) == 2 else registros(c[1]) if c[:1] == ['registros'] and len(c) == 2 else print(__doc__)
