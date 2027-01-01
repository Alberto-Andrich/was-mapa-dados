"""Catorze parques nacionais do Brasil (01/01/2027). A pasta diz "9br" porque o lote começou com nove; os cinco do br10 entraram depois. Adaptado do lote anterior, 4br. Passo a passo: MONTAGEM-9BR.md.
  Araguaia e Rio Tanaru ficaram FORA, à espera de decisão do Alberto: "conferir" para se algum texto citar o endereço de um deles.
  X = python3 -B ferramentas/destinos/parques-9br-2027-01/gerar.py
  X textos           -> copia de novo os catorze .py e o comum_br.py de br9, br10 e br11 para esta pasta (para se alguém corrigiu um destes aqui, para não perder a correção)
  X gerar            -> <slug>.json de cada guia, categorias.json (com marcador no lugar do id), criar-itens.json (só quem ainda não tem id), lista-commons.txt e consultas-commons.txt (só as fotos que faltam em v1/leves-h), entradas.txt. Foto ainda não escolhida (marca @... ou galeria vazia) é listada em FALTAM-FOTOS.txt e não para os outros guias
  X conferir         -> valida os JSON desta pasta (não escreve nada)
  X fotos RESULTADOS -> confere autor, licença e medidas com o resultado do "Buscar Commons"
  X juntar RESPOSTA  -> lê a resposta do create_collection_items (arquivo JSON) e põe os ids novos em ids.json
  X ids              -> com ids.json completo e todas as fotos, grava em ferramentas/cms/fila/ as filas -1, -2 e -3 (5, 5 e 4 guias; 56 textos) e a das categorias, e faz os registros (alerta, atlas, cópia no gerador)
  X filas            -> o mesmo, mas dentro de filas/, sem mexer em mais nada
  X categorias COPIA -> REFAZ a fila das categorias sobre a cópia VIVA que o "CMS gravar" (teste) guardou: a lista do CMS, na ordem do CMS, mais os novos
Os links entre os catorze ficam em perto.py, e não nos textos: assim os .py podem mudar e ser copiados de novo.
Não grava no Webflow e não faz commit."""
import glob, gzip, hashlib, html, importlib, json, os, re, shutil, subprocess, sys, time
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); G = R + '/backup-webflow/destinos-europa-2026-12-20/gerador'; F = R + '/ferramentas/cms/fila'; NOME = 'destinos-parques-9br-2027-01'; ORIGEM = '/home/claude/parques-2027'
sys.path[:0] = [R + '/ferramentas/destinos/lote11', R + '/ferramentas/destinos/peruacu-lund', R + '/ferramentas/fotos-leves', G]
from lote11 import COL, COLCAT, L, LOC, W, ORDEM, PAL, M, J, grava, frances, icones
import comum                                   # peruacu-lund: reserva(), o desenho neutro no lugar do mapa
comum.RESERVA_ALT = dict(comum.RESERVA_ALT, es='Dibujo de un globo terráqueo, en lugar del mapa interactivo')   # 29/12, trocas da Conta 2 H: só nestes três guias
sys.path.insert(0, A)
from perto import MAIS, PERTO                          # links deste lote, somados ao "Por perto" de cada texto
# ===== ÍCONE: o único lugar. Trocar PERGUNTAR pela resposta do Alberto: parque-nacional, vulcao, mergulho, caverna ou expedicao =====
ICONE = 'parque-nacional'
ICONE_DIFERENTE = {}   # só se ele quiser outro em algum guia. Ex.: {'crater-lake-national-park': 'vulcao'}
# =====
MOD = {   # categorias: campo "ordem" (ferramentas/guias/categorias.py). O motivo está em MONTAGEM-9BR.md
 'guaricana-national-park': [1],
 'alto-cariri-national-park': [1],
 'campos-ferruginosos-national-park': [1],
 'juruena-national-park': [1, 11],
 'serra-do-pardo-national-park': [1],
 'serra-da-mocidade-national-park': [1, 8, 11],
 'mapinguari-national-park': [1],
 'campos-amazonicos-national-park': [1],
 'acari-national-park': [1],
 'nascentes-do-lago-jari-national-park': [1],
 'pacaas-novos-national-park': [1],
 'serra-da-cutia-national-park': [1, 11],
 'jamanxim-national-park': [1],
 'rio-novo-national-park': [1],
 }
