"""Ajustes sobre os 16 perfis da Conta 2 (27/12/2026). Os .py da Conta 2 NÃO mudam: tudo aqui é aplicado na memória por montar.py.
Cada troca exige que o texto antigo exista, e uma vez só."""
LG = ('pt', 'en', 'es', 'fr')
def L(pt, en, es, fr): return dict(pt=pt, en=en, es=es, fr=fr)
def I(x): return L(x, x, x, x)

REC = L(' Recorte da WAS.', ' Cropped by WAS.', ' Recorte de la WAS.', ' Recadrage de la WAS.')
def recorte(P, i):
    "foto i (0 principal, 1 segunda) recortada por recortes.py: diz isso na legenda e no crédito"
    for l in LG:
        for o in (P['foto' if i == 0 else 'foto2']['cap'], P['creditos'][i]['txt']):
            assert o[l].endswith('.'), o[l]; o[l] += REC[l]
def troca(o, l, velho, novo):
    s = o[l]; assert s.count(velho) == 1, (l, velho, s.count(velho)); o[l] = s.replace(velho, novo)
def sec(P, i): return next(s for s in P['secoes'] if s['id'] == i)
def soma(P, i, k, t):
    "acrescenta uma frase ao fim do parágrafo k da seção i"
    ps = sec(P, i)['ps']
    for l in LG: ps[l][k] = ps[l][k] + ' ' + t[l]

# nome no CMS (título da página, cartões e ligador), quando muda por língua ou difere do nome no .py
NOME_CMS = {
 'enrique': L('Enrique de Malaca', 'Enrique of Malacca', 'Enrique de Malaca', 'Enrique de Malacca'),
 'therese': L('Teresa da Baviera', 'Therese of Bavaria', 'Teresa de Baviera', 'Thérèse de Bavière'),
 'ibnjubayr': L('Ibn Jubayr', 'Ibn Jubayr', 'Ibn Yubair', 'Ibn Jubayr'),
 'shirase': I('Nobu Shirase'), 'uemura': I('Naomi Uemura'), 'pardo': I('Luis Pardo')}
# outros nomes, para o ligador. Ficam de fora de propósito: "Pardo", "Sobral", "Barth", "North" e "Enrique" (são cidade, rio, ilha, ponto cardeal ou outra pessoa)
VARIANTES = {
 'pardo': ['Luis Pardo Villalón', 'Luis Alberto Pardo', 'Piloto Pardo'], 'sobral': ['alférez Sobral', 'José Sobral'],
 'faxian': ['Fa-Hien', 'Fa Hien', 'Fa-hsien', 'Fa Hsien', 'Fah-Hian'], 'ibnfadlan': ['Ahmad ibn Fadlan', 'Ibn Fadhlan', 'Ibn Faḍlān'],
 'enrique': ['Enrique de Malaca', 'Enrique of Malacca', 'Enrique de Malacca', 'Henrique de Malaca', 'Panglima Awang'],
 'barreto': ['Isabel Barreto de Castro'], 'dorugu': ['James Henry Dorugu'], 'barth': ['Henry Barth'],
 'shirase': ['Shirase Nobu', 'Shirase'], 'uemura': ['Uemura Naomi', 'Uemura'], 'north': [],
 'therese': ['Therese von Bayern', 'Teresa da Baviera', 'Therese da Baviera', 'Therese of Bavaria', 'Princess Therese of Bavaria', 'Teresa de Baviera', 'Thérèse de Bavière'],
 'cruls': ['Luís Cruls', 'Luis Cruls', 'Louis Cruls', 'Louis Ferdinand Cruls'], 'roquette': ['Roquette-Pinto', 'Edgar Roquette-Pinto', 'Roquette Pinto'],
 'evliya': ['Evliya Celebi', 'Evliya'], 'ibnjubayr': ['Ibn Jubair', 'Ibn Yubair', 'Ibn Djubayr']}

TRIB = '/court-of-history/first-around-the-world-elcano-or-enrique'
def pardo(P): pass
def sobral(P):
    # 27/12: Eduardo Ottone (Revista del Museo de La Plata) dá outro dia para o título de Uppsala
    n = P['certezas']['nao']; t = L('O dia do doutorado em Uppsala, em 1913: 31 de maio para Marenssi, 28 de maio para o geólogo Eduardo Ottone.', 'The day of his doctorate at Uppsala in 1913: 31 May for Marenssi, 28 May for the geologist Eduardo Ottone.',
      'El día del doctorado en Uppsala, en 1913: 31 de mayo para Marenssi, 28 de mayo para el geólogo Eduardo Ottone.', 'Le jour du doctorat à Uppsala, en 1913 : le 31 mai pour Marenssi, le 28 mai pour le géologue Eduardo Ottone.')
    for l in LG: n[l] = n[l] + [t[l]]
