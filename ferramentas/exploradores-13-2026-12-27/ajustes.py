"""Ajustes sobre os 13 perfis (27/12/2026). Os .py dos grupos NÃO mudam: tudo aqui é aplicado na memória por montar.py.
Quase tudo é foto: alt escrito depois de VER cada imagem, e legenda e crédito dizendo que há recorte. Cada troca exige que o texto antigo exista, e uma vez só."""
LG = ('pt', 'en', 'es', 'fr')
def L(pt, en, es, fr): return dict(pt=pt, en=en, es=es, fr=fr)
REC = L(' Recorte da WAS.', ' Cropped by WAS.', ' Recorte de la WAS.', ' Recadrage de la WAS.')
DESF = L(' Recorte da WAS, com as laterais desfocadas.', ' Cropped by WAS, with blurred sides.', ' Recorte de la WAS, con los lados desenfocados.', ' Recadrage de la WAS, avec les côtés floutés.')
def recorte(P, t=REC):
    "foto principal recortada por recortes.py: diz isso na legenda e no crédito"
    for l in LG:
        for o in (P['foto']['cap'], P['creditos'][0]['txt']): assert o[l].endswith('.'), o[l]; o[l] += t[l]
def troca(o, *pares):
    for l, (velho, novo) in zip(LG, pares): assert o[l].count(velho) == 1, (l, velho, o[l]); o[l] = o[l].replace(velho, novo)
def alt(P, *t, foto='foto'): P[foto]['alt'] = L(*t)
NOME_CMS = {}
# outros nomes, para o ligador. Fora de propósito: sobrenomes sozinhos (Barros, Acosta, Crean, Coudreau, Reis, Mehdi, Lizárraga, Reiche, Krafft) e "Manoel Urbano" (município do Acre)
VARIANTES = {
 'barros': ['Ribeiro de Barros', 'Comandante João Ribeiro de Barros'], 'acosta': ['Aida D’Acosta', 'Aida de Acosta Root', 'Aida Breckinridge', 'Aida de Acosta Breckinridge'],
 'crean': ['Thomas Crean'], 'octavie': ['Marie Octavie Coudreau', 'Octavie Renard-Coudreau', 'Madame Coudreau'],
 'nimuendaju': ['Curt Unckel', 'Nimuendajú', 'Curt Nimuendaju', 'Nimuendaju'], 'manuelurbano': ['Manoel Urbano da Encarnação'], 'thomazreis': ['Thomaz Reis', 'Major Thomaz Reis', 'Luiz Tomás Reis', 'Major Reis'],
 'guamanpoma': ['Guaman Poma', 'Guamán Poma', 'Guaman Poma de Ayala', 'Guamán Poma de Ayala', 'Huamán Poma', 'Waman Puma'],
 'mehdi': ['Amir Mahdi', 'Hunza Mehdi'], 'lizarraga': ['Agustín Lizárraga Ruiz', 'Agustin Lizarraga'], 'reiche': ['María Reiche', 'Maria Reiche-Grosse'], 'katia': ['Katia Conrad'], 'maurice': []}

def barros(P):
    recorte(P, DESF)
    alt(P, 'Retrato antigo de João Ribeiro de Barros jovem, de paletó e gravata, cabelo escuro penteado para trás e um leve sorriso', 'Old portrait of João Ribeiro de Barros as a young man, in jacket and tie, with dark swept-back hair and a slight smile', 'Retrato antiguo de João Ribeiro de Barros joven, de chaqueta y corbata, con el pelo oscuro hacia atrás y una leve sonrisa', 'Portrait ancien de João Ribeiro de Barros jeune, en veste et cravate, cheveux sombres coiffés en arrière et léger sourire')
    alt(P, 'O hidroavião Jahú parado na água, com o nome num casco e a frase “Já volto” no outro; há homens em cima dele, entre latas', 'The flying boat Jahú at rest on the water, with its name on one hull and “Já volto” (back soon) on the other; men are on top of it, among metal cans', 'El hidroavión Jahú quieto en el agua, con el nombre en un casco y la frase “Já volto” (ya vuelvo) en el otro; hay hombres encima, entre latas', 'L’hydravion Jahú immobile sur l’eau, son nom sur une coque et « Já volto » (je reviens) sur l’autre ; des hommes sont dessus, parmi des bidons', foto='foto2')