DE = {'br9': ('guaricana', 'alto-cariri', 'campos-ferruginosos', 'juruena', 'serra-do-pardo'), 'br10': ('serra-da-mocidade', 'mapinguari', 'campos-amazonicos', 'acari', 'nascentes-do-lago-jari'), 'br11': ('pacaas-novos', 'serra-da-cutia', 'jamanxim', 'rio-novo')}   # de que pasta vem cada texto
FORA = ('araguaia-national-park', 'tanaru')   # esperam decisão do Alberto: nenhum link para eles, e o nome do Tanaru não aparece em lugar nenhum
GRUPO = 5   # guias por fila: -1 e -2 com cinco, -3 com quatro
CAMPOS = {'name', 'resumo', 'titulo-seo', 'descricao-seo', 'icone-do-cabecalho', 'categorias', 'continente', 'publicado-em', 'atualizado-em', 'corpo', 'foto-de-compartilhamento-worker'}

def publicados():
    """{id: endereço} dos guias no site: ferramentas/guias/ids.json mais os dos lotes 7eua e 4br, que já estão lá."""
    return {**{v: k for x in ('7eua', '4br') for k, v in J(R + f'/ferramentas/destinos/parques-{x}-2027-01/ids.json').items() if v}, **J(R + '/ferramentas/guias/ids.json')}

def near_p(D, l):
    """A frase de abertura do "Por perto", com a ressalva de perto.py quando um cartão dali entrou."""
    return D[l]['near_p'] + (' ' + MAIS[D['slug']][L.index(l)] if D['slug'] in MAIS and perto(D, l) else '')

def perto(D, l):
    """Cartões de perto.py que o texto ainda não tem."""
    tem = {x[0] for x in D[l]['near']}; p = '' if l == 'pt' else '/' + l
    return [x for x in ((f'{p}/destinations/{z}', *q[L.index(l)]) for z, q in PERTO.get(D['slug'], [])) if x[0] not in tem]

AUTOR_LINK = {'TripOfALifestyle.com': 'https://www.TripOfALifestyle.com'}   # o autor pede crédito com link para o site dele
CORTE = {'pt': 'recortada', 'en': 'cropped', 'es': 'recortada', 'fr': 'recadrée'}
MARCA = re.compile(r'@[A-Z]\d\w*')   # marca de foto por escolher, nos textos do Brasil (@P0file, @V0alt...)
FALTA = {}                            # {guia: [o que falta de foto]}; enche em dados()

def sem_foto(m, D):
    """Anota o que falta de foto e põe SEM-FOTO no lugar das marcas, só para o resto do guia poder ser conferido. 'ids' e 'filas' param enquanto a capa faltar."""
    f = []; tem = lambda x: bool(MARCA.search(json.dumps(x, ensure_ascii=False)))
    if any(tem(D[k]) or not D[k] for k in ('photo_file', 'photo_author', 'photo_lic', 'photo_page')) or any(tem([D[l]['alt'], D[l]['cap']]) for l in L): f.append('CAPA')
    g = [z for z in D['galeria'] if not tem({k: v for k, v in z.items()})]
    if len(g) < 3: f.append(f'GALERIA {len(g)} de 3')
    D['galeria'] = g
    if 'CAPA' in f:
        for k, v in (('photo_file', 'SEM-FOTO.jpg'), ('photo_author', 'SEM-FOTO'), ('photo_lic', 'CC BY-SA 4.0'), ('photo_page', 'https://commons.wikimedia.org/')):
            if tem(D[k]) or not D[k]: D[k] = v
    troca = lambda x: MARCA.sub('SEM-FOTO', x) if isinstance(x, str) else type(x)(troca(y) for y in x) if isinstance(x, (list, tuple)) else {k: troca(y) for k, y in x.items()} if isinstance(x, dict) else x
    resto = [l for l in L if tem({k: v for k, v in D[l].items() if k not in ('alt', 'cap')})]
    if resto: f.append('MARCA @ NO TEXTO ' + ' '.join(resto))
    for l in L: D[l] = troca(D[l])
    if f: FALTA[m] = f
    return D

def credito(corpo):
    """Põe o link do autor no crédito da foto, quando o autor pede (AUTOR_LINK)."""
    for n, u in AUTOR_LINK.items(): corpo = re.sub(r'(Foto: |Photo: |Photo\u00a0: )' + re.escape(n) + ',', lambda m: f'{m[1]}<a href="{u}" class="dw-link" target="_blank" rel="noopener">{n}</a>,', corpo)
    return corpo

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
        D = sem_foto(m, dict(importlib.import_module(m).D)); D['icon'] = ICONE_DIFERENTE.get(m) or os.environ.get('ICONE_ENSAIO') or ICONE; D['key'] = commons.chave(D['photo_file']) if D['key'] == 'PENDENTE' else D['key']   # o texto pode trazer chave própria para a capa
        for l in L: D[l] = dict(D[l], near=list(D[l]['near']) + perto(D, l), near_p=near_p(D, l))
        D['fr'] = {k: ([(u, frances(t)) for u, t in v] if k == 'src' else frances(v)) for k, v in D['fr'].items()}
        if 'legend' in D: D['legend'] = dict(D['legend'], fr=frances(D['legend']['fr']))
        D['xl'] = dict(D['xl'], fr=[(frances(t), u) for t, u in D['xl']['fr']]); out[m] = D
    return build, out

