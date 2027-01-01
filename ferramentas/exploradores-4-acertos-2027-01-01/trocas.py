"""Trocas dos quatro perfis (1/1/2027). Cada troca: (slug, campo, língua, antes, depois, vezes)."""
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'
LG = ('pt', 'en', 'es', 'fr')
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
IDS = {'auguste-de-saint-hilaire': '6b37394ba422febe9dcd6545', 'anesia-pinheiro-machado': '6b3751d946a4546db2074ff6',
       'margaret-mee': '6b3751d946a4546db2075014', 'selim-aga': '6b3751db30182adf79080bbf'}
L = lambda *a: dict(zip(LG, a))
VER = L('Ver no Commons', 'View on Commons', 'Ver en Commons', 'Voir sur Commons')
C = 'https://commons.wikimedia.org/wiki/File:'
T = []
def troca(slug, campo, antes, depois, vezes=1):
    for l in LG: T.append((slug, campo, l, antes[l], depois[l], vezes))
def igual(x): return {l: x for l in LG}
def fig(cls, estilo, url, alt, cap, extra=''):
    return {l: f"<figure class='{cls}' style='{estilo}'><img src='{url}'{extra} loading='lazy' alt='{alt[l]}' class='dw-img'><figcaption class='dw-cap dw-cap'>{cap[l]}</figcaption></figure>" for l in LG}
def cred(txt, arq): return {l: f"<p class='dw-small'>{txt[l]} <a href='{C}{arq}' class='dw-link'>{VER[l]}</a></p>" for l in LG}

# 1. SAINT-HILAIRE: a foto já é o busto; a legenda passa a dizer que é escultura
S = 'auguste-de-saint-hilaire'
SH_A = L('Busto de Saint-Hilaire no Jardim Botânico do Rio de Janeiro. Foto de', 'Bust of Saint-Hilaire in the Botanical Garden of Rio de Janeiro. Photo by',
         'Busto de Saint-Hilaire en el Jardín Botánico de Río de Janeiro. Foto de', 'Buste de Saint-Hilaire au Jardin botanique de Rio de Janeiro. Photo d’')
SH_D = L('Esta é uma escultura: o busto de Saint-Hilaire no Jardim Botânico do Rio de Janeiro. Foto de', 'This is a sculpture: the bust of Saint-Hilaire in the Botanical Garden of Rio de Janeiro. Photo by',
         'Esta es una escultura: el busto de Saint-Hilaire en el Jardín Botánico de Río de Janeiro. Foto de', 'Ceci est une sculpture : le buste de Saint-Hilaire au Jardin botanique de Rio de Janeiro. Photo d’')
troca(S, 'corpo', {l: "<figcaption class='dw-cap dw-cap'>" + SH_A[l] for l in LG}, {l: "<figcaption class='dw-cap dw-cap'>" + SH_D[l] for l in LG})

# 2. ANÉSIA
S = 'anesia-pinheiro-machado'
VELHA = W + 'Caudron_G3_musal-99119844-1600.webp'
V_ALT = L('Biplano antigo de madeira e tela amarela, com círculos vermelho, branco e azul sob a asa, exposto no salão de um museu',
          'Old biplane of wood and yellow fabric, with red, white and blue circles under the wing, on show in a museum hall',
          'Biplano antiguo de madera y tela amarilla, con círculos rojo, blanco y azul bajo el ala, expuesto en la sala de un museo',
          'Biplan ancien en bois et toile jaune, avec des cercles rouge, blanc et bleu sous l’aile, exposé dans la salle d’un musée')
V_CAP = L('Um Caudron G.3 no Museu Aeroespacial, no Rio, em 2008. É o modelo em que Anésia aprendeu a voar, não o avião dela. Não achamos retrato dela em licença livre e boa resolução. Foto: Lgtrapp, domínio público, via Wikimedia Commons.',
          'A Caudron G.3 at the Museu Aeroespacial in Rio, in 2008. It is the model Anésia learned to fly in, not her own plane. We found no portrait of her under a free licence and in good resolution. Photo: Lgtrapp, public domain, via Wikimedia Commons.',
          'Un Caudron G.3 en el Museu Aeroespacial, en Río, en 2008. Es el modelo en que Anésia aprendió a volar, no su avión. No hallamos un retrato suyo con licencia libre y buena resolución. Foto: Lgtrapp, dominio público, vía Wikimedia Commons.',
          'Un Caudron G.3 au Museu Aeroespacial de Rio, en 2008. C’est le modèle sur lequel Anésia apprit à voler, non son avion. Nous n’avons pas trouvé de portrait d’elle sous licence libre et en bonne résolution. Photo : Lgtrapp, domaine public, via Wikimedia Commons.')
