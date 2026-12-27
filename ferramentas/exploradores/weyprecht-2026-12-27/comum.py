"""Peças comuns do perfil de Karl Weyprecht (27/12/2026), copiadas do lote W78. Muda: fotos, texto das fontes e legenda de pintura ou de autor desconhecido.
As 2 fotos foram vistas em 27/12/2026. Autor e licença: resultado da busca no Commons (commit 7ad660cdd). O ano da pintura, 1899, está na assinatura, no canto de baixo à esquerda."""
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
# chave: (arquivo no Commons, crédito nas 4 línguas, licença, alt nas 4 línguas)
FOT = {
 'retrato': ('Karl Weyprecht.jpg', L('Foto de autor desconhecido', 'Photo by an unknown author', 'Foto de autor desconocido', 'Photo d’un auteur inconnu'), PD,
   L('Retrato antigo de Karl Weyprecht, de barba cheia e casaco de oficial da marinha, olhando para o lado', 'Old portrait of Karl Weyprecht, with a full beard and a naval officer’s coat, looking to the side', 'Retrato antiguo de Karl Weyprecht, con barba poblada y abrigo de oficial de marina, mirando hacia un lado', 'Portrait ancien de Karl Weyprecht, barbe fournie et manteau d’officier de marine, le regard de côté')),
 'saida': ('Franz Chalaupka Das Verlassen der Tegethoff am 20 Mai 1874.jpg', L('Pintura de Franz Chalaupka, 1899', 'Painting by Franz Chalaupka, 1899', 'Pintura de Franz Chalaupka, 1899', 'Tableau de Franz Chalaupka, 1899'), PD,
   L('Pintura de um navio de três mastros preso no gelo, com homens e um cachorro na neve, sob nuvens escuras e um céu vermelho', 'Painting of a three-masted ship trapped in the ice, with men and a dog on the snow, under dark clouds and a red sky', 'Pintura de un barco de tres mástiles atrapado en el hielo, con hombres y un perro en la nieve, bajo nubes oscuras y un cielo rojo', 'Tableau d’un trois-mâts pris dans les glaces, avec des hommes et un chien sur la neige, sous des nuages sombres et un ciel rouge')),
}
def _uma(k, nome, legenda):
    f, por, li, alt = FOT[k]; via = L('via', 'via', 'vía', 'via')
    cap = {l: f'{legenda[l]} {por[l]}, {li[l]}, {via[l]} Wikimedia Commons.' for l in legenda}
    txt = {l: f'{nome[l]}. {por[l]}. {li[l][0].upper() + li[l][1:]}.' for l in legenda}
    return dict(alt=alt, cap=cap), dict(txt=txt, arquivo=f)
def fotos(main, sec):
    "main e sec: (chave em FOT, nome da imagem para o crédito, legenda), textos nas 4 línguas"
    a, ca = _uma(*main); b, cb = _uma(*sec)
    return dict(foto=a, foto2=b, creditos=[ca, cb], imgs=dict(main=main[0], sec=sec[0]))
def fontes(pt, en, es, fr):
    p = L('As imagens vêm do Wikimedia Commons. ', 'Images come from Wikimedia Commons. ', 'Las imágenes vienen de Wikimedia Commons. ', 'Les images viennent de Wikimedia Commons. ')
    q = L('Os fatos foram conferidos em 27 de dezembro de 2026 ', 'Facts were checked on 27 December 2026 ', 'Los hechos se verificaron el 27 de diciembre de 2026 ', 'Les faits ont été vérifiés le 27 décembre 2026 ')
    t = dict(pt=pt, en=en, es=es, fr=fr); return {l: p[l] + q[l] + t[l] for l in t}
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
