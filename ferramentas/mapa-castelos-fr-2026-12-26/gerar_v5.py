"""mapa-castelos-v4 -> v5 (avisos de Israel e Colômbia, 5 fatos, 2 frases do francês) e mapa-aventura-v106 -> v107 (aponta para a v5).
Uso, na raiz do repositório: python3 -B ferramentas/mapa-castelos-fr-2026-12-26/gerar_v5.py . Fontes: SEGUNDA-LEITURA.md. Os arquivos antigos só são lidos."""
import base64, hashlib, json, os, re
A = os.path.dirname(os.path.abspath(__file__)); V = A + '/../../v1/mapa-aventura/'
N = '\u00a0'; D = '2026-12-26'
def fr(s): return re.sub(r' ([:;»!?%])', N + r'\1', s)
def troca(s, a, b): assert s.count(a) == 1, (s.count(a), a, s); return s.replace(a, b)
d = json.load(open(V + 'mapa-castelos-v4.json', encoding='utf8')); I = d['i18n']; P = {p['lk']: p for p in d['CS']['pontos']}
MUDA = [
 ('bam', 'hist', {'pt': ('num oásis da Rota da Seda. ', 'num oásis da Rota da Seda. Foi muito danificada pelo terremoto de dezembro de 2003 e passou por obras de estabilização e restauro. '),
   'en': ('in a Silk Road oasis. ', 'in a Silk Road oasis. It was badly damaged by the earthquake of December 2003 and has undergone stabilisation and restoration work. '),
   'es': ('en un oasis de la Ruta de la Seda. ', 'en un oasis de la Ruta de la Seda. Quedó muy dañada por el terremoto de diciembre de 2003 y pasó por obras de estabilización y restauración. '),
   'fr': ('dans une oasis de la route de la soie. ', 'dans une oasis de la route de la soie. Elle a été très endommagée par le séisme de décembre 2003 et a fait l’objet de travaux de stabilisation et de restauration. ')}),
 ('amber', 'pais', {'pt': ('séc. XVII', 'séc. XVI–XVII'), 'en': ('17th century', '16th–17th centuries'), 'es': ('siglo XVII', 'siglos XVI–XVII'), 'fr': ('XVIIe siècle', 'XVIe–XVIIe siècles')}),
 ('amber', 'hist', {'pt': ('Foi erguido por Man Singh e ampliado por Jai Singh I,', 'Foi erguido por Man Singh a partir de 1592 e ampliado por Jai Singh I no século XVII,'),
   'en': ('It was built by Man Singh and enlarged by Jai Singh I,', 'It was built by Man Singh from 1592 and enlarged by Jai Singh I in the 17th century,'),
   'es': ('Fue levantado por Man Singh y ampliado por Jai Singh I,', 'Fue levantado por Man Singh a partir de 1592 y ampliado por Jai Singh I en el siglo XVII,'),
   'fr': ('Il fut élevé par Man Singh et agrandi par Jai Singh Ier,', 'Il fut élevé par Man Singh à partir de 1592 et agrandi par Jai Singh Ier au XVIIe siècle,')}),
 ('sanfelipe', 'pais', {l: ('1639', '1647–1657') for l in ('pt', 'en', 'es', 'fr')}),
 ('sanfelipe', 'hist', {'pt': ('Começou em 1639 no alto do morro de San Lázaro, sobre Cartagena das Índias, construído pela mão de obra de africanos escravizados.', 'A construção no alto do morro de San Lázaro, sobre Cartagena das Índias, foi ordenada em 1647, e a primeira parte ficou pronta em 1657, com a mão de obra de africanos escravizados.'),
   'en': ('It was begun in 1639 on top of San Lázaro hill, above Cartagena de Indias, built by the labour of enslaved Africans.', 'Its construction on top of San Lázaro hill, above Cartagena de Indias, was ordered in 1647, and the first part was finished in 1657, by the labour of enslaved Africans.'),
   'es': ('Se empezó en 1639 en lo alto del cerro de San Lázaro, sobre Cartagena de Indias, construido por la mano de obra de africanos esclavizados.', 'Su construcción en lo alto del cerro de San Lázaro, sobre Cartagena de Indias, se ordenó en 1647, y la primera parte se terminó en 1657, con la mano de obra de africanos esclavizados.'),
   'fr': ('Il fut commencé en 1639 au sommet de la colline de San Lázaro, au-dessus de Carthagène des Indes, construit par la main-d’œuvre d’Africains réduits en esclavage.', 'Sa construction au sommet de la colline de San Lázaro, au-dessus de Carthagène des Indes, fut ordonnée en 1647, et la première partie fut achevée en 1657, par la main-d’œuvre d’Africains réduits en esclavage.')}),
 ('mouros', 'pais', {'pt': ('séc. VIII–IX', 'por volta do séc. X'), 'en': ('8th–9th centuries', 'around the 10th century'), 'es': ('siglos VIII–IX', 'hacia el siglo X'), 'fr': ('VIIIe–IXe siècles', 'vers le Xe siècle')}),
 ('mouros', 'hist', {'pt': ('nos séculos VIII e IX;', 'por volta do século X;'), 'en': ('in the 8th and 9th centuries;', 'around the 10th century;'), 'es': ('en los siglos VIII y IX;', 'hacia el siglo X;'), 'fr': ('aux VIIIe et IXe siècles', 'vers le Xe siècle')}),
 ('segovia', 'hist', {'pt': ('sofreu incêndios no século XIII e em 1862', 'sofreu incêndios em 1681 e em 1862'), 'en': ('suffered fires in the 13th century and in 1862', 'suffered fires in 1681 and in 1862'),
   'es': ('sufrió incendios en el siglo XIII y en 1862', 'sufrió incendios en 1681 y en 1862'), 'fr': ('subit des incendies au XIIIe siècle et en 1862', 'subit des incendies en 1681 et en 1862')}),
 ('alhambra', 'hist', {'fr': ('commença la forteresse-palais en 1238', 'commença la construction de la forteresse-palais en 1238')}),
 ('casadatorre', 'hist', {'fr': ('commença en 1551 la Torre Singela', 'entreprit en 1551 la construction de la Torre Singela')}),
]
usa = lambda c: ['U.S. Department of State', f'https://travel.state.gov/content/tsg_aem/us/en/home/international-travel/travel-advisories/destination.{c}.html']
uk = lambda c: ['UK FCDO', f'https://www.gov.uk/foreign-travel-advice/{c}']
AVISOS = {
 'masada': {'cc': 'il', 'd': D, 't': {
  'pt': 'Motivos: terrorismo e distúrbios civis. O governo dos EUA pede que se reconsidere a viagem (nível 3 de 4) e o governo do Reino Unido desaconselha viagens a partes do país. O Canadá pede para evitar viagens não essenciais a Israel. O Reino Unido alerta para novos ataques, que podem vir de repente, voos cancelados e fechamento do espaço aéreo e de fronteiras.',
  'en': 'Reasons: terrorism and civil unrest. The US government advises reconsidering travel (level 3 of 4) and the UK government advises against travel to parts of the country. Canada says to avoid non-essential travel to Israel. The UK warns of further attacks, which can come at short notice, flight cancellations, and airspace and border closures.',
  'es': 'Motivos: terrorismo y disturbios civiles. El gobierno de EE. UU. pide reconsiderar el viaje (nivel 3 de 4) y el gobierno del Reino Unido desaconseja viajar a partes del país. Canadá pide evitar los viajes no esenciales a Israel. El Reino Unido advierte de nuevos ataques, que pueden llegar de repente, vuelos cancelados y cierres del espacio aéreo y de fronteras.',
  'fr': 'Motifs : terrorisme et troubles civils. Le gouvernement des États-Unis demande de reconsidérer le voyage (niveau 3 sur 4) et le gouvernement du Royaume-Uni déconseille de se rendre dans certaines parties du pays. Le Canada demande d’éviter les voyages non essentiels en Israël. Le Royaume-Uni met en garde contre de nouvelles attaques, qui peuvent survenir soudainement, des vols annulés et la fermeture de l’espace aérien et de frontières.'},
  'f': [usa('isr'), uk('israel'), ['Government of Canada', 'https://travel.gc.ca/destinations/israel-the-west-bank-and-the-gaza-strip']]},
 # lv: aviso leve. A ficha está ligada ao guia de Cartagena; sem o lv, o aviso apagaria o resumo do guia no mapa.
 'sanfelipe': {'cc': 'co', 'lv': 1, 'd': D, 't': {
  'pt': 'Motivos: criminalidade, terrorismo, sequestros, distúrbios civis e desastres naturais. O governo dos EUA pede que se reconsidere a viagem à Colômbia (nível 3 de 4) e o governo do Reino Unido desaconselha viagens a partes do país. A cidade de Cartagena não aparece nas listas de áreas a evitar dos dois governos, mas o nível 3 vale para o país inteiro.',
  'en': 'Reasons: crime, terrorism, kidnapping, civil unrest and natural disasters. The US government advises reconsidering travel to Colombia (level 3 of 4) and the UK government advises against travel to parts of the country. The city of Cartagena is not on either government’s list of areas to avoid, but level 3 applies to the whole country.',
  'es': 'Motivos: delincuencia, terrorismo, secuestros, disturbios civiles y desastres naturales. El gobierno de EE. UU. pide reconsiderar el viaje a Colombia (nivel 3 de 4) y el gobierno del Reino Unido desaconseja viajar a partes del país. La ciudad de Cartagena no aparece en las listas de zonas a evitar de los dos gobiernos, pero el nivel 3 vale para todo el país.',
  'fr': 'Motifs : criminalité, terrorisme, enlèvements, troubles civils et catastrophes naturelles. Le gouvernement des États-Unis demande de reconsidérer le voyage en Colombie (niveau 3 sur 4) et le gouvernement du Royaume-Uni déconseille de se rendre dans certaines parties du pays. La ville de Carthagène ne figure pas sur les listes de zones à éviter des deux gouvernements, mais le niveau 3 s’applique à tout le pays.'},
  'f': [usa('col'), uk('colombia')]},
}
for lk, campo, m in MUDA:
    p = P[lk]; velho = p[campo]; novo = troca(velho, *m['pt']) if 'pt' in m else velho
    assert sum(q[c] == velho for q in P.values() for c in ('pais', 'hist')) == 1, velho
    for l in ('en', 'es', 'fr'):
        t = I[l][velho]; t = fr(troca(t, *m[l])) if l == 'fr' and l in m else troca(t, *m[l]) if l in m else t
        I[l] = {(novo if k == velho else k): (t if k == velho else v) for k, v in I[l].items()}
    p[campo] = novo