def faxian(P):
    P['morte'] = ''  # 422 é data convencional: a ficha explica, os dados para o Google ficam sem data de morte
    m = P['mapa']['txt']
    troca(m, 'pt', 'A linha vermelha é aproximada', 'A linha é aproximada'); troca(m, 'en', 'The red line is approximate', 'The line is approximate'); troca(m, 'es', 'La línea roja es aproximada', 'La línea es aproximada'); troca(m, 'fr', 'La ligne rouge est approximative', 'La ligne est approximative')
def ibnfadlan(P): pass
def enrique(P):
    m = P['mapa']['txt']
    troca(m, 'pt', 'O mapa é cortado no Atlântico, por isso a linha sai pela esquerda e volta pela direita. ', 'Do Pacífico em diante, a frota chega às Filipinas pelo leste, e Malaca fica logo a oeste: é esse pedaço que falta. ')
    troca(m, 'en', 'The map is cut in the Atlantic, so the line leaves on the left and returns on the right. ', 'Crossing the Pacific, the fleet reaches the Philippines from the east, and Malacca lies just to the west: that is the missing piece. ')
    troca(m, 'es', 'El mapa está cortado en el Atlántico, por eso la línea sale por la izquierda y vuelve por la derecha. ', 'Tras cruzar el Pacífico, la flota llega a Filipinas por el este, y Malaca queda justo al oeste: ese es el tramo que falta. ')
    troca(m, 'fr', 'La carte est coupée dans l’Atlantique : la ligne sort à gauche et revient à droite. ', 'Après le Pacifique, la flotte atteint les Philippines par l’est, et Malacca se trouve juste à l’ouest : c’est le morceau qui manque. ')
    a = P['mapa']['alt']
    troca(a, 'pt', 'Mapa-múndi centrado no Pacífico com', 'Mapa-múndi com'); troca(a, 'en', 'World map centred on the Pacific with', 'World map with'); troca(a, 'es', 'Mapamundi centrado en el Pacífico con', 'Mapamundi con'); troca(a, 'fr', 'Planisphère centré sur le Pacifique avec', 'Planisphère avec')
    # o caso do Tribunal foi ao ar depois de o perfil ser escrito
    soma(P, 'volta', 2, L(f'Os dois lados estão no caso [[Elcano ou Enrique|{TRIB}]], do Tribunal da História.', f'Both sides are set out in the case [[Elcano or Enrique|{TRIB}]], in our Court of History.',
      f'Los dos lados están en el caso [[Elcano o Enrique|{TRIB}]], del Tribunal de la Historia.', f'Les deux points de vue sont dans l’affaire [[Elcano ou Enrique|{TRIB}]], du Tribunal de l’Histoire.'))
    b = P['botoes']; i = next(k for k, x in enumerate(b) if x[1] == '/explorers/juan-sebastian-elcano')
    b[i] = [L('Julgue o caso: Elcano ou Enrique?', 'Judge the case: Elcano or Enrique?', 'Juzga el caso: ¿Elcano o Enrique?', 'Jugez l’affaire : Elcano ou Enrique ?'), TRIB]
def barreto(P): recorte(P, 0)
def dorugu(P): recorte(P, 1)
def barth(P):
    recorte(P, 0); a = P['foto']['alt']  # a assinatura "H. Barth Dr." ficou fora: está colada ao carimbo da biblioteca
    troca(a, 'pt', '; embaixo, a assinatura “H. Barth Dr.”', ''); troca(a, 'en', '; below, the signature “H. Barth Dr.”', ''); troca(a, 'es', '; abajo, la firma “H. Barth Dr.”', ''); troca(a, 'fr', ' ; en bas, la signature « H. Barth Dr. »', '')
def shirase(P):
    f = P['fatos'][1]  # outros sites dão 13 de junho: é a mesma data no calendário antigo do Japão (13º dia do 6º mês do 1º ano Bunkyū)
    f['pt'] += '. No calendário antigo do país, 13 do sexto mês'; f['en'] += '. In the country’s old calendar, the 13th of the sixth month'; f['es'] += '. En el antiguo calendario del país, el 13 del sexto mes'; f['fr'] += '. Dans l’ancien calendrier du pays, le 13 du sixième mois'
