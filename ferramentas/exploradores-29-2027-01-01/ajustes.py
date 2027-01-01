"""Ajustes dos 29 perfis (1/1/2027), feitos só na memória. Os textos não mudam."""
import re
LG = ('pt', 'en', 'es', 'fr')
def L(pt, en, es, fr): return dict(pt=pt, en=en, es=es, fr=fr)
REC = L(' Recorte da WAS.', ' Cropped by WAS.', ' Recorte de la WAS.', ' Recadrage de la WAS.')
DESF = L(' Recorte da WAS, com as laterais desfocadas.', ' Cropped by WAS, with blurred sides.', ' Recorte de la WAS, con los lados desenfocados.', ' Recadrage de la WAS, avec les côtés floutés.')
FT = ('foto', 'foto2'); AVISOS = []
# nome do item quando muda de língua: a grafia que o próprio texto usa
NOME_CMS = {'egeria': L('Egéria', 'Egeria', 'Egeria', 'Égérie'), 'hanno-the-navigator': L('Hanão, o Navegador', 'Hanno the Navigator', 'Hanón el Navegante', 'Hannon le Navigateur'), 'erik-the-red': L('Erik, o Vermelho', 'Erik the Red', 'Erik el Rojo', 'Erik le Rouge')}; ORDEM_LING = {}
# Outros nomes, para o ligador. Fora de propósito, por serem ambíguos: "Darcy", "Hanão"/"Hanno" (nome comum em Cartago, e prenome), "Lehmann", "Batten", "Powell" (lago, Baden-Powell), "Klenova", "Brazil", "Berta", "Payne", "Erik",
# "Stradelli", "Barroso", "Champollion" sozinho (também é museu e cratera; o nome inteiro basta), "Piccard" (Auguste, Jacques), "Kishen", "Krishna" (divindade), "Saman", "Masudi", "Davison", "Andrade", "Góis", "Johnson", "FitzGerald", "Exley".
# "Lim Poon": fica, porque a ordem ocidental só serve a ele. "Etéria": fica fora (palavra comum em outras línguas).
VARIANTES = {
 'babu-chiri-sherpa': ['Babu Chiri', 'Babu Chhiri Sherpa', 'Babu Chhiri'], 'darcy-ribeiro': [], 'egeria': [], 'hanno-the-navigator': ['Hanno, o Navegador', 'Hannon le Carthaginois'], 'inge-lehmann': [], 'jean-batten': ['Jane Gardner Batten'], 'john-wesley-powell': ['Major Powell', 'J. W. Powell'], 'maria-klenova': ['Maria Vasilyevna Klenova', 'Marie Klenova'],
 'poon-lim': ['Lim Poon'], 'vital-brazil': ['Vital Brazil Mineiro da Campanha'], 'berta-ribeiro': ['Berta Gleizer Ribeiro', 'Berta Gleizer'], 'cecilia-payne': ['Cecilia Payne', 'Payne-Gaposchkin'], 'erik-the-red': ['Erik o Vermelho', 'Érico, o Vermelho', 'Eric the Red', 'Érik le Rouge'], 'ermanno-stradelli': ['Conde Stradelli'],
 'graziela-maciel-barroso': ['Graziela Barroso'], 'jean-francois-champollion': ['Jean-François Champollion'], 'jeannette-piccard': [], 'kishen-singh': ['Kishen Singh Rawat'], 'saman-kunan': ['Saman Gunan'],
 'al-masudi': ['Al-Mas’udi'], 'ann-davison': [], 'antonio-de-andrade': ['Antônio de Andrade', 'Antonio de Andrade'], 'bento-de-gois': ['Bento de Goes', 'Benedict de Goes'], 'janaki-ammal': ['E. K. Janaki Ammal', 'Edavalath Kakkat Janaki Ammal'], 'katherine-johnson': ['Katherine G. Johnson'], 'lotfia-el-nadi': ['Lotfia Elnadi', 'Lotfia Al-Nadi'],
 'mabel-purefoy-fitzgerald': ['Mabel FitzGerald'], 'patyegarang': [], 'sheck-exley': ['Irby Sheck Exley']}
