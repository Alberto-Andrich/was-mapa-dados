"""Ajustes dos 23 perfis (1/1/2027), feitos só na memória. Os textos não mudam."""
LG = ('pt', 'en', 'es', 'fr')
def L(pt, en, es, fr): return dict(pt=pt, en=en, es=es, fr=fr)
REC = L(' Recorte da WAS.', ' Cropped by WAS.', ' Recorte de la WAS.', ' Recadrage de la WAS.')
DESF = L(' Recorte da WAS, com as laterais desfocadas.', ' Cropped by WAS, with blurred sides.', ' Recorte de la WAS, con los lados desenfocados.', ' Recadrage de la WAS, avec les côtés floutés.')
FT = ('foto', 'foto2'); AVISOS = []
# nome do item quando muda de língua: a grafia que o próprio texto usa em espanhol e em francês
NOME_CMS = {'nasir-khusraw': L('Nasir Khusraw', 'Nasir Khusraw', 'Nasir Jusraw', 'Nasir-i Khusraw')}
# Outros nomes, para o ligador. Fora de propósito, por serem ambíguos: "Wainwright", "Hubbard", "Hillary" (Edmund), "Boyd", "Caldas" (cidades e departamento), "Maldonado" (cidades), "Pedro Maldonado",
# "Selim Agha" (nome comum entre otomanos), "Mamiya" (câmeras e estreito), "Anésia", "Cão", "Kawaguchi" (cidade e lago).
VARIANTES = {
 'anesia-pinheiro-machado': ['Anesia Pinheiro Machado'], 'antonio-pigafetta': ['Pigafetta'], 'apsley-cherry-garrard': ['Cherry-Garrard'], 'diogo-cao': ['Diogo Cam'], 'jacob-wainwright': [],
 'jean-francois-de-la-perouse': ['La Pérouse', 'Lapérouse', 'Jean-François de Galaup', 'Jean-François de Lapérouse'], 'ma-huan': [], 'margaret-mee': ['Margaret Ursula Mee'], 'mary-anning': [], 'mina-hubbard': ['Mina Benson Hubbard', 'Mina Benson'],
 'annie-londonderry': ['Annie Cohen Kopchovsky', 'Annie Kopchovsky'], 'barbara-hillary': [], 'ekai-kawaguchi': ['Ekai Kawaguchi'], 'francisco-jose-de-caldas': ['Francisco José de Caldas y Tenorio', 'sabio Caldas'],
 'james-beckwourth': ['Jim Beckwourth', 'James Pierson Beckwourth', 'James P. Beckwourth', 'Beckwourth'], 'louise-boyd': ['Louise Arner Boyd', 'Louise A. Boyd'], 'luis-piedrabuena': ['Luis Piedra Buena', 'Miguel Luis Piedra Buena', 'Miguel Luis Piedrabuena'],
 'mamiya-rinzo': ['Mamiya Rinzo', 'Rinzō Mamiya', 'Rinzo Mamiya'], 'nasir-khusraw': ['Nasir-i Khusraw', 'Nasir Jusraw', 'Nasir-i Khusrau', 'Nasir Khusrau', 'Naser Khosrow', 'Nasser Khosrow'],
 'pedro-vicente-maldonado': ['Pedro Vicente Maldonado y Sotomayor'], 'selim-aga': [], 'yijing': ['I-tsing'], 'zhou-daguan': ['Chou Ta-kuan', 'Tcheou Ta-kouan']}
# textos da foto principal quando o corte tira algo que eles descrevem: (pedaço do texto antigo em português que prova que ainda é o mesmo, alt novo, legenda nova ou None)
DET = {
 'apsley-cherry-garrard': ('Três homens', L('Homem jovem de gorro e roupa polar, com arreios brancos no peito, à noite', 'Young man in a cap and polar clothing, with white harness straps on his chest, at night', 'Hombre joven con gorro y ropa polar, con arneses blancos en el pecho, de noche', 'Jeune homme en bonnet et tenue polaire, harnais blanc sur la poitrine, la nuit'),
  L('Cherry-Garrard no cabo Evans, em 27 de junho de 1911, pouco antes de sair com Henry Bowers e Edward Wilson. Detalhe de foto dos três, de Herbert Ponting. Domínio público, via Wikimedia Commons.', 'Cherry-Garrard at Cape Evans on 27 June 1911, shortly before leaving with Henry Bowers and Edward Wilson. Detail of a photograph of the three by Herbert Ponting. Public domain, via Wikimedia Commons.', 'Cherry-Garrard en el cabo Evans, el 27 de junio de 1911, poco antes de salir con Henry Bowers y Edward Wilson. Detalle de una foto de los tres, de Herbert Ponting. Dominio público, vía Wikimedia Commons.', 'Cherry-Garrard au cap Evans, le 27 juin 1911, peu avant de partir avec Henry Bowers et Edward Wilson. Détail d’une photo des trois hommes par Herbert Ponting. Domaine public, via Wikimedia Commons.')),
 'mary-anning': ('um martelo na mão', L('Pintura antiga de uma mulher de touca clara, laço vermelho no pescoço e capa verde', 'Old painting of a woman in a pale bonnet, with a red bow at her neck and a green cape', 'Pintura antigua de una mujer con cofia clara, lazo rojo en el cuello y capa verde', 'Peinture ancienne d’une femme au bonnet clair, nœud rouge au cou et cape verte'),
  L('Mary Anning, em detalhe de uma pintura de autor incerto, feita até 1842. O quadro inteiro mostra também o cachorro Tray e foi do irmão dela, Joseph. Natural History Museum, Londres. Domínio público, via Wikimedia Commons.', 'Mary Anning, in a detail of a painting of uncertain authorship, made by 1842. The full picture also shows her dog Tray, and it belonged to her brother Joseph. Natural History Museum, London. Public domain, via Wikimedia Commons.', 'Mary Anning, en un detalle de una pintura de autor incierto, hecha hasta 1842. El cuadro entero muestra también a su perro Tray y fue de su hermano Joseph. Natural History Museum, Londres. Dominio público, vía Wikimedia Commons.', 'Mary Anning, détail d’une peinture d’auteur incertain, réalisée au plus tard en 1842. Le tableau entier montre aussi son chien Tray et appartint à son frère Joseph. Natural History Museum, Londres. Domaine public, via Wikimedia Commons.')),
 'ekai-kawaguchi': ('Página de revista', L('Foto antiga de um homem de bigode, de meio perfil, com chapéu escuro de abas pontudas viradas para cima e roupa escura com manga clara, contra um fundo preto', 'Old photograph of a man with a moustache, half turned, in a dark hat with pointed upturned flaps and dark clothes with a pale sleeve, against a black background', 'Foto antigua de un hombre con bigote, de medio perfil, con sombrero oscuro de alas puntiagudas hacia arriba y ropa oscura con manga clara, sobre fondo negro', 'Photo ancienne d’un homme à moustache, de trois quarts, coiffé d’un chapeau sombre aux pans pointus relevés, en vêtement sombre à manche claire, sur fond noir'), None),
 'ma-huan': ('Livro chinês antigo aberto', L('Página de um livro chinês antigo, com colunas de caracteres impressos em papel amarelado', 'Page of an old Chinese book, with columns of characters printed on yellowed paper', 'Página de un libro chino antiguo, con columnas de caracteres impresos en papel amarillento', 'Page d’un livre chinois ancien, avec des colonnes de caractères imprimés sur papier jauni'), None)}
