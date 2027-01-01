"""Fatos dos 10 para a Linha do tempo e o Neste dia: só dia provado (ou só o ano, e aí vai só para a Linha do tempo). Gera eventos.json. Na raiz: python3 -B ferramentas/exploradores-10-2027-01-01/eventos.py
Fora, por o dia variar entre as fontes: mortes de Maria Graham (21/11 ou 21/10), Spix (13 ou 15/5) e Saint-Hilaire (30 ou 3/9); nascimento de Burckhardt (24 ou 25/11); entrada de Hester em Palmira.
Já estavam no site e só ganham o link do perfil: chegada de Caillié a Tombuctu e morte dele, nascimentos de Leichhardt e de Spix, Burckhardt em Petra."""
import json, re
import comum
from comum import J, LG, R
Ps = comum.carrega(); lim = lambda s: re.sub(r'\[\[([^|\]]+)\|[^\]]+\]\]', r'\1', s); PD = 'Public domain'
FOT = {  # nome do arquivo no Commons -> (autor, licença), dos créditos de cada perfil. Se a conferência trocar a foto, o script para e pede a linha nova
 'Admiralty Chart No 1229 Sta. Cruz to Cape Bojador, Published 1844.jpg': ('British Admiralty', PD), 'Catalan Atlas BNF Sheet 6 Western Sahara.jpg': ('Abraham Cresques', PD),
 'René Caillié.jpg': ('Amélie Legrand de Saint-Aubin', PD), 'Ludwig Leichhardt by Isobel Fox 1846 SL DG P1-4.jpg': ('Isobel Fox', PD), 'Ludwig Leichhardt6.jpeg': ('Samuel Augustus Perry', PD),
 'Maria, Lady Callcott by Sir Thomas Lawrence.jpg': ('Thomas Lawrence', PD), 'Rio de Janeiro 11 AN.tif': ('Maria Graham / Edward Finden', PD), 'Spix Stich HS 1400px.jpg': ('Hanfstaengl / J. A. Rhomberg', 'CC0'), 'Mesoprion Uninotatus by Johann Baptist Ritter von Spix.jpg': ('Wilfredo Rodríguez', 'CC0'),
 'Auguste de Saint-Hilaire.jpg': ('', PD), 'Busto de Saint-Hilaire (Jardim Botânico, cidade do Rio de Janeiro, Brasil) .jpg': ('Eugenio Hansen, OFS', 'CC BY-SA 4.0'), 'Gomphrena macrocephala.jpg': ('E. Blanchard / Langlumé', PD),
 'Bildnis Johann Ludwig Burckhardt HMB 1947-221.jpg': ('Maurice Babey / Historisches Museum Basel', 'CC BY-SA 4.0'), 'Haddsch-Urkunde von Scheich Ibrahim.jpg': ('', PD),
 'Lady Hester Stanhope on horseback Wellcome L0041138.jpg': ('Wellcome Collection', 'CC BY 4.0'), 'MU Wa 63 C 25 - 27 - Memoirs of the Lady Hester Stanhope - Maastricht University Library p 193 (cropped).jpg': ('Maastricht University Library', PD),
 'Alexandrine Tinne gefotografeerd door Robert Jefferson Bingham.jpg': ('Robert Jefferson Bingham', PD), 'Gondokoro2.jpg': ('Alexine Tinne', PD), 'Pythéas.jpg': ('Rvalette', 'CC BY-SA 3.0'), 'Thule & Orkney & Feroe Carta Marina Olaus Magnus.jpg': ('Olaus Magnus / Kevregourez', 'CC BY-SA 4.0')}
def lk(u, *n): return dict(u=u, n=list(n) if len(n) == 4 else list(n) * 4)
def eu(n): return lk('/explorers/' + n, *[comum.ajustes.NOME_CMS.get(n, {}).get(l, Ps[n]['nome']) for l in LG])
def par(n, *ps):
    s = {x['id']: x['ps'] for x in Ps[n]['secoes']}; s['legado'] = Ps[n]['legado']
    try: return [[lim(s[i][l][k]) for i, k in ps] for l in LG]
    except (KeyError, IndexError): raise SystemExit(f'{n}: a seção ou o parágrafo mudou na conferência ({ps}); acertar em eventos.py. Há: {[(k, len(v["pt"])) for k, v in s.items()]}')
