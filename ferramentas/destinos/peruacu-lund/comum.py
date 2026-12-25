"""Partes iguais nos dois guias: fontes de aviso, entrada no país e saúde, e as frases sobre elas (mesmas do e275 e do e276)."""
import html, re
LG = ('pt', 'en', 'es', 'fr')
def s4(pt, en, es, fr): return dict(zip(LG, (pt, en, es, fr)))
def f(u, org, pt, en, es, fr, dt=''):
    """Fonte: endereço, instituição (texto ou 4 línguas), assunto em 4 línguas, data da página."""
    o = org if isinstance(org, tuple) else (org,) * 4; d = f' ({dt})' if dt else ''
    return (u, s4(f'{o[0]}: {pt}{d}', f'{o[1]}: {en}{d}', f'{o[2]}: {es}{d}', f'{o[3]} : {fr}{d}'))
UK = ('Governo do Reino Unido', 'UK Government', 'Gobierno del Reino Unido', 'Gouvernement du Royaume-Uni')
US = ('Departamento de Estado dos EUA', 'U.S. Department of State', 'Departamento de Estado de EE. UU.', 'Département d’État des États-Unis')
MS = ('Ministério da Saúde', 'Brazilian Ministry of Health', 'Ministerio de Salud de Brasil', 'Ministère de la Santé du Brésil')
WK = ('Wikipédia', 'Wikipedia', 'Wikipedia', 'Wikipédia')
IEF = ('Instituto Estadual de Florestas (IEF)', 'State Forest Institute (IEF)', 'Instituto Estatal de Bosques (IEF)', 'Institut des forêts de l’État (IEF)')
COMUNS = [
 f('https://travel.state.gov/en/international-travel/travel-advisories/brazil.html', US, 'aviso do Brasil, nível 2', 'Brazil advisory, level 2', 'aviso de Brasil, nivel 2', 'avis pour le Brésil, niveau 2', '31/08/2026'),
 f('https://www.gov.uk/foreign-travel-advice/brazil/regional-risks', UK, 'riscos por região no Brasil', 'regional risks in Brazil', 'riesgos por región en Brasil', 'risques par région au Brésil', '17/11/2026'),
 f('https://www.gov.uk/foreign-travel-advice/brazil/entry-requirements', UK, 'regras de entrada no Brasil', 'entry requirements for Brazil', 'requisitos de entrada en Brasil', 'conditions d’entrée au Brésil', '17/11/2026'),
 f('https://en.wikipedia.org/wiki/Visa_policy_of_Brazil', WK, 'política de vistos do Brasil', 'visa policy of Brazil', 'política de visados de Brasil', 'politique des visas du Brésil'),
 f('https://www.peninsulavisa.com/newsroom/brazil-evisa-us-citizens-cost-processing-time-validity', 'Peninsula Visa', 'visto eletrônico para americanos', 'e-visa for US citizens', 'visado electrónico para estadounidenses', 'visa électronique pour les Américains', '05/09/2026'),
 f('https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/f/febre-amarela/viajantes', MS, 'febre amarela e viajantes', 'yellow fever and travellers', 'fiebre amarilla y viajeros', 'fièvre jaune et voyageurs'),
 f('https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/h/histoplasmose', MS, 'histoplasmose', 'histoplasmosis', 'histoplasmosis', 'histoplasmose'),
 f('https://www.agenciaminas.mg.gov.br/noticia/secretaria-de-saude-reforca-importancia-do-controle-e-combate-a-leishmaniose', 'Agência Minas', 'prevenção da leishmaniose', 'preventing leishmaniasis', 'prevención de la leishmaniasis', 'prévention de la leishmaniose', '10/08/2023'),
]
VISTO = s4(
 'Brasileiros viajam com documento de identidade. Americanos precisam de visto; o eletrônico custa 80,90 dólares e é pedido em brazil.vfsevisa.com, segundo uma agência em setembro de 2026. Britânicos, franceses, espanhóis e portugueses não precisam de visto para turismo de até 90 dias. O Reino Unido pede passaporte com 6 meses de validade na chegada. Confirme com a imigração antes de comprar a passagem.',
 'Brazilians travel with an identity document. Americans need a visa; the electronic one costs 80.90 dollars and is requested at brazil.vfsevisa.com, according to an agency in September 2026. British, French, Spanish and Portuguese visitors do not need a visa for tourism of up to 90 days. The UK asks for a passport valid for 6 months on arrival. Confirm with immigration before you buy a ticket.',
 'Los brasileños viajan con documento de identidad. Los estadounidenses necesitan visado; el electrónico cuesta 80,90 dólares y se pide en brazil.vfsevisa.com, según una agencia en septiembre de 2026. Españoles, británicos, franceses y portugueses no necesitan visado para turismo de hasta 90 días. El Reino Unido pide pasaporte con 6 meses de validez a la llegada. Confírmalo con inmigración antes de comprar el billete.',
 'Les Brésiliens voyagent avec une pièce d’identité. Les Américains ont besoin d’un visa ; l’électronique coûte 80,90 dollars et se demande sur brazil.vfsevisa.com, selon une agence en septembre 2026. Français, Britanniques, Espagnols et Portugais n’ont pas besoin de visa pour un séjour touristique de 90 jours au plus. Le Royaume-Uni demande un passeport valable 6 mois à l’arrivée. Vérifiez auprès de l’immigration avant d’acheter le billet.')
