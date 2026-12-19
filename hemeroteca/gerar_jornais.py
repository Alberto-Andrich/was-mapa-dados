# Gera v1/acervo/jornais.json (página Conteúdo › Acervo › Jornais e revistas).
# Fonte: inventario-lote-01*.csv (seleção curada abaixo). Rodar: python3 hemeroteca/gerar_jornais.py
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from resumos import R as RES  # 18/12 16h50: resumo (r) e manchete (h) de cada página lida
SAIDA = os.path.join(AQUI, '..', 'v1', 'acervo', 'jornais.json')
IMG = {}
p = os.path.join(AQUI, 'imagens-loc.json')
if os.path.exists(p):
    IMG = json.load(open(p, encoding='utf-8'))

# 18/12 09h30: cópia própria (v1/acervo/jornais-img, workflow jornais-img.yml) em vez do tile.loc.gov, que falhava ("?" azul).
def loc_img(lccn, data, pag):
    k = f'{lccn}/{data}/{pag}'
    if os.path.exists(os.path.join(AQUI, '..', 'v1/acervo/jornais-img', k.replace('/', '-') + '.jpg')):
        return 'https://was-mapa-dados.albertoandrich.workers.dev/v1/acervo/jornais-img/' + k.replace('/', '-') + '.jpg'
    return IMG.get(k, '')
def loc(jornal, cidade, lccn, data, pag, termo, idioma='en'):
    u = f'https://www.loc.gov/resource/{lccn}/{data}/ed-1/?sp={pag}'
    o = {'j': jornal, 'c': cidade, 'p': 'us', 'd': data, 'pg': int(pag), 't': termo, 'l': idioma,
         'u': u, 'f': 'loc', 'img': loc_img(lccn, data, pag)}
    x = RES.get(f'{lccn}/{data}/{pag}')
    if x:
        o['r'] = x['r']
        if x.get('h'): o['h'] = x['h']
    return o

def gal(jornal, ark, data, pag, termo):
    return {'j': jornal, 'c': 'Paris', 'p': 'fr', 'd': data, 'pg': int(pag), 't': termo, 'l': 'fr',
            'u': f'https://gallica.bnf.fr/ark:/12148/{ark}/f{pag}.item', 'f': 'gallica', 'img': ''}

