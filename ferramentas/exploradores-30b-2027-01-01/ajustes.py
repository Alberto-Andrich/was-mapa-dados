"""Ajustes dos 30 perfis (A, B, C) e dos 5 desligados (D), de 1/1/2027, feitos só na memória. Os textos não mudam. O que sai dos cinco de D está listado em desligados() e no LEIA.md."""
import re
LG = ('pt', 'en', 'es', 'fr')
def L(pt, en, es, fr): return dict(pt=pt, en=en, es=es, fr=fr)
REC = L(' Recorte da WAS.', ' Cropped by WAS.', ' Recorte de la WAS.', ' Recadrage de la WAS.')
DESF = L(' Recorte da WAS, com as laterais desfocadas.', ' Cropped by WAS, with blurred sides.', ' Recorte de la WAS, con los lados desenfocados.', ' Recadrage de la WAS, avec les côtés floutés.')
FT = ('foto', 'foto2'); AVISOS = []
# nome do item quando muda de língua: a grafia que o próprio texto usa
NOME_CMS = {'william-of-rubruck': L('Guilherme de Rubruck', 'William of Rubruck', 'Guillermo de Rubruck', 'Guillaume de Rubrouck'), 'herodotus': L('Heródoto', 'Herodotus', 'Heródoto', 'Hérodote'), 'afanasy-nikitin': L('Afanasy Nikitin', 'Afanasy Nikitin', 'Afanasi Nikitin', 'Afanassi Nikitine')}; ORDEM_LING = {}
# Outros nomes, para o ligador. Fora de propósito, por serem ambíguos: "Clark", "Mani", "Sophia" e "Te Paea" (nome e sala de Whakarewarewa), "Lilienthal" sozinho (nome de lugares), "Aziz", "Coimbra", "Raimondi" (província e planta), "Deloria" (Vine e Philip), "Barbosa Rodrigues" sozinho (também o filho),
# "Dorion", "Nikitin", "Finlay", "Akeley" e "Carl Akeley" (outra pessoa), "Steller" (gaio, vaca-marinha, leão-marinho), "Staden", "Baudin", "Ali", "Hess", "Herodes", "Windich" (fontes), "Button". "Jemmy Button": fica, só serve a ele. "Rubruck" e "Moitessier" sozinhos: ficam, só servem a eles.
VARIANTES = {
 'eugenie-clark': [], 'anna-mani': ['Anna Modayil Mani'], 'wangari-maathai': ['Wangari Muta Maathai'], 'sophia-hinerangi': ['Te Paea Hinerangi', 'Guide Sophia'], 'gan-ying': [], 'otto-lilienthal': [], 'nuno-tristao': ['Nuno Tristao'], 'aziz-ab-saber': ['Aziz Nacib Ab’Sáber', 'Aziz Ab’Saber', 'Ab’Sáber'],
 'william-of-rubruck': ['Rubruck', 'Guilherme de Rubrouck'], 'adelmar-coimbra-filho': ['Coimbra-Filho', 'Adelmar Faria Coimbra-Filho'], 'antonio-raimondi': [], 'bernard-moitessier': ['Moitessier'], 'ella-deloria': ['Ella Deloria'], 'herodotus': ['Heródoto de Halicarnasso', 'Herodotus of Halicarnassus'],
 'joao-barbosa-rodrigues': ['Joao Barbosa Rodrigues'], 'katsuko-saruhashi': ['Saruhashi'], 'marie-dorion': ['Madame Dorion'], 'tatiana-proskouriakoff': ['Proskouriakoff'],
 'afanasy-nikitin': ['Athanasius Nikitin'], 'carlos-finlay': ['Carlos Juan Finlay'], 'delia-akeley': [], 'georg-wilhelm-steller': ['Georg Steller'], 'hans-staden': [], 'maria-czaplicka': ['Czaplicka'], 'nicolas-baudin': ['Nicolas Thomas Baudin'], 'paulo-vanzolini': ['Paulo Emílio Vanzolini', 'Vanzolini'],
 'salim-ali': ['Sálim Ali', 'Salim Moizuddin Abdul Ali'], 'shen-kuo': ['Shen Gua', 'Shen Kua'], 'tevake': [], 'victor-hess': ['Victor Franz Hess', 'Victor F. Hess'],
 'orundellico': ['Jemmy Button'], 'yuranigh': [], 'patyegarang': [], 'cristina-calderon': [], 'tommy-windich': ['Tommy Windiitj']}
