"""Os 30 parques num lote só (01/01/2027): 15 do Brasil e 15 dos EUA. Junta os lotes BR1, EUA1, BR2, EUA2, EUA3 e BR3. Passo a passo: MONTAGEM-30.md.
  X = python3 -B ferramentas/destinos/parques-30-2027-01/gerar.py
  X gerar            -> <slug>.json de cada guia, categorias.json (com marcador no lugar do id), criar-itens.json (só quem ainda não tem id), lista-commons.txt e consultas-commons.txt (só as fotos que faltam em v1/leves-h), entradas.txt
  X conferir         -> valida os JSON desta pasta (não escreve nada)
  X fotos RESULTADOS -> confere autor, licença e medidas com o resultado do "Buscar Commons"
  X juntar RESPOSTA  -> lê a resposta do create_collection_items (arquivo JSON) e põe os ids novos em ids.json
  X ids              -> com ids.json completo, grava em ferramentas/cms/fila/ as filas -1 a -6 (5 guias cada) e a das categorias, e faz os registros (alerta, atlas, cópia no gerador)
  X filas            -> o mesmo, mas dentro de filas/, sem mexer em mais nada
  X categorias COPIA -> confere a fila das categorias com a cópia que o "CMS gravar" (teste) guardou
Não grava no Webflow e não faz commit."""
import gzip, html, importlib, json, os, re, shutil, subprocess, sys
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); G = R + '/backup-webflow/destinos-europa-2026-12-20/gerador'; F = R + '/ferramentas/cms/fila'; NOME = 'destinos-parques-30-2027-01'
sys.path[:0] = [R + '/ferramentas/destinos/lote11', R + '/ferramentas/destinos/peruacu-lund', R + '/ferramentas/fotos-leves', G]
from lote11 import COL, COLCAT, L, LOC, W, ORDEM, PAL, M, J, grava, frances, icones
import comum                                   # peruacu-lund: reserva(), o desenho neutro no lugar do mapa
comum.RESERVA_ALT = dict(comum.RESERVA_ALT, es='Dibujo de un globo terráqueo, en lugar del mapa interactivo')   # 29/12, trocas da Conta 2 H: só nestes três guias
sys.path.insert(0, A)
# ===== ÍCONE: o único lugar. Trocar PERGUNTAR pela resposta do Alberto: parque-nacional, vulcao, mergulho, caverna ou expedicao =====
ICONE = 'parque-nacional'
ICONE_DIFERENTE = {}   # só se ele quiser outro em algum guia. Ex.: {'crater-lake-national-park': 'vulcao'}
# =====
MOD = {   # categorias: campo "ordem" (ferramentas/guias/categorias.py)
 'serra-da-bocaina-national-park': [1, 2, 9, 10, 11],
 'restinga-de-jurubatiba-national-park': [1, 5, 8],
 'ubajara-national-park': [1, 6, 9, 11],
 'brasilia-national-park': [1, 9],
 'campos-gerais-national-park': [1, 9, 11],
 'acadia-national-park': [1, 2, 5, 9],
 'joshua-tree-national-park': [1, 7, 9],
 'mount-rainier-national-park': [1, 2, 3, 9],
 'redwood-national-and-state-parks': [1, 5, 8, 9, 12],
 'crater-lake-national-park': [1, 3, 9],
 'sao-joaquim-national-park': [1, 2, 7, 9],
 'monte-pascoal-national-park': [1, 2, 5, 9, 10, 12],
 'serra-geral-national-park': [1, 7, 8, 9, 11],
 'sete-cidades-national-park': [1, 8, 9, 11],
 'superagui-national-park': [1, 5, 8, 9, 12],
 'ocmulgee-mounds-national-park': [1, 9, 10],
 'chiricahua-national-park': [1, 2, 7, 9],
 'glacier-bay-national-park': [1, 4, 5, 8, 12],
 'haleakala-national-park': [1, 2, 3, 9],
 'capitol-reef-national-park': [1, 7, 9],
 'shenandoah-national-park': [1, 2, 9, 11],
 'badlands-national-park': [1, 7, 8, 9],
 'saguaro-national-park': [1, 7, 9],
 'katmai-national-park': [1, 3, 8],
 'kenai-fjords-national-park': [1, 5, 8],
 'serra-da-bodoquena-national-park': [1, 6, 9, 11],
 'catimbau-national-park': [1, 7, 9, 10],
 'chapada-das-mesas-national-park': [1, 7, 11],
 'lagoa-do-peixe-national-park': [1, 5, 8],
 'serra-de-itabaiana-national-park': [1, 9, 11],
 }