TEMAS = [
 {'id': 'polo', 'tt': ['A corrida ao Polo Sul: Amundsen e Scott', 'The race to the South Pole: Amundsen and Scott', 'La carrera al Polo Sur: Amundsen y Scott', 'La course au pôle Sud : Amundsen et Scott']},
 {'id': 'endurance', 'tt': ['Shackleton e o Endurance', 'Shackleton and the Endurance', 'Shackleton y el Endurance', 'Shackleton et l’Endurance']},
]
M = [
 {'id': 'polo-sul', 'tm': 'polo', 'ano': '1912',
  'tt': ['O Polo Sul foi conquistado', 'The South Pole is reached', 'El Polo Sur ha sido conquistado', 'Le pôle Sud est conquis'],
  'tx': ['Roald Amundsen chegou ao Polo Sul em 14 de dezembro de 1911, mas o mundo só soube em 7 de março de 1912, quando ele telegrafou de Hobart, na Tasmânia. No dia seguinte, a notícia estava nas primeiras páginas dos dois lados do Atlântico.',
         'Roald Amundsen reached the South Pole on 14 December 1911, but the world only found out on 7 March 1912, when he cabled from Hobart, Tasmania. The next day the news was on front pages on both sides of the Atlantic.',
         'Roald Amundsen llegó al Polo Sur el 14 de diciembre de 1911, pero el mundo solo lo supo el 7 de marzo de 1912, cuando telegrafió desde Hobart, en Tasmania. Al día siguiente, la noticia estaba en las portadas a ambos lados del Atlántico.',
         'Roald Amundsen atteignit le pôle Sud le 14 décembre 1911, mais le monde ne l’apprit que le 7 mars 1912, quand il télégraphia de Hobart, en Tasmanie. Le lendemain, la nouvelle faisait la une des deux côtés de l’Atlantique.'],
  'lk': [['/historic-expeditions/amundsen-south-pole', ['A expedição de Amundsen', 'Amundsen’s expedition', 'La expedición de Amundsen', 'L’expédition d’Amundsen']],
         ['/explorers/roald-amundsen', ['Roald Amundsen', 'Roald Amundsen', 'Roald Amundsen', 'Roald Amundsen']]],
  'it': [
   loc('The Washington Herald', 'Washington', 'sn83045433', '1912-03-08', 1, 'Amundsen'),
   loc('The San Francisco Call', 'San Francisco', 'sn85066387', '1912-03-08', 1, 'Amundsen'),
   loc('The Evening Standard', 'Ogden, Utah', 'sn85058397', '1912-03-08', 1, 'Amundsen'),
   loc('L’Italia', 'San Francisco', 'sn85066408', '1912-03-08', 1, 'Amundsen', 'it'),
   loc('New-York Tribune', 'New York', 'sn83030214', '1912-03-09', 1, 'Amundsen'),
   loc('The Sun', 'New York', 'sn83030272', '1912-03-09', 1, 'Amundsen'),
   gal('Le Petit Parisien', 'bpt6k564269n', '1912-03-08', 1, 'Amundsen'),
   gal('Le Matin', 'bpt6k570090s', '1912-03-08', 1, 'Amundsen'),
   gal('Le Petit Journal', 'bpt6k619653n', '1912-03-08', 1, 'Amundsen'),
   gal('Le Figaro', 'bpt6k289515k', '1912-03-08', 1, 'Amundsen'),
   gal('Excelsior', 'bpt6k46016241', '1912-03-09', 1, 'Amundsen'),
  ]},
 {'id': 'scott', 'tm': 'polo', 'ano': '1913',
  'tt': ['A tragédia de Scott', 'Scott’s tragedy', 'La tragedia de Scott', 'La tragédie de Scott'],
  'tx': ['Em 10 de fevereiro de 1913, o mundo soube que Robert Falcon Scott e quatro companheiros tinham morrido na volta do Polo Sul, um ano antes.',
         'On 10 February 1913 the world learned that Robert Falcon Scott and four companions had died on the way back from the South Pole a year earlier.',
         'El 10 de febrero de 1913, el mundo supo que Robert Falcon Scott y cuatro compañeros habían muerto en el regreso del Polo Sur, un año antes.',
         'Le 10 février 1913, le monde apprit que Robert Falcon Scott et quatre compagnons étaient morts au retour du pôle Sud, un an plus tôt.'],
  'lk': [['/historic-expeditions/terra-nova-expedition', ['A expedição Terra Nova', 'The Terra Nova Expedition', 'La expedición Terra Nova', 'L’expédition Terra Nova']],
         ['/explorers/robert-falcon-scott', ['Robert Falcon Scott', 'Robert Falcon Scott', 'Robert Falcon Scott', 'Robert Falcon Scott']]],
  'it': [loc('The Tacoma Times', 'Tacoma, Washington', 'sn88085187', '1913-02-10', 1, 'Scott')]},
 {'id': 'endurance-anuncio', 'tm': 'endurance', 'ano': '1913',
  'tt': ['Shackleton anuncia a travessia da Antártida', 'Shackleton announces the crossing of Antarctica', 'Shackleton anuncia la travesía de la Antártida', 'Shackleton annonce la traversée de l’Antarctique'],
  'tx': ['No fim de dezembro de 1913, Ernest Shackleton anunciou em Londres a Expedição Imperial Transantártica: atravessar a Antártida a pé, de um mar ao outro.',
         'At the end of December 1913, Ernest Shackleton announced in London the Imperial Trans-Antarctic Expedition: to cross Antarctica on foot, from one sea to the other.',
         'A fines de diciembre de 1913, Ernest Shackleton anunció en Londres la Expedición Imperial Transantártica: atravesar la Antártida a pie, de un mar al otro.',
         'Fin décembre 1913, Ernest Shackleton annonça à Londres l’Expédition impériale transantarctique : traverser l’Antarctique à pied, d’une mer à l’autre.'],
  'lk': [['/historic-expeditions/endurance', ['A expedição Endurance', 'The Endurance expedition', 'La expedición Endurance', 'L’expédition Endurance']]],
  'it': [loc('Evening Star', 'Washington', 'sn83045462', '1913-12-29', 2, 'Shackleton'),
         # 18/12: saiu The Washington Herald 29/12/1913 p. 8: o 'Shackleton' da página é um cavalo de corrida (OCR lido)
         gal('Le Figaro', 'bpt6k290179p', '1913-12-30', 2, 'Shackleton')]},
 {'id': 'endurance-vivo', 'tm': 'endurance', 'ano': '1916',
  'tt': ['Shackleton está vivo', 'Shackleton is alive', 'Shackleton está vivo', 'Shackleton est vivant'],
  'tx': ['Depois de mais de um ano sem notícias, Shackleton telegrafou das Malvinas no fim de maio de 1916: o Endurance tinha sido esmagado pelo gelo, e 22 homens esperavam resgate na ilha Elefante.',
         'After more than a year without news, Shackleton cabled from the Falklands at the end of May 1916: the Endurance had been crushed by the ice, and 22 men were waiting for rescue on Elephant Island.',
         'Tras más de un año sin noticias, Shackleton telegrafió desde las Malvinas a fines de mayo de 1916: el Endurance había sido aplastado por el hielo, y 22 hombres esperaban rescate en la isla Elefante.',
         'Après plus d’un an sans nouvelles, Shackleton télégraphia des Malouines fin mai 1916 : l’Endurance avait été broyé par les glaces, et 22 hommes attendaient les secours sur l’île de l’Éléphant.'],
  'lk': [['/explorers/ernest-shackleton', ['Ernest Shackleton', 'Ernest Shackleton', 'Ernest Shackleton', 'Ernest Shackleton']]],
  'it': [loc('The Washington Times', 'Washington', 'sn84026749', '1916-06-01', 1, 'Shackleton'),
         loc('The Washington Herald', 'Washington', 'sn83045433', '1916-06-01', 1, 'Shackleton'),
         loc('New-York Tribune', 'New York', 'sn83030214', '1916-06-01', 1, 'Shackleton'),
         loc('The Sun', 'New York', 'sn83030272', '1916-06-01', 1, 'Shackleton'),
         gal('Le Matin', 'bpt6k571653p', '1916-06-03', 1, 'Shackleton'),
         gal('Le Petit Parisien', 'bpt6k5658179', '1916-06-01', 3, 'Shackleton'),
         gal('Le Figaro', 'bpt6k2910618', '1916-06-02', 4, 'Shackleton')]},
 {'id': 'endurance-resgate', 'tm': 'endurance', 'ano': '1916',
  'tt': ['Todos salvos', 'All saved', 'Todos a salvo', 'Tous sauvés'],
  'tx': ['Em 30 de agosto de 1916, na quarta tentativa, o rebocador chileno Yelcho, comandado por Luis Pardo, resgatou os 22 homens da ilha Elefante. Nenhum dos 28 homens do Endurance morreu.',
         'On 30 August 1916, on the fourth attempt, the Chilean tug Yelcho, commanded by Luis Pardo, rescued the 22 men on Elephant Island. None of the Endurance’s 28 men died.',
         'El 30 de agosto de 1916, en el cuarto intento, el remolcador chileno Yelcho, al mando de Luis Pardo, rescató a los 22 hombres de la isla Elefante. Ninguno de los 28 hombres del Endurance murió.',
         'Le 30 août 1916, à la quatrième tentative, le remorqueur chilien Yelcho, commandé par Luis Pardo, sauva les 22 hommes de l’île de l’Éléphant. Aucun des 28 hommes de l’Endurance ne mourut.'],
  'lk': [['/historic-expeditions/endurance', ['A expedição Endurance', 'The Endurance expedition', 'La expedición Endurance', 'L’expédition Endurance']]],
  'it': [loc('The Washington Herald', 'Washington', 'sn83045433', '1916-09-04', 1, 'Shackleton'),
         loc('New-York Tribune', 'New York', 'sn83030214', '1916-09-04', 1, 'Shackleton'),
         loc('The Sun', 'New York', 'sn83030431', '1916-09-04', 1, 'Shackleton'),
         loc('Golden Valley Chronicle', 'Beach, North Dakota', 'sn89074109', '1916-09-08', 3, 'Shackleton'),
         gal('Le Petit Parisien', 'bpt6k5659133', '1916-09-05', 3, 'Shackleton'),
         gal('Le Matin', 'bpt6k571750v', '1916-09-05', 2, 'Shackleton'),
         gal('Le Figaro', 'bpt6k2911564', '1916-09-05', 3, 'Shackleton')]},
]
# ===== 18/12/2026 18h30: lote 02, jornais do mundo (Holanda, Alemanha, Noruega e mais EUA) =====
from resumos_mundo import R2
SEL = json.load(open(os.path.join(AQUI, 'selecao-lote-02.json'), encoding='utf-8'))
IMG2 = {}  # chave -> url, para o workflow jornais-img (copia para v1/acervo/jornais-img/)
LIVRE_DE = ('publicdomain/mark', 'publicdomain/zero', 'licenses/by/', 'licenses/by-sa/')
def img_ou_vazio(k, u):
    f = os.path.join(AQUI, '..', 'v1/acervo/jornais-img', k.replace('/', '-') + '.jpg')
    IMG2[k] = u
    return 'https://was-mapa-dados.albertoandrich.workers.dev/v1/acervo/jornais-img/' + k.replace('/', '-') + '.jpg' if os.path.exists(f) else ''
