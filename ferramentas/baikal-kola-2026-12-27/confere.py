"""Confere as filas: fotos, mapa, âncoras, etiquetas, ligações, dados do Google, tamanhos de SEO, travessão e palavras de viagem que sobraram. Uso: python3 -B confere.py"""
import html, json, re, sys
sys.dont_write_bytecode = True
import monta as M
F, antes, N = M.monta(); ruim = 0; IDX = {x['p'] for x in json.load(open(M.R + '/v1/busca/indice.json'))['itens']}
limpa = lambda c: html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>', '', c, flags=re.S)))
V = {'pt': r'roteiro|como chegar|quando ir|melhor época|custo|preço|reserv(?:e|ar) |hospedagem|hotéis|\bvoo|aeroporto|visto\b|leve\b|confirme|visita|passeio|turis|agência|dica|guia local|trilha|\besqui|balsa', 'en': r'itinerar|how to get|getting there|when to go|best time|\bcosts?\b|price|book\b|hotel|flight|airport|visa\b|pack\b|bring\b|check before|visit|tour|agenc|\btips?\b|local guide|trail|\bski|ferry',
     'es': r'itinerari|cómo llegar|cuándo ir|mejor época|\bcostos?\b|precio|hotel|vuelo|aeropuerto|visado|lleve\b|confirm|visita|excursi|turis|agencia|consejo|guía local|sendero|esquí|ferry', 'fr': r'itinérair|s’y rendre|quand partir|meilleure période|\bcoûts?\b|\bprix\b|hôtel|\bvols?\b|aéroport|\bvisa\b|emporte[zr]|prévoyez|visit|excursion|touris|agence|\bconseil\b|guide local|sentier|\bski|\bbac\b'}
fila = {(i['slug'], i['lingua']): i for a in ('baikal-sem-viagem', 'kola-sem-viagem') for i in F[a]['itens']}
for (s, l), c in N.items():
    a = antes[s]['l'][l]['corpo']; e = []; src = lambda x: set(re.findall(r'<img[^>]*? src="([^"]+)"', x))
    nova = {M.T.P[s]['foto']['src']} if M.T.P[s].get('foto') else set()
    if src(c) - src(a) != nova or src(a) - src(c): e.append('fotos')
    mm = lambda x: json.loads(re.search(r"data-mm='([^']*)'", x)[1]); x, y = mm(a), mm(c)
    if [p[:2] + p[3:] for p in x['pts']] != [p[:2] + p[3:] for p in y['pts']] or x['c'][:2] != y['c'][:2] or x['bb'] != y['bb']: e.append('mapa')
    ids = re.findall(r'\bid="([\w-]+)"', c); an = re.findall(r'href="#([\w-]+)"', c)
    if len(ids) != len(set(ids)) or set(an) - set(ids) or set(ids) - set(an) != {'inicio', 'relacionados', 'creditos'}: e.append(('âncoras', ids, an))
    cl = re.findall(r'<section id="[\w-]+" class="([\w-]+)"', c)
    if cl != ['dw-section', 'ds-sec-alt'] * 4: e.append(('fundo das partes', cl))
    for g in 'div p strong a li ul section h2 h3 figure figcaption script'.split():
        if len(re.findall(rf'<{g}\b', c)) != c.count(f'</{g}>'): e.append(('etiqueta', g))
    for u in re.findall(r'href="(/[^"#]*)', c):
        p = re.match(r'/(en|es|fr)(?=/)', u); q = u[3:] if p else u
        if (p[1] if p else 'pt') != l: e.append(('língua da ligação', u))
        if q not in IDX and not q.startswith(('/world/', '/temas/', '/paises/', '/records')): e.append(('página fora da busca', q))
    j = json.loads(re.search(r'ld\+json">(.*?)</script>', c, re.S)[1])
    if re.search('Tourist|FAQ', json.dumps(j)): e.append('dados do Google')
    if re.search('ds-m-(?:hi|mid|lo)|ds-key', c): e.append('meses')
    fd = {**{k: v for k, v in antes[s]['l'][l].items()}, **fila[s, l]['fieldData']}; t60 = fd.get('titulo-seo') or json.load(__import__('gzip').open(f'{M.R}/backup-webflow/cms-gravar/{M.G[s][2]}.json.gz'))
    if isinstance(t60, list): t60 = next(x for x in t60 if x['id'] == M.G[s][0] and x['cmsLocaleId'] == M.LOC[l])['fieldData']['titulo-seo']
    if len(t60) > 60: e.append(('título', len(t60)))
    if not 120 <= len(fd['descricao-seo']) <= 155: e.append(('descrição', len(fd['descricao-seo'])))
    if '—' in limpa(c) + json.dumps(j, ensure_ascii=False) + fd['resumo'] + fd['descricao-seo']: e.append('travessão')
    if l == 'es' and re.search(r'\b(tu|tus|viajes|lee|escribe|encuentras)\b', limpa(c)): e.append('tú no espanhol')
    nu = re.sub(r"data-mm='.*?'|<script.*?</script>|<[^>]+>", '', c, flags=re.S)
    if l == 'fr' and re.search(r'\w [:;?!»]', nu): e.append(('espaço francês', re.findall(r'.{20}\w [:;?!»]', nu)[:4]))
    achou = [m for x in (limpa(c.split('id="creditos"')[0]), fd['resumo'], fd['descricao-seo']) for m in re.findall(r'.{0,30}(?:' + V[l] + r').{0,25}', x, re.I)]
    print(s, l, 'ERRO' if e else 'certo', e or '', '| título', len(t60), '| descrição', len(fd['descricao-seo']), '| resumo', len(fd['resumo']), '| a olhar:', achou); ruim += bool(e)
print('TUDO CERTO' if not ruim else f'{ruim} ERROS'); sys.exit(bool(ruim))