fr = lambda s: s.replace(' :', '\u00a0:').replace(' ;', '\u00a0;').replace(' ?', '\u00a0?')
E = []
def ev(n, d, k, th, imp, h, x, ps, lug, *l, foto=0, dl=None):
    arq = Ps[n]['creditos'][foto]['arquivo']
    if arq not in FOT: raise SystemExit(f'{n}: foto nova "{arq}"; pôr autor e licença em FOT, em eventos.py')
    a, c = FOT[arq]; f = Ps[n]['foto2' if foto else 'foto']; assert len(h) == len(x) == 4; h, x = [*h[:3], fr(h[3])], [*x[:3], fr(x[3])]
    E.append(dict(id='lt10p-e%02d' % (len(E) + 1), n=n, d=d, k=k, th=th, imp=imp, x=x, h=h, lx=[x[i] + '\n\n' + '\n\n'.join(t) for i, t in enumerate(par(n, *ps))], l=[eu(n), *l][:3], img=arq, a=a, c=c, alt=[f['alt'][y] for y in LG], lug=lug, **({'dl': list(dl)} if dl else {})))
HE = lk('/explorers/prince-henry-the-navigator', 'Infante D. Henrique', 'Prince Henry the Navigator', 'Infante Enrique', 'Infant Henri'); BARTH = lk('/explorers/heinrich-barth', 'Heinrich Barth'); MART = lk('/explorers/carl-von-martius', 'Carl von Martius')
# ---------- A ----------
ev('gil-eanes', '1434', 'marco', 'oceanos', 4, ('Gil Eanes passa o cabo Bojador', 'Gil Eanes passes Cape Bojador', 'Gil Eanes pasa el cabo Bojador', 'Gil Eanes passe le cap Bojador'),
  ('Numa barca, Gil Eanes passa o cabo Bojador, na costa do Saara, que os marinheiros portugueses temiam. Traz de volta um punhado de ervas.', 'In a small ship, Gil Eanes passes Cape Bojador, on the Saharan coast, which Portuguese sailors feared. He brings back a handful of herbs.', 'En una barca, Gil Eanes pasa el cabo Bojador, en la costa del Sáhara, que los marineros portugueses temían. Trae de vuelta un puñado de hierbas.', 'Sur une barque, Gil Eanes passe le cap Bojador, sur la côte du Sahara, que les marins portugais redoutaient. Il rapporte une poignée d’herbes.'),
  [('medo', 0), ('bojador', 1)], [-14.5, 26.13, 'e'], HE)
ev('gil-eanes', '1444-08-08', 'marco', 'terras', 3, ('A partilha dos cativos em Lagos', 'The sharing out of the captives in Lagos', 'El reparto de los cautivos en Lagos', 'Le partage des captifs à Lagos'),
  ('Em Lagos, 235 africanos capturados na costa da atual Mauritânia são repartidos. Famílias são separadas. Gil Eanes comandava um dos navios.', 'In Lagos, 235 Africans captured on the coast of present-day Mauritania are shared out. Families are split up. Gil Eanes commanded one of the ships.', 'En Lagos reparten a 235 africanos capturados en la costa de la actual Mauritania. Separan a las familias. Gil Eanes mandaba uno de los barcos.', 'À Lagos, 235 Africains capturés sur la côte de l’actuelle Mauritanie sont partagés. Des familles sont séparées. Gil Eanes commandait l’un des navires.'),
  [('lagos', 0), ('lagos', 1)], [-8.67, 37.1, 'c'], HE, foto=1)
ev('rene-caillie', '1799-11-19', 'nasc', 'terras', 1, ('Nasce René Caillié', 'René Caillié is born', 'Nace René Caillié', 'Naissance de René Caillié'),
  ('Nasce em Mauzé, na França, René Caillié, que iria a Tombuctu disfarçado de egípcio e voltaria com um relato.', 'René Caillié is born in Mauzé, France. He would go to Timbuktu disguised as an Egyptian and come back with an account.', 'Nace en Mauzé, Francia, René Caillié, que iría a Tombuctú disfrazado de egipcio y volvería con un relato.', 'Naissance à Mauzé, en France, de René Caillié, qui ira à Tombouctou déguisé en Égyptien et en reviendra avec un récit.'),
  [('abdallahi', 0), ('abdallahi', 2)], [-0.67, 46.2, 'c'], BARTH)