LNG_US = {'Le messager': 'fr', 'La gaceta': 'es', 'Der Deutsche correspondent': 'de'}
def mundo(mid, termo, sel=None, res=None, semimg=()):
    # 19/12: sel/res/semimg para o lote 03 (semimg = acervos sem imagem por direitos)
    out = []
    for i, o in enumerate((sel or SEL)[mid]['it']):
        x = (res or R2).get(f'{mid}:{i}')
        if not x: continue
        if o['ac'] == 'nl':
            urn = o['urn'].rsplit(':ocr', 1)[0]
            it = {'j': o['j'], 'c': o['c'].split(';')[0].strip(), 'p': 'nl', 'd': o['d'], 'pg': o['pg'], 't': termo, 'l': 'nl',
                  'u': 'https://www.delpher.nl/nl/kranten/view?coll=ddd&identifier=' + urn, 'f': 'delpher', 'fn': 'Delpher (KB)',
                  'img': '' if 'nl' in semimg else img_ou_vazio('nl/' + o['pageurl'].replace(':', '_'), 'https://resolver.kb.nl/resolve?urn=' + o['pageurl'] + ':image')}
        elif o['ac'] == 'de':
            iss = o['id'].split('-')[0]; livre = any(t in o.get('lic', '') for t in LIVRE_DE)
            fn = 'Deutsches Zeitungsportal / ' + o['prov'] + (' (CC BY-SA 4.0)' if 'by-sa' in o.get('lic', '') else '')
            it = {'j': o['j'].split(' : ')[0].split('. 1')[0].strip(), 'c': o['c'], 'p': 'de', 'd': o['d'], 'pg': o['pg'], 't': termo, 'l': 'de',
                  'u': f'https://www.deutsche-digitale-bibliothek.de/newspaper/item/{iss}?issuepage={o["pg"]}', 'f': 'ddb', 'fn': fn,
                  'img': img_ou_vazio('de/' + iss + '-' + str(o['pg']), f'https://iiif.deutsche-digitale-bibliothek.de/image/2/{o["thumb"]}/full/700,/0/default.jpg') if livre and o.get('thumb') and 'de' not in semimg else ''}
        elif o['ac'] == 'no':
            d = o['d']; d = f'{d[:4]}-{d[4:6]}-{d[6:]}'
            it = {'j': o['j'], 'c': o['c'], 'p': 'no', 'd': d, 'pg': 1, 't': termo, 'l': 'no',
                  'u': 'https://www.nb.no/items/' + o['urn'], 'f': 'nb', 'fn': 'Nasjonalbiblioteket', 'img': ''}
            if o.get('pages'):
                try: it['pg'] = int(o['pages'][0].split('_')[-2])
                except Exception: pass
        else:  # us
            import re as _re
            m = _re.search(r' of (.*?) \((.*?)\)', o['tt'])
            j, c = (m.group(1), m.group(2)) if m else (o['j'], '')
            j = j[:1].upper() + j[1:]
            seg = o['seg']
            it = {'j': j, 'c': c, 'p': 'us', 'd': o['d'], 'pg': o['pg'], 't': termo, 'l': LNG_US.get(j, 'en'),
                  'u': f'https://www.loc.gov/resource/{o["lccn"]}/{o["d"]}/ed-1/?sp={o["pg"]}', 'f': 'loc',
                  'img': '' if 'us' in semimg else img_ou_vazio(f'{o["lccn"]}/{o["d"]}/{o["pg"]}', f'https://tile.loc.gov/image-services/iiif/{seg}/full/pct:12.5/0/default.jpg')}
        it['r'] = x['r']
        if x.get('h'): it['h'] = x['h']
        out.append(it)
    return out
