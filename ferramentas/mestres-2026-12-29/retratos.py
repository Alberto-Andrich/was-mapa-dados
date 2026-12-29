"""Retratos. PRONTOS: já em v1/leves-h e vistos em 29/12/2026: arquivo do Commons, recorte (centro x, centro y, lado; tudo em fração da LARGURA da foto, para a cabeça sair inteira) e legenda com crédito nas 4 línguas.
A_PEDIR: nome no Commons e o que a busca mostrou da licença. Quando o robô baixar: OLHAR a foto, conferir a licença, e passar a linha para PRONTOS com recorte e legenda. Enquanto isso a página desenha as iniciais."""
PD = ['domínio público', 'public domain', 'dominio público', 'domaine public']
def L(pt, en, es, fr, autor, lic=PD):
    lic = [lic] * 4 if isinstance(lic, str) else lic
    via = ['via Wikimedia Commons', 'via Wikimedia Commons', 'vía Wikimedia Commons', 'via Wikimedia Commons']
    return [f'{t} {autor[i] if isinstance(autor, list) else autor}, {lic[i]}, {via[i]}.' for i, t in enumerate((pt, en, es, fr))]
IMAG = ['O rosto é imaginado: não existe retrato antigo dele.', 'The face is imagined: no ancient portrait of him exists.', 'El rostro es imaginado: no existe un retrato antiguo suyo.', 'Le visage est imaginé : il n’existe aucun portrait antique de lui.']
PRONTOS = {
 'eratostenes': ('Eratosthenes Teaching in Alexandria (Bernardo Strozzi, Montreal).jpg', (.27, .27, .50), L(*IMAG, ['Pintura de Bernardo Strozzi, por volta de 1635', 'Painting by Bernardo Strozzi, around 1635', 'Pintura de Bernardo Strozzi, hacia 1635', 'Tableau de Bernardo Strozzi, vers 1635'])),
 'ptolomeu': ('Ptolemy 1476 with armillary sphere model.jpg', (.44, .36, .66), L(*IMAG, ['Justus van Gent e Pedro Berruguete, cerca de 1476, Louvre', 'Justus van Gent and Pedro Berruguete, around 1476, Louvre', 'Justus van Gent y Pedro Berruguete, hacia 1476, Louvre', 'Juste de Gand et Pedro Berruguete, vers 1476, Louvre'])),
 'galileu': ('Justus Sustermans - Portrait of Galileo Galilei, 1636FXD.jpg', (.50, .35, .60), L('Galileu em 1636.', 'Galileo in 1636.', 'Galileo en 1636.', 'Galilée en 1636.', 'Justus Sustermans')),
 'newton': ('Portrait of Sir Isaac Newton, 1689 (brightened).jpg', (.52, .31, .62), L('Newton em 1689.', 'Newton in 1689.', 'Newton en 1689.', 'Newton en 1689.', 'Godfrey Kneller')),
 'einstein': ('Albert Einstein 1921 by F Schmutzer.jpg', (.58, .40, .54), L('Einstein em Viena, em 1921.', 'Einstein in Vienna in 1921.', 'Einstein en Viena, en 1921.', 'Einstein à Vienne, en 1921.', 'Ferdinand Schmutzer')),
 'cecilia-payne': ('Cecilia Helena Payne-Gaposchkin (1900-1979) - Science Service.jpg', (.42, .35, .40), L('Cecilia Payne no observatório de Harvard.', 'Cecilia Payne at the Harvard observatory.', 'Cecilia Payne en el observatorio de Harvard.', 'Cecilia Payne à l’observatoire de Harvard.', ['Smithsonian Institution/Science Service, restauração de Adam Cuerden', 'Smithsonian Institution/Science Service, restored by Adam Cuerden', 'Smithsonian Institution/Science Service, restauración de Adam Cuerden', 'Smithsonian Institution/Science Service, restauration d’Adam Cuerden'])),
 'katherine-johnson': ('Katherine Johnson at NASA, in 1966.jpg', (.43, .42, .56), L('Katherine Johnson na NASA, em 1966.', 'Katherine Johnson at NASA in 1966.', 'Katherine Johnson en la NASA, en 1966.', 'Katherine Johnson à la NASA, en 1966.', 'NASA, Adam Cuerden')),
 'lynn-margulis': ('Lynn Margulis 2005.jpg', (.50, .42, .62), L('Lynn Margulis em La Coruña, em 2005.', 'Lynn Margulis in La Coruña in 2005.', 'Lynn Margulis en La Coruña, en 2005.', 'Lynn Margulis à La Corogne, en 2005.', 'Javier Pedreira', 'CC BY 2.0')),
 'rachel-carson': ('Rachel Carson w.jpg', (.48, .46, .92), L('Rachel Carson.', 'Rachel Carson.', 'Rachel Carson.', 'Rachel Carson.', 'U.S. Fish and Wildlife Service')),
}
A_PEDIR = {  # slug: (arquivo no Commons, o que se leu na busca em 29/12/2026)
 'copernico': ('Nikolaus Kopernikus.jpg', 'domínio público; retrato de Toruń, cerca de 1580, 1024 x 1001'),
 'kepler': ('Johannes Kepler, van der Heyden.jpg', 'domínio público; gravura de Jacob van der Heyden. NÃO usar "Johannes Kepler 1610.jpg": o próprio Commons diz que é outro homem'),
 'caroline-herschel': ('Herschel Caroline 1829.jpg', 'domínio público; M. G. Tieleman, 1829, 1500 x 1850'),
 'henrietta-leavitt': ('Henrietta Swan Leavitt.jpg', 'domínio público nos EUA (antes de 1931); cerca de 1898, 2388 x 3171'),
 'edwin-hubble': ('Studio portrait photograph of Edwin Powell Hubble.JPG', 'domínio público nos EUA (sem aviso de direitos); Johan Hagemeyer, 1931. O autor morreu em 1962: conferir se serve fora dos EUA'),
 'georges-lemaitre': ('GLemaitre30.jpg', 'marcada domínio público, autor desconhecido, 1930; 602 x 900. O Commons já apagou outra foto dele: conferir'),
 'marie-curie': ('Marie Curie c. 1920s.jpg', 'domínio público; Henri Manuel (morto em 1947), 1920 x 2609'),
 'chien-shiung-wu': ('Chien-Shiung Wu (1912-1997) in 1963 - Restoration.jpg', 'sem restrições conhecidas, Smithsonian Institution Archives'),
 'richard-feynman': ("Richard Feynman's badge photo from Los Alamos National Laboratory.jpg", 'CC0; Los Alamos National Laboratory, 2490 x 3058'),
 'abdus-salam': ('Abdus Salam 1987.jpg', 'CC BY-SA 3.0 nl; Bart Molendijk / Anefo, 1520 x 1872'),
 'carl-sagan': ('Carl Sagan Planetary Society cropped.png', 'domínio público, NASA JPL; pequena, 326 x 389'),
 'stephen-hawking': ('Stephen hawking 2008 nasa.jpg', 'domínio público, NASA/Paul Alers, 2591 x 2709'),
 'jocelyn-bell-burnell': ('Susan Jocelyn Bell (Burnell), 1967.jpg', 'CC BY-SA 2.0; Roger W Haworth'),
 'vera-rubin': ('Vera Rubin measuring spectra.jpg', 'CC BY 4.0; NOIRLab/NSF/AURA, 1920 x 1525'),
 'brian-cox': ('Professor Brian Cox OBE FRS.jpg', 'CC BY-SA 3.0; Royal Society, 960 x 1440'),
 'gladys-west': ('181206-F-DT527-087 (cropped).jpg', 'domínio público, Força Aérea dos EUA, 2459 x 2965'),
 'milton-santos': ('Milton Santos (TV Brasil).jpg', 'CC BY 3.0 br; TV Brasil, 881 x 673'),
 'meghnad-saha': ('Dr-Meghnad-Saha.jpg', 'domínio público na Índia, 444 x 640'),
 'cesar-lattes': ('César Lattes (crop 1).jpg', 'Arquivo Nacional; a etiqueta desta versão não apareceu na busca: conferir'),
 'inge-lehmann': ('Inge Lehman.jpg', 'Even Neuhaus, 1932, Biblioteca Real da Dinamarca; licença a conferir'),
 'marcelo-gleiser': ('LowResMarcelo-Gleiser.jpg', 'licença NÃO vista: conferir'),
}
SEM = {'aristarco': 'só estátua moderna', 'hiparco': 'só imagem inventada', 'zhang-heng': 'só busto moderno e selo', 'hipatia': 'só imagem inventada', 'aryabhata': 'só estátua moderna; não há registro do rosto', 'al-khwarizmi': 'só estátua e selo', 'ibn-al-haytham': 'só imagem inventada',
 'al-biruni': 'só imagem inventada', 'shen-kuo': 'só imagem moderna', 'ulugh-beg': 'só reconstituição', 'wang-zhenyi': 'só desenho moderno', 'chandrasekhar': 'fotos com direitos em dúvida (American Institute of Physics)', 'rosalind-franklin': 'fotos com direitos reservados', 'beatrice-tinsley': 'nenhuma livre à vista',
 'margaret-burbidge': 'há 5 arquivos na categoria do Commons: ver', 'johanna-dobereiner': 'a do Commons tem direitos duvidosos; pedir uma à Embrapa', 'thebe-medupe': 'nenhuma livre à vista'}