ev('rene-caillie', '1828-09-07', 'exped', 'terras', 3, ('Caillié chega a Tânger', 'Caillié reaches Tangier', 'Caillié llega a Tánger', 'Caillié arrive à Tanger'),
  ('René Caillié chega a Tânger à noite, em farrapos, depois de ir a Tombuctu e cruzar o Saara com uma caravana.', 'René Caillié reaches Tangier at night, in rags, after going to Timbuktu and crossing the Sahara with a caravan.', 'René Caillié llega a Tánger de noche, en harapos, después de ir a Tombuctú y cruzar el Sáhara con una caravana.', 'René Caillié arrive à Tanger la nuit, en haillons, après être allé à Tombouctou et avoir traversé le Sahara avec une caravane.'),
  [('saara', 0), ('saara', 1)], [-5.81, 35.76, 'c'], lk('/mishaps/rene-caillie-timbuktu', 'A crônica desta viagem', 'The story of this journey', 'La crónica de este viaje', 'La chronique de ce voyage'), lk('/destinations/mali', 'Mali'))
ev('ludwig-leichhardt', '1845-06-28', 'morte', 'terras', 1, ('Morre John Gilbert', 'John Gilbert dies', 'Muere John Gilbert', 'Mort de John Gilbert'),
  ('O coletor de aves John Gilbert morre num ataque ao acampamento de Leichhardt, no norte de Queensland. Um dos atacantes também morre.', 'The bird collector John Gilbert is killed in an attack on Leichhardt’s camp in northern Queensland. One of the attackers dies too.', 'El recolector de aves John Gilbert muere en un ataque al campamento de Leichhardt, en el norte de Queensland. También muere un atacante.', 'Le collecteur d’oiseaux John Gilbert meurt lors d’une attaque du camp de Leichhardt, dans le nord du Queensland. Un assaillant meurt aussi.'),
  [('gilbert', 0), ('gilbert', 1)], [141.8, -15.9, 'a'], foto=1)
ev('ludwig-leichhardt', '1845-12-17', 'exped', 'terras', 3, ('Leichhardt chega a Port Essington', 'Leichhardt reaches Port Essington', 'Leichhardt llega a Port Essington', 'Leichhardt atteint Port Essington'),
  ('Dado por morto em Sydney, o grupo de Ludwig Leichhardt entra em Port Essington, no norte da Austrália, guiado em boa parte por dois homens aborígenes.', 'Given up for dead in Sydney, Ludwig Leichhardt’s party walks into Port Essington, in northern Australia, guided much of the way by two Aboriginal men.', 'Dado por muerto en Sídney, el grupo de Ludwig Leichhardt entra en Port Essington, en el norte de Australia, guiado en buena parte por dos aborígenes.', 'Tenu pour mort à Sydney, le groupe de Ludwig Leichhardt entre à Port Essington, au nord de l’Australie, guidé en bonne partie par deux Aborigènes.'),
  [('marcha', 2), ('guias', 0)], [132.15, -11.36, 'e'], lk('/destinations/kakadu-national-park', 'Kakadu'), lk('/unsolved-mysteries/leichhardt-expedition-1848', 'O mistério de Leichhardt', 'The Leichhardt mystery', 'El misterio de Leichhardt', 'Le mystère Leichhardt'))
ev('maria-graham', '1785-07-19', 'nasc', 'ciencia', 1, ('Nasce Maria Graham', 'Maria Graham is born', 'Nace Maria Graham', 'Naissance de Maria Graham'),
  ('Nasce em Papcastle, na Inglaterra, Maria Graham, que escreveria os diários do Brasil e do Chile.', 'Maria Graham is born in Papcastle, England. She would write the journals of Brazil and Chile.', 'Nace en Papcastle, Inglaterra, Maria Graham, que escribiría los diarios de Brasil y de Chile.', 'Naissance à Papcastle, en Angleterre, de Maria Graham, qui écrira les journaux du Brésil et du Chili.'),
  [('india', 0), ('india', 1)], [-3.38, 54.67, 'c'], lk('/explorers/charles-darwin', 'Charles Darwin'))
