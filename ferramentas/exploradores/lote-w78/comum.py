"""Peças comuns dos perfis do lote W78 (25/12/2026), copiadas do lote W75c. Muda: categoria Sertão, fotos deste lote e data da conferência.
Autor e licença de FOT vêm de v1/mapa-aventura/guias/fotos e v1/neste-dia; os alt foram escritos olhando as cópias pequenas que já estão no repositório."""
def L(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
def I(x): return L(x, x, x, x)  # igual nas 4 línguas
CAT = {'Sertão e povos indígenas': ('15070314f0a48a72124e97c2578ab42', L('Sertão e povos indígenas', 'Brazil’s interior and Indigenous peoples', 'Interior de Brasil y pueblos indígenas', 'Sertão et peuples autochtones')),
       'Polos': ('0ea20562d9cfa9314cda14cc36e3fd6a', L('Polos', 'Poles', 'Polos', 'Pôles')),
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
 'chilkoot': ('Chilkoot Trail Summit.jpg', 'Alec Knowles', 'CC BY-SA 3.0', L('O alto do passo Chilkoot com neve, pedras escuras, montanhas e uma placa vermelha de sinalização, sob céu fechado', 'The top of the Chilkoot Pass with snow, dark rocks, mountains and a red trail marker, under an overcast sky', 'Lo alto del paso Chilkoot con nieve, piedras oscuras, montañas y una señal roja del sendero, bajo un cielo cubierto', 'Le haut du col Chilkoot avec de la neige, des roches sombres, des montagnes et un repère rouge du sentier, sous un ciel couvert')),
 'degraus': ('ChilkootPass steps.jpg', 'George G. Cantwell', PD, L('Foto antiga de uma fila de homens com cargas nas costas subindo uma encosta íngreme de neve', 'Old photograph of a line of men with loads on their backs climbing a steep snow slope', 'Foto antigua de una fila de hombres con cargas a la espalda que suben una ladera empinada de nieve', 'Photo ancienne d’une file d’hommes, charge sur le dos, montant une pente de neige raide')),
 'pinturas': ('Parque Nacional da Serra da Capivara (31729564913).jpg', 'Janine Moraes / Ministério da Cultura', 'CC BY 2.0', L('Pinturas rupestres vermelhas numa parede de pedra clara: animais grandes e pequenas figuras humanas em movimento', 'Red rock paintings on a pale stone wall: large animals and small human figures in motion', 'Pinturas rupestres rojas en una pared de piedra clara: animales grandes y pequeñas figuras humanas en movimiento', 'Peintures rupestres rouges sur une paroi de pierre claire : de grands animaux et de petites figures humaines en mouvement')),
 'arco': ('Parque nacional serra da capivara-THIAGO CAMPI-03.jpg', 'Thiago Campi', 'CC BY-SA 4.0', L('A Via Láctea no céu noturno sobre a Pedra Furada, um arco de rocha cercado de mata na Serra da Capivara', 'The Milky Way in the night sky above Pedra Furada, a rock arch among trees in the Serra da Capivara', 'La Vía Láctea en el cielo nocturno sobre la Pedra Furada, un arco de roca entre árboles en la Serra da Capivara', 'La Voie lactée dans le ciel nocturne au-dessus de la Pedra Furada, une arche de roche parmi les arbres dans la Serra da Capivara')),
}
def _uma(k, nome, legenda):
    f, autor, lic, alt = FOT[k]; li = lic if isinstance(lic, dict) else I(lic)
    por = L(f'Foto de {autor}', f'Photo by {autor}', f'Foto de {autor}', f'Photo d’{autor}' if autor[0] in 'AEIOUYÉ' else f'Photo de {autor}') if autor else None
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
    q = L('Os fatos foram conferidos em 25 de dezembro de 2026 ', 'Facts were checked on 25 December 2026 ', 'Los hechos se verificaron el 25 de diciembre de 2026 ', 'Les faits ont été vérifiés le 25 décembre 2026 ')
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