for m in M:
    if m['id'] in SEL: m['it'] += mundo(m['id'], {'polo-sul': 'Amundsen', 'scott': 'Scott', 'endurance-vivo': 'Shackleton'}[m['id']])
TEMAS += [
 {'id': 'artico', 'tt': ['O Ártico: o Polo Norte e o dirigível Italia', 'The Arctic: the North Pole and the airship Italia', 'El Ártico: el Polo Norte y el dirigible Italia', 'L’Arctique : le pôle Nord et le dirigeable Italia']},
 {'id': 'aviacao', 'tt': ['Os pioneiros da aviação', 'The pioneers of aviation', 'Los pioneros de la aviación', 'Les pionniers de l’aviation']},
]
M += [
 {'id': 'polo-norte', 'tm': 'artico', 'ano': '1909',
  'tt': ['Dois homens no Polo Norte?', 'Two men at the North Pole?', '¿Dos hombres en el Polo Norte?', 'Deux hommes au pôle Nord ?'],
  'tx': ['Em 1º de setembro de 1909, Frederick Cook telegrafou das ilhas Shetland que tinha chegado ao Polo Norte em abril de 1908. Cinco dias depois, Robert Peary telegrafou do Labrador que chegara lá em abril de 1909. Começava uma disputa que dura até hoje: a viagem de Cook foi desacreditada, e a de Peary é questionada por muitos especialistas.',
         'On 1 September 1909 Frederick Cook cabled from the Shetland Islands that he had reached the North Pole in April 1908. Five days later Robert Peary cabled from Labrador that he had got there in April 1909. A dispute began that lasts to this day: Cook’s journey was discredited, and Peary’s is questioned by many experts.',
         'El 1 de septiembre de 1909, Frederick Cook telegrafió desde las islas Shetland que había llegado al Polo Norte en abril de 1908. Cinco días después, Robert Peary telegrafió desde Labrador que había llegado en abril de 1909. Empezaba una disputa que dura hasta hoy: el viaje de Cook fue desacreditado, y el de Peary es cuestionado por muchos expertos.',
         'Le 1er septembre 1909, Frederick Cook télégraphia des îles Shetland qu’il avait atteint le pôle Nord en avril 1908. Cinq jours plus tard, Robert Peary télégraphia du Labrador qu’il y était parvenu en avril 1909. Une querelle commençait, qui dure encore : le voyage de Cook fut discrédité, et celui de Peary est mis en doute par de nombreux spécialistes.'],
  'lk': [['/explorers/robert-peary', ['Robert Peary', 'Robert Peary', 'Robert Peary', 'Robert Peary']], ['/explorers/frederick-cook', ['Frederick Cook', 'Frederick Cook', 'Frederick Cook', 'Frederick Cook']]],
  'it': mundo('polo-norte', 'Peary, Cook')},
 {'id': 'italia', 'tm': 'artico', 'ano': '1928',
  'tt': ['O Italia no gelo e o sumiço de Amundsen', 'The Italia on the ice and Amundsen’s disappearance', 'El Italia en el hielo y la desaparición de Amundsen', 'L’Italia sur la glace et la disparition d’Amundsen'],
  'tx': ['Em 25 de maio de 1928, o dirigível Italia, de Umberto Nobile, caiu no gelo ao norte de Spitsbergen, na volta do Polo Norte. Em 18 de junho, Roald Amundsen decolou de Tromsø no hidroavião Latham para ajudar na busca e nunca mais foi visto. Em 20 de junho, o piloto italiano Maddalena achou o acampamento dos sobreviventes; os jornais de 21 a 23 de junho falam das duas coisas ao mesmo tempo.',
         'On 25 May 1928 Umberto Nobile’s airship Italia crashed on the ice north of Spitsbergen on the way back from the North Pole. On 18 June Roald Amundsen took off from Tromsø in the Latham flying boat to join the search and was never seen again. On 20 June Italian pilot Maddalena found the survivors’ camp; the papers of 21–23 June report both stories at once.',
         'El 25 de mayo de 1928, el dirigible Italia, de Umberto Nobile, cayó en el hielo al norte de Spitsbergen, al volver del Polo Norte. El 18 de junio, Roald Amundsen despegó de Tromsø en el hidroavión Latham para sumarse a la búsqueda y nunca más fue visto. El 20 de junio, el piloto italiano Maddalena encontró el campamento de los supervivientes; los diarios del 21 al 23 de junio hablan de las dos cosas a la vez.',
         'Le 25 mai 1928, le dirigeable Italia d’Umberto Nobile s’écrasa sur la glace au nord du Spitzberg, au retour du pôle Nord. Le 18 juin, Roald Amundsen décolla de Tromsø à bord de l’hydravion Latham pour participer aux recherches et ne fut jamais revu. Le 20 juin, le pilote italien Maddalena trouva le camp des survivants ; les journaux des 21 au 23 juin parlent des deux à la fois.'],
  'lk': [['/explorers/umberto-nobile', ['Umberto Nobile', 'Umberto Nobile', 'Umberto Nobile', 'Umberto Nobile']], ['/explorers/roald-amundsen', ['Roald Amundsen', 'Roald Amundsen', 'Roald Amundsen', 'Roald Amundsen']]],
  'it': mundo('italia', 'Nobile, Amundsen')},
 {'id': 'santos-dumont', 'tm': 'aviacao', 'ano': '1906',
  'tt': ['Santos-Dumont voa em Paris', 'Santos-Dumont flies in Paris', 'Santos-Dumont vuela en París', 'Santos-Dumont vole à Paris'],
  'tx': ['Em 12 de novembro de 1906, no campo de Bagatelle, em Paris, o brasileiro Alberto Santos-Dumont voou 220 metros em 21,5 segundos com o 14-bis, o primeiro recorde de aviação homologado pelo Aeroclube da França. Os jornais divergem nos números de cada voo do dia.',
         'On 12 November 1906, at the Bagatelle field in Paris, the Brazilian Alberto Santos-Dumont flew 220 metres in 21.5 seconds in the 14-bis, the first aviation record certified by the Aéro-Club de France. The papers differ on the figures of each flight that day.',
         'El 12 de noviembre de 1906, en el campo de Bagatelle, en París, el brasileño Alberto Santos-Dumont voló 220 metros en 21,5 segundos con el 14-bis, el primer récord de aviación homologado por el Aeroclub de Francia. Los diarios difieren en las cifras de cada vuelo del día.',
         'Le 12 novembre 1906, sur le terrain de Bagatelle, à Paris, le Brésilien Alberto Santos-Dumont vola 220 mètres en 21,5 secondes avec le 14-bis, premier record d’aviation homologué par l’Aéro-Club de France. Les journaux divergent sur les chiffres de chaque vol de la journée.'],
  'lk': [['/explorers/alberto-santos-dumont', ['Alberto Santos-Dumont', 'Alberto Santos-Dumont', 'Alberto Santos-Dumont', 'Alberto Santos-Dumont']]],
  'it': mundo('santos-dumont', 'Santos-Dumont')},
 {'id': 'bleriot', 'tm': 'aviacao', 'ano': '1909',
  'tt': ['Blériot atravessa o canal da Mancha', 'Blériot crosses the English Channel', 'Blériot cruza el canal de la Mancha', 'Blériot traverse la Manche'],
  'tx': ['Na madrugada de 25 de julho de 1909, Louis Blériot decolou perto de Calais e pousou em Dover cerca de 37 minutos depois: o primeiro voo de avião sobre o canal da Mancha. Os jornais do dia seguinte dão durações diferentes.',
         'At dawn on 25 July 1909 Louis Blériot took off near Calais and landed at Dover about 37 minutes later: the first aeroplane flight across the English Channel. The next day’s papers give different durations.',
         'En la madrugada del 25 de julio de 1909, Louis Blériot despegó cerca de Calais y aterrizó en Dover unos 37 minutos después: el primer vuelo en avión sobre el canal de la Mancha. Los diarios del día siguiente dan duraciones distintas.',
         'À l’aube du 25 juillet 1909, Louis Blériot décolla près de Calais et se posa à Douvres environ 37 minutes plus tard : la première traversée de la Manche en aéroplane. Les journaux du lendemain donnent des durées différentes.'],
  'lk': [['/explorers/louis-bleriot', ['Louis Blériot', 'Louis Blériot', 'Louis Blériot', 'Louis Blériot']]],
  'it': mundo('bleriot', 'Blériot')},
 {'id': 'lindbergh', 'tm': 'aviacao', 'ano': '1927',
  'tt': ['Lindbergh chega a Paris', 'Lindbergh reaches Paris', 'Lindbergh llega a París', 'Lindbergh arrive à Paris'],
  'tx': ['Em 20 de maio de 1927, Charles Lindbergh decolou sozinho de Nova York no Spirit of St. Louis e, 33 horas e meia depois, às 22h22 de 21 de maio, pousou em Le Bourget, em Paris: o primeiro voo solitário e sem escalas sobre o Atlântico.',
         'On 20 May 1927 Charles Lindbergh took off alone from New York in the Spirit of St. Louis and, 33 and a half hours later, at 10:22 p.m. on 21 May, landed at Le Bourget, Paris: the first solo non-stop flight across the Atlantic.',
         'El 20 de mayo de 1927, Charles Lindbergh despegó solo de Nueva York en el Spirit of St. Louis y, 33 horas y media después, a las 22.22 del 21 de mayo, aterrizó en Le Bourget, en París: el primer vuelo en solitario y sin escalas sobre el Atlántico.',
         'Le 20 mai 1927, Charles Lindbergh décolla seul de New York à bord du Spirit of St. Louis et, 33 heures et demie plus tard, à 22 h 22 le 21 mai, se posa au Bourget, à Paris : le premier vol transatlantique en solitaire et sans escale.'],
  'lk': [['/explorers/charles-lindbergh', ['Charles Lindbergh', 'Charles Lindbergh', 'Charles Lindbergh', 'Charles Lindbergh']]],
  'it': mundo('lindbergh', 'Lindbergh')},
]
# ===== 19/12/2026 08h35: lote 03 (Piccard 1931, Earhart 1937, Everest 1953). Ver hemeroteca/LEIA.md =====
from resumos_lote03 import R3
SEL3 = json.load(open(os.path.join(AQUI, 'selecao-lote-03.json'), encoding='utf-8'))
TEMAS += [{'id': 'montanhas', 'tt': ['As grandes montanhas', 'The great mountains', 'Las grandes montañas', 'Les grandes montagnes']}]
M += [
 {'id': 'piccard', 'tm': 'aviacao', 'ano': '1931',
  'tt': ['Piccard sobe à estratosfera', 'Piccard rises into the stratosphere', 'Piccard sube a la estratosfera', 'Piccard monte dans la stratosphère'],
  'tx': ['Na madrugada de 27 de maio de 1931, Auguste Piccard e o assistente Paul Kipfer subiram de Augsburgo, na Alemanha, numa gôndola de alumínio fechada e pressurizada, pendurada num balão de hidrogênio. Chegaram a 15 781 m, os primeiros a entrar na estratosfera, e pousaram à noite numa geleira do Tirol. Durante horas a Europa os deu como perdidos.',
         'Before dawn on 27 May 1931, Auguste Piccard and his assistant Paul Kipfer rose from Augsburg, Germany, in a sealed, pressurised aluminium gondola hanging from a hydrogen balloon. They reached 15,781 m, the first people to enter the stratosphere, and landed that night on a glacier in the Tyrol. For hours Europe feared them lost.',
         'En la madrugada del 27 de mayo de 1931, Auguste Piccard y su asistente Paul Kipfer subieron desde Augsburgo, en Alemania, en una góndola de aluminio cerrada y presurizada, colgada de un globo de hidrógeno. Llegaron a 15 781 m, los primeros en entrar en la estratosfera, y aterrizaron de noche en un glaciar del Tirol. Durante horas Europa los dio por perdidos.',
         'Avant l’aube du 27 mai 1931, Auguste Piccard et son assistant Paul Kipfer s’élevèrent d’Augsbourg, en Allemagne, dans une nacelle d’aluminium close et pressurisée, suspendue à un ballon d’hydrogène. Ils atteignirent 15 781 m, premiers hommes à entrer dans la stratosphère, et se posèrent la nuit sur un glacier du Tyrol. Pendant des heures, l’Europe les crut perdus.'],
  'lk': [['/explorers/auguste-piccard', ['Auguste Piccard', 'Auguste Piccard', 'Auguste Piccard', 'Auguste Piccard']]],
  'it': mundo('piccard', 'Piccard', SEL3, R3)},
 {'id': 'earhart', 'tm': 'aviacao', 'ano': '1937',
  'tt': ['Amelia Earhart desaparece no Pacífico', 'Amelia Earhart vanishes over the Pacific', 'Amelia Earhart desaparece en el Pacífico', 'Amelia Earhart disparaît dans le Pacifique'],
  'tx': ['Em 2 de julho de 1937, Amelia Earhart e o navegador Fred Noonan decolaram de Lae, na Nova Guiné, rumo à minúscula ilha Howland, no meio do Pacífico, na etapa mais longa da volta ao mundo. As últimas mensagens de rádio diziam que o combustível estava acabando; o Lockheed Electra nunca chegou e nunca foi achado. Nos dias seguintes, os jornais misturaram esperança e boatos.',
         'On 2 July 1937 Amelia Earhart and her navigator Fred Noonan took off from Lae, New Guinea, for tiny Howland Island in the middle of the Pacific, on the longest leg of their round-the-world flight. Their last radio messages said fuel was running low; the Lockheed Electra never arrived and was never found. In the following days the papers mixed hope and rumour.',
         'El 2 de julio de 1937, Amelia Earhart y el navegante Fred Noonan despegaron de Lae, en Nueva Guinea, rumbo a la diminuta isla Howland, en medio del Pacífico, en la etapa más larga de la vuelta al mundo. Los últimos mensajes de radio decían que el combustible se acababa; el Lockheed Electra nunca llegó ni fue hallado. En los días siguientes, los diarios mezclaron esperanza y rumores.',
         'Le 2 juillet 1937, Amelia Earhart et son navigateur Fred Noonan décollèrent de Lae, en Nouvelle-Guinée, vers la minuscule île Howland, au milieu du Pacifique, pour la plus longue étape de leur tour du monde. Leurs derniers messages radio disaient que le carburant s’épuisait ; le Lockheed Electra n’arriva jamais et ne fut jamais retrouvé. Les jours suivants, les journaux mêlèrent espoir et rumeurs.'],
  'lk': [['/explorers/amelia-earhart', ['Amelia Earhart', 'Amelia Earhart', 'Amelia Earhart', 'Amelia Earhart']]],
  'it': mundo('earhart', 'Earhart', SEL3, R3, ('us', 'de'))},  # de: a miniatura da DDB é a capa (propaganda de 1937), não a p. 7
 {'id': 'everest', 'tm': 'montanhas', 'ano': '1953',
  'tt': ['Hillary e Tenzing no topo do Everest', 'Hillary and Tenzing on top of Everest', 'Hillary y Tenzing en la cima del Everest', 'Hillary et Tenzing au sommet de l’Everest'],
  'tx': ['Em 29 de maio de 1953, o neozelandês Edmund Hillary e o sherpa Tenzing Norgay, da expedição britânica de John Hunt, chegaram ao topo do Everest. A notícia, levada por corredor e por rádio em código, saiu no Times na manhã de 2 de junho, dia da coroação de Elizabeth II. Estas páginas aparecem só com ficha, resumo e link: as fotos de agência dos jornais de 1953 podem ter direitos.',
         'On 29 May 1953 the New Zealander Edmund Hillary and the Sherpa Tenzing Norgay, of John Hunt’s British expedition, reached the summit of Everest. The news, carried by runner and coded radio message, appeared in The Times on the morning of 2 June, the day of Elizabeth II’s coronation. These pages appear with record, summary and link only: the agency photos in 1953 papers may still be in copyright.',
         'El 29 de mayo de 1953, el neozelandés Edmund Hillary y el sherpa Tenzing Norgay, de la expedición británica de John Hunt, llegaron a la cima del Everest. La noticia, llevada por un corredor y por radio en clave, salió en el Times la mañana del 2 de junio, día de la coronación de Isabel II. Estas páginas aparecen solo con ficha, resumen y enlace: las fotos de agencia de los diarios de 1953 pueden tener derechos.',
         'Le 29 mai 1953, le Néo-Zélandais Edmund Hillary et le sherpa Tenzing Norgay, de l’expédition britannique de John Hunt, atteignirent le sommet de l’Everest. La nouvelle, portée par un coureur puis par un message radio codé, parut dans le Times le matin du 2 juin, jour du couronnement d’Élisabeth II. Ces pages ne figurent qu’avec fiche, résumé et lien : les photos d’agence des journaux de 1953 peuvent être protégées.'],
  'lk': [['/explorers/edmund-hillary', ['Edmund Hillary', 'Edmund Hillary', 'Edmund Hillary', 'Edmund Hillary']], ['/explorers/tenzing-norgay', ['Tenzing Norgay', 'Tenzing Norgay', 'Tenzing Norgay', 'Tenzing Norgay']]],
  'it': mundo('everest', 'Everest', SEL3, R3, ('nl', 'de', 'us'))},
]
HL = ['A hemeroteca histórica da WAS: as páginas de jornal em que o mundo leu, no dia seguinte, as grandes notícias da exploração e da aventura. São {n} páginas de jornais dos Estados Unidos, da França, da Holanda, da Alemanha e da Noruega, das conquistas dos polos e dos pioneiros da aviação ao Everest.',
      'WAS’s historical newspaper archive: the pages where the world read, the next morning, the great news of exploration and adventure. {n} pages from newspapers in the United States, France, the Netherlands, Germany and Norway, from the conquest of the poles and the pioneers of aviation to Everest.',
      'La hemeroteca histórica de la WAS: las páginas de periódico en las que el mundo leyó, al día siguiente, las grandes noticias de la exploración y la aventura. Son {n} páginas de periódicos de Estados Unidos, Francia, Países Bajos, Alemania y Noruega, de la conquista de los polos y los pioneros de la aviación al Everest.',
      'La hémérothèque historique de la WAS : les pages de journaux où le monde a lu, le lendemain, les grandes nouvelles de l’exploration et de l’aventure. {n} pages de journaux des États-Unis, de France, des Pays-Bas, d’Allemagne et de Norvège, de la conquête des pôles et des pionniers de l’aviation à l’Everest.']
json.dump(dict(json.load(open(os.path.join(AQUI, 'imagens-loc.json'), encoding='utf-8')), **IMG2), open(os.path.join(AQUI, 'imagens-loc.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'v': '1.3.0', 'gerado': '2026-12-19', 'hl': HL, 'temas': TEMAS, 'momentos': M}, open(SAIDA, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
n = sum(len(m['it']) for m in M)
print('itens', n, 'com imagem', sum(1 for m in M for i in m['it'] if i['img']), '->', os.path.normpath(SAIDA))
