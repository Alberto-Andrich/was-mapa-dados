"""Ajustes dos 26 perfis (1/1/2027), feitos só na memória. Os textos não mudam."""
import re
LG = ('pt', 'en', 'es', 'fr')
def L(pt, en, es, fr): return dict(pt=pt, en=en, es=es, fr=fr)
REC = L(' Recorte da WAS.', ' Cropped by WAS.', ' Recorte de la WAS.', ' Recadrage de la WAS.')
DESF = L(' Recorte da WAS, com as laterais desfocadas.', ' Cropped by WAS, with blurred sides.', ' Recorte de la WAS, con los lados desenfocados.', ' Recadrage de la WAS, avec les côtés floutés.')
FT = ('foto', 'foto2'); AVISOS = []
# nome do item quando muda de língua: a grafia que o próprio texto usa em francês
NOME_CMS = {'harkhuf': L('Harkhuf', 'Harkhuf', 'Harkhuf', 'Herkhouf')}; ORDEM_LING = {'harkhuf': {'fr': 'Herkhouf'}}
# Outros nomes, para o ligador. Fora de propósito, por serem ambíguos: "Mackenzie" (rio, delta), "Stefansson", "Laroche", "Fossey" (fundação), "Lutz" (Adolpho), "Baker" (Samuel), "Gudrid" (há duas na saga), "Léry", "Döbereiner" (químico alemão), "Ross", "Flinders" (ilha, serra, rua),
# "Gombu", "Raposo Tavares" (rodovia e bairro), "Ronne" (plataforma de gelo e Finn), "Lacerda", "Jones", "Carson", "Wu".
VARIANTES = {
 'lucy-walker': [], 'alexander-mackenzie': ['Sir Alexander Mackenzie'], 'vilhjalmur-stefansson': ['Vilhjálmur Stefánsson'], 'raymonde-de-laroche': ['Élise Raymonde Deroche', 'Raymonde Delaroche'], 'dian-fossey': [], 'phanthog': ['Pan Duo'],
 'bertha-lutz': ['Bertha Maria Júlia Lutz'], 'florence-baker': ['Lady Florence Baker'], 'gudrid-thorbjarnardottir': ['Gudrid Thorbjarnardottir', 'Guðríðr Þorbjarnardóttir'], 'harkhuf': ['Herkhuf', 'Horkhuf', 'Herkhouf', 'Harkhouf'], 'ipiirvik': ['Ebierbing', 'Joe Ebierbing'],
 'jean-de-lery': ['Jean de Lery'], 'johanna-dobereiner': ['Johanna Dobereiner'], 'john-ross': ['Sir John Ross'], 'matthew-flinders': [], 'nawang-gombu': ['Nawang Gombu Sherpa'],
 'alain-bombard': [], 'amy-johnson': [], 'antonio-raposo-tavares': ['Antonio Raposo Tavares', 'António Raposo Tavares'], 'edith-ronne': ['Jackie Ronne'], 'francisco-jose-de-lacerda-e-almeida': ['Lacerda e Almeida'], 'ibn-al-haytham': ['Alhazen', 'Alhacén'], 'lois-jones': [],
 'luis-valcarcel': ['Luis Valcárcel', 'Luis Eduardo Valcárcel'], 'rachel-carson': ['Rachel Louise Carson'], 'wu-lien-teh': []}
