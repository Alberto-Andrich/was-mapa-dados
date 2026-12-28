"""Ajustes sobre os 23 perfis (28/12/2026). Os .py de origem NÃO mudam: tudo aqui é aplicado na memória por comum.carrega().
Quase tudo é foto: alt escrito depois de VER cada imagem; autor e licença lidos na API do Commons em 28/12/2026; recorte dito na legenda e no crédito.
Troca de texto exige que a frase antiga exista, e uma vez só: se um leitor mexer nela, o script para e diz qual."""
LG = ('pt', 'en', 'es', 'fr')
def L(pt, en, es, fr): return dict(pt=pt, en=en, es=es, fr=fr)
def I(x): return L(x, x, x, x)
REC = L(' Recorte da WAS.', ' Cropped by WAS.', ' Recorte de la WAS.', ' Recadrage de la WAS.')
DESF = L(' Recorte da WAS, com as laterais desfocadas.', ' Cropped by WAS, with blurred sides.', ' Recorte de la WAS, con los lados desenfocados.', ' Recadrage de la WAS, avec les côtés floutés.')
FT = ('foto', 'foto2')
def recorte(P, i):
    "foto i do corpo (0 principal, 1 segunda) sem margem de papel, moldura ou carimbo: diz isso na legenda e no crédito"
    P.setdefault('_rec', set()).add(i)
    for l in LG:
        for o in (P[FT[i]]['cap'], P['creditos'][i]['txt']): assert o[l].endswith('.'), o[l]; o[l] += REC[l]
def troca(o, *pares):
    for l, (velho, novo) in zip(LG, pares): assert o[l].count(velho) == 1, ('o texto de origem mudou: rever ajustes.py', l, velho, o[l][:200]); o[l] = o[l].replace(velho, novo)
def alt(P, i, *t): P[FT[i]]['alt'] = L(*t)
def cap(P, i, *t): P[FT[i]]['cap'] = L(*t)
def cred(P, i, *t): P['creditos'][i]['txt'] = L(*t)
def sec(P, i): return next(s for s in P['secoes'] if s['id'] == i)
VIA = L(' via Wikimedia Commons.', ' via Wikimedia Commons.', ' vía Wikimedia Commons.', ' via Wikimedia Commons.')

NOME_CMS = {}
# outros nomes, para o ligador. Fora de propósito os sobrenomes sozinhos: são rua, rio, ilha, monte, ministro ou outra pessoa (Hooker, Hayes, Kane, Capelo, Roosevelt, Müller, Chagas...)
VARIANTES = {
 'haeckel': ['Ernst Häckel', 'Haeckel'], 'maclay': ['Miklouho-Maclay', 'Mikluho-Maklai', 'Miklukho-Maklai', 'Nicholas Miklouho-Maclay', 'Miklucho-Maclay', 'Nikolaï Miklouho-Maclay'],
 'serpa': ['Serpa Pinto'], 'capelo': ['Brito Capelo', 'Hermenegildo de Brito Capelo', 'Hermenegildo Capello', 'Brito Capello'], 'ivens': [],
 'lacondamine': ['La Condamine', 'Charles Marie de La Condamine', 'Charles-Marie de la Condamine'], 'maupertuis': ['Maupertuis', 'Pierre Louis Moreau de Maupertuis', 'Pierre-Louis Moreau de Maupertuis'],
 'hooker': ['Joseph Hooker', 'J. D. Hooker'], 'catonthompson': ['Caton-Thompson', 'Gertrude Caton Thompson'],
 'agassiz': ['Jean Louis Rodolphe Agassiz'], 'hartt': ['Charles Hartt', 'Carlos Frederico Hartt', 'Charles F. Hartt'], 'muller': ['Johann Friedrich Theodor Müller', 'Frederico Müller'], 'chagas': [],
 'habeler': [], 'kellas': ['Alexander Mitchell Kellas'], 'roosevelt': ['Anna Roosevelt', 'Anna C. Roosevelt'], 'meggers': ['Betty Jane Meggers', 'Betty J. Meggers'], 'uhle': ['Friedrich Max Uhle'],
 'kane': ['Elisha Kane'], 'hayes': ['Isaac Hayes', 'Isaac I. Hayes'], 'delong': ['George De Long', 'George Washington De Long'], 'finney': [], 'bretz': ['Harlen Bretz', 'J. Harlen Bretz']}