A_ALT = L('Retrato antigo em preto e branco de uma mulher de cabelo curto e ondulado, suéter claro e gola branca, que olha para o lado',
          'Old black-and-white portrait of a woman with short wavy hair, a light sweater and a white collar, looking to one side',
          'Retrato antiguo en blanco y negro de una mujer de pelo corto y ondulado, suéter claro y cuello blanco, que mira hacia un lado',
          'Portrait ancien en noir et blanc d’une femme aux cheveux courts et ondulés, pull clair et col blanc, le regard tourné de côté')
A_CAP = L('Anésia Pinheiro Machado junto a um simulador de voo, nos Estados Unidos. O arquivo data a foto de cerca de 1948; ela estudou na escola da Pan American em 1943. Smithsonian Institution Archives, sem restrições de direitos autorais conhecidas, via Wikimedia Commons. Recorte da WAS.',
          'Anésia Pinheiro Machado beside a flight simulator, in the United States. The archive dates the photo to around 1948; she studied at Pan American’s school in 1943. Smithsonian Institution Archives, no known copyright restrictions, via Wikimedia Commons. Cropped by WAS.',
          'Anésia Pinheiro Machado junto a un simulador de vuelo, en Estados Unidos. El archivo fecha la foto hacia 1948; ella estudió en la escuela de Pan American en 1943. Smithsonian Institution Archives, sin restricciones de derechos de autor conocidas, vía Wikimedia Commons. Recorte de la WAS.',
          'Anésia Pinheiro Machado près d’un simulateur de vol, aux États-Unis. Les archives datent la photo d’environ 1948 ; elle étudia à l’école de la Pan American en 1943. Smithsonian Institution Archives, sans restriction de droits d’auteur connue, via Wikimedia Commons. Recadrage de la WAS.')
troca(S, 'corpo', {l: f"<figure class='dw-fig-sm'><img src='{VELHA}' loading='lazy' alt='{V_ALT[l]}' class='dw-img'><figcaption class='dw-cap dw-cap'>{V_CAP[l]}</figcaption></figure>" for l in LG},
      fig('dw-fig-sm', 'max-width:420px', W + 'anesia-pinheiro-machado-busto-1600.webp', A_ALT, A_CAP))
# dados para o Google (a figura acima já saiu, então sobra 1)
troca(S, 'corpo', igual(f'"image": "{VELHA}"'), igual(f'"image": "{W}anesia-pinheiro-machado-cartao-1600.webp"'))
D_ALT = L('Fotografia antiga em preto e branco de uma mulher de cabelo curto e ondulado, casaco de tweed e calça escura, agachada ao lado de um homem de sobretudo claro; os dois olham um papel, diante de um avião com o nome Pan American Airways',
          'Old black-and-white photograph of a woman with short wavy hair, a tweed jacket and dark trousers, crouching beside a man in a light overcoat; both look at a paper, in front of an aircraft marked Pan American Airways',
          'Fotografía antigua en blanco y negro de una mujer de pelo corto y ondulado, chaqueta de tweed y pantalón oscuro, agachada junto a un hombre de abrigo claro; los dos miran un papel, delante de un avión con el nombre Pan American Airways',
          'Photographie ancienne en noir et blanc d’une femme aux cheveux courts et ondulés, veste de tweed et pantalon sombre, accroupie près d’un homme en pardessus clair ; tous deux regardent un papier, devant un avion marqué Pan American Airways')