# fotos que não estão no Commons e trocas que dependem de foto nova: nenhuma neste lote
VERF = L('Ver a origem da foto', 'See the source of the photo', 'Ver el origen de la foto', 'Voir l’origine de la photo')
FORA_DO_COMMONS = {}; TROCA = {}
def troca(P, t): P['foto'] = dict(alt=dict(t['alt']), cap=dict(t['cap'])); P['creditos'][0] = dict(txt=dict(t['txt']), arquivo=t['arquivo'])
URL = {t['arquivo']: t['url'] for t in (*FORA_DO_COMMONS.values(), *TROCA.values())}
# textos da foto principal quando o corte tira algo que eles descrevem: (pedaço do texto antigo em português que prova que ainda é o mesmo, alt novo, legenda nova ou None)
DET = {
 'darcy-ribeiro': ('mesa comprida', L('Foto antiga de um homem de terno, em pé, falando ao microfone, com outro homem de terno atrás e um de óculos sentado à frente', 'Old photo of a man in a suit, standing and speaking into a microphone, with another man in a suit behind him and one in glasses seated in front', 'Foto antigua de un hombre de traje, de pie, hablando ante el micrófono, con otro hombre de traje detrás y uno con gafas sentado delante', 'Photo ancienne d’un homme en costume, debout, parlant au micro, avec un autre homme en costume derrière lui et un autre à lunettes assis devant'), None),
 'cecilia-payne': ('com os óculos na mão', L('Retrato em preto e branco de uma mulher de cabelo curto e suéter, da cabeça ao peito, olhando para a câmera', 'Black-and-white portrait of a woman with short hair and a sweater, head and shoulders, looking at the camera', 'Retrato en blanco y negro de una mujer de pelo corto y suéter, de la cabeza al pecho, mirando a la cámara', 'Portrait en noir et blanc d’une femme aux cheveux courts et en pull, en buste, regardant l’objectif'), None),
 'al-masudi': ('com um rolo na mão', L('Estátua de pedra clara de um homem de turbante, da cabeça ao peito, contra o céu azul', 'Pale stone statue of a man in a turban, head and shoulders, against a blue sky', 'Estatua de piedra clara de un hombre con turbante, de la cabeza al pecho, contra el cielo azul', 'Statue de pierre claire d’un homme coiffé d’un turban, en buste, sur fond de ciel bleu'), None),
 'bento-de-gois': ('pedestal', L('Estátua de bronze de um homem de barba e veste comprida, da cabeça às coxas, com árvores e céu atrás', 'Bronze statue of a bearded man in a long robe, from head to thighs, with trees and sky behind', 'Estatua de bronce de un hombre con barba y túnica larga, de la cabeza a los muslos, con árboles y cielo detrás', 'Statue de bronze d’un homme barbu en longue robe, de la tête aux cuisses, avec des arbres et le ciel derrière'), None),
 'janaki-ammal': ('pedestal com placa', L('Busto de metal de uma mulher idosa de sári, com o cabelo preso', 'Metal bust of an elderly woman in a sari, with her hair tied back', 'Busto de metal de una mujer mayor con sari y el pelo recogido', 'Buste en métal d’une femme âgée en sari, les cheveux attachés'), None)}