# ---------- lote N ----------
def haeckel(P):
    alt(P, 0, 'Retrato antigo de Ernst Haeckel já idoso, de barba branca, chapéu escuro de aba larga e paletó', 'Old portrait of Ernst Haeckel in later life, with a white beard, a dark broad-brimmed hat and a jacket', 'Retrato antiguo de Ernst Haeckel ya mayor, con barba blanca, sombrero oscuro de ala ancha y chaqueta', 'Portrait ancien d’Ernst Haeckel âgé, barbe blanche, chapeau sombre à large bord et veste')
    alt(P, 1, 'Prancha antiga em cores com águas-vivas azuis e laranja, de tentáculos longos e ondulados', 'Old colour plate showing blue and orange jellyfish with long, flowing tentacles', 'Lámina antigua en color con medusas azules y naranjas de tentáculos largos y ondulados', 'Planche ancienne en couleurs montrant des méduses bleues et orange aux longs tentacules ondulants')
    cap(P, 0, 'Ernst Haeckel por volta de 1910. Foto de Nicola Perscheid. Domínio público, via Wikimedia Commons.', 'Ernst Haeckel in about 1910. Photo by Nicola Perscheid. Public domain, via Wikimedia Commons.', 'Ernst Haeckel hacia 1910. Foto de Nicola Perscheid. Dominio público, vía Wikimedia Commons.', 'Ernst Haeckel vers 1910. Photo de Nicola Perscheid. Domaine public, via Wikimedia Commons.')
    cred(P, 0, 'Ernst Haeckel, entre 1905 e 1910, foto de Nicola Perscheid. Domínio público.', 'Ernst Haeckel, between 1905 and 1910, photo by Nicola Perscheid. Public domain.', 'Ernst Haeckel, entre 1905 y 1910, foto de Nicola Perscheid. Dominio público.', 'Ernst Haeckel, entre 1905 et 1910, photo de Nicola Perscheid. Domaine public.')
def maclay(P):
    # o diário diz que Kolle era de Bongu e veio com o menino; do menino, só dá o nome (aviso da conversa principal, 28/12)
    k = next(i for i, x in enumerate(sec(P, 'medidas')['ps']['pt']) if 'Siroya' in x); ps = sec(P, 'medidas')['ps']; o = {l: ps[l][k] for l in LG}
    troca(o, ('a cabeça de Siroya, um menino de Bongu de cabelo curto.', 'a cabeça de Siroya, um menino de cabelo curto que veio com Kolle, de Bongu.'), ('the head of Siroya, a boy from Bongu with short hair.', 'the head of Siroya, a boy with short hair who had come with Kolle, of Bongu.'),
      ('la cabeza de Siroya, un niño de Bongu con el pelo corto.', 'la cabeza de Siroya, un niño de pelo corto que vino con Kolle, de Bongu.'), ('la tête de Siroya, un garçon de Bongu aux cheveux courts.', 'la tête de Siroya, un garçon aux cheveux courts venu avec Kolle, de Bongu.'))
    for l in LG: ps[l][k] = o[l]
    alt(P, 0, 'Foto antiga de estúdio de Nikolai Miklouho-Maclay de pé, de barba, botas altas e um caderno na mão, diante de um cenário de galhos e folhas', 'Old studio photograph of Nikolai Miklouho-Maclay standing, bearded, in high boots with a notebook in his hand, before a backdrop of branches and leaves', 'Foto antigua de estudio de Nikolai Miklouho-Maclay de pie, con barba, botas altas y un cuaderno en la mano, ante un decorado de ramas y hojas', 'Photo ancienne de studio de Nikolaï Miklouho-Maclay debout, barbu, bottes hautes et carnet à la main, devant un décor de branches et de feuilles')
    alt(P, 1, 'Foto antiga de Haeckel sentado e do jovem Maclay de pé, com uma rede de coleta na mão; em volta, frascos, uma estrela-do-mar e equipamento de viagem', 'Old photograph of Haeckel seated and the young Maclay standing with a collecting net in his hand; around them, jars, a starfish and travelling gear', 'Foto antigua de Haeckel sentado y del joven Maclay de pie, con una red de recolección en la mano; alrededor, frascos, una estrella de mar y equipo de viaje', 'Photo ancienne de Haeckel assis et du jeune Maclay debout, un filet de récolte à la main ; autour d’eux, des bocaux, une étoile de mer et du matériel de voyage')
    cap(P, 0, 'Miklouho-Maclay em Queensland, na Austrália, por volta de 1880. Autor desconhecido, Biblioteca Estadual de Queensland. Domínio público, via Wikimedia Commons.', 'Miklouho-Maclay in Queensland, Australia, in about 1880. Unknown author, State Library of Queensland. Public domain, via Wikimedia Commons.', 'Miklouho-Maclay en Queensland, Australia, hacia 1880. Autor desconocido, Biblioteca Estatal de Queensland. Dominio público, vía Wikimedia Commons.', 'Miklouho-Maclay dans le Queensland, en Australie, vers 1880. Auteur inconnu, Bibliothèque d’État du Queensland. Domaine public, via Wikimedia Commons.')
    cred(P, 0, 'Miklouho-Maclay, c. 1880, autor desconhecido. John Oxley Library, Biblioteca Estadual de Queensland. Domínio público.', 'Miklouho-Maclay, c. 1880, unknown author. John Oxley Library, State Library of Queensland. Public domain.', 'Miklouho-Maclay, c. 1880, autor desconocido. John Oxley Library, Biblioteca Estatal de Queensland. Dominio público.', 'Miklouho-Maclay, v. 1880, auteur inconnu. John Oxley Library, Bibliothèque d’État du Queensland. Domaine public.')
