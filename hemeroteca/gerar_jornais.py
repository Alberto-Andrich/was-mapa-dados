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
json.dump({'v': '1.1.0', 'gerado': '2026-12-18', 'temas': TEMAS, 'momentos': M}, open(SAIDA, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
n = sum(len(m['it']) for m in M)
print('itens', n, 'com imagem', sum(1 for m in M for i in m['it'] if i['img']), '->', os.path.normpath(SAIDA))
