"""Confere as filas artico-russo-*.json: fotos, âncoras, etiquetas, ligações, dados do Google e palavras de viagem que sobraram. Uso: python3 -B confere.py"""
import html, json, re, sys
sys.dont_write_bytecode = True
import monta as M
F, antes = M.monta(); N = F.pop('_novo'); ruim = 0; IDX = {x['p'] for x in json.load(open(M.R + '/v1/busca/indice.json'))['itens']}
limpa = lambda c: html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>', '', c, flags=re.S)))
VIAGEM = {'pt': r'roteiro|como chegar|quando ir|melhor época|custo|preço|reserv(?:e|ar) |hospedagem|hotéis|\bvoo|aeroporto|visto\b|leve\b|\babaixo\b|confirme|visitar|passeio|visitante|turista|agência|dica|seguro\b', 'en': r'itinerar|how to get|getting there|when to go|best time|\bcosts?\b|price|book\b|hotel|flight|airport|visa\b|pack\b|below\b|check before|visit|tour|tourist|agenc|\btips?\b|insurance',
          'es': r'itinerari|cómo llegar|cuándo ir|mejor época|\bcostos?\b|precio|hotel|vuelo|aeropuerto|visado|lleva\b|abajo\b|confirma|visita|excursi|turista|agencia|consejo|seguro\b', 'fr': r'itinérair|s’y rendre|quand partir|meilleure période|\bcoûts?\b|\bprix\b|hôtel|\bvols?\b|aéroport|\bvisa\b|emporte[zr]|ci-dessous|plus bas|vérifiez|visite|excursion|touriste|agence|\bconseil\b|assurance'}
for (s, l), c in N.items():
    a = antes[s]['l'][l]['corpo']; e = []; src = lambda x: sorted(re.findall(r'<img[^>]*? src="([^"]+)"', x) + re.findall(r'data-orig="([^"]+)"', x))
    if src(a) != src(c): e.append(('fotos', set(src(a)) ^ set(src(c))))
    mm = lambda x: json.loads(re.search(r"data-mm='([^']*)'", x)[1]); x, y = mm(a), mm(c); dif = [p[2]['pt'] for p, q in zip(x['pts'], y['pts']) if p != q]; x['pts'] = y['pts'] = 0
    if x != y or dif != {'murmansk': ['Montes Khibiny'], 'cape-chelyuskin': ['Khatanga']}.get(s, []): e.append(('mapa', dif))
    ids = re.findall(r'\bid="([\w-]+)"', c); an = re.findall(r'href="#([\w-]+)"', c)
    if len(ids) != len(set(ids)) or set(an) - set(ids) or set(ids) - set(an) != {'inicio', 'creditos'}: e.append(('âncoras', ids, an))
    for g in 'div p strong a li ul section h2 h3 figure figcaption script'.split():
        if len(re.findall(rf'<{g}\b', c)) != c.count(f'</{g}>'): e.append(('etiqueta', g))
    for u in re.findall(r'href="(/[^"#]*)"', c):
        p = re.match(r'/(en|es|fr)(?=/)', u)
        if (p[1] if p else 'pt') != l: e.append(('língua da ligação', u))
        q = u[3:] if p else u
        if q not in IDX and not q.startswith('/world/'): e.append(('página fora da busca', q))
    j = json.loads(re.search(r'ld\+json">(.*?)</script>', c, re.S)[1])
    if re.search('Tourist|touristType|FAQ|isAccessible', json.dumps(j)): e.append('dados do Google')
    if len(re.findall('ds-m-(?:hi|mid|lo)|ds-key', c)): e.append('meses')
    if c.count('—') > a.count('—') or re.search(r'  |\s[.,]|\.\.(?!\.)', limpa(re.sub('>\s*<', '><', c)).replace('   ', ' ')) and 0: e.append('pontuação')
    if l == 'fr' and re.search(r'\w [:;?!»]', re.sub(r"data-mm='.*?'|<script.*?</script>|<[^>]+>", '', c, flags=re.S)): e.append(('espaço francês', re.findall(r'.{20}\w [:;?!»]', re.sub(r"data-mm='.*?'|<script.*?</script>|<[^>]+>", '', c, flags=re.S))[:4]))
    fd = next(i for i in F[s]['itens'] if i['lingua'] == l)['fieldData']; achou = [m for x in (limpa(c.split('id="galeria"')[0]), json.dumps(j, ensure_ascii=False), fd['resumo'], fd['descricao-seo']) for m in re.findall(r'.{30}(?:' + VIAGEM[l] + r').{25}', x, re.I)]
    print(s, l, 'ERRO' if e else 'certo', e or '', '| a olhar:', achou); ruim += bool(e)
print('TUDO CERTO' if not ruim else f'{ruim} ERROS'); sys.exit(bool(ruim))