D_CAP = L('Anésia com Donald Dionne, instrutor da Pan American, nos Estados Unidos. O arquivo data a foto de cerca de 1948; o site da família, de 1943, ano do curso dela. Smithsonian Institution Archives, sem restrições de direitos autorais conhecidas, via Wikimedia Commons. Recorte da WAS.',
          'Anésia with Donald Dionne, a Pan American instructor, in the United States. The archive dates the photo to around 1948; the family’s website, to 1943, the year of her course. Smithsonian Institution Archives, no known copyright restrictions, via Wikimedia Commons. Cropped by WAS.',
          'Anésia con Donald Dionne, instructor de Pan American, en Estados Unidos. El archivo fecha la foto hacia 1948; el sitio de la familia, en 1943, año de su curso. Smithsonian Institution Archives, sin restricciones de derechos de autor conocidas, vía Wikimedia Commons. Recorte de la WAS.',
          'Anésia avec Donald Dionne, instructeur de la Pan American, aux États-Unis. Les archives datent la photo d’environ 1948 ; le site de la famille, de 1943, année de son stage. Smithsonian Institution Archives, sans restriction de droits d’auteur connue, via Wikimedia Commons. Recadrage de la WAS.')
FIM = L('e a alunos da Força Aérea na base do Galeão.</p>', 'and to Air Force students at the Galeão base.</p>', 'y a alumnos de la Fuerza Aérea en la base de Galeão.</p>', 'et à des élèves de l’armée de l’air à la base de Galeão.</p>')
F2 = fig('dw-fig', 'max-width:820px;margin-left:auto;margin-right:auto', W + 'anesia-donald-dionne-pan-american-1600.webp', D_ALT, D_CAP)
troca(S, 'corpo', FIM, {l: FIM[l] + F2[l] for l in LG})
CR_1 = cred(L('Anésia Pinheiro Machado e o piloto Dean E. Robinson, cerca de 1948, segundo o arquivo; recorte. Science Service, Smithsonian Institution Archives (SIA2008-5752). Sem restrições de direitos autorais conhecidas.',
              'Anésia Pinheiro Machado and the pilot Dean E. Robinson, around 1948, according to the archive; cropped. Science Service, Smithsonian Institution Archives (SIA2008-5752). No known copyright restrictions.',
              'Anésia Pinheiro Machado y el piloto Dean E. Robinson, hacia 1948, según el archivo; recorte. Science Service, Smithsonian Institution Archives (SIA2008-5752). Sin restricciones de derechos de autor conocidas.',
              'Anésia Pinheiro Machado et le pilote Dean E. Robinson, vers 1948, selon les archives ; recadrage. Science Service, Smithsonian Institution Archives (SIA2008-5752). Sans restriction de droits d’auteur connue.'),
            'Left_to_right-_Anesia_Pinheiro_Machado_(1902-1999)_and_Pilot_Dean_E._Robinson_(8492315930).jpg')
CR_2 = cred(L('Anésia Pinheiro Machado e Donald Dionne, cerca de 1948, segundo o arquivo; recorte. Science Service, Smithsonian Institution Archives (SIA2008-5753). Sem restrições de direitos autorais conhecidas.',
              'Anésia Pinheiro Machado and Donald Dionne, around 1948, according to the archive; cropped. Science Service, Smithsonian Institution Archives (SIA2008-5753). No known copyright restrictions.',
              'Anésia Pinheiro Machado y Donald Dionne, hacia 1948, según el archivo; recorte. Science Service, Smithsonian Institution Archives (SIA2008-5753). Sin restricciones de derechos de autor conocidas.',
              'Anésia Pinheiro Machado et Donald Dionne, vers 1948, selon les archives ; recadrage. Science Service, Smithsonian Institution Archives (SIA2008-5753). Sans restriction de droits d’auteur connue.'),
            'Left_to_right-_Anesia_Pinheiro_Machado_(1904-1999)_and_Donald_Dionne_(8492316156).jpg')
troca(S, 'corpo', cred(L('Caudron G.3 no Museu Aeroespacial, 2008. Foto: Lgtrapp. Domínio público.', 'Caudron G.3 at the Museu Aeroespacial, 2008. Photo: Lgtrapp. Public domain.',
                         'Caudron G.3 en el Museu Aeroespacial, 2008. Foto: Lgtrapp. Dominio público.', 'Caudron G.3 au Museu Aeroespacial, 2008. Photo : Lgtrapp. Domaine public.'), 'Caudron_G3_musal.jpg'),
      {l: CR_1[l] + CR_2[l] for l in LG})