# ligações que faltavam nos textos: 1ª menção fora de outro link, só se o perfil citado estiver neste lote pedido ou no ar, e só se o texto ainda não tiver o link
CT = L('Constantinopla', 'Constantinople', 'Constantinopla', 'Constantinople'); HAV = L('Havana', 'Havana', 'La Habana', 'La Havane'); CHI = L('Chichén Itzá', 'Chichen Itza', 'Chichén Itzá', 'Chichén Itzá')
LIGAR = {'aziz-ab-saber': [('Paulo Vanzolini', '/explorers/paulo-vanzolini')], 'paulo-vanzolini': [('Aziz Ab’Sáber', '/explorers/aziz-ab-saber')],
 # guias de destino: link de ida, para os lugares que levam a pessoa na lista "quem passou por aqui" (lugares, em lote.json)
 'william-of-rubruck': [(CT, '/destinations/istanbul')], 'antonio-raimondi': [('Cusco', '/destinations/cusco-sacred-valley'), ('Titicaca', '/destinations/lake-titicaca'), ('Tiahuanaco', '/destinations/tiwanaku')],
 'tatiana-proskouriakoff': [(CHI, '/destinations/chichen-itza-and-yucatan-cenotes')], 'carlos-finlay': [(HAV, '/destinations/old-havana')], 'georg-wilhelm-steller': [(L('Kamchatka', 'Kamchatka', 'Kamchatka', 'Kamtchatka'), '/destinations/kamchatka-volcanoes')]}
def ligar(n, P, pode):
    for termo_, u in LIGAR.get(n, []):
        if (u.startswith('/explorers/') and u not in pode) or f'|{u}]]' in str(P['lead']) + str(P['secoes']) + str(P['legado']): continue
        for l in LG:
            feito = False; termo = termo_[l] if isinstance(termo_, dict) else termo_
            for s in P['secoes']:
                for i, x in enumerate(s['ps'][l]):
                    ps = re.split(r'(\[\[.*?\]\])', x)
                    for j in range(0, len(ps), 2):
                        t = re.sub(r'(?<!\w)' + re.escape(termo) + r'(?!\w)', lambda _: f'[[{termo}|{u}]]', ps[j], count=1)
                        if t != ps[j]: ps[j] = t; feito = True; break
                    if feito: s['ps'][l][i] = ''.join(ps); break
                if feito: break
            if not feito: raise SystemExit(f'{n} {l}: não achei "{termo}" para ligar; rever LIGAR, em ajustes.py')
# fotos que não estão no Commons: nenhuma neste lote. URL vazia = crédito sem link
VERF = L('Ver a origem da foto', 'See the source of the photo', 'Ver el origen de la foto', 'Voir l’origine de la photo')
FORA_DO_COMMONS = {}; TROCA = {}
def troca(P, t): P['foto'] = dict(alt=dict(t['alt']), cap=dict(t['cap'])); P['creditos'][0] = dict(txt=dict(t['txt']), arquivo=t['arquivo'])
URL = {t['arquivo']: t['url'] for t in (*FORA_DO_COMMONS.values(), *TROCA.values())}
# textos da foto principal quando o corte tira algo que eles descrevem: (pedaço do texto antigo em português que prova que ainda é o mesmo, alt novo, legenda nova ou None)
DET = {}
ALT_CARD = {  # texto alternativo do cartão, quando só o corte do cartão tira algo que o alt do corpo descreve
 'anna-mani': L('Prédio antigo de pedra escura, com arcos e uma torre alta com relógio', 'Old dark-stone building with arches and a tall clock tower', 'Edificio antiguo de piedra oscura, con arcos y una torre alta con reloj', 'Ancien bâtiment de pierre sombre, avec des arcs et une haute tour à horloge'),
 'bernard-moitessier': L('Foto em preto e branco de um homem de cabelo comprido, de perfil, sem camisa, no convés de um veleiro', 'Black-and-white photo of a long-haired man in profile, shirtless, on the deck of a sailing boat', 'Foto en blanco y negro de un hombre de pelo largo, de perfil, sin camisa, en la cubierta de un velero', 'Photo en noir et blanc d’un homme aux cheveux longs, de profil, torse nu, sur le pont d’un voilier'),
 'herodotus': L('Busto de mármore de um homem de barba comprida', 'Marble bust of a man with a long beard', 'Busto de mármol de un hombre de barba larga', 'Buste en marbre d’un homme à longue barbe'),
 'joao-barbosa-rodrigues': L('Chafariz diante dos troncos de palmeiras muito altas, em foto antiga', 'Fountain in front of the trunks of very tall palm trees, in an old photo', 'Fuente ante los troncos de palmeras muy altas, en una foto antigua', 'Fontaine devant les troncs de très hauts palmiers, sur une photo ancienne'),
 'delia-akeley': L('Retrato antigo de uma mulher de cabelo claro preso, olhando para a câmera', 'Old portrait of a woman with fair hair tied up, looking at the camera', 'Retrato antiguo de una mujer de pelo claro recogido, mirando a la cámara', 'Portrait ancien d’une femme aux cheveux clairs relevés, regardant l’objectif'),
 'georg-wilhelm-steller': L('Cabeça e costelas do esqueleto de um grande mamífero marinho, numa sala escura de museu', 'Head and ribs of the skeleton of a large marine mammal, in a dark museum room', 'Cabeza y costillas del esqueleto de un gran mamífero marino, en una sala oscura de museo', 'Tête et côtes du squelette d’un grand mammifère marin, dans une salle sombre de musée'),
 'tevake': L('Fundo escuro com a letra T', 'Dark background with the letter T', 'Fondo oscuro con la letra T', 'Fond sombre avec la lettre T'),
 'victor-hess': L('Fundo escuro com as letras V e H', 'Dark background with the letters V and H', 'Fondo oscuro con las letras V y H', 'Fond sombre avec les lettres V et H')}