GRUPO = 5   # guias por fila: 20 textos, o tamanho dos lotes que já deram certo no "CMS gravar"
CAMPOS = {'name', 'resumo', 'titulo-seo', 'descricao-seo', 'icone-do-cabecalho', 'categorias', 'continente', 'publicado-em', 'atualizado-em', 'corpo', 'foto-de-compartilhamento-worker'}

def dados():
    import build, commons
    build._tem800 = lambda u: u.endswith('-1600.webp')   # as fotos ainda vão ser feitas pelo workflow, em 800 e 1600
    b = build.L['es']                                     # textos fixos em "tú"
    for a, n in (('Toque el mapa', 'Toca el mapa'), ('Explore el Mapa', 'Explora el Mapa'), ('Conozca a', 'Conoce a'), ('confírmelos', 'confírmalos'), ('Si encuentra algo desactualizado, escriba', 'Si encuentras algo desactualizado, escribe')):
        for k in [k for k in b if isinstance(b[k], str) and a in b[k]]: b[k] = b[k].replace(a, n)
        assert any(n in v for v in b.values() if isinstance(v, str)), n
    for k in ('mapcap', 'cred_p', 'cred_s'): build.L['fr'][k] = frances(build.L['fr'][k])
    ge = build.G['es']                                    # modo alerta: os textos fixos em espanhol também em "tú", e o francês com o espaço certo
    ge['more'] = ge['more'].replace('Conozca', 'Conoce')
    for a, n in (('consulte el aviso de viaje de su país', 'consulta el aviso de viaje de tu país'), ('Si encuentra algo desactualizado, escriba', 'Si encuentras algo desactualizado, escribe')):
        assert a in ge['cred_p'] or n in ge['cred_p'], a; ge['cred_p'] = ge['cred_p'].replace(a, n)
    build.G['fr'] = {k: frances(v) for k, v in build.G['fr'].items()}
    out = {}
    for m in MOD:
        D = dict(importlib.import_module(m).D); D['icon'] = ICONE_DIFERENTE.get(m) or os.environ.get('ICONE_ENSAIO') or ICONE; assert D['key'] == 'PENDENTE'; D['key'] = commons.chave(D['photo_file'])
        D['fr'] = {k: ([(u, frances(t)) for u, t in v] if k == 'src' else frances(v)) for k, v in D['fr'].items()}
        if 'legend' in D: D['legend'] = dict(D['legend'], fr=frances(D['legend']['fr']))
        D['xl'] = dict(D['xl'], fr=[(frances(t), u) for t, u in D['xl']['fr']]); out[m] = D
    return build, out

def licenca(t, l):
    """(nome na língua, endereço do texto). Aceita CC BY e CC BY-SA 2.0 a 4.0, a versão IGO (agências como a ESA) e domínio público (27/12/2026)."""
    if t in ('PD', 'Public domain'): import base as B; return B.DP[l], ''
    m = re.fullmatch(r'CC (BY|BY-SA) ([234]\.\d)( IGO)?', t); assert m, ('licença não aceita', t)
    return t, f"https://creativecommons.org/licenses/{m[1].lower()}/{m[2]}/{'igo/' if m[3] else ''}"