ev('maria-graham', '1822-11-19', 'natureza', 'natureza', 3, ('O terremoto que ergueu a costa do Chile', 'The earthquake that raised the coast of Chile', 'El terremoto que levantó la costa de Chile', 'Le séisme qui souleva la côte du Chili'),
  ('Um terremoto arrasa a costa do Chile. Em Quintero, Maria Graham anota a hora e vê depois o fundo do mar no seco. Um geólogo duvidaria dela.', 'An earthquake wrecks the coast of Chile. At Quintero, Maria Graham notes the time and later sees the sea bed high and dry. A geologist would doubt her.', 'Un terremoto arrasa la costa de Chile. En Quintero, Maria Graham anota la hora y ve después el fondo del mar en seco. Un geólogo dudaría de ella.', 'Un séisme ravage la côte du Chili. À Quintero, Maria Graham note l’heure, puis voit le fond de la mer à sec. Un géologue doutera d’elle.'),
  [('chile', 1), ('chile', 2)], [-71.53, -32.78, 'c'], lk(comum.ajustes.CRONICA, 'Ela viu a praia subir, e ele duvidou', 'She saw the beach rise, and he doubted her', 'Ella vio subir la playa, y él dudó', 'Elle vit la plage monter, et il en douta'))
ev('maria-graham', '1823-08-29', 'marco', 'terras', 2, ('Maria Quitéria visita Maria Graham', 'Maria Quitéria visits Maria Graham', 'Maria Quitéria visita a Maria Graham', 'Maria Quitéria rend visite à Maria Graham'),
  ('No Rio, Maria Graham recebe Maria Quitéria de Jesus, que se vestira de homem para lutar pela independência. O diário dela guarda o encontro.', 'In Rio, Maria Graham receives Maria Quitéria de Jesus, who had dressed as a man to fight for independence. Her journal records the meeting.', 'En Río, Maria Graham recibe a Maria Quitéria de Jesus, que se vistió de hombre para luchar por la independencia. Su diario guarda el encuentro.', 'À Rio, Maria Graham reçoit Maria Quitéria de Jesus, qui s’était habillée en homme pour se battre pour l’indépendance. Son journal garde la rencontre.'),
  [('rio', 0)], [-43.19, -22.91, 'c'], foto=1)
ev('johann-baptist-von-spix', '1817-07-15', 'exped', 'natureza', 3, ('Spix e Martius chegam ao Rio', 'Spix and Martius arrive in Rio', 'Spix y Martius llegan a Río', 'Spix et Martius arrivent à Rio'),
  ('Os bávaros Johann Baptist von Spix e Carl von Martius chegam ao Rio de Janeiro. Em três anos, cruzariam o Brasil até o Amazonas.', 'The Bavarians Johann Baptist von Spix and Carl von Martius arrive in Rio de Janeiro. In three years they would cross Brazil as far as the Amazon.', 'Los bávaros Johann Baptist von Spix y Carl von Martius llegan a Río de Janeiro. En tres años cruzarían Brasil hasta el Amazonas.', 'Les Bavarois Johann Baptist von Spix et Carl von Martius arrivent à Rio de Janeiro. En trois ans, ils traverseront le Brésil jusqu’à l’Amazone.'),
  [('brasil', 0), ('brasil', 1)], [-43.19, -22.91, 'c'], MART)
ev('johann-baptist-von-spix', '1820-01-09', 'exped', 'natureza', 2, ('Spix chega a Tabatinga', 'Spix reaches Tabatinga', 'Spix llega a Tabatinga', 'Spix atteint Tabatinga'),
  ('Subindo o Solimões sem Martius, Johann Baptist von Spix chega a Tabatinga, na fronteira do Peru.', 'Going up the Solimões without Martius, Johann Baptist von Spix reaches Tabatinga, on the border of Peru.', 'Remontando el Solimões sin Martius, Johann Baptist von Spix llega a Tabatinga, en la frontera del Perú.', 'En remontant le Solimões sans Martius, Johann Baptist von Spix atteint Tabatinga, à la frontière du Pérou.'),
  [('brasil', 2)], [-69.94, -4.25, 'c'], MART, lk('/destinations/manaus-meeting-of-waters', 'Manaus', 'Manaus', 'Manaos', 'Manaus'), foto=1)