def serpa(P): recorte(P, 0)
def capelo(P): recorte(P, 0); recorte(P, 1)
def ivens(P): recorte(P, 1)
def lacondamine(P):
    alt(P, 0, 'La Condamine já idoso, em desenho colorido: sentado de perfil, de peruca branca e casaca vermelha, com papéis e livros numa mesa ao ar livre', 'La Condamine in later life, in a coloured drawing: seated in profile, in a white wig and red coat, with papers and books on an outdoor table', 'La Condamine ya mayor, en dibujo coloreado: sentado de perfil, con peluca blanca y casaca roja, con papeles y libros en una mesa al aire libre', 'La Condamine âgé, dessin en couleurs : assis de profil, perruque blanche et habit rouge, des papiers et des livres sur une table en plein air')
    cap(P, 0, 'La Condamine por Louis Carrogis, chamado Carmontelle, em 1760 (detalhe). Domínio público, via Wikimedia Commons.', 'La Condamine by Louis Carrogis, known as Carmontelle, 1760 (detail). Public domain, via Wikimedia Commons.', 'La Condamine por Louis Carrogis, llamado Carmontelle, en 1760 (detalle). Dominio público, vía Wikimedia Commons.', 'La Condamine par Louis Carrogis, dit Carmontelle, en 1760 (détail). Domaine public, via Wikimedia Commons.')
    recorte(P, 1)
def maupertuis(P):
    alt(P, 0, 'Retrato pintado de Maupertuis com gorro e roupa de pele; uma mão aperta um globo e a outra aponta para o lado', 'Painted portrait of Maupertuis in a fur hat and fur clothing; one hand presses down on a globe and the other points to the side', 'Retrato pintado de Maupertuis con gorro y ropa de piel; una mano aprieta un globo y la otra señala hacia un lado', 'Portrait peint de Maupertuis en bonnet et vêtements de fourrure ; une main appuie sur un globe et l’autre montre le côté')
    recorte(P, 1)