def acosta(P):
    troca(P['foto']['cap'], ('Aida de Acosta entre 1910 e 1915', 'No centro, Aida de Acosta entre 1910 e 1915'), ('Aida de Acosta between 1910 and 1915', 'In the centre, Aida de Acosta between 1910 and 1915'), ('Aida de Acosta entre 1910 y 1915', 'En el centro, Aida de Acosta entre 1910 y 1915'), ('Aida de Acosta entre 1910 et 1915', 'Au centre, Aida de Acosta entre 1910 et 1915')); recorte(P)
    alt(P, 'Aida de Acosta sorri, de chapéu com pluma, casaco escuro e luvas claras, entre dois homens de chapéu-coco, num campo com outras pessoas ao fundo', 'Aida de Acosta smiles, in a plumed hat, dark coat and pale gloves, between two men in bowler hats, on a field with other people behind', 'Aida de Acosta sonríe, con sombrero de pluma, abrigo oscuro y guantes claros, entre dos hombres de bombín, en un campo con más gente al fondo', 'Aida de Acosta sourit, chapeau à plume, manteau sombre et gants clairs, entre deux hommes en chapeau melon, sur un terrain où l’on voit d’autres personnes')
    alt(P, 'O dirigível nº 9 de Santos-Dumont no ar, acima das árvores; Aida de Acosta vai de pé no cesto, pequena sob o balão', 'Santos-Dumont’s airship No. 9 in the air above the trees; Aida de Acosta stands in the basket, small beneath the balloon', 'El dirigible n.º 9 de Santos-Dumont en el aire, sobre los árboles; Aida de Acosta va de pie en la cesta, pequeña bajo el globo', 'Le dirigeable nº 9 de Santos-Dumont en l’air, au-dessus des arbres ; Aida de Acosta est debout dans la nacelle, petite sous le ballon', foto='foto2')
def crean(P):
    recorte(P, DESF)
    alt(P, 'Tom Crean na neve, de capuz, cachimbo na boca e luvas de pele, com um par de esquis no ombro e um bastão na mão', 'Tom Crean in the snow, hooded, a pipe in his mouth and fur mitts on, with a pair of skis on his shoulder and a pole in his hand', 'Tom Crean en la nieve, con capucha, pipa en la boca y guantes de piel, con un par de esquís al hombro y un bastón en la mano', 'Tom Crean dans la neige, capuche, pipe à la bouche et moufles de fourrure, une paire de skis sur l’épaule et un bâton à la main')
    alt(P, 'Estátua de Tom Crean em metal esverdeado, encostada num bloco, num jardim de Annascaul, na Irlanda', 'Greenish metal statue of Tom Crean leaning against a block, in a garden in Annascaul, Ireland', 'Estatua de Tom Crean en metal verdoso, apoyada en un bloque, en un jardín de Annascaul, Irlanda', 'Statue de Tom Crean en métal verdâtre, appuyée contre un bloc, dans un jardin d’Annascaul, en Irlande', foto='foto2')
def octavie(P):
    recorte(P, DESF)
    alt(P, 'Octavie Coudreau de pé, de boina, cabelo comprido solto, casaco abotoado e calças, com uma mão no bolso, diante de um cenário de mar', 'Octavie Coudreau standing in a beret, long loose hair, buttoned jacket and trousers, one hand in her pocket, before a seascape backdrop', 'Octavie Coudreau de pie, con boina, pelo largo suelto, chaqueta abotonada y pantalones, una mano en el bolsillo, ante un decorado de mar', 'Octavie Coudreau debout, en béret, longs cheveux dénoués, veste boutonnée et pantalon, une main dans la poche, devant un décor de mer')
    alt(P, 'O rio Trombetas, no Pará, de água escura e parada, com a mata e as nuvens refletidas', 'The Trombetas River, in Pará, its dark, still water reflecting forest and clouds', 'El río Trombetas, en Pará, de agua oscura y quieta, con el bosque y las nubes reflejados', 'Le rio Trombetas, au Pará, eau sombre et calme où se reflètent la forêt et les nuages', foto='foto2')