# ---------- B ----------
ev('auguste-de-saint-hilaire', '1779-10-04', 'nasc', 'natureza', 1, ('Nasce Auguste de Saint-Hilaire', 'Auguste de Saint-Hilaire is born', 'Nace Auguste de Saint-Hilaire', 'Naissance d’Auguste de Saint-Hilaire'),
  ('Nasce em Orléans, na França, Auguste de Saint-Hilaire, botânico que percorreria o Brasil por seis anos.', 'Auguste de Saint-Hilaire is born in Orléans, France, the botanist who would travel through Brazil for six years.', 'Nace en Orleans, Francia, Auguste de Saint-Hilaire, botánico que recorrería Brasil durante seis años.', 'Naissance à Orléans, en France, d’Auguste de Saint-Hilaire, botaniste qui parcourra le Brésil pendant six ans.'),
  [('partida', 0)], [1.9, 47.9, 'c'], MART)
ev('auguste-de-saint-hilaire', '1816-06-01', 'exped', 'natureza', 2, ('Saint-Hilaire chega ao Rio', 'Saint-Hilaire arrives in Rio', 'Saint-Hilaire llega a Río', 'Saint-Hilaire arrive à Rio'),
  ('O botânico francês Auguste de Saint-Hilaire chega ao Rio de Janeiro. Levaria milhares de plantas e escreveria como se vivia no interior do Brasil.', 'The French botanist Auguste de Saint-Hilaire arrives in Rio de Janeiro. He would take home thousands of plants and describe life in inland Brazil.', 'El botánico francés Auguste de Saint-Hilaire llega a Río de Janeiro. Se llevaría miles de plantas y contaría cómo se vivía en el interior de Brasil.', 'Le botaniste français Auguste de Saint-Hilaire arrive à Rio de Janeiro. Il emportera des milliers de plantes et décrira la vie à l’intérieur du Brésil.'),
  [('partida', 0), ('partida', 1)], [-43.2, -22.91, 'c'], lk('/destinations/serra-da-canastra-national-park', 'Serra da Canastra'), foto=1)
AS = lk('/destinations/abu-simbel', 'Abu Simbel', 'Abu Simbel', 'Abu Simbel', 'Abou Simbel'); PT = lk('/destinations/petra', 'Petra', 'Petra', 'Petra', 'Pétra'); PL = lk('/destinations/palmyra', 'Palmira', 'Palmyra', 'Palmira', 'Palmyre')
ev('johann-ludwig-burckhardt', '1813-03-22', 'descob', 'origens', 3, ('Burckhardt vê os gigantes de Abu Simbel', 'Burckhardt sees the giants of Abu Simbel', 'Burckhardt ve los gigantes de Abu Simbel', 'Burckhardt voit les géants d’Abou Simbel'),
  ('Na Núbia, Johann Ludwig Burckhardt vê quatro estátuas enormes quase cobertas de areia. A Europa saberia de Abu Simbel por ele.', 'In Nubia, Johann Ludwig Burckhardt sees four huge statues almost covered in sand. Europe would learn of Abu Simbel through him.', 'En Nubia, Johann Ludwig Burckhardt ve cuatro estatuas enormes casi cubiertas de arena. Europa sabría de Abu Simbel por él.', 'En Nubie, Johann Ludwig Burckhardt voit quatre statues énormes presque couvertes de sable. L’Europe connaîtra Abou Simbel par lui.'),
  [('abu-simbel', 0), ('abu-simbel', 1)], [31.63, 22.34, 'e'], AS)