CAP_CARD = {  # legenda do cartão, quando o corte não mostra o que a legenda do corpo conta
 'bernard-moitessier': L('Bernard Moitessier a bordo do Joshua, no Taiti, em 1971. Foto: William Rodarmor, CC BY-SA 4.0, via Wikimedia Commons.', 'Bernard Moitessier aboard Joshua in Tahiti in 1971. Photo: William Rodarmor, CC BY-SA 4.0, via Wikimedia Commons.', 'Bernard Moitessier a bordo del Joshua, en Tahití, en 1971. Foto: William Rodarmor, CC BY-SA 4.0, vía Wikimedia Commons.', 'Bernard Moitessier à bord du Joshua, à Tahiti, en 1971. Photo : William Rodarmor, CC BY-SA 4.0, via Wikimedia Commons.'),
 'tevake': L('A inicial de Tevake. Não usamos retrato dele. Arte da WAS.', 'Tevake’s initial. We do not use a portrait of him. Artwork by WAS.', 'La inicial de Tevake. No usamos un retrato suyo. Arte de la WAS.', 'L’initiale de Tevake. Nous n’utilisons pas de portrait de lui. Création de la WAS.'),
 'victor-hess': L('As iniciais de Victor Hess. Não achamos retrato com licença segura. Arte da WAS.', 'Victor Hess’s initials. We found no portrait with a reliable licence. Artwork by WAS.', 'Las iniciales de Victor Hess. No hallamos un retrato con licencia segura. Arte de la WAS.', 'Les initiales de Victor Hess. Nous n’avons pas trouvé de portrait à licence sûre. Création de la WAS.')}
def detalhe(n, P):
    "só é chamado quando a foto principal do corpo foi mesmo cortada"
    if n not in DET: return
    prova, alt, cap = DET[n]
    if prova not in P['foto']['alt']['pt']: AVISOS.append(f'{n}: o texto alternativo da foto mudou ("{P["foto"]["alt"]["pt"][:60]}"); ficou o do perfil. Ver se combina com o recorte (DET, em ajustes.py)'); return
    P['foto']['alt'] = dict(alt)
    if cap: P['foto']['cap'] = dict(cap)
def recorte(P, i):
    "foto i do corpo (0 principal, 1 segunda) cortada: diz isso na legenda e no crédito (a CC BY e a CC BY-SA pedem que a mudança seja dita). O 'Recorte' ou 'Imagem recortada' que o texto já trazia sai, para não repetir"
    if P['creditos'][i]['txt']['pt'].endswith('Foto recortada.'): return  # já diz, na legenda e no crédito
    for l in LG:
        for o in (P[FT[i]]['cap'], P['creditos'][i]['txt']):
            if not o[l].endswith(REC[l]): o[l] = re.sub(r'[\s,]*\(?((imagem |imagen |image |photo |foto )?(recorte|recortada|cropped|recadrage|recadrée?))( (image|photo))?\)?\.?$', '', o[l], flags=re.I).rstrip('.,; ') + '.' + REC[l]
