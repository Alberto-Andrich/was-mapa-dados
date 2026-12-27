"""Fatos do grupo 1 para a Linha do tempo e o Neste dia, no formato de ferramentas/exploradores-16-2026-12-27/eventos.py. Só dia confirmado. Gera eventos.json aqui.
Uso, na raiz do repositório: python3 -B ferramentas/exploradores-novos-2026-12-27/grupo-1/eventos.py
Ficaram fora, porque o dia (ou o ano) varia: saída do Jahú de Gênova (16 a 18/10/1926) e chegada a São Paulo (1 ou 2/8/1927); voo de Aida (27 a 29/6/1903) e morte dela (26 a 28/5/1962);
nascimento de Octavie (30/4, mas 1867 ou 1870). Nascimento (16/2/1877) e morte (27/7/1938) de Crean já estão nos dois lugares: só ganham o link. O id "g1-eNN" é provisório: quem juntar os grupos renumera."""
import importlib.util, json, os, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); LG = ('pt', 'en', 'es', 'fr')
def carrega(n):
    s = importlib.util.spec_from_file_location('g1_' + n, f'{B}/{n}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.P
Ps = {n: carrega(n) for n in ('barros', 'acosta', 'crean', 'octavie')}; lim = lambda s: re.sub(r'\[\[([^|\]]+)\|[^\]]+\]\]', r'\1', s)
FOT = {'barros': (('', 'Public domain'), ('', 'Public domain')), 'acosta': (('Bain News Service', 'Public domain'), ('', 'Public domain')),
       'crean': (('Herbert Ponting', 'Public domain'), ('Humphrey Bolton', 'CC BY-SA 2.0')), 'octavie': (('', 'Public domain'), ('Carolina Teixeira de Melo Franco', 'CC BY-SA 3.0'))}
def lk(u, *n): return dict(u=u, n=list(n) if len(n) == 4 else list(n) * 4)
def par(n, *ps):
    P = Ps[n]; s = {x['id']: x['ps'] for x in P['secoes']}; s['legado'] = P['legado']; return [[lim(s[i][l][k]) for i, k in ps] for l in LG]
E = []
def ev(n, d, k, th, imp, h, x, ps, lug, *l, foto=0):
    a, c = FOT[n][foto]; f = Ps[n]['foto' if not foto else 'foto2']; assert len(h) == len(x) == 4
    fr = lambda s: s.replace(' :', '\u00a0:').replace(' ;', '\u00a0;').replace(' ?', '\u00a0?')
    h, x = [*h[:3], fr(h[3])], [*x[:3], fr(x[3])]
    E.append(dict(id='g1-e%02d' % (len(E) + 1), n=n, d=d, k=k, th=th, imp=imp, x=x, h=h, lx=[x[i] + '\n\n' + '\n\n'.join(t) for i, t in enumerate(par(n, *ps))], l=[lk('/explorers/' + Ps[n]['slug'], Ps[n]['nome']), *l][:3],
      img=Ps[n]['creditos'][foto]['arquivo'], a=a, c=c, alt=[f['alt'][y] for y in LG], lug=lug))
FN = lk('/destinations/fernando-de-noronha-marine-national-park', 'Fernando de Noronha'); SH = lk('/explorers/ernest-shackleton', 'Ernest Shackleton'); SC = lk('/explorers/robert-falcon-scott', 'Robert Falcon Scott')
HC = lk('/explorers/henri-coudreau', 'Henri Coudreau'); SD = lk('/explorers/alberto-santos-dumont', 'Alberto Santos-Dumont'); FW = lk('/explorers/frank-worsley', 'Frank Worsley')
ev('barros', '1900-04-04', 'nasc', 'ceu', 1, ('Nasce João Ribeiro de Barros', 'João Ribeiro de Barros is born', 'Nace João Ribeiro de Barros', 'Naissance de João Ribeiro de Barros'),
  ('Nasce em Jaú, no interior de São Paulo, João Ribeiro de Barros, que comandaria o hidroavião Jahú na travessia do Atlântico Sul em 1927.', 'João Ribeiro de Barros is born in Jaú, inland São Paulo. In 1927 he would command the flying boat Jahú across the South Atlantic.', 'Nace en Jaú, en el interior de São Paulo, João Ribeiro de Barros, que mandaría el hidroavión Jahú en la travesía del Atlántico Sur en 1927.', 'Naissance à Jaú, dans l’État de São Paulo, de João Ribeiro de Barros, qui mènera l’hydravion Jahú à travers l’Atlantique Sud en 1927.'),
  [('aviao', 0), ('aviao', 1)], [-48.56, -22.3, 'c'])
ev('barros', '1927-04-28', 'voo', 'ceu', 3, ('O Jahú cruza o Atlântico Sul', 'The Jahú crosses the South Atlantic', 'El Jahú cruza el Atlántico Sur', 'Le Jahú traverse l’Atlantique Sud'),
  ('João Ribeiro de Barros, João Negrão, Newton Braga e Vasco Cinquini voam 12 horas no hidroavião Jahú, de Cabo Verde até perto de Fernando de Noronha.', 'João Ribeiro de Barros, João Negrão, Newton Braga and Vasco Cinquini fly for 12 hours in the Jahú, from Cape Verde to near Fernando de Noronha.', 'João Ribeiro de Barros, João Negrão, Newton Braga y Vasco Cinquini vuelan 12 horas en el hidroavión Jahú, de Cabo Verde hasta cerca de Fernando de Noronha.', 'João Ribeiro de Barros, João Negrão, Newton Braga et Vasco Cinquini volent 12 heures à bord du Jahú, du Cap-Vert aux abords de Fernando de Noronha.'),
  [('travessia', 0), ('travessia', 1)], [-32.42, -3.84, 'c'], FN, foto=1)
ev('barros', '1947-07-20', 'morte', 'ceu', 1, ('Morre João Ribeiro de Barros', 'João Ribeiro de Barros dies', 'Muere João Ribeiro de Barros', 'Mort de João Ribeiro de Barros'),
  ('Morre em Jaú, aos 47 anos, João Ribeiro de Barros, o comandante do Jahú.', 'João Ribeiro de Barros, commander of the Jahú, dies in Jaú, aged 47.', 'Muere en Jaú, a los 47 años, João Ribeiro de Barros, el comandante del Jahú.', 'Mort à Jaú, à 47 ans, de João Ribeiro de Barros, le commandant du Jahú.'),
  [('politica', 2), ('legado', 1)], [-48.56, -22.3, 'c'])
ev('acosta', '1884-07-28', 'nasc', 'ceu', 1, ('Nasce Aida de Acosta', 'Aida de Acosta is born', 'Nace Aida de Acosta', 'Naissance d’Aida de Acosta'),
  ('Nasce em Elberon, Nova Jersey, Aida de Acosta, que pilotaria sozinha o dirigível nº 9 de Santos-Dumont, em Paris, em 1903.', 'Aida de Acosta is born in Elberon, New Jersey. In 1903 she would pilot Santos-Dumont’s airship No. 9 alone in Paris.', 'Nace en Elberon, Nueva Jersey, Aida de Acosta, que pilotaría sola el dirigible n.º 9 de Santos-Dumont, en París, en 1903.', 'Naissance à Elberon, dans le New Jersey, d’Aida de Acosta, qui pilotera seule le dirigeable nº 9 de Santos-Dumont, à Paris, en 1903.'),
  [('jovem', 0), ('voo', 1)], [-73.98, 40.28, 'c'], SD)
ev('crean', '1912-02-18', 'exped', 'polos', 3, ('Tom Crean sai sozinho pelo gelo', 'Tom Crean sets out alone over the ice', 'Tom Crean sale solo por el hielo', 'Tom Crean part seul sur la glace'),
  ('Para salvar Edward Evans, doente de escorbuto, Tom Crean anda 56 quilômetros sozinho na Antártida, em 18 horas, até Hut Point.', 'To save Edward Evans, sick with scurvy, Tom Crean walks 56 kilometres alone in Antarctica, in 18 hours, to Hut Point.', 'Para salvar a Edward Evans, enfermo de escorbuto, Tom Crean camina 56 kilómetros solo en la Antártida, en 18 horas, hasta Hut Point.', 'Pour sauver Edward Evans, atteint du scorbut, Tom Crean marche seul 56 kilomètres en Antarctique, en 18 heures, jusqu’à Hut Point.'),
  [('caminhada', 1), ('caminhada', 2)], [168.9, -78.05, 'c'], SC, lk('/historic-expeditions/terra-nova-expedition', 'Terra Nova'))
ev('crean', '1916-05-20', 'exped', 'polos', 2, ('Shackleton, Crean e Worsley chegam a Stromness', 'Shackleton, Crean and Worsley reach Stromness', 'Shackleton, Crean y Worsley llegan a Stromness', 'Shackleton, Crean et Worsley atteignent Stromness'),
  ('Depois de 36 horas a pé pelas montanhas da Geórgia do Sul, Ernest Shackleton, Tom Crean e Frank Worsley chegam à estação baleeira de Stromness.', 'After 36 hours on foot across the mountains of South Georgia, Ernest Shackleton, Tom Crean and Frank Worsley reach the whaling station at Stromness.', 'Tras 36 horas a pie por las montañas de Georgia del Sur, Ernest Shackleton, Tom Crean y Frank Worsley llegan a la estación ballenera de Stromness.', 'Après 36 heures à pied dans les montagnes de Géorgie du Sud, Ernest Shackleton, Tom Crean et Frank Worsley atteignent la station baleinière de Stromness.'),
  [('endurance', 1), ('endurance', 2)], [-36.71, -54.16, 'c'], SH, FW)
ev('octavie', '1900-04-20', 'exped', 'terras', 2, ('Octavie Coudreau volta à Amazônia, como chefe', 'Octavie Coudreau returns to the Amazon, in charge', 'Octavie Coudreau vuelve a la Amazonia, como jefa', 'Octavie Coudreau revient en Amazonie, à la tête de l’équipe'),
  ('Cinco meses depois de enterrar o marido, Octavie Coudreau começa a viagem ao rio Cuminá, no Pará, no comando da própria expedição.', 'Five months after burying her husband, Octavie Coudreau begins the journey up the Cuminá River, in Pará, Brazil, in command of her own expedition.', 'Cinco meses después de enterrar a su marido, Octavie Coudreau empieza el viaje al río Cuminá, en Pará, al mando de su propia expedición.', 'Cinq mois après avoir enterré son mari, Octavie Coudreau commence le voyage du rio Cuminá, au Pará, à la tête de sa propre expédition.'),
  [('chefe', 0), ('chefe', 2)], [-55.52, -1.92, 'c'], HC, foto=1)
ev('octavie', '1938-02-06', 'morte', 'terras', 1, ('Morre Octavie Coudreau', 'Octavie Coudreau dies', 'Muere Octavie Coudreau', 'Mort d’Octavie Coudreau'),
  ('Morre em Sonnac, na França, Octavie Coudreau, que mapeou e fotografou rios da Amazônia entre 1899 e 1906.', 'Octavie Coudreau, who mapped and photographed rivers of the Amazon between 1899 and 1906, dies in Sonnac, France.', 'Muere en Sonnac, Francia, Octavie Coudreau, que cartografió y fotografió ríos de la Amazonia entre 1899 y 1906.', 'Mort à Sonnac, en France, d’Octavie Coudreau, qui cartographia et photographia des rivières d’Amazonie entre 1899 et 1906.'),
  [('legado', 0), ('legado', 1)], [-0.26, 45.86, 'c'], HC)
TC, OC = lk('/explorers/tom-crean', 'Tom Crean'), lk('/explorers/octavie-coudreau', 'Octavie Coudreau')
LIG = [dict(n='crean', lt='n92', nd='02-16 1877', tem='Tom Crean', l=TC), dict(n='crean', lt='n420', nd='07-27 1938', tem='Tom Crean', l=TC), dict(n='octavie', lt='n633', nd='11-10 1899', tem='Henri Coudreau', l=OC)]
for e in E:
    s = json.dumps([e['x'], e['h'], e['lx']], ensure_ascii=False); m = re.search(".{0,20}(—|  |').{0,20}", s); assert not m, (e['id'], m[0])
    for i in range(4): assert len(e['x'][i]) <= 200, (e['id'], i, len(e['x'][i]))
    assert all(len(l['n']) == 4 for l in e['l'])
json.dump(dict(v=1, feito='2026-12-27', eventos=E, ligar=LIG), open(B + '/eventos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(E), 'fatos |', len(LIG), 'links em fatos antigos')