def licenca(t, l):
    """(nome na língua, endereço do texto). Aceita CC BY e CC BY-SA 2.0 a 4.0, a versão IGO (agências como a ESA) e domínio público (27/12/2026)."""
    if t in ('PD', 'Public domain'): import base as B; return B.DP[l], ''
    if t == 'CC0': return 'CC0', 'https://creativecommons.org/publicdomain/zero/1.0/'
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

BASES = ('destinos-parques-30-2027-01-categorias-2', 'destinos-parques-10-2027-01-categorias', 'destinos-parques-10b-2027-01-categorias', 'destinos-parques-10c-2027-01-categorias', 'destinos-parques-10d-2027-01-categorias', 'destinos-parques-7eua-2027-01-categorias', 'destinos-parques-4br-2027-01-categorias')   # filas de categorias já gravadas em 01/01/2027, na ordem

def catbase():
    """A lista VIVA do CMS, nunca a calculada: a cópia mais nova de cada fila de BASES, com a fila publicada por cima. A de 30 parques tem as 12 categorias; as de 10, 10b, 10c, 10d, 7eua e 4br, mais novas, só as que cada uma mudou.
    Se o teste deste lote já guardou cópia, ela vem por último. Para se uma fila tirasse guia da cópia, ou se a cópia seguinte não tivesse o que já estava no ar.
    O passo 'categorias COPIA' ainda refaz tudo sobre a cópia do dia: esta base é só para montar antes."""
    P = R + '/backup-webflow/cms-gravar/'; vivo = {}; usou = []; todas = {p for p in glob.glob(P + '*categoria*.json.gz') if le_cat(p)}
    for n in BASES + (NOME + '-categorias',):
        cs = [p for p in todas if re.fullmatch(re.escape(n) + r'-\d{4}\.json\.gz', os.path.basename(p))]
        if not cs: assert n.startswith(NOME), ('falta a cópia', n); continue
        c = max(cs, key=lambda p: (os.path.getmtime(p), p)); k0 = le_cat(c); usou.append(os.path.basename(c))
        for k, g in k0.items():
            sumiu = set(vivo.get(k, [])) - set(g)
            if sumiu: print('AVISO: saiu do CMS depois da fila anterior:', k, sorted(sumiu))
            vivo[k] = g
        if n.startswith(NOME): continue   # a fila deste lote ainda vai ser refeita: não serve de base
        for i in J(f'{F}/{n}.json')['itens']:
            k = i['id'], i['cmsLocaleId']; assert not set(vivo[k]) - set(i['fieldData']['guias']), ('a fila tiraria guia', k); vivo[k] = i['fieldData']['guias']
    novas = sorted(os.path.basename(p) for p in todas if os.path.getmtime(p) > max(os.path.getmtime(P + u) for u in usou) + 60)
    if novas: print('AVISO: há cópia de categorias mais nova que a base, de outra fila:', novas, '| o passo categorias COPIA resolve')
    print('base das categorias:', ' + '.join(usou)); return vivo

def le_cat(p):
    """{(categoria, língua): [guias]} de uma cópia do CMS; vazio se a cópia não for das categorias de guias."""
    sl = J(R + '/ferramentas/guias/categorias-ids.json'); d = json.load(gzip.open(p, 'rt', encoding='utf8') if p.endswith('.gz') else open(p, encoding='utf8')); d = d if isinstance(d, list) else d.get('itens', [])
    return {(i['id'], i['cmsLocaleId']): list(i['fieldData'].get('guias') or []) for i in d if i.get('id') in sl and 'guias' in (i.get('fieldData') or {})}