ev('johann-ludwig-burckhardt', '1817-10-15', 'morte', 'terras', 1, ('Morre Johann Ludwig Burckhardt', 'Johann Ludwig Burckhardt dies', 'Muere Johann Ludwig Burckhardt', 'Mort de Johann Ludwig Burckhardt'),
  ('Morre no Cairo, aos 32 anos, Johann Ludwig Burckhardt, o xeique Ibrahim. Esperava a caravana que o levaria ao Níger.', 'Johann Ludwig Burckhardt, or Sheikh Ibrahim, dies in Cairo aged 32. He was waiting for the caravan that would take him to the Niger.', 'Muere en El Cairo, a los 32 años, Johann Ludwig Burckhardt, el jeque Ibrahim. Esperaba la caravana que lo llevaría al Níger.', 'Mort au Caire, à 32 ans, de Johann Ludwig Burckhardt, le cheikh Ibrahim. Il attendait la caravane qui le mènerait au Niger.'),
  [('meca', 0), ('meca', 1)], [31.24, 30.04, 'c'], PT, foto=1)
ev('hester-stanhope', '1776-03-12', 'nasc', 'terras', 1, ('Nasce Lady Hester Stanhope', 'Lady Hester Stanhope is born', 'Nace Lady Hester Stanhope', 'Naissance de Lady Hester Stanhope'),
  ('Nasce em Chevening, na Inglaterra, Lady Hester Stanhope, que entraria em Palmira com uma escolta beduína.', 'Lady Hester Stanhope is born at Chevening, England. She would enter Palmyra with a Bedouin escort.', 'Nace en Chevening, Inglaterra, Lady Hester Stanhope, que entraría en Palmira con una escolta beduina.', 'Naissance à Chevening, en Angleterre, de Lady Hester Stanhope, qui entrera à Palmyre avec une escorte bédouine.'),
  [('saida', 0), ('saida', 1)], [0.13, 51.3, 'c'], PL)
ev('hester-stanhope', '1839-06-23', 'morte', 'terras', 1, ('Morre Lady Hester Stanhope', 'Lady Hester Stanhope dies', 'Muere Lady Hester Stanhope', 'Mort de Lady Hester Stanhope'),
  ('Morre em Joun, no Líbano, Lady Hester Stanhope, sem dinheiro, na casa que tinha aberto a muitos refugiados.', 'Lady Hester Stanhope dies at Joun, Lebanon, without money, in the house she had opened to many refugees.', 'Muere en Joun, Líbano, Lady Hester Stanhope, sin dinero, en la casa que había abierto a muchos refugiados.', 'Mort à Joun, au Liban, de Lady Hester Stanhope, sans argent, dans la maison qu’elle avait ouverte à de nombreux réfugiés.'),
  [('joun', 1), ('dividas', 0), ('dividas', 1)], [35.45, 33.57, 'c'], PL, lk('/explorers/gertrude-bell', 'Gertrude Bell'), foto=1)
ev('alexine-tinne', '1835-10-17', 'nasc', 'terras', 1, ('Nasce Alexine Tinne', 'Alexine Tinne is born', 'Nace Alexine Tinne', 'Naissance d’Alexine Tinne'),
  ('Nasce em Haia Alexine Tinne, que subiria o Nilo Branco com a mãe e a tia e fotografaria Gondokoro.', 'Alexine Tinne is born in The Hague. She would go up the White Nile with her mother and aunt and photograph Gondokoro.', 'Nace en La Haya Alexine Tinne, que remontaría el Nilo Blanco con su madre y su tía y fotografiaría Gondokoro.', 'Naissance à La Haye d’Alexine Tinne, qui remontera le Nil Blanc avec sa mère et sa tante et photographiera Gondokoro.'),
  [('haia', 0), ('haia', 1)], [4.31, 52.08, 'c'], lk('/explorers/isabelle-eberhardt', 'Isabelle Eberhardt'))
ev('alexine-tinne', '1869-08-01', 'morte', 'tragedias', 2, ('Alexine Tinne é morta no Saara', 'Alexine Tinne is killed in the Sahara', 'Matan a Alexine Tinne en el Sáhara', 'Alexine Tinne est tuée au Sahara'),
  ('A oeste de Murzuq, na atual Líbia, Alexine Tinne é morta com dois marinheiros holandeses. As testemunhas se contradizem, e ninguém foi punido.', 'West of Murzuq, in present-day Libya, Alexine Tinne is killed along with two Dutch sailors. The witnesses contradict each other, and no one was punished.', 'Al oeste de Murzuq, en la actual Libia, matan a Alexine Tinne y a dos marineros holandeses. Los testigos se contradicen y nadie fue castigado.', 'À l’ouest de Mourzouq, dans l’actuelle Libye, Alexine Tinne est tuée avec deux marins néerlandais. Les témoins se contredisent, et personne ne fut puni.'),
  [('saara', 1), ('morte', 0), ('morte', 1)], [12.9, 26.3, 'a'], lk('/destinations/libya', 'Líbia', 'Libya', 'Libia', 'Libye'))