for lk, a in AVISOS.items():
    assert 'al' not in P[lk]; a['t']['fr'] = a['t']['fr'].replace('Motifs :', 'Motifs' + (N if N + ':' in P['bam']['al']['t']['fr'] else ' ') + ':'); P[lk]['al'] = a
def grava(p, b):
    open(p, 'wb').write(b); print(os.path.basename(p), len(b), 'sha384-' + base64.b64encode(hashlib.sha384(b).digest()).decode())
grava(V + 'mapa-castelos-v5.json', json.dumps(d, ensure_ascii=False, separators=(',', ':')).encode())
CAB = '/* mapa-aventura-v107 (26/12/2026): = v106 + mapa-castelos-v5 (avisos de viagem em Masada e San Felipe de Barajas, datas e fatos conferidos). Gerado por ferramentas/mapa-castelos-fr-2026-12-26/gerar_v5.py; SEGUNDA-LEITURA na mesma pasta. Desfazer: voltar para mapa-aventura-v106.js. */\n'
s = open(V + 'mapa-aventura-v106.js', encoding='utf8').read()
grava(V + 'mapa-aventura-v107.js', (CAB + troca(s, "/v1/mapa-aventura/mapa-castelos-v4.json'", "/v1/mapa-aventura/mapa-castelos-v5.json'")).encode())