def hooker(P, antigas):
    if antigas: return
    # as duas fotos de origem são pequenas (328 x 454 e 512 x 606); estas foram vistas no Commons em 28/12/2026
    P['creditos'][0]['arquivo'] = 'Joseph Dalton Hooker by George Richmond 1855.png'; P['creditos'][1]['arquivo'] = 'Sir Joseph Dalton Hooker. Wood engraving by Butterworth & He Wellcome V0002862.jpg'
    alt(P, 0, 'Retrato desenhado de Joseph Dalton Hooker em 1855, de costeletas, gravata larga com laço e casaco', 'Drawn portrait of Joseph Dalton Hooker in 1855, with side-whiskers, a broad bow-tied neckcloth and a coat', 'Retrato dibujado de Joseph Dalton Hooker en 1855, con patillas, corbata ancha de lazo y abrigo', 'Portrait dessiné de Joseph Dalton Hooker en 1855, favoris, large cravate nouée et manteau')
    cap(P, 0, 'Hooker em 1855, quatro anos depois de voltar da Índia. Desenho de George Richmond. Domínio público, via Wikimedia Commons.', 'Hooker in 1855, four years after his return from India. Drawing by George Richmond. Public domain, via Wikimedia Commons.', 'Hooker en 1855, cuatro años después de volver de la India. Dibujo de George Richmond. Dominio público, vía Wikimedia Commons.', 'Hooker en 1855, quatre ans après son retour d’Inde. Dessin de George Richmond. Domaine public, via Wikimedia Commons.')
    cred(P, 0, 'George Richmond, Joseph Dalton Hooker, 1855. Domínio público.', 'George Richmond, Joseph Dalton Hooker, 1855. Public domain.', 'George Richmond, Joseph Dalton Hooker, 1855. Dominio público.', 'George Richmond, Joseph Dalton Hooker, 1855. Domaine public.')
    alt(P, 1, 'Gravura de Hooker sentado na montanha, cercado de coletores Lepcha que lhe mostram flores; à direita, um carregador com um grande cesto nas costas', 'Print of Hooker seated on a mountainside, surrounded by Lepcha collectors showing him flowers; on the right, a porter with a large basket on his back', 'Grabado de Hooker sentado en la montaña, rodeado de recolectores lepcha que le muestran flores; a la derecha, un porteador con un gran cesto a la espalda', 'Gravure de Hooker assis dans la montagne, entouré de collecteurs lepcha qui lui montrent des fleurs ; à droite, un porteur chargé d’un grand panier')
    cap(P, 1, 'Hooker e coletores Lepcha em Sikkim. Gravura de Butterworth & Heath, a partir da pintura de Frank Stone, a mesma que William Walker gravou em 1854. O título impresso só dá o nome dele. Wellcome Collection, CC BY 4.0, via Wikimedia Commons.', 'Hooker and Lepcha collectors in Sikkim. Print by Butterworth & Heath after the painting by Frank Stone, the same one that William Walker engraved in 1854. The printed title names only him. Wellcome Collection, CC BY 4.0, via Wikimedia Commons.', 'Hooker y recolectores lepcha en Sikkim. Grabado de Butterworth & Heath, a partir de la pintura de Frank Stone, la misma que William Walker grabó en 1854. El título impreso solo lo nombra a él. Wellcome Collection, CC BY 4.0, vía Wikimedia Commons.', 'Hooker et des collecteurs lepcha au Sikkim. Gravure de Butterworth & Heath d’après le tableau de Frank Stone, celui que William Walker grava en 1854. Le titre imprimé ne nomme que lui. Wellcome Collection, CC BY 4.0, via Wikimedia Commons.')
    cred(P, 1, 'Butterworth & Heath, a partir de Frank Stone, gravura em madeira. Wellcome Collection. CC BY 4.0.', 'Butterworth & Heath, after Frank Stone, wood engraving. Wellcome Collection. CC BY 4.0.', 'Butterworth & Heath, a partir de Frank Stone, grabado en madera. Wellcome Collection. CC BY 4.0.', 'Butterworth & Heath, d’après Frank Stone, gravure sur bois. Wellcome Collection. CC BY 4.0.')
    recorte(P, 1)
def catonthompson(P):
    for o in (P['foto']['cap'], P['creditos'][0]['txt']): troca(o, *[('CC BY-SA 2.5', 'CC BY-SA 3.0')] * 4)  # a página do arquivo diz cc-by-sa-3.0

