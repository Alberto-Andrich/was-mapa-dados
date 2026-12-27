"""Fatos do grupo 2 para a Linha do tempo e o Neste dia, no formato de ferramentas/exploradores-16-2026-12-27/eventos.py. Gera eventos.json aqui.
Uso, na raiz do repositório: python3 -B ferramentas/exploradores-novos-2026-12-27/grupo-2/eventos.py
Com dia confirmado (servem aos dois lugares): Nimuendajú (17/4/1883, noite de 14/7/1906, 10/12/1945), Manuel Urbano (16/2/1862, 12/6/1897), Guaman Poma (14/2/1615). Só com ano (só Linha do tempo): Reis 1916 e 1918, Guaman Poma 1908.
Ficaram fora, porque o dia varia ou não se acha: nascimento e morte de Reis; sentença de Guaman Poma (18 ou 19/12/1600); contato com os Parintintin (1922, sem dia). Morte de Manuel Urbano: duas fontes dão 12/6, o Wikidata dá 17/6.
Nenhum destes fatos estava nos dois lugares em 27/12/2026 (busca por nome). O id "g2-eNN" é provisório: quem juntar os grupos renumera."""
import importlib.util, json, os, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); LG = ('pt', 'en', 'es', 'fr')
def carrega(n):
    s = importlib.util.spec_from_file_location('g2_' + n, f'{B}/{n}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.P
Ps = {n: carrega(n) for n in ('nimuendaju', 'manuelurbano', 'thomazreis', 'guamanpoma')}; lim = lambda s: re.sub(r'\[\[([^|\]]+)\|[^\]]+\]\]', r'\1', s)
FOT = {'nimuendaju': (('Michael B. (BeVor)', 'CC BY-SA 3.0 DE'), ('JLPizzol', 'CC BY-SA 4.0')), 'manuelurbano': (('Gleilson Miranda / Governo do Acre', 'CC BY 2.0'), ('Michael Kleiman', 'Public domain')),
       'thomazreis': (('Luiz Thomaz Reis', 'Public domain'), ('Valter Campanato / Agência Brasil', 'CC BY 3.0 BR')), 'guamanpoma': (('Felipe Guaman Poma de Ayala', 'Public domain'), ('Felipe Guaman Poma de Ayala', 'Public domain'))}
def lk(u, *n): return dict(u=u, n=list(n) if len(n) == 4 else list(n) * 4)
def par(n, *ps):
    P = Ps[n]; s = {x['id']: x['ps'] for x in P['secoes']}; s['legado'] = P['legado']; return [[lim(s[i][l][k]) for i, k in ps] for l in LG]
E = []
def ev(n, d, k, th, imp, h, x, ps, lug, *l, foto=0):
    a, c = FOT[n][foto]; f = Ps[n]['foto' if not foto else 'foto2']; assert len(h) == len(x) == 4
    fr = lambda s: s.replace(' :', '\u00a0:').replace(' ;', '\u00a0;').replace(' ?', '\u00a0?')
    h, x = [*h[:3], fr(h[3])], [*x[:3], fr(x[3])]
    E.append(dict(id='g2-e%02d' % (len(E) + 1), n=n, d=d, k=k, th=th, imp=imp, x=x, h=h, lx=[x[i] + '\n\n' + '\n\n'.join(t) for i, t in enumerate(par(n, *ps))], l=[lk('/explorers/' + Ps[n]['slug'], Ps[n]['nome']), *l][:3],
      img=Ps[n]['creditos'][foto]['arquivo'], a=a, c=c, alt=[f['alt'][y] for y in LG], lug=lug))
MP = lk('/content/maps', 'Mapas históricos', 'Historical maps', 'Mapas históricos', 'Cartes historiques'); ES_ = lk('/explorers/emilie-snethlage', 'Emilie Snethlage'); EC = lk('/explorers/euclides-da-cunha', 'Euclides da Cunha')
RO = lk('/explorers/candido-rondon', 'Cândido Rondon'); NA = lk('/films/nanook-of-the-north', 'Nanook, o esquimó', 'Nanook of the North', 'Nanook, el esquimal', 'Nanouk l’Esquimau'); TR = lk('/explorers/theodore-roosevelt', 'Theodore Roosevelt')
CU = lk('/destinations/cusco-sacred-valley', 'Cusco')
ev('nimuendaju', '1883-04-17', 'nasc', 'terras', 1, ('Nasce Curt Nimuendajú', 'Curt Nimuendajú is born', 'Nace Curt Nimuendajú', 'Naissance de Curt Nimuendajú'),
  ('Nasce em Jena, na Alemanha, Curt Unckel, que os Guarani chamariam de Nimuendajú. Ele desenharia o Mapa Etno-Histórico do Brasil.', 'Curt Unckel, whom the Guarani would name Nimuendajú, is born in Jena, Germany. He would draw the Ethno-Historical Map of Brazil.', 'Nace en Jena, Alemania, Curt Unckel, a quien los guaraníes llamarían Nimuendajú. Dibujaría el Mapa Etnohistórico de Brasil.', 'Naissance à Iéna, en Allemagne, de Curt Unckel, que les Guarani nommeront Nimuendajú. Il dessinera la Carte ethno-historique du Brésil.'),
  [('nome', 0), ('o-mapa', 0)], [11.59, 50.93, 'c'], MP)
ev('nimuendaju', '1906-07-14', 'marco', 'terras', 2, ('Os Guarani dão um nome a Curt Unckel', 'The Guarani give Curt Unckel a name', 'Los guaraníes dan un nombre a Curt Unckel', 'Les Guarani donnent un nom à Curt Unckel'),
  ('Na noite de 14 para 15 de julho, os Apapocuva-Guarani do rio Batalha, em São Paulo, dão ao alemão Curt Unckel o nome de Nimuendajú.', 'On the night of 14 to 15 July, the Apapocuva-Guarani of the Batalha River, in São Paulo, give the German Curt Unckel the name Nimuendajú.', 'En la noche del 14 al 15 de julio, los apapocuva-guaraní del río Batalha, en São Paulo, dan al alemán Curt Unckel el nombre de Nimuendajú.', 'Dans la nuit du 14 au 15 juillet, les Apapocuva-Guarani du rio Batalha, dans l’État de São Paulo, donnent à l’Allemand Curt Unckel le nom de Nimuendajú.'),
  [('nome', 1), ('nome', 2)], [-49.3, -22.2, 'a'])
ev('nimuendaju', '1945-12-10', 'morte', 'terras', 2, ('Morre Curt Nimuendajú', 'Curt Nimuendajú dies', 'Muere Curt Nimuendajú', 'Mort de Curt Nimuendajú'),
  ('Morre entre os Ticuna, no alto Solimões, Curt Nimuendajú, aos 62 anos. A causa nunca foi esclarecida.', 'Curt Nimuendajú dies among the Ticuna, on the upper Solimões, aged 62. The cause was never settled.', 'Muere entre los ticuna, en el alto Solimões, Curt Nimuendajú, a los 62 años. La causa nunca se aclaró.', 'Mort chez les Ticuna, sur le haut Solimões, de Curt Nimuendajú, à 62 ans. La cause ne fut jamais établie.'),
  [('morte', 0), ('morte', 1)], [-69.3, -3.5, 'a'], ES_, MP, foto=1)
ev('manuelurbano', '1862-02-16', 'exped', 'terras', 2, ('O primeiro vapor sobe o Purus', 'The first steamer goes up the Purus', 'El primer vapor remonta el Purus', 'Le premier vapeur remonte le Purus'),
  ('O vapor Pirajá parte para o rio Purus com o prático Manuel Urbano da Encarnação, que no ano anterior tinha navegado 20 dias pelo rio Acre.', 'The steamer Pirajá leaves for the Purus River with the pilot Manuel Urbano da Encarnação, who the year before had spent 20 days going up the Acre.', 'El vapor Pirajá parte hacia el río Purus con el práctico Manuel Urbano da Encarnação, que el año anterior había navegado 20 días por el río Acre.', 'Le vapeur Pirajá part pour le Purus avec le pilote Manuel Urbano da Encarnação, qui l’année précédente avait remonté l’Acre pendant 20 jours.'),
  [('acre', 1), ('acre', 2)], [-61.47, -3.69, 'a'], EC, foto=1)
ev('manuelurbano', '1897-06-12', 'morte', 'terras', 1, ('Morre Manuel Urbano da Encarnação', 'Manuel Urbano da Encarnação dies', 'Muere Manuel Urbano da Encarnação', 'Mort de Manuel Urbano da Encarnação'),
  ('Morre em Manaus, de varíola, Manuel Urbano da Encarnação, prático do Purus e diretor de índios. Tinha cerca de 90 anos.', 'Manuel Urbano da Encarnação, pilot of the Purus and director of Indians, dies of smallpox in Manaus. He was about 90.', 'Muere en Manaos, de viruela, Manuel Urbano da Encarnação, práctico del Purus y director de indios. Tenía unos 90 años.', 'Mort à Manaus, de la variole, de Manuel Urbano da Encarnação, pilote du Purus et directeur d’Indiens. Il avait environ 90 ans.'),
  [('diretor', 0), ('legado', 0)], [-60.02, -3.12, 'c'], EC)
ev('thomazreis', '1916', 'marco', 'terras', 2, ('Thomaz Reis filma os Bororo', 'Thomaz Reis films the Bororo', 'Thomaz Reis filma a los bororo', 'Thomaz Reis filme les Bororo'),
  ('De julho a outubro, Luiz Thomaz Reis filma uma aldeia Bororo em Mato Grosso. Há quem veja ali o primeiro documentário etnográfico do mundo.', 'From July to October, Luiz Thomaz Reis films a Bororo village in Mato Grosso. Some see it as the world’s first ethnographic documentary.', 'De julio a octubre, Luiz Thomaz Reis filma una aldea bororo en Mato Grosso. Hay quien ve allí el primer documental etnográfico del mundo.', 'De juillet à octobre, Luiz Thomaz Reis filme un village bororo au Mato Grosso. Certains y voient le premier documentaire ethnographique du monde.'),
  [('bororo', 0), ('bororo', 1), ('boe', 0)], [-55.3, -16.5, 'a'], RO, NA, foto=1)
ev('thomazreis', '1918', 'marco', 'terras', 1, ('Os filmes de Rondon em Nova York', 'Rondon’s films in New York', 'Las películas de Rondon en Nueva York', 'Les films de Rondon à New York'),
  ('Luiz Thomaz Reis mostra Wilderness no Carnegie Hall, em Nova York, com cenas dos Bororo e das cataratas do Iguaçu. Theodore Roosevelt fala na sessão.', 'Luiz Thomaz Reis shows Wilderness at Carnegie Hall, New York, with scenes of the Bororo and of the Iguaçu Falls. Theodore Roosevelt speaks at the event.', 'Luiz Thomaz Reis muestra Wilderness en el Carnegie Hall, en Nueva York, con escenas de los bororo y de las cataratas del Iguazú. Theodore Roosevelt habla en la función.', 'Luiz Thomaz Reis montre Wilderness au Carnegie Hall, à New York, avec des scènes des Bororo et des chutes d’Iguaçu. Theodore Roosevelt y prend la parole.'),
  [('nova-york', 0), ('nova-york', 1)], [-73.98, 40.76, 'c'], TR, RO)
ev('guamanpoma', '1615-02-14', 'marco', 'terras', 2, ('Guaman Poma escreve ao rei', 'Guaman Poma writes to the king', 'Guaman Poma escribe al rey', 'Guaman Poma écrit au roi'),
  ('De Santiago de Chipao, nos Andes, Felipe Guaman Poma de Ayala avisa o rei Felipe III de que terminou a crônica: 1.189 páginas e 398 desenhos.', 'From Santiago de Chipao, in the Andes, Felipe Guaman Poma de Ayala tells King Philip III that his chronicle is finished: 1,189 pages and 398 drawings.', 'Desde Santiago de Chipao, en los Andes, Felipe Guaman Poma de Ayala avisa al rey Felipe III de que terminó la crónica: 1.189 páginas y 398 dibujos.', 'De Santiago de Chipao, dans les Andes, Felipe Guaman Poma de Ayala annonce au roi Philippe III que sa chronique est finie : 1 189 pages et 398 dessins.'),
  [('carta', 0), ('carta', 1)], [-73.87, -14.37, 'a'], CU)
ev('guamanpoma', '1908', 'marco', 'ciencia', 2, ('A crônica esquecida reaparece', 'The forgotten chronicle resurfaces', 'La crónica olvidada reaparece', 'La chronique oubliée réapparaît'),
  ('Em Copenhague, Richard Pietschmann encontra o manuscrito de Guaman Poma, com um mapa-múndi de cerca de 1615 que põe Cusco no centro.', 'In Copenhagen, Richard Pietschmann finds Guaman Poma’s manuscript, with a world map of around 1615 that puts Cusco at the centre.', 'En Copenhague, Richard Pietschmann encuentra el manuscrito de Guaman Poma, con un mapamundi de hacia 1615 que pone Cusco en el centro.', 'À Copenhague, Richard Pietschmann trouve le manuscrit de Guaman Poma, avec une mappemonde d’environ 1615 qui place Cusco au centre.'),
  [('mapa-mundi', 0), ('caminho', 1)], [12.58, 55.67, 'c'], CU, MP, foto=1)
IDX = {x['p'] for x in json.load(open(B + '/../../../v1/busca/indice.json', encoding='utf-8'))['itens']}; MEUS = {'/explorers/' + P['slug'] for P in Ps.values()}
for e in E:
    s = json.dumps([e['x'], e['h'], e['lx']], ensure_ascii=False); m = re.search(".{0,20}(—|  |').{0,20}", s); assert not m, (e['id'], m[0])
    for i in range(4): assert len(e['x'][i]) <= 200, (e['id'], i, len(e['x'][i]))
    assert all(len(l['n']) == 4 and l['u'] in IDX | MEUS for l in e['l']), e['id']
json.dump(dict(v=1, feito='2026-12-27', eventos=E, ligar=[]), open(B + '/eventos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(E), 'fatos')