def cats_de(vivo, DD, ident):
    """Fila das categorias: lista viva, na ordem do CMS, mais os guias novos no fim. Só as categorias que ganham guia."""
    sl = J(R + '/ferramentas/guias/categorias-ids.json'); inv = {v: k for k, v in LOC.items()}; out = []; assert len(vivo) == 4 * len(sl), ('faltam categorias na cópia', len(vivo))
    for (c, loc), tem in vivo.items():
        o = next(k for k, v in ORDEM.items() if v == sl[c]); g = tem + [x for x in (ident(D['slug']) for m, D in DD.items() if o in MOD[m]) if x not in tem]
        if any(o in MOD[m] for m in DD): assert len(g) == len(set(g)) and g[:len(tem)] == tem; out.append({'id': c, 'cmsLocaleId': loc, 'fieldData': {'guias': g, 'contagem': f'{len(g)} {PAL[inv[loc]]}'}})
    return out

def itens_de(build, D, IC):
    img = W % D['key']; ic = {'fileId': IC[D['icon']][0], 'url': IC[D['icon']][1]}; out = []
    for l in L:
        c = D[l]; assert set(c) == set(D['pt']); assert len(c['seo_t']) <= 65 and 110 <= len(c['seo_d']) <= 160 and len(c['resumo']) <= 330, (D['slug'], l, len(c['seo_t']), len(c['seo_d']), len(c['resumo']))
        for k, v in D['pt'].items(): assert not isinstance(v, (list, tuple)) or len(v) == len(c[k]), (D['slug'], l, k)
        fd = build.fielddata(D, l, None, ic); fd.pop('slug'); fd.pop('foto-principal')   # foto nova nunca em campo de imagem do CMS
        fd['corpo'] = enquadra(D, fundos(galeria(D, l, comum.reserva(corpo(build, D, l, img), l).replace(' Photo : ', ' Photo\u00a0: ')))); fd['foto-de-compartilhamento-worker'] = img; fd['corpo'] = credito(fd['corpo'])
        if l != 'pt': fd['corpo'] = re.sub(r'href="/(?!en/|es/|fr/)', f'href="/{l}/', fd['corpo'])   # os links fixos do build.py também levam a língua
        out.append({'id': M(D['slug']), 'cmsLocaleId': LOC[l], 'fieldData': fd})
    return out

DIA = time.strftime('%d/%m', time.gmtime(time.time() - 3 * 3600))   # dia de Brasília
def gerar():
    IDS = J(A + '/ids.json') if os.path.exists(A + '/ids.json') else {}
    build, DD = dados(); IC = icones(); usados = {s for i, s in publicados().items() if IDS.get(s) != i}   # endereço de outro item. Com o id deste lote, pode gerar de novo
    for m, D in DD.items():
        assert D['slug'] not in usados, ('já está no site', m); assert D['icon'] in IC, 'FALTA O ÍCONE: trocar ICONE, no alto deste arquivo'
        grava(f"{A}/{D['slug']}.json", {'colecao': COL, 'itens': itens_de(build, D, IC)})
    cats = cats_de(catbase(), DD, M)
    grava(A + '/categorias.json', {'colecao': COLCAT, 'itens': cats})
    novos_ = [D for D in DD.values() if not IDS.get(D['slug'])]
    grava(A + '/criar-itens.json', {'collection_id': COL, 'request': {'items': [{'allCmsLocales': True, 'isDraft': True, 'fieldData': {'name': D['pt']['name'], 'slug': D['slug']}} for D in novos_]}})
    if not os.path.exists(A + '/ids.json'): grava(A + '/ids.json', {D['slug']: '' for D in DD.values()})
    w = lambda f, ls: open(f'{A}/{f}', 'w', encoding='utf8').write('\n'.join(ls) + '\n')
    from commons import chave; tem = lambda k: all(os.path.exists(f'{R}/v1/leves-h/{k}-{t}.webp') for t in ('800', '1600'))
    ts = [(a, k) for m, D in DD.items() for a, k in [(D['photo_file'], D['key'])] + [(z['arquivo'], z.get('chave') or chave(z['arquivo'])) for z in D['galeria']]]
    ts = [x for x in ts if x[0] != 'SEM-FOTO.jpg']; fs = [a for a, k in ts if not tem(k) and k == chave(a)]   # as de chave própria são recorte feito à mão: o workflow das fotos não as faz
    cortes = [f'recorte por pôr em v1/leves-h: {k}-{t}.webp | {a}' for a, k in ts if k != chave(a) for t in ('800', '1600') if not os.path.exists(f'{R}/v1/leves-h/{k}-{t}.webp')]
    w('lista-commons.txt', fs); w('consultas-commons.txt', ['intitle:"' + re.sub(r'\.[A-Za-z]+$', '', x) + '"' for x in fs])
    w('entradas.txt', [f"- {DIA} · Destinos · {D['pt']['name'].split(' — ')[0]} · /destinations/{D['slug']} · alimenta: mapa, quando ir, busca, categorias, alerta" for D in DD.values()])
    linhas = [f'{m}: ' + ', '.join(v) for m, v in FALTA.items()] + [f'por baixar: {a}' for a in fs] + cortes; w('FALTAM-FOTOS.txt', linhas or ['nenhuma'])
    for x in linhas: print('FALTA FOTO |', x)
    print('guias', len(DD), '| gravações', 4 * len(DD), '| categorias', len(cats), '| fotos que faltam', len(fs), '| recortes que faltam', len(cortes), '| itens a criar', sum(not IDS.get(D['slug']) for D in DD.values())); conferir()