def uemura(P):
    m = P['mapa']['txt']
    troca(m, 'pt', 'a saída para o Polo Norte, que fica além da borda do mapa, e', 'a ida ao Polo Norte e'); troca(m, 'en', 'the start for the North Pole, which lies beyond the edge of the map, and', 'the way to the North Pole and')
    troca(m, 'es', 'la salida hacia el Polo Norte, que queda más allá del borde del mapa, y', 'la ida al Polo Norte y'); troca(m, 'fr', 'le départ pour le pôle Nord, situé au-delà du bord de la carte, et', 'la route du pôle Nord et')
def north(P): recorte(P, 0)
def therese(P):
    # 27/12/2026, 21h: busto dela em domínio público, no lugar da paisagem do rio Doce (pedido do Alberto: "tenta achar alguma coisa")
    P['foto'] = dict(alt=L('Busto em mármore claro de uma mulher de perfil, com o cabelo preso no alto, gola de babado e um laço no peito', 'Pale marble bust of a woman in profile, with her hair pinned up, a ruffled collar and a bow on her chest', 'Busto de mármol claro de una mujer de perfil, con el pelo recogido en alto, cuello de volantes y un lazo en el pecho', 'Buste en marbre clair d’une femme de profil, cheveux relevés, col à volants et nœud sur la poitrine'),
      cap=L('Teresa da Baviera num busto do escultor Wilhelm von Rümann (1850 a 1906). Domínio público, via Wikimedia Commons.', 'Therese of Bavaria in a bust by the sculptor Wilhelm von Rümann (1850–1906). Public domain, via Wikimedia Commons.', 'Teresa de Baviera en un busto del escultor Wilhelm von Rümann (1850-1906). Dominio público, vía Wikimedia Commons.', 'Thérèse de Bavière, buste du sculpteur Wilhelm von Rümann (1850-1906). Domaine public, via Wikimedia Commons.'))
    P['creditos'][0] = dict(txt=L('Busto de Teresa da Baviera, de Wilhelm von Rümann. Domínio público.', 'Bust of Therese of Bavaria, by Wilhelm von Rümann. Public domain.', 'Busto de Teresa de Baviera, de Wilhelm von Rümann. Dominio público.', 'Buste de Thérèse de Bavière, par Wilhelm von Rümann. Domaine public.'), arquivo='Wilhelm von Rümann - Prinzessin Therese von Bayern.jpg')
    recorte(P, 0)
    troca(P['headline'], 'pt', 'Therese da Baviera', 'Teresa da Baviera')
    a = P['mapa']['alt']; troca(a, 'pt', 'linha tracejada', 'linha'); troca(a, 'en', 'a dashed line', 'a line'); troca(a, 'es', 'una línea discontinua', 'una línea'); troca(a, 'fr', 'une ligne en pointillé', 'une ligne')
    m = P['mapa']['txt']
    for l, t in L(' Dois pontos mostram a viagem de 1898: o Chimborazo e os cemitérios do litoral do Peru.', ' Two points show the journey of 1898: Chimborazo and the cemeteries on the coast of Peru.', ' Dos puntos muestran el viaje de 1898: el Chimborazo y los cementerios de la costa del Perú.', ' Deux points montrent le voyage de 1898 : le Chimborazo et les cimetières de la côte du Pérou.').items(): m[l] += t
def cruls(P):
    recorte(P, 0)
    m = P['mapa']['txt']
    troca(m, 'pt', 'e a nascente do Javari, na fronteira amazônica, em 1901', 'e a fronteira do Javari, na Amazônia, em 1901, com posição só aproximada'); troca(m, 'en', 'and the source of the Javari, on the Amazon border, in 1901', 'and the Javari border, in the Amazon, in 1901, in an approximate position only')
    troca(m, 'es', 'y la naciente del Javari, en la frontera amazónica, en 1901', 'y la frontera del Javari, en la Amazonia, en 1901, con posición solo aproximada'); troca(m, 'fr', 'et la source du Javari, à la frontière amazonienne, en 1901', 'et la frontière du Javari, en Amazonie, en 1901, à une position seulement approximative')
def roquette(P): pass
def evliya(P):
    pass
def ibnjubayr(P):
    P['nasc'], P['morte'] = '1145', '1217'  # só o ano nos dados para o Google: o dia do nascimento varia (31/8 ou 1/9) e o da morte também (29/11 ou 29/9)

def aplica(n, P, quando):
    globals()[n](P); P['publicado_em'] = quando
    return P