# foto que não está no Commons: i = posição (0 principal, 1 segunda), a chave com que tem de entrar em v1/leves-h e a página de origem
VERF = L('Ver a origem da foto', 'See the source of the photo', 'Ver el origen de la foto', 'Voir l’origine de la photo')
FORA_DO_COMMONS = {}
# troca recomendada pela conferência, que só vale se a foto chegar em v1/leves-h com esta chave. Textos da conferência
TROCA = {'lucy-walker': dict(arquivo='lucy-walker-retrato-1871', url='https://alpinejournal.org.uk/Contents/Contents_1917_files/AJ%201917%20Vol%2031%2097-109%20In%20Memoriam.pdf',
  alt=L('Retrato antigo de uma mulher, da cabeça ao peito, em preto e branco', 'Old black-and-white portrait of a woman, head and shoulders', 'Retrato antiguo de una mujer, de la cabeza al pecho, en blanco y negro', 'Portrait ancien d’une femme, en buste, en noir et blanc'),
  cap=L('Lucy Walker em 1871, o ano do Matterhorn. Autor desconhecido, publicada no Alpine Journal em 1917. Domínio público.', 'Lucy Walker in 1871, the year of the Matterhorn. Unknown photographer, published in the Alpine Journal in 1917. Public domain.', 'Lucy Walker en 1871, el año del Cervino. Autor desconocido, publicada en el Alpine Journal en 1917. Dominio público.', 'Lucy Walker en 1871, l’année du Cervin. Photographe inconnu, publiée dans l’Alpine Journal en 1917. Domaine public.'),
  txt=L('Lucy Walker em 1871, autor desconhecido, Alpine Journal, volume 31, 1917. Domínio público.', 'Lucy Walker in 1871, unknown photographer, Alpine Journal, volume 31, 1917. Public domain.', 'Lucy Walker en 1871, autor desconocido, Alpine Journal, volumen 31, 1917. Dominio público.', 'Lucy Walker en 1871, photographe inconnu, Alpine Journal, volume 31, 1917. Domaine public.'))}
def troca(P, t): ALT_CARD.pop(P['slug'], None); P['foto'] = dict(alt=dict(t['alt']), cap=dict(t['cap'])); P['creditos'][0] = dict(txt=dict(t['txt']), arquivo=t['arquivo'])
URL = {t['arquivo']: t['url'] for t in (*FORA_DO_COMMONS.values(), *TROCA.values())}
# textos da foto principal quando o corte tira algo que eles descrevem: (pedaço do texto antigo em português que prova que ainda é o mesmo, alt novo, legenda nova ou None)
DET = {
 'alexander-mackenzie': ('Gravura oval', L('Gravura de um homem de cabelo curto e ondulado, com casaco escuro e lenço claro no pescoço', 'Engraving of a man with short wavy hair, in a dark coat and pale neckcloth', 'Grabado de un hombre de pelo corto y ondulado, con abrigo oscuro y pañuelo claro al cuello', 'Gravure d’un homme aux cheveux courts et ondulés, en manteau sombre et cravate claire'), None),
 'vilhjalmur-stefansson': ('sentado numa escadaria', L('Fotografia antiga de um homem de cabelo crespo, terno escuro, camisa branca e gravata, olhando para a câmera', 'Old photograph of a man with curly hair, in a dark suit, white shirt and tie, looking at the camera', 'Fotografía antigua de un hombre de pelo rizado, con traje oscuro, camisa blanca y corbata, mirando a la cámara', 'Photographie ancienne d’un homme aux cheveux bouclés, en costume sombre, chemise blanche et cravate, regardant l’objectif'), None),
 'harkhuf': ('com um bastão comprido', L('Relevo pintado de um homem egípcio, da cabeça ao peito, com colar largo e barba curta', 'Painted relief of an Egyptian man, head and shoulders, with a broad collar and short beard', 'Relieve pintado de un hombre egipcio, de la cabeza al pecho, con collar ancho y barba corta', 'Relief peint d’un Égyptien, en buste, avec un large collier et une barbe courte'), None),
 'jean-de-lery': ('a data de 1578', L('Parte de cima da página de rosto de um livro antigo, em papel amarelado, com o título em francês', 'Upper part of the title page of an old book on yellowed paper, with its title in French', 'Parte superior de la portada de un libro antiguo, en papel amarillento, con el título en francés', 'Haut de la page de titre d’un livre ancien, sur papier jauni, avec le titre en français'), None),
 'alain-bombard': ('sentado numa plateia', L('Homem de barba curta grisalha e terno escuro, olhando para o lado', 'Man with a short greying beard and a dark suit, looking to one side', 'Hombre de barba corta canosa y traje oscuro, mirando hacia un lado', 'Homme à la barbe courte grisonnante, en costume sombre, regardant de côté'), None)}