# ---------- lote A ----------
def agassiz(P): recorte(P, 1)
def hartt(P): pass
def muller(P): pass
def chagas(P, antigas):
    recorte(P, 0)
    if antigas: return
    # a foto com Einstein tem só 364 x 300; esta combina com a seção da Academia. Olhada de perto: nenhum doente na sala, e os cartazes ao fundo não deixam reconhecer ninguém
    P['creditos'][1]['arquivo'] = 'Moléstia "Carlos Chagas".jpg'
    alt(P, 1, 'Foto antiga de um salão cheio de homens de terno; ao fundo, de pé, Carlos Chagas lê uma conferência', 'Old photograph of a hall full of men in suits; at the back, standing, Carlos Chagas reads a lecture', 'Foto antigua de un salón lleno de hombres de traje; al fondo, de pie, Carlos Chagas lee una conferencia', 'Photo ancienne d’une salle pleine d’hommes en costume ; au fond, debout, Carlos Chagas lit une conférence')
    cap(P, 1, 'Carlos Chagas, de pé, fala da doença na Academia Nacional de Medicina, no Rio, em 1911. Foto da revista O Malho, 12 de agosto de 1911. Domínio público, via Wikimedia Commons.', 'Carlos Chagas, standing, speaks about the disease at the National Academy of Medicine in Rio, in 1911. Photo from the magazine O Malho, 12 August 1911. Public domain, via Wikimedia Commons.', 'Carlos Chagas, de pie, habla de la enfermedad en la Academia Nacional de Medicina, en Río, en 1911. Foto de la revista O Malho, 12 de agosto de 1911. Dominio público, vía Wikimedia Commons.', 'Carlos Chagas, debout, parle de la maladie à l’Académie nationale de médecine, à Rio, en 1911. Photo de la revue O Malho, 12 août 1911. Domaine public, via Wikimedia Commons.')
    cred(P, 1, 'Conferência de Carlos Chagas na Academia Nacional de Medicina, revista O Malho, 1911. Domínio público.', 'Lecture by Carlos Chagas at the National Academy of Medicine, O Malho magazine, 1911. Public domain.', 'Conferencia de Carlos Chagas en la Academia Nacional de Medicina, revista O Malho, 1911. Dominio público.', 'Conférence de Carlos Chagas à l’Académie nationale de médecine, revue O Malho, 1911. Domaine public.')

# ---------- lote C ----------
def vivo(P): P['fatos'][2] = I('')  # sem data de morte, a ficha não mostra a linha "Morte"
def habeler(P):
    vivo(P); recorte(P, 1)
    alt(P, 0, 'Peter Habeler em 2017, de cabelo grisalho, camisa xadrez e paletó escuro, fala e gesticula com a mão erguida', 'Peter Habeler in 2017, grey-haired, in a checked shirt and dark jacket, talking with one hand raised', 'Peter Habeler en 2017, de pelo canoso, camisa de cuadros y chaqueta oscura, habla y gesticula con la mano en alto', 'Peter Habeler en 2017, cheveux gris, chemise à carreaux et veste sombre, parle la main levée')
def kellas(P):
    # conferido em 28/12/2026: a página 74 do livro digitalizado traz a legenda "Kampa Dzong"; o Commons não dá o autor da foto
    alt(P, 0, 'Foto antiga da fortaleza de Kampa Dzong, no Tibete, no alto de um morro de pedra, com torres redondas que descem pela encosta', 'Old photograph of the fortress of Kampa Dzong, Tibet, on top of a rocky hill, with round towers running down the slope', 'Foto antigua de la fortaleza de Kampa Dzong, en el Tíbet, en lo alto de un cerro de piedra, con torres redondas que bajan por la ladera', 'Photo ancienne de la forteresse de Kampa Dzong, au Tibet, au sommet d’une colline rocheuse, avec des tours rondes qui descendent le versant')
    alt(P, 1, 'Montanha coberta de neve e gelo no norte do Sikkim, com um pequeno lago de geleira aos pés e encostas secas em primeiro plano', 'Snow- and ice-covered mountain in northern Sikkim, with a small glacial lake at its foot and dry slopes in the foreground', 'Montaña cubierta de nieve y hielo en el norte de Sikkim, con un pequeño lago glaciar al pie y laderas secas en primer plano', 'Montagne couverte de neige et de glace au nord du Sikkim, avec un petit lac glaciaire à son pied et des pentes sèches au premier plan')
    troca(P['creditos'][0]['txt'], ('autor da foto a conferir', 'fotógrafo não identificado'), ('photographer to be checked', 'photographer not identified'), ('autor de la foto por comprobar', 'fotógrafo no identificado'), ('auteur de la photo à vérifier', 'photographe non identifié'))
    recorte(P, 0)
def roosevelt(P):
    vivo(P)
    alt(P, 1, 'Urna funerária marajoara de barro em forma de pessoa, com olhos, nariz e braços em relevo e desenhos pintados', 'Marajoara clay funeral urn in the shape of a person, with eyes, nose and arms in relief and painted designs', 'Urna funeraria marajoara de barro en forma de persona, con ojos, nariz y brazos en relieve y dibujos pintados', 'Urne funéraire marajoara en terre cuite, en forme de personne, avec yeux, nez et bras en relief et motifs peints')