troca(S, 'foto-de-compartilhamento-worker', igual(W + 'anesia-caudron-g3-musal-cartao-1600.webp'), igual(W + 'anesia-pinheiro-machado-cartao-1600.webp'))

# 3. MARGARET MEE: retrato pequeno na seção "Uma noite em 1988", entre os dois parágrafos
S = 'margaret-mee'
M_ALT = L('Retrato em preto e branco de Margaret Mee idosa, de cabelo claro preso com um laço escuro e blusa estampada de gola alta, olhando para o lado',
          'Black-and-white portrait of Margaret Mee in old age, her light hair tied with a dark bow, in a patterned high-necked blouse, looking to one side',
          'Retrato en blanco y negro de Margaret Mee ya mayor, con el pelo claro recogido con un lazo oscuro y blusa estampada de cuello alto, mirando hacia un lado',
          'Portrait en noir et blanc de Margaret Mee âgée, cheveux clairs retenus par un nœud sombre, chemisier imprimé à col montant, le regard tourné de côté')
M_CAP = L('Margaret Mee no dia em que fez 79 anos, 22 de maio de 1988, na viagem pelo rio Negro em busca da flor-da-lua. Foto de Tony Morrison, CC BY-SA 4.0, via Wikimedia Commons.',
          'Margaret Mee on her 79th birthday, 22 May 1988, on the journey up the Rio Negro in search of the moonflower. Photo by Tony Morrison, CC BY-SA 4.0, via Wikimedia Commons.',
          'Margaret Mee el día en que cumplió 79 años, 22 de mayo de 1988, en el viaje por el río Negro en busca de la flor de luna. Foto de Tony Morrison, CC BY-SA 4.0, vía Wikimedia Commons.',
          'Margaret Mee le jour de ses 79 ans, le 22 mai 1988, pendant le voyage sur le rio Negro à la recherche de la fleur de lune. Photo de Tony Morrison, CC BY-SA 4.0, via Wikimedia Commons.')
MP = L('Achou-a de novo em 1972, e nunca aberta.</p>', 'She found it again in 1972, and never open.</p>', 'La halló de nuevo en 1972, y nunca abierta.</p>', 'Elle la retrouva en 1972, et jamais ouverte.</p>')
MF = fig('dw-fig', 'max-width:300px;margin-left:auto;margin-right:auto', W + 'Margaret_Mee_MBE-17df76aa-1600.webp', M_ALT, M_CAP, " width='375' height='509' style='height:auto'")
troca(S, 'corpo', MP, {l: MP[l] + MF[l] for l in LG})
MC = cred(L('Flor-da-lua, Strophocactus wittii, Wilhelm Barthlott. CC BY 4.0.', 'Moonflower, Strophocactus wittii, Wilhelm Barthlott. CC BY 4.0.', 'Flor de luna, Strophocactus wittii, Wilhelm Barthlott. CC BY 4.0.', 'Fleur de lune, Strophocactus wittii, Wilhelm Barthlott. CC BY 4.0.'),
          'Strophocactus_wittii_2_(Cactaceae)_Foto_%C2%A9_W._Barthlott.jpg')
MN = cred(L('Margaret Mee, 22 de maio de 1988, Tony Morrison (Nonesuch Expeditions). CC BY-SA 4.0.', 'Margaret Mee, 22 May 1988, Tony Morrison (Nonesuch Expeditions). CC BY-SA 4.0.',
            'Margaret Mee, 22 de mayo de 1988, Tony Morrison (Nonesuch Expeditions). CC BY-SA 4.0.', 'Margaret Mee, 22 mai 1988, Tony Morrison (Nonesuch Expeditions). CC BY-SA 4.0.'), 'Margaret_Mee_MBE.jpg')
troca(S, 'corpo', MC, {l: MC[l] + MN[l] for l in LG})

