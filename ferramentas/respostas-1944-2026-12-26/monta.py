"""Respostas do Alberto de 26/12/2026, 19h44: monta as filas públicas. Uso: python3 -B monta.py (confere tudo e reescreve as filas).
A do Waldemar (respostas-1944-reservada.json) é feita fora do repositório, porque leva dado pessoal."""
from comum import *
HISTO = '64deae254b5dc28b318043ce'  # Uma foto, uma história
AVISO = 'SÓ COM SEGUNDA LEITURA. gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>; gravar só com PODE GRAVAR.'
marcas = lambda v: re.findall('<[^>]*>', v)

def aplica(v, pares, onde):
    n = v
    for a, d in pares:
        assert v.count(a) == 1 and n.count(a) == 1, (onde, v.count(a), a[:70])
        assert a != d and not re.search('[—–]', d) and a.count("'") == d.count("'") and a.count('"') == d.count('"'), (onde, d)
        n = n.replace(a, d)
    assert marcas(v) == marcas(n), onde
    for t in re.findall(r"ld\+json['\"]>(.*?)</script>", n, flags=re.S) + re.findall(r"data-mm='([^']*)'", n): json.loads(t)
    return n

class Fila:
    def __init__(s, nome, col, aviso=''): s.nome, s.col, s.aviso, s.itens = nome, col, (aviso + ' ' + AVISO).strip(), []
    def corpo(s, i, slug, l, pares):
        v = ATUAL[i, l]['corpo']; aplica(v, pares, (slug, l))
        s.itens.append({'id': i, 'cmsLocaleId': LOC[l], 'slug': slug, 'lingua': l, 'antes_sha256': {'corpo': h(v)}, 'fieldData': {}, 'trocas': [{'antes': a, 'depois': d} for a, d in pares]})
    def campos(s, i, slug, l, porcampo):  # o gravar.py só faz "trocas" em corpo: nos outros campos vai o texto inteiro
        fd, novos = ATUAL[i, l], {}
        for c, pares in porcampo.items():
            novos[c] = aplica(fd[c], pares, (slug, l, c)); assert '@' not in novos[c] and 'fora da copia' not in novos[c]
        s.itens.append({'id': i, 'cmsLocaleId': LOC[l], 'slug': slug, 'lingua': l, 'antes_sha256': {c: h(fd[c]) for c in novos}, 'fieldData': novos})
    def salva(s):
        s.itens.sort(key=lambda i: (i['id'], LS.index(i['lingua']))); assert len({(i['id'], i['cmsLocaleId']) for i in s.itens}) == len(s.itens)
        json.dump({'colecao': s.col, 'aviso': s.aviso, 'itens': s.itens}, open(f'{FI}{s.nome}.json', 'w'), ensure_ascii=False, indent=1)
        print(s.nome, len(s.itens), 'itens')