def nimuendaju(P):
    alt(P, 'Casarão cor-de-rosa com varanda e escadaria, entre árvores, no parque do Museu Goeldi, em Belém', 'Pink mansion with a veranda and a flight of steps, among trees, in the park of the Goeldi Museum in Belém', 'Casona rosada con galería y escalinata, entre árboles, en el parque del Museo Goeldi, en Belém', 'Grande maison rose avec véranda et escalier, parmi les arbres, dans le parc du musée Goeldi, à Belém', foto='foto2')
    for l, e in zip(LG, (' e ', ' and ', ' y ', ' et ')):  # o mapa da WAS não tem ponto na capital paulista: tira do alt o último nome da lista
        a = P['mapa']['alt'][l]; i = a.rindex(e + 'São Paulo'); j = a[:i].rindex(', '); P['mapa']['alt'][l] = a[:j] + e + a[j + 2:i] + a[i + len(e + 'São Paulo'):]
def manuelurbano(P): pass
def thomazreis(P):
    P['nasc'] = ''  # 1878 ou 1879: a ficha explica, os dados para o Google ficam sem o ano
    alt(P, 'Foto antiga de oficiais do Exército brasileiro, de farda e casaco comprido, de pé na escadaria de um prédio; entre eles está o general Cândido Rondon', 'Old photograph of Brazilian Army officers in uniform and long coats, standing on the steps of a building; General Cândido Rondon is among them', 'Foto antigua de oficiales del Ejército brasileño, de uniforme y abrigo largo, de pie en la escalinata de un edificio; entre ellos está el general Cândido Rondon', 'Photo ancienne d’officiers de l’armée brésilienne, en uniforme et long manteau, debout sur les marches d’un bâtiment ; le général Cândido Rondon est parmi eux')
    alt(P, 'Homens Boe-Bororo com grandes cocares de penas azuis, vermelhas e amarelas; o da frente olha para o lado e outros sorriem atrás dele', 'Boe-Bororo men in large headdresses of blue, red and yellow feathers; the one in front looks to the side and others smile behind him', 'Hombres boe-bororo con grandes tocados de plumas azules, rojas y amarillas; el de delante mira hacia un lado y otros sonríen detrás', 'Hommes Boe-Bororo coiffés de grandes parures de plumes bleues, rouges et jaunes ; celui de devant regarde de côté, d’autres sourient derrière lui', foto='foto2')
def guamanpoma(P):
    recorte(P, DESF)
    alt(P, 'Desenho a tinta: um homem de chapéu largo e capa caminha com um bastão; atrás dele vem um cavalo, à frente vai um menino, e há dois cães', 'Ink drawing: a man in a broad hat and cloak walks with a staff; a horse follows him, a boy walks ahead, and there are two dogs', 'Dibujo a tinta: un hombre de sombrero ancho y capa camina con un bastón; detrás viene un caballo, delante va un niño, y hay dos perros', 'Dessin à l’encre : un homme au large chapeau et à la cape marche avec un bâton ; un cheval le suit, un garçon le précède, et il y a deux chiens')
def mehdi(P):
    recorte(P, DESF)
    alt(P, 'Amir Mehdi já idoso, de gorro de lã clara e casaco branco comprido, com medalhas no peito e a mão numa bengala', 'Amir Mehdi in old age, in a pale wool cap and long white coat, with medals on his chest and a hand on a walking stick', 'Amir Mehdi ya anciano, con gorro de lana claro y abrigo blanco largo, medallas en el pecho y la mano en un bastón', 'Amir Mehdi âgé, en bonnet de laine claire et long manteau blanc, des médailles sur la poitrine et la main sur une canne')
def lizarraga(P):
    recorte(P, DESF)
    alt(P, 'Retrato antigo de Agustín Lizárraga, de chapéu escuro de aba larga, bigode fino, paletó escuro e gravata avermelhada', 'Old portrait of Agustín Lizárraga, in a dark broad-brimmed hat, thin moustache, dark jacket and reddish tie', 'Retrato antiguo de Agustín Lizárraga, con sombrero oscuro de ala ancha, bigote fino, chaqueta oscura y corbata rojiza', 'Portrait ancien d’Agustín Lizárraga, chapeau sombre à large bord, fine moustache, veste sombre et cravate rougeâtre')