ev('pytheas', '-325', 'exped', 'oceanos', 4, ('Píteas chega à Grã-Bretanha', 'Pytheas reaches Britain', 'Piteas llega a Gran Bretaña', 'Pythéas atteint la Grande-Bretagne'),
  ('Píteas, grego de Massália, hoje Marselha, chega à Grã-Bretanha e ouve falar de Thule. O livro dele se perdeu; a data é aproximada.', 'Pytheas, a Greek from Massalia, now Marseille, reaches Britain and tells of Thule. His book is lost; the date is approximate.', 'Piteas, griego de Masalia, hoy Marsella, llega a Gran Bretaña y habla de Thule. Su libro se perdió; la fecha es aproximada.', 'Pythéas, Grec de Massalia, aujourd’hui Marseille, atteint la Grande-Bretagne et parle de Thulé. Son livre est perdu ; la date est approximative.'),
  [('bretanha', 0), ('thule', 0)], [-5.6, 50.1, 'a'], lk('/explorers/eratosthenes', 'Eratóstenes', 'Eratosthenes', 'Eratóstenes', 'Ératosthène'), dl=('c. 325 a.C.', 'c. 325 BC', 'c. 325 a. C.', 'v. 325 av. J.-C.'), foto=1)
def lg(n, lt, nd, tem): return dict(n=n, lt=lt, nd=nd, tem=tem, l=eu(n))
LIG = [lg('rene-caillie', 'n220', '04-20 1828', 'Caillié'), lg('rene-caillie', 'n275', '05-17 1838', 'Caillié'), lg('ludwig-leichhardt', 'n596', '10-23 1813', 'Leichhardt'), lg('johann-baptist-von-spix', 'n78', '02-09 1781', 'Spix'), lg('johann-ludwig-burckhardt', '', '08-22 1812', 'Burckhardt')]
def fnv(bs):
    h = 0x811c9dc5
    for x in bs: h = ((h ^ x) * 16777619) & 0xffffffff
    return '%08x' % h
FRT = J(R + '/v1/linha-do-tempo/linha-do-tempo-fr.json')['t']
for z in [l for e in E for l in e['l']] + [g['l'] for g in LIG]:
    v = FRT.get(fnv(z['n'][0].encode()))
    if v and v != z['n'][3]: print('francês já usado no site:', z['n'][3], '->', v); z['n'][3] = v
BUSCA = {x['p'] for x in J(R + '/v1/busca/indice.json')['itens']} | {'/explorers/' + n for n in Ps}; er = []
for e in E:
    s = json.dumps([e['x'], e['h'], e['lx']], ensure_ascii=False); m = re.search("—|  |'|\\[\\[[^\"]", s)
    if m: er.append((e['id'], e['n'], s[max(0, m.start() - 30):m.start() + 30]))
    for i in range(4):
        if len(e['x'][i]) > 200: er.append((e['id'], e['n'], LG[i], 'texto com', len(e['x'][i])))
    for l in e['l']:
        if len(l['n']) != 4 or l['u'] not in BUSCA: er.append((e['id'], 'sem página', l['u']))
    f = comum.faltam_no_perfil(Ps[e['n']], e['x'][0] + ' ' + e['h'][0])
    if f: print('AVISO', e['id'], e['n'], 'número que não está mais no perfil:', f)
if er: print('\n'.join('ERRO ' + str(x) for x in er)); raise SystemExit('nada gravado')
json.dump(dict(v=1, feito=comum.DATA, eventos=E, ligar=LIG), open(comum.B + '/eventos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(E), 'fatos |', len(LIG), 'links em fatos antigos | sem foto em v1/leves-h:', sum(not comum.tem(comum.commons.chave(e['img'])) for e in E))