AVISOS = s4(
 'Os Estados Unidos põem o Brasil no nível 2, cautela maior, por crime e sequestro (31 de agosto de 2026), e pedem que não se entre em favelas. O Reino Unido, em página de 17 de novembro de 2026, só desaconselha viagem a alguns rios do Amazonas. Nenhum dos dois manda evitar Minas Gerais. Nas cidades grandes, guarde o celular na rua.',
 'The United States puts Brazil at level 2, increased caution, because of crime and kidnapping (31 August 2026), and says not to enter favelas. The United Kingdom, on a page dated 17 November 2026, advises against travel only to some rivers in Amazonas. Neither tells you to avoid Minas Gerais. In big cities, keep your phone out of sight in the street.',
 'Estados Unidos pone a Brasil en el nivel 2, mayor precaución, por delincuencia y secuestro (31 de agosto de 2026), y pide no entrar en favelas. El Reino Unido, en una página del 17 de noviembre de 2026, solo desaconseja viajar a algunos ríos de Amazonas. Ninguno de los dos manda evitar Minas Gerais. En las ciudades grandes, guarda el móvil en la calle.',
 'Les États-Unis placent le Brésil au niveau 2, prudence accrue, à cause de la criminalité et des enlèvements (31 août 2026), et demandent de ne pas entrer dans les favelas. Le Royaume-Uni, sur une page du 17 novembre 2026, ne déconseille que certaines rivières de l’Amazonas. Aucun des deux ne dit d’éviter le Minas Gerais. Dans les grandes villes, gardez votre téléphone rangé dans la rue.')
RESERVA = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/reserva-1.0.0.svg'
RESERVA_ALT = s4('Desenho de um globo, no lugar do mapa interativo', 'Drawing of a globe, in place of the interactive map', 'Dibujo de un globo, en lugar del mapa interactivo', 'Dessin d’un globe, à la place de la carte interactive')
def reserva(corpo, l):
    """Troca a foto da capa, que build.corpo põe como imagem reserva do mapa, por um desenho neutro com alt verdadeiro (24/12/2026).
    A descrição do mapa vai em data-mapa-alt: o mini-mapa destinos-v83 a dá aos leitores de tela quando o mapa abre."""
    def um(m):
        alt = re.search(r'\balt="([^"]*)"', m[2]); assert alt, m[2]
        return f'{m[1]}<img src="{RESERVA}" width="1200" height="800" alt="{html.escape(RESERVA_ALT[l], quote=True)}" data-mapa-alt="{alt[1]}" class="dw-img" loading="lazy">'
    novo, n = re.subn(r'(<figure class="ds-fig-map"[^>]*>)(<img\b[^>]*>)', um, corpo); assert n == 1, n
    return novo