def conferir():
    """Lê os JSON prontos e confere campos, línguas, HTML, travessões, links internos e tamanho."""
    from html.parser import HTMLParser
    idx = {i['p'] for i in J(R + '/v1/busca/indice.json')['itens']} | {'/world/adventure-map', '/world/great-explorers'} | {'/destinations/' + s for s in publicados().values()}; inv = {v: k for k, v in LOC.items()}; VOID = {'img', 'br', 'meta', 'link', 'input', 'hr'}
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
            assert 'PENDENTE' not in c and 'website-files' not in c and D['photo_author'] in c and not MARCA.search(c)
            for z in D['galeria']:   # foto cortada à mão tem de dizer isso na legenda (CC BY e BY-SA pedem)
                if z.get('chave'): assert CORTE[l] in z['cap'][l].lower() and c.count(z['chave'] + '-1600.webp') >= 1, (D['slug'], l, 'recorte sem aviso na legenda')
            for z in D['galeria']:   # link do autor no crédito, quando ele pede
                if z['autor'] in AUTOR_LINK: assert c.count(f'<a href="{AUTOR_LINK[z["autor"]]}" class="dw-link" target="_blank" rel="noopener">{z["autor"]}</a>,') == 1, (D['slug'], l, 'crédito sem o link do autor')
            json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', c, re.S)[1]); json.loads(html.unescape(re.search(r"data-mm='([^']*)'", c)[1]))
            fundo = re.findall(r'<section id="[^"]+" class="([^"]+)"', c); assert all(a != b for a, b in zip(fundo, fundo[1:])), (D['slug'], l, 'dois fundos iguais seguidos', fundo)
            mm = json.loads(html.unescape(re.search(r"data-mm='([^']*)'", c)[1])); lo0, lo1, la0, la1 = mm['bb']
            assert all(lo0 < x[0] < lo1 and la0 < x[1] < la1 for x in [mm['c']] + mm['pts']), (l, 'ponto fora do mapa'); assert c.count('class="ds-fig-map"') == 1 and 'data-mapa-alt=' in c
            if D.get('modo') == 'guerra':
                ids = re.findall(r'<section id="([^"]+)"', c); assert ids == 'inicio aviso alternativas o-que-fazer mapa natureza historia no-mundo galeria creditos'.split(), ids
                assert 'class="ds-note"' in c and 3 <= len(D[l]['alts']) <= 4
                for a in re.findall(r'class="dw-nav-a"', c) and re.findall(r'<a href="#([^"]+)" class="dw-nav-a"', c): assert a in ids, a
            assert not [x for x in FORA if x in json.dumps(fd, ensure_ascii=False).lower()], (D['slug'], l, 'link para um guia que está fora', FORA)
            heads.append(re.findall(r'<section id="([^"]+)"', c)); inter = {x for x in h.l if x.startswith('/')}
            for x in inter:
                if (x if l == 'pt' else x[3:] if x.startswith('/' + l + '/') else 'SEM PREFIXO ' + x) not in idx | novos: ruim += 1; print('LINK FORA DO ÍNDICE', D['slug'], l, x)
            v = html.unescape(t); assert not re.search(r'&(?:amp;)?#\d+;', v), (D['slug'], l, 'código de letra aparecendo no texto')
            for u in [y for _, y in D['xl'][l]] + [y[0] for y in D[l]['exp'] + D[l]['near']]: assert u in inter, (l, u)
            assert len(D[l]['exp']) >= 3, 'regra de ouro: exploradores com link no fim'
            for x in h.l:
                if x.startswith('http://') and l == 'pt': print('AVISO, fonte sem https (não para):', D['slug'], x)
                assert x.startswith(('/', '#', 'https://', 'http://')), (D['slug'], l, x)
            print(D['slug'], l, '| corpo', len(c), '| palavras', len(t.split()), '| título', len(fd['titulo-seo']), '| descrição', len(fd['descricao-seo']), '| resumo', len(fd['resumo']), '| links internos', len(inter), '| fontes', len(D[l]['src']))
        assert all(x == heads[0] for x in heads), 'seções diferentes entre as línguas'; print(D['slug'], 'seções:', ' '.join(heads[0]))
    for i in J(A + '/categorias.json')['itens']: assert set(i['fieldData']) == {'guias', 'contagem'}
    if FALTA: print('FALTA FOTO EM', len(FALTA), 'GUIAS:', ' | '.join(f"{m.replace('-national-park', '')}: {', '.join(v)}" for m, v in FALTA.items()), '(ids e filas param se faltar a capa)')
    print('TUDO CERTO' if not ruim else f'{ruim} links para olhar'); sys.exit(1 if ruim else 0)

def copia(m, D):
    """O .py como vai para o gerador antigo: com a chave da foto, o ícone e as partes comuns dentro."""
    s = open(f'{A}/{m}.py', encoding='utf8').read(); assert s.count("key='PENDENTE'") <= 1 and len(re.findall(r"\bicon='[^']*'", s)) == 1, m; assert D['icon'] != 'PERGUNTAR', 'FALTA O ÍCONE: trocar ICONE e rodar gerar de novo'; n = re.search(r'^from (comum_\w+) import \*$', s, re.M)
    mais = ''.join(f"\nD[{l!r}]['near'] = list(D[{l!r}]['near']) + {perto(importlib.import_module(m).D, l)!r}; D[{l!r}]['near_p'] = {near_p(importlib.import_module(m).D, l)!r}   # perto.py" for l in L if PERTO.get(D['slug']))
    return s.rstrip('\n').replace("key='PENDENTE'", f"key='{D['key']}'").replace(re.search(r"\bicon='[^']*'", s)[0], f"icon='{D['icon']}'").replace(n[0], open(f'{A}/{n[1]}.py', encoding='utf8').read()) + mais + '\n'

def lotes(DD):
    assert all(D['icon'] != 'PERGUNTAR' for D in DD.values()), 'FALTA O ÍCONE: trocar ICONE e rodar gerar de novo'
    ds = list(DD.values()); gs = [ds[i:i + GRUPO] for i in range(0, len(ds), GRUPO)]
    return [(f'{NOME}-{n}', {'colecao': COL, 'itens': [i for D in g for i in J(f"{A}/{D['slug']}.json")['itens']]}) for n, g in enumerate(gs, 1)] + [(f'{NOME}-categorias', J(A + '/categorias.json'))]

def juntar(arq):
    ids = J(A + '/ids.json'); novos = {}
    def anda(x):
        if isinstance(x, dict):
            for k, v in x.items():   # aceita também a lista simples {endereço: id}, como ids-criados.json
                if k in ids and re.fullmatch(r'[0-9a-f]{24}', str(v)): assert novos.get(k, v) == v, ('dois ids', k); novos[k] = v
            s = (x.get('fieldData') or {}).get('slug') if isinstance(x.get('fieldData'), dict) else None
            if s in ids and re.fullmatch(r'[0-9a-f]{24}', str(x.get('id'))): assert novos.get(s, x['id']) == x['id'], ('dois ids', s); novos[s] = x['id']
            for v in x.values(): anda(v)
        elif isinstance(x, list): [anda(v) for v in x]
    anda(json.load(open(arq, encoding='utf8')))
    for s, v in novos.items(): assert ids[s] in ('', v), ('já tinha outro id', s); ids[s] = v
    grava(A + '/ids.json', ids); print('ids novos:', len(novos), '| ainda vazios:', [s for s, v in ids.items() if not v] or 'nenhum')

def registros(DD):
    """Alerta, cópia no gerador e atlas da home. O atlas parte do rascunho, que tem de ser igual à versão mais nova (sem a linha do alto) e ter o acerto de 320 a 390 px. Pode rodar de novo: enquanto o porteiro não usa a versão deste lote, ela é refeita no mesmo número."""
    p = R + '/v1/alerta/destinos-paises.json'; s = open(p, encoding='utf8').read(); at = R + '/ferramentas/destinos/atlas-rascunho.js'; a = open(at, encoding='utf8').read(); H = R + '/v1/home/destinos-atlas-1.0.%d.js'
    v = max(int(x) for x in re.findall(r'destinos-atlas-1\.0\.(\d+)\.js', ' '.join(os.listdir(R + '/v1/home')))); ult = open(H % v, encoding='utf8').read(); topo, resto = ult.split('\n', 1)
    assert a in (ult, resto), f'PARE: atlas-rascunho.js não é igual à versão mais nova (1.0.{v})'
    assert '@media (max-width:991px){#destinos-home .dsa-grid{grid-template-columns:minmax(0,1fr)!important}' in a, 'PARE: falta o acerto de 320 a 390 px'
    for m, D in DD.items():
        open(f'{G}/{m}.py', 'w', encoding='utf8').write(copia(m, D))
        d = json.loads(s)['d']
        if D['slug'] not in d:
            u = list(d)[-1]; q = re.search(re.escape(json.dumps(u)) + r'\s*:\s*\[[^\]]*\]', s); s = s[:q.end()] + f', "{D["slug"]}": ["{D["cc"].lower()}"]' + s[q.end():]; assert json.loads(s)['d'][D['slug']]
        novo = "'%s':['%s','%s']," % (D['slug'], W % D['key'], D['pt']['alt'].replace("'", '’')); a = re.sub(r"'" + re.escape(D['slug']) + r"':\['[^']*','[^']*'\],", '', a)
        assert "'" + D['slug'] + "':[" not in a and a.count('var FOTOW={') == 1; a = a.replace('var FOTOW={', 'var FOTOW={' + novo, 1)
    if a not in (ult, resto):
        nosso = 'os 14 parques de parques-9br-2027-01' in topo; noar = f'destinos-atlas-1.0.{v}.js' in open(R + '/worker/porteiro.js', encoding='utf8').read()
        de = v
        if nosso and not noar: de = v - 1
        else: v += 1
        open(H % v, 'w', encoding='utf8').write(f'/* destinos-atlas-1.0.{v} ({time.strftime("%d/%m/%Y", time.gmtime(time.time() - 3 * 3600))}) = 1.0.{de} + os 14 parques de parques-9br-2027-01. Mantém o acerto de telas de 320 a 390 px. Nunca editar: fazer versão nova. */\n' + a)
    open(p, 'w', encoding='utf8').write(s); open(at, 'w', encoding='utf8').write(a)
    for x in (at, H % v): subprocess.run(['node', '--check', x], check=True)
    print('registros prontos. Atlas: v1/home/destinos-atlas-1.0.%d.js. Falta trocar o número em worker/porteiro.js (SCRIPTS_NOVOS).' % v)

def velhos(DD):
    """Os JSON têm de ser dos textos de agora: refaz em memória e compara."""
    build, _ = dados(); IC = icones()
    for D in DD.values():
        if J(f"{A}/{D['slug']}.json")['itens'] != json.loads(json.dumps(itens_de(build, D, IC))): raise SystemExit(f"PARE: {D['slug']}.json não é do texto de agora. Rode gerar e depois ids")

def pronto():
    """Para antes de montar fila se algum guia está sem capa ou com marca de foto no texto. Galeria incompleta só avisa."""
    ruim = {m: [x for x in v if not x.startswith('GALERIA')] for m, v in FALTA.items()}; ruim = {m: v for m, v in ruim.items() if v}
    if ruim: raise SystemExit(f'PARE, falta foto: {ruim}')
    if FALTA: print('AVISO, galeria incompleta:', FALTA)

def aplica(arq=A + '/ids.json'):
    from commons import chave
    _, DD = dados(); pronto(); velhos(DD); ids = J(arq); q = {D['slug'] for D in DD.values()}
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
    _, DD = dados(); pronto(); velhos(DD); ids = J(arq); q = {D['slug'] for D in DD.values()}; P = A + '/filas'; os.makedirs(P + '/gerador', exist_ok=True)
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
    """Refaz a fila sobre a cópia viva. Se a cópia já tem os novos, não duplica."""
    vivo = le_cat(copia); _, DD = dados(); ids = J(A + '/ids.json'); assert all(ids.values()), 'ids.json incompleto'; f = f'{F}/{NOME}-categorias.json'; velha = {(i['id'], i['cmsLocaleId']): i['fieldData']['guias'] for i in J(f)['itens']}
    novos = {k: [ids[D['slug']] for m, D in DD.items() if o in MOD[m]] for k in vivo for o in [next(n for n, v in ORDEM.items() if v == J(R + '/ferramentas/guias/categorias-ids.json')[k[0]])]}
    parcial = len(vivo) < 48   # o teste só lê as categorias da fila
    if parcial: assert set(vivo) == set(velha), 'a cópia não é desta fila'
    itens = [{'id': k[0], 'cmsLocaleId': k[1], 'fieldData': {'guias': tem + [x for x in novos[k] if x not in tem]}} for k, tem in vivo.items() if novos[k]]; inv = {v: k for k, v in LOC.items()}
    for i in itens:
        g = i['fieldData']['guias']; k = i['id'], i['cmsLocaleId']; assert len(g) == len(set(g)) and not set(vivo[k]) - set(g); i['fieldData']['contagem'] = f"{len(g)} {PAL[inv[k[1]]]}"
        dif = set(g) ^ set(velha.get(k, []))
        if dif: print('mudou desde a montagem:', k, len(dif), 'guias')
    assert set(velha) == {(i['id'], i['cmsLocaleId']) for i in itens}; open(f, 'w', encoding='utf8').write(json.dumps({'colecao': COLCAT, 'itens': itens}, ensure_ascii=False, indent=1))
    print('fila refeita sobre a cópia viva:', len(itens), 'itens. Nenhum guia sai. PODE GRAVAR')

def fotos(arq):
    _, DD = dados(); n_ = lambda s: re.sub(r'\W+', '', s if isinstance(s, str) else s['en']).lower(); res = {r['t'][5:].replace('_', ' '): r for r in J(arq)}; ruim = 0
    for m, D in DD.items():
        for a, au, li in [(D['photo_file'], D['photo_author'], D['photo_lic'])] + [(z['arquivo'], z['autor'], z['lic']) for z in D['galeria']]:
            r = res.get(a)
            if not r: ruim += 1; print(m, 'não veio no resultado: conferir à mão', a); continue
            ok = n_(li) == n_(r['lic']) and n_(r['autor']).startswith(n_(au)) and r['w'] > r['h'] and r['w'] >= 1600
            z = next((z for z in D['galeria'] if z['arquivo'] == a), None); corte = bool(z and z.get('chave')); ok = ok and (not z or (z['w'] <= r['w'] and z['h'] <= r['h'] if corte else (z['w'], z['h']) == (r['w'], r['h'])))
            ruim += not ok; print(m, 'ok' if ok else 'OLHAR', '|', a, '|', li, '=', r['lic'], '|', au, '=', r['autor'], '|', r['w'], 'x', r['h'], '| RECORTE, o texto tem %d x %d' % (z['w'], z['h']) if corte else '')
    print('tudo certo' if not ruim else f'{ruim} para olhar')

def textos():
    """Copia de br9, br10 e br11 os catorze textos de MOD e o comum_br.py (nunca o do Araguaia nem o do Tanaru). Confere todos antes de copiar o primeiro: se um não compila, nada muda. origem.json guarda a marca do que foi copiado: se um .py daqui mudou depois, para."""
    sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest(); o = A + '/origem.json'; marca = J(o) if os.path.exists(o) else {}; fs = {}
    assert sorted(x + '-national-park' for v in DE.values() for x in v) == sorted(MOD), 'DE e MOD não batem'
    assert len({sha(f'{ORIGEM}/{d}/comum_br.py') for d in DE}) == 1, 'os comum_br.py de br9, br10 e br11 deixaram de ser iguais'
    fs = {'comum_br.py': f'{ORIGEM}/br9/comum_br.py', **{f'{x}-national-park.py': f'{ORIGEM}/{d}/{x}-national-park.py' for d, v in DE.items() for x in v if os.path.exists(f'{ORIGEM}/{d}/{x}-national-park.py')}}
    assert len(fs) == len(MOD) + 1, ('falta texto', sorted(set(m + '.py' for m in MOD) - set(fs)))
    for n in fs:
        if os.path.exists(f'{A}/{n}') and marca.get(n) != sha(f'{A}/{n}') and sha(f'{A}/{n}') != sha(fs[n]): raise SystemExit(f'PARE: {n} foi corrigido nesta pasta depois da cópia. Levar a correção para {fs[n]} e rodar de novo')
    mudou = [n for n in fs if marca.get(n) != sha(fs[n])]
    for n, p in fs.items(): compile(open(p, encoding='utf8').read(), p, 'exec')
    for n, p in fs.items(): shutil.copyfile(p, f'{A}/{n}'); marca[n] = sha(f'{A}/{n}')
    open(o, 'w', encoding='utf8').write(json.dumps(marca, indent=1)); print('textos copiados:', len(fs), '| mudaram desde a última cópia:', mudou or 'nenhum')

if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else ''
    if c in ('textos', 'gerar', 'conferir', 'ids', 'filas') and len(sys.argv) == 2: {'textos': textos, 'gerar': gerar, 'conferir': conferir, 'ids': aplica, 'filas': filas}[c]()
    elif c in ('categorias', 'fotos', 'juntar') and len(sys.argv) == 3: {'categorias': categorias, 'fotos': fotos, 'juntar': juntar}[c](sys.argv[2])
    else: print(__doc__)
