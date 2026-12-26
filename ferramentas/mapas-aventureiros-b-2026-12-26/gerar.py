"""Mapas dos perfis de Mike O'Shea, Igor Bely, Beto Pandiani e Alexandre Socci com os dados do lote 11 (26/12/2026).
Uso: python3 -B gerar.py   Grava dois arquivos novos em v1/mini/ e não toca em nenhum publicado:
  mini-mapa-v74.js  -> mini-mapa-aventureiros-v1.js (é o que o modelo Aventureiros chama)
  mini-mapa-v142.js -> mini-mapa-v143.js            (modelo Grandes exploradores; só para a base seguinte sair certa)
Toda troca exige o texto antigo exato. Para se algo não bater."""
import base64, copy, hashlib, json, os
V = '/home/claude/was-mapa-dados/v1/mini/'; N = '\u00a0'
def q(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
def troca(o, k, de, para):
    """de/para: texto inteiro (dict) por língua. A língua que faltava (o mapa usava o português) entra."""
    x = o[k]
    for l in ('pt', 'en', 'es', 'fr'):
        if l in de: assert x.get(l) == de[l], (l, x.get(l), de[l])
        else: assert l not in x, (l, x)
    o[k] = {**x, **para}
def parte(o, k, tr):
    for l, (a, d) in tr.items():
        assert o[k][l].count(a) == 1, (l, a, o[k][l]); o[k][l] = o[k][l].replace(a, d)
def ponto(c, nome):
    r = [p for p in c['pts'] if p[2]['pt'] == nome]; assert len(r) == 1, nome; return r[0]
def linha(c, ini):
    r = [x for x in c['lin'] if x['n']['pt'].startswith(ini)]; assert len(r) == 1, ini; return r[0]
def muda(C):
    # Mike O'Shea
    m = C['mike-oshea']
    jun, mai = q('Junho de 2014', 'June 2014', 'Junio de 2014', 'Juin 2014'), q('Maio de 2014', 'May 2014', 'Mayo de 2014', 'Mai 2014')
    p = ponto(m, 'Mizen Head'); troca(p, 4, jun, mai)
    parte(p, 5, {'pt': ('Ponto mais ao sul da Irlanda', 'Extremo sudoeste da Irlanda'), 'en': ('Ireland’s most southerly point', 'In the far southwest of Ireland'),
                 'es': ('Punto más al sur de Irlanda', 'Extremo suroeste de Irlanda'), 'fr': ('Point le plus au sud de l’Irlande', 'Extrême sud-ouest de l’Irlande')})
    p = ponto(m, 'Malin Head'); troca(p, 4, jun, mai)
    parte(p, 5, {'pt': ('Ponto mais ao norte da Irlanda', 'Extremo norte da Irlanda'), 'en': ('Ireland’s most northerly point', 'In the far north of Ireland'),
                 'es': ('Punto más al norte de Irlanda', 'Extremo norte de Irlanda'), 'fr': ('Point le plus au nord de l’Irlande', 'Extrême nord de l’Irlande')})
    p = ponto(m, 'Calota da Groenlândia')
    parte(p, 5, {'pt': ('Travessia de cerca de 575 km de trenó de cães, numa equipe de seis.', 'Travessia com esquis e trenós de cães, cerca de 570 km em 24 dias.'),
                 'en': ('Crossing of about 575 km by dog sled, in a team of six.', 'Crossing on skis with dog sleds, about 570 km in 24 days.'),
                 'es': ('Travesía de unos 575 km en trineo de perros, en un equipo de seis.', 'Travesía con esquís y trineos de perros, unos 570 km en 24 días.'),
                 'fr': ('Traversée d’environ 575 km en traîneau à chiens, dans une équipe de six.', 'Traversée à ski, avec des traîneaux à chiens, environ 570 km en 24 jours.')})
    troca(ponto(m, 'Possession Bay'), 4, {l: '2015–2016' for l in ('pt', 'en', 'es')}, q('Fim de 2015', 'Late 2015', 'Fines de 2015', 'Fin 2015'))
    # Rota Polar: até onde foi e de quem é a conta de 3.100 km (Igor e Beto)
    nome = (q('2022: Rota Polar, a Passagem Noroeste', '2022: Polar Route, the Northwest Passage', '2022: Ruta Polar, el Paso del Noroeste', f'2022{N}: Rota Polar, le passage du Nord-Ouest'),
            q('2022: Rota Polar, a Passagem Noroeste até Arctic Bay', '2022: Polar Route, the Northwest Passage as far as Arctic Bay', '2022: Ruta Polar, el Paso del Noroeste hasta Arctic Bay', f'2022{N}: Rota Polar, le passage du Nord-Ouest jusqu’à Arctic Bay'))
    fim = {'pt': ('quilômetros sem barco', 'quilômetros, segundo a expedição, sem barco'), 'en': ('kilometres with no support', 'kilometres, by the expedition’s own count, with no support'),
           'es': ('kilómetros sin barco', 'kilómetros, según la expedición, sin barco'), 'fr': ('kilomètres sans bateau', 'kilomètres, selon l’expédition, sans bateau')}
    # igor-bely e o endereço antigo igor-belly
    for s in ('igor-bely', 'igor-belly'):
        i = C[s]; r = linha(i, '2022: Rota Polar'); troca(r, 'n', *nome)
        parte(r, 'd', {'pt': ('pela Passagem Noroeste, sem barco', 'pela Passagem Noroeste, segundo a expedição, sem barco'),
                       'en': ('through the Northwest Passage, with no support', 'through the Northwest Passage, by the expedition’s own count, with no support'),
                       'es': ('por el Paso del Noroeste, sin barco', 'por el Paso del Noroeste, según la expedición, sin barco'),
                       'fr': ('par le passage du Nord-Ouest, sans bateau', 'par le passage du Nord-Ouest, selon l’expédition, sans bateau')})
        parte(ponto(i, 'Arctic Bay'), 5, fim)
        parte(linha(i, '2013'), 'd', {'es': ('el primer viaje de la pareja sin', 'el primer viaje del dúo sin')})
    b = C['beto-pandiani'][2]; r = linha(b, '2022: Rota Polar'); troca(r, 'n', *nome); parte(r, 'd', fim); parte(ponto(b, 'Arctic Bay'), 5, fim)
    # Socci: só o aviso da lava, com a mesma frase do perfil (USGS, 28/7/2016)
    p = ponto(C['alexandre-socci'][0], 'Kilauea, Havaí')
    for l, f in q('Não repita: a lava que entra no mar solta vapor ácido e pode causar explosões.', 'Do not try this: lava entering the ocean gives off acidic steam and can cause explosions.',
                  'No lo repitas: la lava que entra en el mar desprende vapor ácido y puede causar explosiones.',
                  f'À ne pas imiter{N}: la lave qui entre dans la mer dégage une vapeur acide et peut provoquer des explosions.').items():
        assert p[5][l].endswith('.') and f not in p[5][l]; p[5][l] += ' ' + f
def folhas(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from folhas(v, f'{p}.{k}')
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from folhas(v, f'{p}[{i}]')
    else: yield p, o
DIF = 'dados do lote de 26/12/2026 nos mapas de Mike O’Shea (maio de 2014, extremo sudoeste, Groenlândia com esquis e trenós, 570 km em 24 dias, fim de 2015), Igor Bely e Beto Pandiani (Passagem Noroeste até Arctic Bay; 3.100 km segundo a expedição) e Alexandre Socci (aviso da lava). Código igual.'
for de, para, topo in (
    ('mini-mapa-v74', 'mini-mapa-aventureiros-v1', f'/* mini-mapa-aventureiros-v1 (26/12/2026): SÓ para o modelo Aventureiros. = mini-mapa-v74 + {DIF} Gerador: ferramentas/mapas-aventureiros-b-2026-12-26/gerar.py. Desfazer: voltar o rodapé do modelo para mini-mapa-v74.js. */\n'),
    ('mini-mapa-v142', 'mini-mapa-v143', f'/* mini-mapa-v143 (26/12/2026): = mini-mapa-v142 + {DIF} Gerador: ferramentas/mapas-aventureiros-b-2026-12-26/gerar.py. Desfazer: voltar para mini-mapa-v142.js. */\n')):
    src = open(f'{V}{de}.js', encoding='utf8', newline='').read(); a = src.index('const CFG=') + 10
    C, n = json.JSONDecoder().raw_decode(src[a:]); D = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':')); assert D(C) == src[a:a + n]
    novo = copy.deepcopy(C); muda(novo); saida = topo + src[:a] + D(novo) + src[a + n:]
    x, y = dict(folhas(C)), dict(folhas(novo)); dif = [k for k in y if x.get(k) != y[k]]; assert not set(x) - set(y)
    assert not any(c in y[k] for k in dif for c in '—"<>')
    f = f'{V}{para}.js'
    if os.path.exists(f): assert open(f, encoding='utf8', newline='').read() == saida, f'{f} já existe e é diferente'
    else: open(f, 'w', encoding='utf8', newline='').write(saida)
    print(f'== {para}: {len(dif)} textos; sha384-' + base64.b64encode(hashlib.sha384(saida.encode()).digest()).decode())
    if '74' in de:
        for k in dif: print(k, '\n   -', x.get(k), '\n   +', y[k])