# ---------- Aconcágua: 7.000 m é a altitude do voo; o cume tem 6.961 m ----------
AL, GA, HI, GU = '64deae264b5dc28b318046fb', '64deae264b5dc28b318046ce', '64deae264b5dc28b3180473a', '6b08534b6a462c6b86fb4629'
PERFIL = {
 'pt': [('fotografou o Aconcágua da porta aberta de um helicóptero de resgate, de frente para o cume, a cerca de 7 mil metros de altitude e com frio de uns 20 graus negativos.',
         'fotografou o Aconcágua, de 6.961 metros, da porta aberta de um helicóptero de resgate, de frente para o cume e com frio de uns 20 graus negativos. Durante o voo, o helicóptero atingiu 7.000 metros de altitude. O piloto, Horacio Freschi, contou que Alberto foi a única pessoa que ele levou até lá para fotografar. Por isso, talvez Alberto seja o único fotógrafo com fotos assim.'),
        ("'>7 mil m</div><div class='dw-stat-t'>de altitude no voo diante do Aconcágua<", "'>7.000 m</div><div class='dw-stat-t'>altitude do voo diante do Aconcágua, que tem 6.961 m<")],
 'en': [('photographed Aconcagua from the open door of a rescue helicopter, facing the summit, at about 7,000 metres and in roughly minus 20 degrees Celsius.',
         'photographed Aconcagua, which is 6,961 metres high, from the open door of a rescue helicopter, facing the summit and in roughly minus 20 degrees Celsius. During the flight, the helicopter reached an altitude of 7,000 metres. The pilot, Horacio Freschi, said that Alberto was the only person he ever took there to take photographs. That is why Alberto may be the only photographer with photos like these.'),
        ("'>7,000 m</div><div class='dw-stat-t'>altitude of the flight facing Aconcagua<", "'>7,000 m</div><div class='dw-stat-t'>altitude of the flight facing Aconcagua, which is 6,961 m high<")],
 'es': [('fotografió el Aconcagua desde la puerta abierta de un helicóptero de rescate, frente a la cumbre, a unos 7.000 metros de altitud y con un frío de unos 20 grados bajo cero.',
         'fotografió el Aconcagua, de 6.961 metros, desde la puerta abierta de un helicóptero de rescate, frente a la cumbre y con un frío de unos 20 grados bajo cero. Durante el vuelo, el helicóptero alcanzó los 7.000 metros de altitud. El piloto, Horacio Freschi, contó que Alberto fue la única persona que él llevó hasta allí para fotografiar. Por eso, quizá Alberto sea el único fotógrafo con fotos así.'),
        ("'>7.000 m</div><div class='dw-stat-t'>de altitud en el vuelo frente al Aconcagua<", "'>7.000 m</div><div class='dw-stat-t'>altitud del vuelo frente al Aconcagua, que mide 6.961 m<")],
 'fr': [('photographié l’Aconcagua depuis la porte ouverte d’un hélicoptère de secours, face au sommet, à environ 7 000 mètres d’altitude et par un froid d’environ moins 20 degrés.',
         'photographié l’Aconcagua, haut de 6 961 mètres, depuis la porte ouverte d’un hélicoptère de secours, face au sommet et par un froid d’environ moins 20 degrés. Pendant le vol, l’hélicoptère a atteint 7 000 mètres d’altitude. Le pilote, Horacio Freschi, a raconté qu’Alberto est la seule personne qu’il ait emmenée jusque-là pour photographier. Alberto est donc peut-être le seul photographe à avoir de telles photos.'),
        ("'>7 000 m</div><div class='dw-stat-t'>d’altitude lors du vol face à l’Aconcagua<", "'>7 000 m</div><div class='dw-stat-t'>altitude du vol face à l’Aconcagua, qui culmine à 6 961 m<")]}
GALERIA = {
 'pt': ('de um helicóptero de resgate, que nos levou a uma grande altitude, proporcionando uma visão única do cume do Aconcágua.', 'de um helicóptero de resgate, que atingiu 7.000 metros de altitude durante o voo. O cume do Aconcágua tem 6.961 metros, e a visão que tive dele foi única.'),
 'en': ('from a rescue helicopter that took us to a great altitude, giving a unique view of the summit of Aconcagua.', 'from a rescue helicopter that reached an altitude of 7,000 meters during the flight. The summit of Aconcagua is 6,961 meters high, and I had a unique view of it.'),
 'es': ('desde un helicóptero de rescate que nos llevó a gran altitud, con una vista única de la cumbre del Aconcagua.', 'desde un helicóptero de rescate que alcanzó los 7.000 metros de altitud durante el vuelo. La cumbre del Aconcagua está a 6.961 metros, y la vista que tuve de ella fue única.'),
 'fr': ('depuis un hélicoptère de secours qui nous a emmenés à très haute altitude, avec une vue unique sur le sommet de l’Aconcagua.', 'depuis un hélicoptère de secours qui a atteint 7 000 mètres d’altitude pendant le vol. Le sommet de l’Aconcagua culmine à 6 961 mètres, et la vue que j’en ai eue était unique.')}