# 4. SELIM AGA: parágrafo novo em "1857: o naufrágio no Níger" e a fonte
S = 'selim-aga'
SP = L('pela estrada de Ilorin, buscar socorro.</p>', 'by the Ilorin road, to fetch help.</p>', 'por el camino de Ilorin, a buscar socorro.</p>', 'par la route d’Ilorin, pour chercher du secours.</p>')
SN = L("<p class='dw-p'>Em 1858, Selim escreveu sobre o comércio no Níger a um comerciante inglês que, segundo o jornal, o tinha comprado no Egito quando menino. O Preston Chronicle publicou trechos em 25 de setembro. Neles, Selim sugere tirar jovens da escravidão, pagando por eles, para cuidar das cargas no caminho até Lagos. Mas termina com outra proposta. Diz que os africanos livres não trabalhariam para os comerciantes e que restava comprar pessoas escravizadas, “para fins domésticos e outros, até que se encontre um remédio melhor”. Quem escreveu isso tinha sido, ele mesmo, capturado e vendido em criança.</p>",
       "<p class='dw-p'>In 1858 Selim wrote about trade on the Niger to an English merchant who, according to the newspaper, had bought him in Egypt as a boy. The Preston Chronicle printed extracts on 25 September. In them Selim suggests paying to free young men from slavery, to look after the loads on the road to Lagos. But he ends with another proposal. He says free Africans would not work for the traders, and that what remained was to buy enslaved people, “for domestic and other purposes till a better remedy is found out”. The man who wrote this had himself been captured and sold as a child.</p>",
       "<p class='dw-p'>En 1858, Selim escribió sobre el comercio en el Níger a un comerciante inglés que, según el periódico, lo había comprado en Egipto cuando era niño. El Preston Chronicle publicó fragmentos el 25 de septiembre. En ellos, Selim sugiere pagar para sacar a jóvenes de la esclavitud y que cuiden de las cargas en el camino a Lagos. Pero termina con otra propuesta. Dice que los africanos libres no trabajarían para los comerciantes y que quedaba comprar personas esclavizadas, “para fines domésticos y otros, hasta que se encuentre un remedio mejor”. Quien escribió esto había sido, él mismo, capturado y vendido de niño.</p>",
       "<p class='dw-p'>En 1858, Selim écrivit au sujet du commerce sur le Niger à un marchand anglais qui, selon le journal, l’avait acheté en Égypte lorsqu’il était enfant. Le Preston Chronicle publia des extraits le 25 septembre. Selim y suggère de payer pour sortir des jeunes gens de l’esclavage, afin qu’ils veillent sur les charges en route vers Lagos. Mais il finit par une autre proposition. Il dit que les Africains libres ne travailleraient pas pour les marchands et qu’il restait à acheter des personnes esclavisées, « à des fins domestiques et autres, jusqu’à ce qu’on trouve un meilleur remède ». Celui qui écrivait cela avait lui-même été capturé et vendu enfant.</p>")
troca(S, 'corpo', SP, {l: SP[l] + SN[l] for l in LG})
OMV = 'https://onemorevoice.org/html/transcriptions/liv_020017_TEI.html'
SF = L('e nos despachos da legação dos Estados Unidos em Monróvia, de 1875.', 'and in the dispatches of the United States legation in Monrovia, 1875.', 'y en los despachos de la legación de Estados Unidos en Monrovia, de 1875.', 'et dans les dépêches de la légation des États-Unis à Monrovia, de 1875.')
SG = L(f" As cartas de 1858 (The Preston Chronicle and Lancashire Advertiser, 25 de setembro de 1858) foram lidas em 1º de janeiro de 2027 na <a href='{OMV}' class='dw-link'>One More Voice</a>.",
       f" The letters of 1858 (The Preston Chronicle and Lancashire Advertiser, 25 September 1858) were read on 1 January 2027 at <a href='{OMV}' class='dw-link'>One More Voice</a>.",
       f" Las cartas de 1858 (The Preston Chronicle and Lancashire Advertiser, 25 de septiembre de 1858) se leyeron el 1 de enero de 2027 en <a href='{OMV}' class='dw-link'>One More Voice</a>.",
       f" Les lettres de 1858 (The Preston Chronicle and Lancashire Advertiser, 25 septembre 1858) ont été lues le 1er janvier 2027 sur <a href='{OMV}' class='dw-link'>One More Voice</a>.")
troca(S, 'corpo', SF, {l: SF[l] + SG[l] for l in LG})