# título e descrição de busca fora do tamanho no texto. Só valem enquanto os do texto estiverem fora
SEO_T = {'otto-lilienthal': {'es': 'Otto Lilienthal, el hombre que aprendió de cigüeñas | WAS'}}
SEO_D = {'ella-deloria': {'en': 'Who was Ella Cara Deloria: the Dakota linguist who recorded Lakota stories, worked with Franz Boas and wrote the novel Waterlily.'}}
# datas que o próprio perfil diz serem incertas não vão para os dados do Google; a ficha mostra o texto. (campo, valor do texto, valor que entra). Se a conferência mudar o campo, vale o do texto
DATAS = {'maria-czaplicka': [('morte', '1921-05-27', '1921')], 'salim-ali': [('nasc', '1896-11-12', '1896')], 'marie-dorion': [('nasc', '1786', '')], 'wangari-maathai': [('nasc', '1940-04-01', '1940')], 'afanasy-nikitin': [('morte', '1475', '')], 'delia-akeley': [('nasc', '1869-12-05', '')], 'hans-staden': [('nasc', '1525', ''), ('morte', '1576', '')], 'orundellico': [('morte', '1864', '')],
         'carlos-finlay': [('nasc', '1833', '1833-12-03'), ('morte', '1915', '1915-08-20')], 'georg-wilhelm-steller': [('nasc', '1709', '1709-03-10')]}
def data(d):
    "'c. 896' e anos com menos de 4 algarismos não servem para os dados do Google: saem, e a ficha mostra o texto"
    return d if not d or re.fullmatch(r'\d{4}(-\d\d(-\d\d)?)?', d) else ''

# ---------- lote D, desligado: sem retrato de pessoa falecida, sem a foto do túmulo de Yuranigh, sem a fala de Richard Green; aviso no começo ----------
UMA_FOTO = {'orundellico', 'yuranigh', 'tommy-windich', 'victor-hess'}
AVISO = {'orundellico': L('Aviso: esta página traz o nome de pessoas yaganes falecidas. ', 'Notice: this page contains the names of Yagán people who have died. ', 'Aviso: esta página contiene el nombre de personas yaganes fallecidas. ', 'Avertissement : cette page contient le nom de personnes yagáns décédées. ')}
TIRA = {  # (onde, trecho do texto, trecho que fica), por língua
 'yuranigh': ('lead', L(' e a imagem do lugar onde está enterrado', ' and an image of the place where he is buried', ' y la imagen del lugar donde está enterrado', ' et l’image du lieu où il est enterré'), L('', '', '', '')),
 'tommy-windich': ('lead', L('o nome e a imagem de pessoas', 'the names and images of Aboriginal people', 'el nombre y la imagen de personas', 'le nom et l’image de personnes'), L('o nome de pessoas', 'the names of Aboriginal people', 'el nombre de personas', 'le nom de personnes')),
 'patyegarang': ('secoes', L(' Num texto em dharug, Green conta a chegada dos navios: “Demos a eles nossas canções”, diz. “Eles levaram toda a terra.”', ' In a text in Dharug, Green tells of the arrival of the ships: “We gave to them our songs,” he says. “They took all the country.”', ' En un texto en dharug, Green cuenta la llegada de los barcos: “Les dimos nuestras canciones”, dice. “Se llevaron toda la tierra.”', ' Dans un texte en dharug, Green raconte l’arrivée des navires : « Nous leur avons donné nos chants », dit-il. « Ils ont pris tout le pays. »'), L('', '', '', ''))}