# texto alternativo do cartão, quando só o corte do cartão tira algo que o alt do corpo descreve
ALT_CARD = {
 'mina-hubbard': L('Foto em preto e branco de uma mulher de chapéu claro e suéter escuro, com bolsas presas ao corpo, entre arbustos e pinheiros finos', 'Black-and-white photograph of a woman in a pale hat and dark sweater, with pouches strapped to her, among shrubs and thin conifers', 'Foto en blanco y negro de una mujer con sombrero claro y suéter oscuro, con bolsas sujetas al cuerpo, entre arbustos y pinos finos', 'Photo en noir et blanc d’une femme au chapeau clair et au chandail sombre, des sacoches attachées sur elle, parmi des arbustes et de minces conifères'),
 'annie-londonderry': L('Fotografia antiga de estúdio em tom sépia: uma mulher de chapéu de palha, casaco escuro de mangas bufantes e gravata-borboleta segura o guidão de uma bicicleta', 'Old sepia studio photograph: a woman in a straw hat, dark jacket with puffed sleeves and bow tie holds the handlebar of a bicycle', 'Fotografía antigua de estudio en tono sepia: una mujer con sombrero de paja, chaqueta oscura de mangas abullonadas y pajarita sujeta el manillar de una bicicleta', 'Photographie ancienne de studio, en sépia : une femme au chapeau de paille, veste sombre à manches bouffantes et nœud papillon, tient le guidon d’une bicyclette'),
 'mamiya-rinzo': L('Desenho japonês antigo, colorido, de um homem de bigode com casaco de pele escura e chapéu pontudo', 'Old Japanese colour drawing of a man with a moustache, in a dark fur coat and pointed hat', 'Dibujo japonés antiguo, en color, de un hombre con bigote, abrigo de piel oscura y gorro puntiagudo', 'Dessin japonais ancien, en couleurs, d’un homme à moustache, en manteau de fourrure sombre et chapeau pointu'),
 'francisco-jose-de-caldas': L('Pintura escura de um homem jovem de casaco preto e gravata de renda branca, com a mão no peito, entre um frade de capuz, soldados e um oficial de uniforme', 'Dark painting of a young man in a black coat and white lace cravat, his hand on his chest, among a hooded friar, soldiers and a uniformed officer', 'Pintura oscura de un hombre joven con abrigo negro y corbata de encaje blanco, con la mano en el pecho, entre un fraile con capucha, soldados y un oficial de uniforme', 'Peinture sombre d’un homme jeune en manteau noir et cravate de dentelle blanche, la main sur la poitrine, entre un moine à capuche, des soldats et un officier en uniforme')}
def detalhe(n, P):
    "só é chamado quando a foto principal do corpo foi mesmo cortada"
    if n not in DET: return
    prova, alt, cap = DET[n]
    if prova not in P['foto']['alt']['pt']: AVISOS.append(f'{n}: o texto alternativo da foto mudou ("{P["foto"]["alt"]["pt"][:60]}"); ficou o do perfil. Ver se combina com o recorte (DET, em ajustes.py)'); return
    P['foto']['alt'] = dict(alt)
    if cap: P['foto']['cap'] = dict(cap)
def recorte(P, i):
    "foto i do corpo (0 principal, 1 segunda) cortada: diz isso na legenda e no crédito (a CC BY e a CC BY-SA pedem que a mudança seja dita)"
    for l in LG:
        for o in (P[FT[i]]['cap'], P['creditos'][i]['txt']):
            if not o[l].endswith(REC[l]): o[l] = o[l].rstrip('. ') + '.' + REC[l]
# título de busca que passou de 60 letras no texto: {slug: {língua: título}}. Só vale enquanto o do texto for comprido demais
SEO_T = {'jacob-wainwright': {'es': 'Jacob Wainwright y la caravana de Livingstone | WAS'}}
def aplica(n, P, quando):
    for l, t in SEO_T.get(n, {}).items():
        if len(P['seo_t'][l]) > 60: P['seo_t'][l] = t
    P['publicado_em'] = quando; return P