def reiche(P):
    P['foto']['cap'] = L('A fonte com a estátua que homenageia Maria Reiche, na praça de Vista Alegre, em Nasca. Não achamos retrato livre dela. Foto de Kevo287, 2016, CC BY-SA 4.0, via Wikimedia Commons.', 'The fountain with the statue honouring Maria Reiche, in the square of Vista Alegre, Nasca. We found no freely licensed portrait of her. Photo by Kevo287, 2016, CC BY-SA 4.0, via Wikimedia Commons.',
      'La fuente con la estatua que rinde homenaje a Maria Reiche, en la plaza de Vista Alegre, en Nasca. No encontramos un retrato libre de ella. Foto de Kevo287, 2016, CC BY-SA 4.0, vía Wikimedia Commons.', 'La fontaine et la statue en hommage à Maria Reiche, sur la place de Vista Alegre, à Nasca. Nous n’avons pas trouvé de portrait libre d’elle. Photo de Kevo287, 2016, CC BY-SA 4.0, via Wikimedia Commons.')
    recorte(P)
    alt(P, 'Fonte de pedra numa praça, com a estátua de uma mulher no alto, a mão na testa como quem olha ao longe, entre os dois lados de um arco avermelhado', 'Stone fountain in a square, topped by the statue of a woman with her hand to her forehead as if looking far away, between the two sides of a reddish arch', 'Fuente de piedra en una plaza, con la estatua de una mujer en lo alto, la mano en la frente como quien mira a lo lejos, entre los dos lados de un arco rojizo', 'Fontaine de pierre sur une place, surmontée de la statue d’une femme, la main au front comme pour regarder au loin, entre les deux côtés d’une arche rougeâtre')
def casal(P, outro, junto):
    "Katia e Maurice: a mesma foto do USGS, um recorte para cada"
    troca(P['foto']['cap'], *[(a, P['nome'] + (' ;' if l == 'fr' else ';')) for l, a in zip(LG, outro)])
    for l, t in zip(LG, junto): P['foto']['cap'][l] += DESF[l] + ' ' + t; P['creditos'][0]['txt'][l] += DESF[l]
def katia(P):
    casal(P, ('Katia e Maurice Krafft;', 'Katia and Maurice Krafft;', 'Katia y Maurice Krafft;', 'Katia et Maurice Krafft ;'), ('Na foto inteira, Maurice está ao lado dela.', 'In the full photo Maurice is beside her.', 'En la foto completa, Maurice está a su lado.', 'Sur la photo entière, Maurice est à côté d’elle.'))
    alt(P, 'Katia Krafft sorri, de gorro vermelho e óculos, com jaqueta clara de proteção e máscara contra gases pendurada no pescoço', 'Katia Krafft smiles, in a red knitted cap and glasses, with a pale protective jacket and a gas mask hanging from her neck', 'Katia Krafft sonríe, con gorro rojo y gafas, chaqueta clara de protección y una máscara antigás colgada del cuello', 'Katia Krafft sourit, en bonnet rouge et lunettes, veste de protection claire et masque à gaz suspendu au cou')
    alt(P, 'Vista aérea do monte Unzen, com o rastro cinza que desceu pelo vale até os campos e as casas', 'Aerial view of Mount Unzen, with the grey trail that ran down the valley to the fields and houses', 'Vista aérea del monte Unzen, con el rastro gris que bajó por el valle hasta los campos y las casas', 'Vue aérienne du mont Unzen, avec la traînée grise descendue par la vallée jusqu’aux champs et aux maisons', foto='foto2')
def maurice(P):
    casal(P, ('Maurice e Katia Krafft;', 'Maurice and Katia Krafft;', 'Maurice y Katia Krafft;', 'Maurice et Katia Krafft ;'), ('Na foto inteira, Katia está ao lado dele.', 'In the full photo Katia is beside him.', 'En la foto completa, Katia está a su lado.', 'Sur la photo entière, Katia est à côté de lui.'))
    alt(P, 'Maurice Krafft, de cabelo cacheado, olha para o lado, com jaqueta clara de proteção e máscara contra gases pendurada no pescoço', 'Maurice Krafft, curly-haired, looks to the side, in a pale protective jacket with a gas mask hanging from his neck', 'Maurice Krafft, de pelo rizado, mira hacia un lado, con chaqueta clara de protección y una máscara antigás colgada del cuello', 'Maurice Krafft, cheveux bouclés, regarde de côté, en veste de protection claire, un masque à gaz suspendu au cou')

def aplica(n, P, quando):
    globals()[n](P); P['publicado_em'] = quando
    return P
