"""Peças comuns dos perfis do lote W75c (24/12/2026): textos em 4 línguas, categorias e fotos com crédito já registrado neste repositório.
Os alt e créditos de FOT vêm de v1/mapa-aventura/guias/fotos e dos lotes anteriores; nenhum foi escrito de memória."""
def L(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
def I(x): return L(x, x, x, x)  # igual nas 4 línguas
CAT = {'Polos': ('0ea20562d9cfa9314cda14cc36e3fd6a', L('Polos', 'Poles', 'Polos', 'Pôles')),
       'Ciência': ('2b0dc983e5e0e4cb6897f9b5a4cd2005', L('Ciência', 'Science', 'Ciencia', 'Science')),
       'Oceanos e navegação': ('5f2c7f2625795075578ccbd4266cf7f0', L('Oceanos e navegação', 'Oceans and navigation', 'Océanos y navegación', 'Océans et navigation')),
       'Desertos e grandes travessias': ('75fa537366d532796c7205be5c4d0f79', L('Desertos e grandes travessias', 'Deserts and great crossings', 'Desiertos y grandes travesías', 'Déserts et grandes traversées')),
       'Selvas e florestas tropicais': ('1ef194a5a69b0145188243a8cf1eb68c', L('Selvas e florestas tropicais', 'Jungles and rainforests', 'Selvas y bosques tropicales', 'Jungles et forêts tropicales')),
       'Cavernas e mundo subterrâneo': ('62587ff6218ec55d2d19aa5241b2cc62', L('Cavernas e mundo subterrâneo', 'Caves and the underground world', 'Cuevas y mundo subterráneo', 'Grottes et monde souterrain')),
       'Montanhas': ('a634eb561b2de3972adfc227807dad19', L('Montanhas', 'Mountains', 'Montañas', 'Montagnes'))}
def cat(lista, pt, en, es, fr):
    "categorias (a 1ª é a principal) e o complemento da etiqueta do card"
    c, n = CAT[lista.split(',')[0].strip()]; k = dict(pt=pt, en=en, es=es, fr=fr)
    return dict(cat_id=c, categorias=lista, cat_nome=n, kicker={l: f'{n[l]} · {k[l]}' for l in n})
PD = L('domínio público', 'public domain', 'dominio público', 'domaine public')
# chave: (arquivo no Commons, autor, licença, alt nas 4 línguas)
FOT = {
 'polo': ('North Pole, Arctic Ocean, sea ice 04.jpg', 'Lorenz King (Matti&Keti)', 'CC BY-SA 4.0', L('Campo de gelo do mar com cristas de blocos levantados pela pressão, perto do Polo Norte', 'Field of sea ice with ridges of blocks raised by pressure, near the North Pole', 'Campo de hielo marino con crestas de bloques levantados por la presión, cerca del Polo Norte', 'Champ de glace de mer avec des crêtes de blocs soulevés par la pression, près du pôle Nord')),
 'gelo': ('Sea ice terrain.jpg', 'Harley D. Nygren (NOAA)', PD, L('Foto antiga do gelo do mar de Beaufort no inverno, visto do norte do Alasca', 'Old photograph of the Beaufort Sea ice in winter, off northern Alaska', 'Foto antigua del hielo del mar de Beaufort en invierno, al norte de Alaska', 'Photo ancienne de la glace de la mer de Beaufort en hiver, au nord de l’Alaska')),
 'degraus': ('62 Meter hoch ist die Stufenpyramide in Sakkara. 05.jpg', 'Holger Uwe Schmitt', 'CC BY-SA 4.0', L('Pirâmide de degraus sob céu azul, com colunas e blocos de pedra clara em primeiro plano, em Saqqara', 'Step pyramid under a blue sky, with columns and pale stone blocks in the foreground, at Saqqara', 'Pirámide escalonada bajo un cielo azul, con columnas y bloques de piedra clara en primer plano, en Saqqara', 'Pyramide à degrés sous un ciel bleu, avec des colonnes et des blocs de pierre claire au premier plan, à Saqqara')),
 'unas': ('Khaemwaset Restoration Text on Pyramid of Unas 1.jpg', 'DominicPerryEgyptPodcast', 'CC0', L('Face de pedra lisa e gasta da pirâmide de Unas, em Saqqara, sob céu com nuvens', 'Smooth, worn stone face of the pyramid of Unas, at Saqqara, under a cloudy sky', 'Cara de piedra lisa y gastada de la pirámide de Unas, en Saqqara, bajo un cielo con nubes', 'Face de pierre lisse et usée de la pyramide d’Ounas, à Saqqara, sous un ciel nuageux')),
 'serapeu': ('By ovedc - Serapeum of Saqqara - 04.jpg', 'Ovedc', 'CC BY-SA 4.0', L('Grande sarcófago de pedra numa galeria subterrânea de paredes ásperas, iluminada por luz amarela', 'Large stone sarcophagus in an underground gallery with rough walls, lit by yellow light', 'Gran sarcófago de piedra en una galería subterránea de paredes ásperas, iluminada con luz amarilla', 'Grand sarcophage de pierre dans une galerie souterraine aux parois rugueuses, éclairée d’une lumière jaune')),
 'gize': ('Pyramids of Giza and boat pit.jpg', 'kallerna', 'CC BY-SA 3.0', None),
 'ennedi': ('Ourini Arch at sunset, Ennedi, Chad (40598172781).jpg', 'Valerian Guillot', 'CC BY 2.0', None),
 'fez': ('Fez Medina, Morocco (6343784162).jpg', 'yeowatzup', 'CC BY 2.0', None),
 'alhambra': ('Alhambra Granada Mirador san Nicolas.jpg', 'Jebulon', PD, None),
 'varanasi': ('Varanasi 2010 ghats1.jpg', 'Marcin Białek', 'CC BY-SA 3.0', None),
 'registan': ('Registan 01.jpg', 'Bernard Gagnon', 'CC0', None),
 'charyn': ('Charyn Canyon, Kazakhstan 02.jpg', 'Bgag', 'CC0', None),
 'songkul': ('Riding at Song Kol lake.jpg', 'Kondephy', 'CC BY-SA 4.0', None),
 'everest': ('Everest North Face toward Base Camp Tibet Luca Galuzzi 2006.jpg', 'Luca Galuzzi - www.galuzzi.it', 'CC BY-SA 2.5', L('Face norte do Everest, coberta de neve e rocha, vista do lado do Tibete', 'The north face of Everest, covered in snow and rock, seen from the Tibetan side', 'Cara norte del Everest, cubierta de nieve y roca, vista desde el lado del Tíbet', 'La face nord de l’Everest, couverte de neige et de roche, vue du côté du Tibet')),
 'kangchen': ('Kangchenjunga-from-Gangtok.jpg', 'Johannes Bahrdt', 'CC BY-SA 4.0', None),
 'borneo': ('Over borneo.jpg', 'Brendan', 'CC BY-SA 2.0', None),
 'raja': ('Piaynemo Raja Ampat.jpg', 'Rolandandika', 'CC BY-SA 4.0', None),
 'aitutaki': ('Maina Island, Aitutaki Lagoon, Cook Islands.jpg', 'Patrick Nunn', 'CC BY-SA 4.0', None),
 'nazca': ('Líneas de Nazca, Nazca, Perú, 2015-07-29, DD 52.JPG', 'Diego Delso', 'CC BY-SA 4.0', None),
 'garcilaso': ('Nevado Piramide de Garcilaso desde la laguna Parón.jpg', 'PercyDextre', 'CC BY-SA 4.0', None),
 'tsingy': ('Tsingy de Bemaraha Strict Nature Reserve.jpg', 'ASMaloney', PD, None),
 'drach': ('Cuevas del Drach (35534457390).jpg', 'Sergiy Galyonkin', 'CC BY-SA 2.0', None),
 'gibraltar': ('Rock of Gibraltar South View.jpg', 'Joe Vinent', 'CC BY 3.0', None),
 'roque': ('Roque Saint-Christophe.jpg', 'Wester', 'CC BY 2.5', None),
 'canoas': ('Canoes near Tahiti. Drawing by Tupaia, c. 1769.jpg', None, PD, L('Desenho antigo de canoas polinésias com velas e remadores no mar', 'Old drawing of Polynesian canoes with sails and paddlers at sea', 'Dibujo antiguo de canoas polinesias con velas y remeros en el mar', 'Dessin ancien de pirogues polynésiennes avec voiles et pagayeurs en mer')),
 'belgica': ('La Belgica 1898.jpg', None, PD, L('Foto antiga de um veleiro de três mastros preso no gelo do mar antártico', 'Old photograph of a three-masted sailing ship trapped in Antarctic sea ice', 'Foto antigua de un velero de tres mástiles atrapado en el hielo del mar antártico', 'Photo ancienne d’un voilier à trois mâts pris dans la glace de la mer antarctique')),
}
import json, os
_AQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alt-guias.json')  # alt nas 4 línguas, copiado dos guias por arquivo do Commons
ALT = json.load(open(_AQ, encoding='utf-8'))
def _uma(k, nome, legenda):
    f, autor, lic, alt = FOT[k]; alt = alt or ALT[f]; li = lic if isinstance(lic, dict) else I(lic)
    por = L(f'Foto de {autor}', f'Photo by {autor}', f'Foto de {autor}', f'Photo de {autor}') if autor else None
    if k == 'canoas': por = L('Desenho de Tupaia, British Library', 'Drawing by Tupaia, British Library', 'Dibujo de Tupaia, British Library', 'Dessin de Tupaia, British Library')
    if k == 'belgica': por = L('Fotógrafo não identificado', 'Photographer not identified', 'Fotógrafo no identificado', 'Photographe non identifié')
    via = L('via', 'via', 'vía', 'via')
    cap = {l: f'{legenda[l]} {por[l]}, {li[l]}, {via[l]} Wikimedia Commons.' for l in legenda}
    pre = L('Licença', 'Licence', 'Licencia', 'Licence')
    txt = {l: f'{nome[l]}. {por[l]}. ' + ((li[l][0].upper() + li[l][1:]) if isinstance(lic, dict) else f'{pre[l]} {lic}') + '.' for l in legenda}
    return dict(alt=alt, cap=cap), dict(txt=txt, arquivo=f)
def fotos(main, sec):
    "main e sec: (chave em FOT, nome da imagem para o crédito, legenda), textos nas 4 línguas"
    a, ca = _uma(*main); b, cb = _uma(*sec)
    return dict(foto=a, foto2=b, creditos=[ca, cb], imgs=dict(main=main[0], sec=sec[0]))
SEM = L('Não achamos retrato com licença livre confirmada. ', 'We found no portrait with a confirmed free licence. ', 'No hallamos un retrato con licencia libre confirmada. ', 'Nous n’avons pas trouvé de portrait dont la licence libre soit confirmée. ')
def fontes(pt, en, es, fr):
    p = L('As imagens vêm do Wikimedia Commons. ', 'Images come from Wikimedia Commons. ', 'Las imágenes vienen de Wikimedia Commons. ', 'Les images viennent de Wikimedia Commons. ')
    q = L('Os fatos foram conferidos em 24 de dezembro de 2026 ', 'Facts were checked on 24 December 2026 ', 'Los hechos se verificaron el 24 de diciembre de 2026 ', 'Les faits ont été vérifiés le 24 décembre 2026 ')
    t = dict(pt=pt, en=en, es=es, fr=fr); return {l: p[l] + SEM[l] + q[l] + t[l] for l in t}
def S(id_, h2, pt, en, es, fr, **k): return dict(id=id_, h2=L(*h2), ps=L(pt, en, es, fr), **k)
def N(n, *t): return [n if isinstance(n, dict) else I(n), L(*t)]          # número em destaque
def T(ano, *t): return [ano, L(*t)]                                       # linha do tempo
def F(tit, txt): return [L(*tit), L(*txt)]                                # feito
def B(url, *t): return [L(*t), url]                                       # botão
def mapa(h2, txt, alt, cap, pts, **spec):
    "pts: lista de (lon, lat, (nomes nas 4 línguas) ou nome único, âncora, [rótulo deslocado])"
    P = {l: [[p[0], p[1], p[2] if isinstance(p[2], str) else p[2][i], *p[3:]] for p in pts] for i, l in enumerate(('pt', 'en', 'es', 'fr'))}
    return dict(h2=L(*h2), txt=L(*txt), alt=L(*alt), cap=L(*cap), spec=dict(dict(proj='merc', W=1000, tracejado=True, rotas=[]), pts=P, **spec))
def certezas(sim, nao, esp): return dict(confirmado=L(*sim), nao=L(*nao), espec=L(*esp))