def galeria(D, l, corpo):
    """Galeria antes de Fontes e créditos, com o código de ferramentas/fotos-guias/galeria.py. A legenda é própria, diferente do alt."""
    sys.path.insert(0, R + '/ferramentas/fotos-guias'); import galeria as GA, base as B; sys.path.pop(0); fs = []
    if not D['galeria']: return corpo   # ainda sem foto livre provada além da capa
    GA.NOTA['es'] = GA.NOTA['es'].replace('Abra la foto', 'Abre la foto')
    for z in D['galeria']:
        fs.append(dict(chave=z.get('chave') or B.chave(z['arquivo']), fp=B.pagina(z['arquivo']), autor=z['autor'], lic={x: licenca(z['lic'], x)[0] for x in L}, lic_url=licenca(z['lic'], 'pt')[1],
                       w=1600, h=round(z['h'] * 1600 / z['w']), w800=800, fx=z['foco'][0], fy=z['foco'][1], alt={x: frances(z['alt'][x]) if x == 'fr' else z['alt'][x] for x in L}))
    novo, erro = GA.poe(corpo, fs, l, '00'); assert not erro, (D['slug'], l, erro)
    for z, f in zip(D['galeria'], fs):
        a = f'<figcaption class="dw-cap">{GA.e(f["alt"][l])}. '; c = frances(z['cap'][l]) if l == 'fr' else z['cap'][l]; assert novo.count(a) == 1, a
        novo = novo.replace(a, f'<figcaption class="dw-cap">{GA.e(c)} ')
    return novo

TIT = {'regras': ('Regras de visita', 'Visitor rules', 'Reglas de visita', 'Règles de visite'),
       'levar': ('O que levar', 'What to bring', 'Qué llevar', 'Quoi emporter'),
       'povos': ('Gente e povos do lugar', 'People of the place', 'Gente y pueblos del lugar', 'Habitants et peuples du lieu'),
       'exploradores': ('Exploradores e cientistas ligados ao lugar', 'Explorers and scientists linked to the place', 'Exploradores y científicos ligados al lugar', 'Explorateurs et scientifiques liés au lieu'),
       'por-perto': ('Por perto e parecidos', 'Nearby and similar places', 'Cerca y parecidos', 'À proximité et lieux semblables'),
       'perguntas': ('Perguntas frequentes', 'Frequently asked questions', 'Preguntas frecuentes', 'Questions fréquentes')}
MENU = {'regras': ('Regras', 'Rules', 'Reglas', 'Règles'), 'levar': ('O que levar', 'What to bring', 'Qué llevar', 'Quoi emporter'), 'povos': ('Povos', 'People', 'Pueblos', 'Peuples'),
        'exploradores': ('Exploradores', 'Explorers', 'Exploradores', 'Explorateurs'), 'por-perto': ('Por perto', 'Nearby', 'Cerca', 'À proximité'), 'perguntas': ('Perguntas', 'FAQ', 'Preguntas', 'Questions')}
ANTES = {'regras': 'seguranca', 'levar': 'natureza', 'povos': 'historia', 'exploradores': 'creditos', 'por-perto': 'creditos', 'perguntas': 'creditos'}
VER = {'pt': 'Conheça ›', 'en': 'Read more ›', 'es': 'Conoce más ›', 'fr': 'Découvrir ›'}

def extras(build, D, l, c):
    """Seis seções a mais, com as classes que já existem no site: regras, o que levar, povos, exploradores (com link), por perto e perguntas (também como FAQPage nos dados estruturados)."""
    t = D[l]; i = L.index(l); li = lambda xs: '<ul class="ds-list">' + ''.join(build.LI(x) for x in xs) + '</ul>'
    cards = lambda xs: '<div class="dw-cards">' + ''.join(build.cardlink(*x, VER[l]) for x in xs) + '</div>'
    corpo_ = {'regras': build.P(t['rules_p']) + li(t['rules']), 'levar': li(t['pack']), 'povos': ''.join(build.P(x) for x in t['people']), 'exploradores': build.P(t['exp_p']) + cards(t['exp']),
              'por-perto': build.P(t['near_p']) + cards(t['near']), 'perguntas': '<div class="dw-cards">' + ''.join(build.card('', q, r) for q, r in t['faq']) + '</div>'}
    for k, a in ANTES.items():
        alvo = f'<section id="{a}" class="'; assert c.count(alvo) == 1, a
        c = c.replace(alvo, f'<section id="{k}" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{TIT[k][i]}</h2>{corpo_[k]}</div></section>' + alvo)
    ids = re.findall(r'<section id="([^"]+)"', c); nav = re.search(r'<div class="dw-nav">(.*?)</div>', c); tem = dict(re.findall(r'<a href="#([^"]+)" class="dw-nav-a">([^<]+)</a>', nav[1])); tem.update({k: v[i] for k, v in MENU.items()})
    c = c.replace(nav[0], '<div class="dw-nav">' + ''.join(f'<a href="#{x}" class="dw-nav-a">{tem[x]}</a>' for x in ids if x in tem) + '</div>')
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', c, re.S); d = json.loads(m[1]); sem = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x))
    d['@graph'].append({'@type': 'FAQPage', 'inLanguage': build.L[l]['lang'], 'mainEntity': [{'@type': 'Question', 'name': sem(q), 'acceptedAnswer': {'@type': 'Answer', 'text': sem(r)}} for q, r in t['faq']]})
    return c.replace(m[1], json.dumps(d, ensure_ascii=False, separators=(',', ':')))