def meggers(P):
    alt(P, 0, 'Grande urna funerária marajoara de barro escuro, de gargalo largo, coberta de desenhos em relevo, numa sala de museu', 'Large Marajoara funeral urn of dark clay, with a broad neck, covered in relief designs, in a museum room', 'Gran urna funeraria marajoara de barro oscuro, de cuello ancho, cubierta de dibujos en relieve, en una sala de museo', 'Grande urne funéraire marajoara en terre sombre, au col large, couverte de motifs en relief, dans une salle de musée')
    alt(P, 1, 'O rio Arari visto do alto, largo e barrento, entre mata e campos, com uma balsa e casas na margem, na ilha de Marajó', 'The Arari River from above, broad and muddy, between forest and grassland, with a barge and houses on the bank, on Marajó Island', 'El río Arari visto desde arriba, ancho y fangoso, entre selva y campos, con una barcaza y casas en la orilla, en la isla de Marajó', 'La rivière Arari vue du ciel, large et boueuse, entre forêt et prairies, avec une barge et des maisons sur la rive, sur l’île de Marajó')
def uhle(P):
    alt(P, 0, 'Retrato antigo de Max Uhle em preto e branco, de bigode farto, óculos pincenê, paletó escuro e gravata clara', 'Old black and white portrait of Max Uhle, with a thick moustache, pince-nez, dark jacket and pale tie', 'Retrato antiguo de Max Uhle en blanco y negro, con bigote poblado, quevedos, chaqueta oscura y corbata clara', 'Portrait ancien de Max Uhle en noir et blanc, moustache fournie, pince-nez, veste sombre et cravate claire')
    alt(P, 1, 'Muros e plataformas de adobe e pedra do Templo do Sol, em Pachacamac, no deserto ao sul de Lima', 'Adobe and stone walls and terraces of the Temple of the Sun at Pachacamac, in the desert south of Lima', 'Muros y plataformas de adobe y piedra del Templo del Sol, en Pachacamac, en el desierto al sur de Lima', 'Murs et terrasses d’adobe et de pierre du temple du Soleil, à Pachacamac, dans le désert au sud de Lima')
    # a página do arquivo no Commons traz as duas marcas: domínio público no Peru (PD-Peru-photo) e nos Estados Unidos (PD-US)
    troca(P['creditos'][0]['txt'], ('Domínio público no Peru; situação nos Estados Unidos a conferir.', 'Domínio público no Peru e nos Estados Unidos.'), ('Public domain in Peru; status in the United States to be checked.', 'Public domain in Peru and in the United States.'),
      ('Dominio público en Perú; situación en Estados Unidos por comprobar.', 'Dominio público en Perú y en Estados Unidos.'), ('Domaine public au Pérou ; statut aux États-Unis à vérifier.', 'Domaine public au Pérou et aux États-Unis.'))

# ---------- lote D ----------
def kane(P): recorte(P, 1)
def hayes(P): pass
def delong(P): pass
def finney(P): pass
def bretz(P): recorte(P, 0); recorte(P, 1)

# ---------- PROPOSTA, NÃO APLICADA: perfil de Suersaq (Hans Hendrik), que já está no ar ----------
# Fonte: Hayes, The Open Polar Sea (Gutenberg 66063), em ferramentas/exploradores-duelos-d-2026-12-28/LEITURA.md. Entra depois da frase "Hayes, que nunca confiou em Suersaq, o culpou por essa morte..."
SUERSAQ_PROPOSTA = L('No próprio livro, porém, Hayes escreve que seria injusto suspeitar que ele tivesse abandonado Sonntag.', 'In his own book, however, Hayes writes that it would be unfair to suspect him of deserting Sonntag.',
  'En su propio libro, sin embargo, Hayes escribe que sería injusto sospechar que hubiera abandonado a Sonntag.', 'Dans son propre livre, pourtant, Hayes écrit qu’il serait injuste de le soupçonner d’avoir abandonné Sonntag.')

def aplica(n, P, quando, antigas=False):
    f = globals()[n]; f(P, antigas) if n in ('hooker', 'chagas') else f(P)
    P['publicado_em'] = quando; return P