ALT_CARD = {'lucy-walker': L('Gravura antiga de alpinistas e guias diante de um hotel; no centro, uma mulher de chapéu está de pé junto à porta', 'Old engraving of climbers and guides in front of a hotel; in the centre a woman in a hat stands by the door', 'Grabado antiguo de alpinistas y guías ante un hotel; en el centro, una mujer con sombrero está de pie junto a la puerta', 'Gravure ancienne d’alpinistes et de guides devant un hôtel ; au centre, une femme en chapeau se tient près de la porte')}  # texto alternativo do cartão, quando só o corte do cartão tira algo que o alt do corpo descreve
def detalhe(n, P):
    "só é chamado quando a foto principal do corpo foi mesmo cortada"
    if n not in DET: return
    prova, alt, cap = DET[n]
    if prova not in P['foto']['alt']['pt']: AVISOS.append(f'{n}: o texto alternativo da foto mudou ("{P["foto"]["alt"]["pt"][:60]}"); ficou o do perfil. Ver se combina com o recorte (DET, em ajustes.py)'); return
    P['foto']['alt'] = dict(alt)
    if cap: P['foto']['cap'] = dict(cap)
def recorte(P, i):
    "foto i do corpo (0 principal, 1 segunda) cortada: diz isso na legenda e no crédito (a CC BY e a CC BY-SA pedem que a mudança seja dita). O 'Recorte' que o texto já trazia sai, para não repetir"
    for l in LG:
        for o in (P[FT[i]]['cap'], P['creditos'][i]['txt']):
            if not o[l].endswith(REC[l]): o[l] = re.sub(r'\s*\(?(recorte|cropped|recadrage|recadrée?)\)?\.?$', '', o[l], flags=re.I).rstrip('. ') + '.' + REC[l]
# título e descrição de busca que passaram do tamanho no texto. Só valem enquanto os do texto forem compridos demais
SEO_T = {'bertha-lutz': {'fr': 'Bertha Lutz, zoologiste à l’écoute des grenouilles | WAS'}}
SEO_D = {'vilhjalmur-stefansson': {'en': 'Who was Vilhjalmur Stefansson: the Arctic with Pannigabluk and Natkusiak, the islands he found, the loss of the Karluk, Wrangel Island and a son he kept quiet.'}}
SEM_RETRATO = L(' Não achamos retrato dela com licença livre fora dos Estados Unidos.', ' We found no portrait of her that is free to use outside the United States.', ' No hallamos un retrato suyo de uso libre fuera de Estados Unidos.', ' Nous n’avons pas trouvé de portrait d’elle libre de droits hors des États-Unis.')
def dian(P):
    "abre com a cabana de Karisoke; a foto do jornal de 1968 sai (domínio público só nos Estados Unidos). Fica sem segunda foto"
    if len(P['creditos']) == 2:
        if 'cabin' not in P['creditos'][1]['arquivo']: raise SystemExit('dian-fossey: a segunda foto do texto não é mais a da cabana; rever dian(), em ajustes.py')
        P['foto'] = P.pop('foto2'); P['creditos'] = [P['creditos'][1]]
        for s in P['secoes']: s.pop('foto', None)
        P['imgs'] = {'main': P['imgs'].get('sec', 'dian-fossey-karisoke')}
        for l in LG: P['foto']['cap'][l] = re.sub(r'(?<=\.)( (?:Foto|Photo) )', lambda m_: SEM_RETRATO[l] + m_[1], P['foto']['cap'][l], count=1)
def aplica(n, P, quando):
    if n == 'dian-fossey': dian(P)
    f = FORA_DO_COMMONS.get(n)
    if f and P['creditos'][f['i']]['arquivo'] == f['url']: P['creditos'][f['i']]['arquivo'] = f['arquivo']
    if n == 'ibn-al-haytham' and P['creditos'][0]['arquivo'] == 'Alhazen (122459248).jpg': P['creditos'][0]['arquivo'] = 'Selenographia 1647 (122459248).jpg'  # o busto foi refeito da folha de rosto inteira
    if n == 'francisco-jose-de-lacerda-e-almeida' and P['nasc'] == '1753-08-22': P['nasc'] = '1753'  # 22/8 é o batismo: os dados para o Google ficam só com o ano
    for l, t in SEO_T.get(n, {}).items():
        if len(P['seo_t'][l]) > 60: P['seo_t'][l] = t
    for l, t in SEO_D.get(n, {}).items():
        if len(P['seo_d'][l]) > 160: P['seo_d'][l] = t
    if n in ORDEM_LING: P['ordem'] = {**P['ordem'], **ORDEM_LING[n]}
    P['publicado_em'] = quando; return P