ALT_CARD = {  # texto alternativo do cartão, quando só o corte do cartão tira algo que o alt do corpo descreve
 'darcy-ribeiro': L('Foto antiga de um homem de terno, em pé, falando ao microfone', 'Old photo of a man in a suit, standing and speaking into a microphone', 'Foto antigua de un hombre de traje, de pie, hablando ante el micrófono', 'Photo ancienne d’un homme en costume, debout, parlant au micro'),
 'cecilia-payne': L('Retrato em preto e branco de uma mulher de cabelo curto e suéter, sentada numa sala com arquivos e estantes', 'Black-and-white portrait of a woman with short hair and a sweater, seated in a room with filing cabinets and shelves', 'Retrato en blanco y negro de una mujer de pelo corto y suéter, sentada en una sala con archivadores y estantes', 'Portrait en noir et blanc d’une femme aux cheveux courts et en pull, assise dans une pièce avec des classeurs et des étagères'),
 'poon-lim': L('Foto em preto e branco de um rapaz chinês de terno, sorrindo', 'Black-and-white photo of a young Chinese man in a suit, smiling', 'Foto en blanco y negro de un joven chino de traje, sonriendo', 'Photo en noir et blanc d’un jeune Chinois en costume, souriant'),
 'vital-brazil': L('Foto antiga de um homem de bigode, de perfil, à esquerda, ao lado de Theodore Roosevelt e de outros homens de terno', 'Old photo of a man with a moustache, in profile, on the left, beside Theodore Roosevelt and other men in suits', 'Foto antigua de un hombre con bigote, de perfil, a la izquierda, junto a Theodore Roosevelt y otros hombres de traje', 'Photo ancienne d’un homme à moustache, de profil, à gauche, près de Theodore Roosevelt et d’autres hommes en costume')}
# legenda do cartão, quando o corte não mostra o que a legenda do corpo conta
CAP_CARD = {'poon-lim': L('Poon Lim em 21 de julho de 1943. Foto da Marinha dos Estados Unidos. Domínio público, via Wikimedia Commons.', 'Poon Lim on 21 July 1943. US Navy photo. Public domain, via Wikimedia Commons.', 'Poon Lim el 21 de julio de 1943. Foto de la Marina de Estados Unidos. Dominio público, vía Wikimedia Commons.', 'Poon Lim le 21 juillet 1943. Photo de la Marine des États-Unis. Domaine public, via Wikimedia Commons.'),
 'vital-brazil': L('Vital Brazil (à esquerda) e Theodore Roosevelt em São Paulo, em 1913. American Museum Journal, 1916. Sem restrições conhecidas, via Wikimedia Commons.', 'Vital Brazil (left) and Theodore Roosevelt in São Paulo in 1913. American Museum Journal, 1916. No known restrictions, via Wikimedia Commons.', 'Vital Brazil (a la izquierda) y Theodore Roosevelt en São Paulo, en 1913. American Museum Journal, 1916. Sin restricciones conocidas, vía Wikimedia Commons.', 'Vital Brazil (à gauche) et Theodore Roosevelt à São Paulo, en 1913. American Museum Journal, 1916. Sans restrictions connues, via Wikimedia Commons.')}
def detalhe(n, P):
    "só é chamado quando a foto principal do corpo foi mesmo cortada"
    if n not in DET: return
    prova, alt, cap = DET[n]
    if prova not in P['foto']['alt']['pt']: AVISOS.append(f'{n}: o texto alternativo da foto mudou ("{P["foto"]["alt"]["pt"][:60]}"); ficou o do perfil. Ver se combina com o recorte (DET, em ajustes.py)'); return
    P['foto']['alt'] = dict(alt)
    if cap: P['foto']['cap'] = dict(cap)
def recorte(P, i):
    "foto i do corpo (0 principal, 1 segunda) cortada: diz isso na legenda e no crédito (a CC BY e a CC BY-SA pedem que a mudança seja dita). O 'Recorte' ou 'Imagem recortada' que o texto já trazia sai, para não repetir"
    for l in LG:
        for o in (P[FT[i]]['cap'], P['creditos'][i]['txt']):
            if not o[l].endswith(REC[l]): o[l] = re.sub(r'[\s,]*\(?((imagem |imagen |image |photo |foto )?(recorte|recortada|cropped|recadrage|recadrée?))( (image|photo))?\)?\.?$', '', o[l], flags=re.I).rstrip('.,; ') + '.' + REC[l]