GUIA = {
 'pt': [('O cume do Aconcágua visto de um helicóptero de resgate, a cerca de 7 mil metros.', 'O cume do Aconcágua, a 6.961 metros, visto de um helicóptero de resgate que atingiu 7.000 metros de altitude durante o voo.'),
        ('de um helicóptero de resgate a cerca de 7 mil metros, de frente para o cume.', 'de um helicóptero de resgate que atingiu 7.000 metros durante o voo, de frente para o cume, que tem 6.961 metros.')],
 'en': [('The summit of Aconcagua seen from a rescue helicopter at about 7,000 metres.', 'The summit of Aconcagua, at 6,961 metres, seen from a rescue helicopter that reached an altitude of 7,000 metres during the flight.'),
        ('of a rescue helicopter at about 7,000 metres, facing the summit.', 'of a rescue helicopter that reached 7,000 metres during the flight, facing the summit, which is 6,961 metres high.')],
 'es': [('La cumbre del Aconcagua vista desde un helicóptero de rescate, a unos 7.000 metros.', 'La cumbre del Aconcagua, a 6.961 metros, vista desde un helicóptero de rescate que alcanzó los 7.000 metros de altitud durante el vuelo.'),
        ('de un helicóptero de rescate a unos 7.000 metros, frente a la cumbre.', 'de un helicóptero de rescate que alcanzó los 7.000 metros durante el vuelo, frente a la cumbre, que está a 6.961 metros.')],
 'fr': [('Le sommet de l’Aconcagua vu d’un hélicoptère de secours, à environ 7 000 mètres.', 'Le sommet de l’Aconcagua, à 6 961 mètres, vu d’un hélicoptère de secours qui a atteint 7 000 mètres d’altitude pendant le vol.'),
        ('d’un hélicoptère de secours à environ 7 000 mètres, face au sommet.', 'd’un hélicoptère de secours qui a atteint 7 000 mètres pendant le vol, face au sommet, qui culmine à 6 961 mètres.')]}
HISTORIA = {  # (descrição de busca, frase da altitude, frase do "talvez")
 'pt': [(', a 7 mil metros e cerca de -20 °C.', ', que atingiu 7.000 metros no voo.'), ('que nos levou a 7 mil metros de altitude, de onde vimos o cume do Aconcágua (por cima!).', 'que atingiu 7.000 metros de altitude durante o voo, de onde vimos o cume do Aconcágua, de 6.961 metros (por cima!).'),
        ('a partir da porta aberta de um helicóptero. Foi', 'a partir da porta aberta de um helicóptero. Segundo o piloto, Horacio Freschi, fui a única pessoa que ele levou até lá para fotografar. Foi')],
 'en': [(', at 7,000 meters and about -20 °C.', ' that reached 7,000 meters in flight.'), ('that carried us up to 7,000 meters, from where we saw the summit of Aconcagua (from above!).', 'that reached an altitude of 7,000 meters during the flight, from where we saw the summit of Aconcagua, at 6,961 meters (from above!).'),
        ('from the open door of a helicopter. It was', 'from the open door of a helicopter. According to the pilot, Horacio Freschi, I was the only person he ever took there to take photographs. It was')],
 'es': [(', a 7000 metros y unos -20 °C.', ' que alcanzó los 7.000 metros en vuelo.'), ('que nos llevó a 7.000 metros de altitud, desde donde vimos la cumbre del Aconcagua (¡desde arriba!).', 'que alcanzó los 7.000 metros de altitud durante el vuelo, desde donde vimos la cumbre del Aconcagua, a 6.961 metros (¡desde arriba!).'),
        ('desde la puerta abierta de un helicóptero. Fue', 'desde la puerta abierta de un helicóptero. Según el piloto, Horacio Freschi, fui la única persona que él llevó hasta allí para fotografiar. Fue')],
 'fr': [(', à 7 000 m et environ -20 °C.', ' qui a atteint 7 000 m en vol.'), ('qui nous a emmenés à 7 000 mètres d’altitude, d’où nous avons vu le sommet de l’Aconcagua (d’en haut !).', 'qui a atteint 7 000 mètres d’altitude pendant le vol, d’où nous avons vu le sommet de l’Aconcagua, à 6 961 mètres (d’en haut !).'),
        ('depuis la porte ouverte d’un hélicoptère. Le moment', 'depuis la porte ouverte d’un hélicoptère. Selon le pilote, Horacio Freschi, je suis la seule personne qu’il ait emmenée jusque-là pour photographier. Le moment')]}