def fundos(c):
    """Os fundos das seções alternam na página inteira, começando pelo claro (dw-section)."""
    n = iter(range(99)); return re.sub(r'(<section id="[^"]+" class=")(?:dw-section|ds-sec-alt)"', lambda m: m[1] + ('ds-sec-alt"' if next(n) % 2 else 'dw-section"'), c)

def corpo(build, D, l, img):
    """modo='guerra' (alerta): build.corpo_guerra, sem Quando ir, Como chegar, Custos e Segurança. A seção de créditos muda de fundo porque a galeria entra antes dela: assim as cores continuam alternando."""
    if D.get('modo') != 'guerra': return extras(build, D, l, build.corpo(D, l, img))
    a, n = '<section id="creditos" class="dw-section">', '<section id="creditos" class="ds-sec-alt">'; c = build.corpo_guerra(D, l, img); assert c.count(a) == 1
    return c.replace(a, n)

def enquadra(D, c):
    """A capa tem altura fixa e corta a foto: hero_pos diz que parte fica (a cabeça do animal), no celular e no computador."""
    a = 'class="ds-hero-img"'; assert c.count(a) == 1; c = c.replace(a, a + f' style="object-position:{D["hero_pos"]}"')
    a = '<section id="regras" class="'; assert c.count(a) == 1   # listas no tema claro: 4,46 de contraste no fundo alternado; o mínimo é 4,5
    return c.replace(a, '<style>' + ','.join(f'html[data-tema=claro] #{i}#{i}#{i} .ds-li' for i in ('regras', 'levar', 'seguranca')) + '{color:#4a5361!important}</style>' + a)

def catbase():
    """Lista de guias por categoria: a primeira fila, com as mais novas por cima, na ordem em que foram feitas."""
    b = {}   # se outro lote publicar categorias antes deste, pôr a fila dele no fim da lista
    for n in ('categorias-guias-1', 'lote11-categorias', 'destinos-peruacu-lund-categorias', 'guia-saqqara-2-categoria', 'destinos-2026-12-25-kgari-categorias', 'destinos-russia-norte-categorias', 'russia-norte-leitura-categorias', 'destinos-fauna-2026-12-29-categorias', 'destinos-fauna-2026-12-29-categorias-2'):
        b.update({(i['id'], i['cmsLocaleId']): i for i in J(f'{F}/{n}.json')['itens'] if 'guias' in i['fieldData']})
    assert '__ID_' not in json.dumps(list(b.values())), 'a base das categorias ainda tem marcador'
    return list(b.values())

def itens_de(build, D, IC):
    img = W % D['key']; ic = {'fileId': IC[D['icon']][0], 'url': IC[D['icon']][1]}; out = []
    for l in L:
        c = D[l]; assert set(c) == set(D['pt']); assert len(c['seo_t']) <= 65 and 110 <= len(c['seo_d']) <= 160 and len(c['resumo']) <= 330, (D['slug'], l, len(c['seo_t']), len(c['seo_d']), len(c['resumo']))
        for k, v in D['pt'].items(): assert not isinstance(v, (list, tuple)) or len(v) == len(c[k]), (D['slug'], l, k)
        fd = build.fielddata(D, l, None, ic); fd.pop('slug'); fd.pop('foto-principal')   # foto nova nunca em campo de imagem do CMS
        fd['corpo'] = enquadra(D, fundos(galeria(D, l, comum.reserva(corpo(build, D, l, img), l).replace(' Photo : ', ' Photo\u00a0: ')))); fd['foto-de-compartilhamento-worker'] = img
        if l != 'pt': fd['corpo'] = re.sub(r'href="/(?!en/|es/|fr/)', f'href="/{l}/', fd['corpo'])   # os links fixos do build.py também levam a língua
        out.append({'id': M(D['slug']), 'cmsLocaleId': LOC[l], 'fieldData': fd})
    return out