# título e descrição de busca que passaram do tamanho no texto. Só valem enquanto os do texto forem compridos demais
SEO_T = {'ermanno-stradelli': {'es': 'Ermanno Stradelli: el conde que se quedó en Amazonia | WAS'}}
SEO_D = {}
def uma_foto(P):
    "Jeannette Piccard: fica só com a foto de 1934. A segunda (livro sueco de 1946) é domínio público na Suécia, e o Commons avisa que falta a etiqueta dos Estados Unidos"
    if len(P['creditos']) != 2: return
    if 'MSH' not in P['creditos'][1]['arquivo']: AVISOS.append('jeannette-piccard: a segunda foto do texto mudou; ver se a nova pode ficar (uma_foto, em ajustes.py, e UMA_FOTO, em montar.py)'); 
    P.pop('foto2', None); P['creditos'] = P['creditos'][:1]; P['imgs'] = {'main': P['imgs']['main']}
    for s in P['secoes']: s.pop('foto', None)
# links nos dois sentidos entre perfis que são par: uma frase a mais no fim de um parágrafo do legado. Só entra se o texto ainda não tiver o link
PARES = {
 'bento-de-gois': ('/explorers/antonio-de-andrade', 1, L('Dezessete anos depois da morte dele, outro jesuíta português, [[António de Andrade|/explorers/antonio-de-andrade]], cruzou o Himalaia e entrou no Tibete.', 'Seventeen years after his death, another Portuguese Jesuit, [[António de Andrade|/explorers/antonio-de-andrade]], crossed the Himalaya into Tibet.', 'Diecisiete años después de su muerte, otro jesuita portugués, [[António de Andrade|/explorers/antonio-de-andrade]], cruzó el Himalaya y entró en el Tíbet.', 'Dix-sept ans après sa mort, un autre jésuite portugais, [[António de Andrade|/explorers/antonio-de-andrade]], franchit l’Himalaya et entra au Tibet.')),
 'antonio-de-andrade': ('/explorers/bento-de-gois', 0, L('Antes dele, entre 1602 e 1605, outro jesuíta português, [[Bento de Góis|/explorers/bento-de-gois]], tinha ido da Índia à China por terra.', 'Before him, between 1602 and 1605, another Portuguese Jesuit, [[Bento de Góis|/explorers/bento-de-gois]], had gone overland from India to China.', 'Antes que él, entre 1602 y 1605, otro jesuita portugués, [[Bento de Góis|/explorers/bento-de-gois]], había ido de la India a China por tierra.', 'Avant lui, entre 1602 et 1605, un autre jésuite portugais, [[Bento de Góis|/explorers/bento-de-gois]], était allé de l’Inde à la Chine par voie de terre.'))}
def par(n, P):
    if n not in PARES: return
    u, i, f = PARES[n]
    if f'|{u}]]' in str(P['lead']) + str(P['secoes']) + str(P['legado']): return
    for l in LG: P['legado'][l][i] = P['legado'][l][i].rstrip() + ' ' + f[l]
def data(d):
    "'c. 896' e anos com menos de 4 algarismos não servem para os dados do Google: saem, e a ficha mostra o texto"
    return d if not d or re.fullmatch(r'\d{4}(-\d\d(-\d\d)?)?', d) else ''
def aplica(n, P, quando):
    if n == 'jeannette-piccard': uma_foto(P)
    par(n, P); P['nasc'], P['morte'] = data(P['nasc']), data(P['morte'])
    for l, t in SEO_T.get(n, {}).items():
        if len(P['seo_t'][l]) > 60: P['seo_t'][l] = t
    for l, t in SEO_D.get(n, {}).items():
        if len(P['seo_d'][l]) > 160: P['seo_d'][l] = t
    if n in ORDEM_LING: P['ordem'] = {**P['ordem'], **ORDEM_LING[n]}
    P['publicado_em'] = quando; return P