def acha(v, a, d):
    """Aceita espaço comum ou fixo no texto de hoje; em francês o texto novo leva espaço fixo nos números e antes de dois-pontos e exclamação."""
    m = re.findall('[ \u00a0\u202f]'.join(re.escape(p) for p in a.split(' ')), v); assert len(m) == 1, (len(m), a[:60])
    d = re.sub(r'(?<=\d) (?=\d{3}\b)', N, d) if '’' in d or ' 000 m' in d else d
    return m[0], re.sub(r'(?<=\d) (?=m\b|mètres)', N, d).replace(' !)', N + '!)') if re.search(r'\d\u00a0\d{3}', d) else d

if __name__ == '__main__':
    f1, f2, f3, f4 = Fila('respostas-1944-aconcagua-perfil', AV), Fila('respostas-1944-aconcagua-galeria', GAL), Fila('respostas-1944-aconcagua-guia', DEST), Fila('respostas-1944-aconcagua-historia', HISTO, 'OPCIONAL: o Alberto não citou esta página; é a mesma altitude, na história "Porta Aberta nas Alturas".')
    for l in LS:
        c = ATUAL[AL, l]['corpo']; f1.corpo(AL, 'al-andrich', l, [acha(c, *p) for p in PERFIL[l]])
        f2.campos(GA, 'monte-aconcagua-aereo', l, {k: [acha(ATUAL[GA, l][k], *GALERIA[l])] for k in ('descricao-rte', 'descricao-html')})
        c = ATUAL[GU, l]['corpo']; f3.corpo(GU, 'aconcagua', l, [acha(c, *p) for p in GUIA[l]])
        r, a, t = HISTORIA[l]; x = ATUAL[HI, l]
        f4.campos(HI, 'porta-aberta-nas-alturas', l, {'leading-de-destaque-do-texto': [acha(x['leading-de-destaque-do-texto'], *r)], 'historia': [acha(x['historia'], *a), acha(x['historia'], *t)], 'historia-html': [acha(x['historia-html'], *a), acha(x['historia-html'], *t)]})
        print(l, len(f4.itens[-1]['fieldData']['leading-de-destaque-do-texto']), f4.itens[-1]['fieldData']['leading-de-destaque-do-texto'])
    for f in (f1, f2, f3, f4): f.salva()
    # ---------- Rota Polar: no perfil do Socci, a foto do cartão (Arctic Bay) é do Igor ----------
    SO = '64deae264b5dc28b31804755'; f5 = Fila('respostas-1944-credito-socci', AV)
    CART = {'pt': ' (foto do cartão da reportagem: Igor Bely / WAS / Rota Polar)', 'en': ' (photo on the story card: Igor Bely / WAS / Rota Polar)', 'es': ' (foto de la tarjeta del reportaje: Igor Bely / WAS / Rota Polar)', 'fr': f' (photo de la carte du reportage{N}: Igor Bely / WAS / Rota Polar)'}
    for l in LS:
        c = ATUAL[SO, l]['corpo']; assert c.count('rp-arctic-bay') == 2 and 'rp-g' not in c and 'rp-igloo' not in c
        m = re.findall(r'Alexandre Socci / WAS / Rota Polar[ \u00a0]?; Brejões', c); assert len(m) == 1
        f5.corpo(SO, 'alexandre-socci', l, [(m[0], m[0].replace('Rota Polar', 'Rota Polar' + CART[l], 1))])
    f5.salva()
    # ---------- Livros: o crédito já foi trocado em 24/12, 23h45; fila só de leitura, para provar ----------
    f6 = Fila('respostas-1944-conferir-creditos-livros', LIV, 'SÓ LEITURA: rodar o gravar.py em teste e a trava. PODE GRAVAR quer dizer que os créditos já estão certos. NÃO GRAVAR.')
    for (i, l), fd in ATUAL.items():
        if COL.get(i) != LIV: continue
        certos = {c: v.replace('Igor Bely / Rota Polar', 'Igor Bely / WAS / Rota Polar') for c, v in fd.items() if isinstance(v, str) and 'Igor Bely / Rota Polar' in v}
        if certos: f6.itens.append({'id': i, 'cmsLocaleId': LOC[l], 'slug': 'livro ' + i[-5:], 'lingua': l, 'antes_sha256': {c: h(v) for c, v in certos.items()}, 'fieldData': {}})
    f6.salva()