def gerar():
    IDS = J(A + '/ids.json') if os.path.exists(A + '/ids.json') else {}
    build, DD = dados(); IC = icones(); usados = set(J(R + '/ferramentas/guias/ids.json').values()) | set(J(R + '/v1/alerta/destinos-paises.json')['d'])
    for m, D in DD.items():
        assert D['slug'] not in usados, ('já está no site', m); assert D['icon'] in IC, 'FALTA O ÍCONE: trocar ICONE, no alto deste arquivo'
        grava(f"{A}/{D['slug']}.json", {'colecao': COL, 'itens': itens_de(build, D, IC)})
    sl = J(R + '/ferramentas/guias/categorias-ids.json'); inv = {v: k for k, v in LOC.items()}; cats = []
    for it in catbase():
        o = next(k for k, v in ORDEM.items() if v == sl[it['id']]); mais = [M(D['slug']) for m, D in DD.items() if o in MOD[m]]
        if mais: g = it['fieldData']['guias'] + mais; assert len(g) == len(set(g)); cats.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'fieldData': {'guias': g, 'contagem': f"{len(g)} {PAL[inv[it['cmsLocaleId']]]}"}})
    grava(A + '/categorias.json', {'colecao': COLCAT, 'itens': cats})
    grava(A + '/criar-itens.json', {'collection_id': COL, 'request': {'items': [{'allCmsLocales': True, 'isDraft': True, 'fieldData': {'name': D['pt']['name'], 'slug': D['slug']}} for D in DD.values() if not IDS.get(D['slug'])]}})
    if not os.path.exists(A + '/ids.json'): grava(A + '/ids.json', {D['slug']: '' for D in DD.values()})
    w = lambda f, ls: open(f'{A}/{f}', 'w', encoding='utf8').write('\n'.join(ls) + '\n')
    fs = [a for D in DD.values() for a in [D['photo_file']] + [z['arquivo'] for z in D['galeria']]]
    from commons import chave; fs = [x for x in fs if any(not os.path.exists(f'{R}/v1/leves-h/{chave(x)}-{t}.webp') for t in ('800', '1600'))]
    w('lista-commons.txt', fs); w('consultas-commons.txt', ['intitle:"' + re.sub(r'\.[A-Za-z]+$', '', x) + '"' for x in fs])
    w('entradas.txt', [f"- 01/01 · Destinos · {D['pt']['name'].split(' — ')[0]} · /destinations/{D['slug']} · alimenta: mapa, quando ir, busca, categorias, alerta" for D in DD.values()])
    print('guias', len(DD), '| gravações', 4 * len(DD), '| categorias', len(cats), '| fotos que faltam', len(fs), '| itens a criar', sum(not IDS.get(D['slug']) for D in DD.values())); conferir()