def desligados(n, P):
    "tira e acrescenta só o que está nas tabelas acima; para com erro se o trecho não estiver lá uma vez em cada língua"
    rx = lambda t: re.escape(t).replace(r'\ ', '[ \u00a0\u202f]')  # o francês usa espaço que não quebra
    if n in TIRA:
        onde, sai, fica = TIRA[n]
        for l in LG:
            k = 0
            if onde == 'lead': P['lead'][l], k = re.subn(rx(sai[l]), lambda _: fica[l], P['lead'][l])
            else:
                for s in P['secoes']:
                    for i, x in enumerate(s['ps'][l]): s['ps'][l][i], q = re.subn(rx(sai[l]), lambda _: fica[l], x); k += q
            if k != 1: raise SystemExit(f'{n} {l}: o trecho a tirar aparece {k} vez(es); rever TIRA, em ajustes.py')
    if n in AVISO and not P['lead']['pt'].startswith('Aviso'): P['lead'] = {l: AVISO[n][l] + P['lead'][l] for l in LG}
    if n == 'orundellico':  # sai a litografia com os três rostos; a aquarela vira a única foto
        if 'Martens' not in P['creditos'][1]['arquivo']: raise SystemExit('orundellico: a segunda foto mudou; rever desligados(), em ajustes.py')
        P['foto'] = P['foto2']; P['creditos'] = P['creditos'][1:]
    if n == 'victor-hess':  # decisão de 1/1/2027: a licença da foto de 1915 no Commons não é confiável. Sai a foto com o crédito; a vista do Hafelekar abre a página
        if 'hafelekar' not in P['creditos'][1]['arquivo']: raise SystemExit('victor-hess: a segunda foto mudou; rever desligados(), em ajustes.py')
        P['foto'] = P['foto2']; P['creditos'] = P['creditos'][1:]
    if n == 'yuranigh':
        if 'gravesite' not in P['creditos'][1]['arquivo']: raise SystemExit('yuranigh: a segunda foto mudou; rever desligados(), em ajustes.py')
        P['creditos'] = P['creditos'][:1]
    if n == 'tommy-windich':  # as duas fotos são retratos: saem; entra uma foto de lugar, já recortada (sem as sombras de quem fotografou, no pé)
        P['foto'] = dict(alt=L('Planície de capim seco com arbustos baixos e colinas suaves, sob céu azul sem nuvens', 'Plain of dry grass with low shrubs and gentle hills under a cloudless blue sky', 'Llanura de hierba seca con arbustos bajos y colinas suaves, bajo un cielo azul sin nubes', 'Plaine d’herbe sèche avec des arbustes bas et des collines douces, sous un ciel bleu sans nuages'),
                         cap=L('O deserto de Gibson, na Austrália Ocidental, em 2007. Em 1874, Windich procurou água para a expedição de Forrest pelo interior árido deste estado. Foto de Gazjo, domínio público, via Wikimedia Commons. Foto recortada.', 'The Gibson Desert, Western Australia, in 2007. In 1874 Windich searched for water for Forrest’s expedition across the arid interior of this state. Photo by Gazjo, public domain, via Wikimedia Commons. Cropped photo.', 'El desierto de Gibson, en Australia Occidental, en 2007. En 1874, Windich buscó agua para la expedición de Forrest por el interior árido de este estado. Foto de Gazjo, dominio público, vía Wikimedia Commons. Foto recortada.', 'Le désert de Gibson, en Australie-Occidentale, en 2007. En 1874, Windich chercha l’eau pour l’expédition de Forrest à travers l’intérieur aride de cet État. Photo de Gazjo, domaine public, via Wikimedia Commons. Photo recadrée.'))
        P['creditos'] = [dict(txt=L('O deserto de Gibson, na Austrália Ocidental, 28 de junho de 2007, foto de Gazjo. Domínio público. Foto recortada.', 'The Gibson Desert, Western Australia, 28 June 2007, photo by Gazjo. Public domain. Cropped photo.', 'El desierto de Gibson, en Australia Occidental, 28 de junio de 2007, foto de Gazjo. Dominio público. Foto recortada.', 'Le désert de Gibson, en Australie-Occidentale, 28 juin 2007, photo de Gazjo. Domaine public. Photo recadrée.'), arquivo='Gibson Desert and moon from Alfred & Marie Range.jpg')]
    if n in UMA_FOTO:
        P.pop('foto2', None); P['imgs'] = {'main': P['imgs']['sec' if n in ('orundellico', 'victor-hess') else 'main']}
        for s in P['secoes']: s.pop('foto', None)
LENDA = set()  # perfis em que o terceiro cartão fala de lendas: montar.py troca o título dele
# categorias que não existem no site
CATS = {'herodotus': ('Ciência, Viajantes', 'Ciência, Desertos e grandes travessias'), 'tommy-windich': ('Desertos e grandes travessias, Povos indígenas', 'Desertos e grandes travessias, Sertão e povos indígenas')}
def aplica(n, P, quando):
    if n in CATS and P['categorias'] == CATS[n][0]: P['categorias'] = CATS[n][1]
    desligados(n, P)
    if 'lenda' in P['certezas'] and 'espec' not in P['certezas']: P['certezas']['espec'] = P['certezas'].pop('lenda'); LENDA.add(n)  # o lote11 chama de "lenda" o que o modelo chama de "espec"
    for c, v, novo in DATAS.get(n, []):
        if P[c] == v: P[c] = novo
    P['nasc'], P['morte'] = data(P['nasc']), data(P['morte'])
    for l, t in SEO_T.get(n, {}).items():
        if len(P['seo_t'][l]) > 60: P['seo_t'][l] = t
    for l, t in SEO_D.get(n, {}).items():
        if not 120 <= len(P['seo_d'][l]) <= 160: P['seo_d'][l] = t
    if n in ORDEM_LING: P['ordem'] = {**P['ordem'], **ORDEM_LING[n]}
    P['publicado_em'] = quando; return P