def conferir():
    """Lê os JSON prontos e confere campos, línguas, HTML, travessões, links internos e tamanho."""
    from html.parser import HTMLParser
    idx = {i['p'] for i in J(R + '/v1/busca/indice.json')['itens']} | {'/world/adventure-map', '/world/great-explorers'}; inv = {v: k for k, v in LOC.items()}; VOID = {'img', 'br', 'meta', 'link', 'input', 'hr'}
    class H(HTMLParser):
        def __init__(s): super().__init__(); s.p = []; s.l = []; s.semalt = 0
        def handle_starttag(s, t, a):
            a = dict(a)
            if t == 'a': s.l.append(a.get('href', ''))
            if t == 'img' and not a.get('alt'): s.semalt += 1
            if t not in VOID: s.p.append(t)
        def handle_endtag(s, t): assert s.p and s.p.pop() == t, ('tag fora de ordem', t)
    _, DD = dados(); novos = {'/destinations/' + D['slug'] for D in DD.values()}; ruim = 0
    for D in DD.values():
        d = J(f"{A}/{D['slug']}.json"); assert d['colecao'] == COL and [inv[i['cmsLocaleId']] for i in d['itens']] == L; heads = []
        for it in d['itens']:
            l = inv[it['cmsLocaleId']]; fd = it['fieldData']; assert set(fd) == CAMPOS and all(fd.values()), set(fd) ^ CAMPOS
            c = fd['corpo']; h = H(); h.feed(c); assert not h.p and not h.semalt, (l, h.p, h.semalt); assert len(c) <= 60000, len(c)
            t = re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)\b.*?</\1>', '', c, flags=re.S)); assert '—' not in t, (D['slug'], l, 'travessão')
            assert 'PENDENTE' not in c and 'website-files' not in c and D['photo_author'] in c
            json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', c, re.S)[1]); json.loads(html.unescape(re.search(r"data-mm='([^']*)'", c)[1]))
            fundo = re.findall(r'<section id="[^"]+" class="([^"]+)"', c); assert all(a != b for a, b in zip(fundo, fundo[1:])), (D['slug'], l, 'dois fundos iguais seguidos', fundo)
            mm = json.loads(html.unescape(re.search(r"data-mm='([^']*)'", c)[1])); lo0, lo1, la0, la1 = mm['bb']
            assert all(lo0 < x[0] < lo1 and la0 < x[1] < la1 for x in [mm['c']] + mm['pts']), (l, 'ponto fora do mapa'); assert c.count('class="ds-fig-map"') == 1 and 'data-mapa-alt=' in c
            if D.get('modo') == 'guerra':
                ids = re.findall(r'<section id="([^"]+)"', c); assert ids == 'inicio aviso alternativas o-que-fazer mapa natureza historia no-mundo galeria creditos'.split(), ids
                assert 'class="ds-note"' in c and 3 <= len(D[l]['alts']) <= 4
                for a in re.findall(r'class="dw-nav-a"', c) and re.findall(r'<a href="#([^"]+)" class="dw-nav-a"', c): assert a in ids, a
            heads.append(re.findall(r'<section id="([^"]+)"', c)); inter = {x for x in h.l if x.startswith('/')}
            for x in inter:
                if (x if l == 'pt' else x[3:] if x.startswith('/' + l + '/') else 'SEM PREFIXO ' + x) not in idx | novos: ruim += 1; print('LINK FORA DO ÍNDICE', D['slug'], l, x)
            for u in [y for _, y in D['xl'][l]] + [y[0] for y in D[l]['exp'] + D[l]['near']]: assert u in inter, (l, u)
            assert len(D[l]['exp']) >= 3, 'regra de ouro: exploradores com link no fim'
            for x in h.l: assert x.startswith(('/', '#', 'https://')), x
            print(D['slug'], l, '| corpo', len(c), '| palavras', len(t.split()), '| título', len(fd['titulo-seo']), '| descrição', len(fd['descricao-seo']), '| resumo', len(fd['resumo']), '| links internos', len(inter), '| fontes', len(D[l]['src']))
        assert all(x == heads[0] for x in heads), 'seções diferentes entre as línguas'; print(D['slug'], 'seções:', ' '.join(heads[0]))
    for i in J(A + '/categorias.json')['itens']: assert set(i['fieldData']) == {'guias', 'contagem'}
    print('TUDO CERTO' if not ruim else f'{ruim} links para olhar'); sys.exit(1 if ruim else 0)

def copia(m, D):
    """O .py como vai para o gerador antigo: com a chave da foto, o ícone e as partes comuns dentro."""
    s = open(f'{A}/{m}.py', encoding='utf8').read(); assert s.count("key='PENDENTE'") == 1 and s.count("icon='PERGUNTAR'") == 1, m; assert D['icon'] != 'PERGUNTAR', 'FALTA O ÍCONE: trocar ICONE e rodar gerar de novo'; n = re.search(r'^from (comum_\w+) import \*$', s, re.M)
    return s.replace("key='PENDENTE'", f"key='{D['key']}'").replace("icon='PERGUNTAR'", f"icon='{D['icon']}'").replace(n[0], open(f'{A}/{n[1]}.py', encoding='utf8').read())

def lotes(DD):
    assert all(D['icon'] != 'PERGUNTAR' for D in DD.values()), 'FALTA O ÍCONE: trocar ICONE e rodar gerar de novo'
    ds = list(DD.values()); gs = [ds[i:i + GRUPO] for i in range(0, len(ds), GRUPO)]
    return [(f'{NOME}-{n}', {'colecao': COL, 'itens': [i for D in g for i in J(f"{A}/{D['slug']}.json")['itens']]}) for n, g in enumerate(gs, 1)] + [(f'{NOME}-categorias', J(A + '/categorias.json'))]

def juntar(arq):
    ids = J(A + '/ids.json'); novos = {}
    def anda(x):
        if isinstance(x, dict):
            s = (x.get('fieldData') or {}).get('slug') if isinstance(x.get('fieldData'), dict) else None
            if s in ids and re.fullmatch(r'[0-9a-f]{24}', str(x.get('id'))): assert novos.get(s, x['id']) == x['id'], ('dois ids', s); novos[s] = x['id']
            for v in x.values(): anda(v)
        elif isinstance(x, list): [anda(v) for v in x]
    anda(json.load(open(arq, encoding='utf8')))
    for s, v in novos.items(): assert ids[s] in ('', v), ('já tinha outro id', s); ids[s] = v
    grava(A + '/ids.json', ids); print('ids novos:', len(novos), '| ainda vazios:', [s for s, v in ids.items() if not v] or 'nenhum')

def registros(DD):
    p = R + '/v1/alerta/destinos-paises.json'; s = open(p, encoding='utf8').read(); at = R + '/ferramentas/destinos/atlas-rascunho.js'; a = open(at, encoding='utf8').read()
    for m, D in DD.items():
        open(f'{G}/{m}.py', 'w', encoding='utf8').write(copia(m, D))
        d = json.loads(s)['d']
        if D['slug'] not in d:
            u = list(d)[-1]; q = re.search(re.escape(json.dumps(u)) + r'\s*:\s*\[[^\]]*\]', s); s = s[:q.end()] + f', "{D["slug"]}": ["{D["cc"].lower()}"]' + s[q.end():]; assert json.loads(s)['d'][D['slug']]
        if "'" + D['slug'] + "':[" not in a: a = a.replace('var FOTOW={', "var FOTOW={'%s':['%s','%s']," % (D['slug'], W % D['key'], D['pt']['alt'].replace("'", '’')), 1)
    open(p, 'w', encoding='utf8').write(s); open(at, 'w', encoding='utf8').write(a); subprocess.run(['node', '--check', at], check=True)
    v = max(int(x) for x in re.findall(r'destinos-atlas-1\.0\.(\d+)\.js', ' '.join(os.listdir(R + '/v1/home'))))
    if open(f'{R}/v1/home/destinos-atlas-1.0.{v}.js', encoding='utf8').read() != a: v += 1; shutil.copy(at, f'{R}/v1/home/destinos-atlas-1.0.{v}.js')
    print('registros prontos. Atlas: v1/home/destinos-atlas-1.0.%d.js' % v)

def aplica(arq=A + '/ids.json'):
    from commons import chave
    _, DD = dados(); ids = J(arq); q = {D['slug'] for D in DD.values()}
    assert set(ids) == q, ('faltam ou sobram', set(ids) ^ q); assert all(re.fullmatch(r'[0-9a-f]{24}', v) for v in ids.values()), 'há id vazio ou errado'; assert len(set(ids.values())) == len(q), 'há id repetido'
    for D in DD.values():
        for k in [D['key']] + [(z.get('chave') or chave(z['arquivo'])) for z in D['galeria']]:
            for t in ('800', '1600'): assert os.path.exists(f"{R}/v1/leves-h/{k}-{t}.webp"), ('falta a foto: rode antes o passo das fotos', k, t)
    for nome, d in lotes(DD):
        s = json.dumps(d, ensure_ascii=False, indent=1)
        for k, v in ids.items(): s = s.replace(M(k), v)
        assert '__ID_' not in s; json.loads(s); open(f'{F}/{nome}.json', 'w', encoding='utf8').write(s); print('fila pronta:', f'{F}/{nome}.json')
    registros(DD)

def filas(arq=A + '/ids.json'):
    """Como 'ids', mas grava tudo em filas/, dentro desta pasta. Não toca em ferramentas/cms, v1, gerador nem atlas: diz o que copiar e o que mudar."""
    from commons import chave
    _, DD = dados(); ids = J(arq); q = {D['slug'] for D in DD.values()}; P = A + '/filas'; os.makedirs(P + '/gerador', exist_ok=True)
    assert set(ids) == q and all(re.fullmatch(r'[0-9a-f]{24}', v) for v in ids.values()) and len(set(ids.values())) == len(q), 'ids.json errado'
    falta = [f'{k}-{t}.webp' for D in DD.values() for k in [D['key']] + [(z.get('chave') or chave(z['arquivo'])) for z in D['galeria']] for t in ('800', '1600') if not os.path.exists(f'{R}/v1/leves-h/{k}-{t}.webp')]
    for nome, d in lotes(DD):
        s = json.dumps(d, ensure_ascii=False, indent=1)
        for k, v in ids.items(): s = s.replace(M(k), v)
        assert '__ID_' not in s; open(f'{P}/{nome}.json', 'w', encoding='utf8').write(s); print('fila:', f'filas/{nome}.json', len(d['itens']))
    for m, D in DD.items():
        open(f'{P}/gerador/{m}.py', 'w', encoding='utf8').write(copia(m, D))
    grava(P + '/registros.json', {'v1/alerta/destinos-paises.json, em d': {D['slug']: [D['cc'].lower()] for D in DD.values()},
          'ferramentas/destinos/atlas-rascunho.js, em FOTOW': {D['slug']: [W % D['key'], D['pt']['alt']] for D in DD.values()}, 'ferramentas/guias/ids.json': {v: k for k, v in ids.items()}})
    print('fotos que faltam em v1/leves-h:', falta or 'nenhuma')

def categorias(copia):
    vivo = {(i['id'], i['cmsLocaleId']): i['fieldData'].get('guias') or [] for i in json.load(gzip.open(copia, 'rt', encoding='utf8'))}; ruim = 0
    for it in J(f'{F}/{NOME}-categorias.json')['itens']:
        falta = set(vivo[it['id'], it['cmsLocaleId']]) - set(it['fieldData']['guias'])
        if falta: ruim += 1; print('PARE:', it['id'], it['cmsLocaleId'], 'a fila tiraria', len(falta), 'guias', sorted(falta)[:5])
    print('PODE GRAVAR' if not ruim else 'NÃO GRAVE: a categoria mudou depois desta lista'); sys.exit(1 if ruim else 0)

def fotos(arq):
    _, DD = dados(); n_ = lambda s: re.sub(r'\W+', '', s if isinstance(s, str) else s['en']).lower(); res = {r['t'][5:].replace('_', ' '): r for r in J(arq)}; ruim = 0
    for m, D in DD.items():
        for a, au, li in [(D['photo_file'], D['photo_author'], D['photo_lic'])] + [(z['arquivo'], z['autor'], z['lic']) for z in D['galeria']]:
            r = res.get(a)
            if not r: ruim += 1; print(m, 'não veio no resultado: conferir à mão', a); continue
            ok = n_(li) == n_(r['lic']) and n_(r['autor']).startswith(n_(au)) and r['w'] > r['h'] and r['w'] >= 1600
            z = next((z for z in D['galeria'] if z['arquivo'] == a), None); ok = ok and (not z or (z['w'], z['h']) == (r['w'], r['h']))
            ruim += not ok; print(m, 'ok' if ok else 'OLHAR', '|', a, '|', li, '=', r['lic'], '|', au, '=', r['autor'], '|', r['w'], 'x', r['h'])
    print('tudo certo' if not ruim else f'{ruim} para olhar')

if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else ''
    if c in ('gerar', 'conferir', 'ids', 'filas') and len(sys.argv) == 2: {'gerar': gerar, 'conferir': conferir, 'ids': aplica, 'filas': filas}[c]()
    elif c in ('categorias', 'fotos', 'juntar') and len(sys.argv) == 3: {'categorias': categorias, 'fotos': fotos, 'juntar': juntar}[c](sys.argv[2])
    else: print(__doc__)
