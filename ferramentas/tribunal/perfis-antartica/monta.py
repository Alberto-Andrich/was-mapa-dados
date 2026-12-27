"""Monta ferramentas/cms/fila/perfis-antartica-1.json: Bellingshausen e Bransfield de acordo com o caso
who-saw-antarctica-first-1820 (27/12/2026). Uso: python3 monta.py [bell.json]. Depois: python3 verifica.py [bell.json]"""
import hashlib, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + '/../../..')
ATUAL = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/w80/bell.json'
SAIDA = RAIZ + '/ferramentas/cms/fila/perfis-antartica-1.json'
LOC = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
def h(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def lk(pre, texto): return f"<a href='{pre}/court-of-history/who-saw-antarctica-first-1820' class='dw-link'>{texto}</a>"
WAS = {
 'pt': 'A WAS conta essa disputa em ' + lk('', 'O Tribunal da História') + '.',
 'en': 'The WAS tells the story of this dispute in ' + lk('/en', 'The Court of History') + '.',
 'es': 'La WAS cuenta esta disputa en ' + lk('/es', 'El Tribunal de la Historia') + '.',
 'fr': 'La WAS raconte ce débat dans ' + lk('/fr', 'Le Tribunal de l’Histoire') + '.'}
B, E = 'fabian-von-bellingshausen', 'edward-bransfield'

CURTOS = {  # só Bellingshausen: os campos curtos de Bransfield não falam em 28 de janeiro nem em 2 dias
 'pt': {'titulo-seo': 'Bellingshausen, um dos primeiros a ver a Antártica | WAS',
  'descricao-seo': 'Fabian von Bellingshausen: o navegador russo que avistou a Antártica em 1820 e deu a volta nela com a Vostok e a Mirny. Foi o primeiro? Com mapa da viagem.',
  'resumo': 'Comandante russo, um dos primeiros a avistar o continente antártico, em 1820. Deu a volta completa nele em dois navios.'},
 'en': {'titulo-seo': 'Bellingshausen, one of the first to see Antarctica | WAS',
  'descricao-seo': 'Fabian von Bellingshausen: the Russian navigator who sighted Antarctica in 1820 and sailed around it with Vostok and Mirny. Was he the first? With a route map.',
  'resumo': 'Russian commander, one of the first to sight the Antarctic continent, in 1820. He sailed all the way around it with two ships.'},
 'es': {'titulo-seo': 'Bellingshausen, uno de los primeros en ver la Antártida | WAS',
  'descricao-seo': 'Fabian von Bellingshausen: el navegante ruso que avistó la Antártida en 1820 y la rodeó con el Vostok y el Mirny. ¿Fue el primero? Con mapa del viaje.',
  'resumo': 'Comandante ruso, uno de los primeros en avistar el continente antártico, en 1820. Le dio la vuelta completa con dos barcos.'},
 'fr': {'titulo-seo': 'Bellingshausen, l’un des premiers à voir l’Antarctique | WAS',
  'descricao-seo': 'Fabian von Bellingshausen : le navigateur russe qui aperçut l’Antarctique en 1820 et en fit le tour avec le Vostok et le Mirny. Fut-il le premier ? Avec carte.',
  'resumo': 'Commandant russe, l’un des premiers à apercevoir le continent antarctique, en 1820. Il en fit le tour complet avec deux navires.'}}

FOTOS = {  # legenda da plataforma Getz, dentro do campo fotos-das-secoes
 'pt': ('Foi uma parede de gelo assim que a tripulação de Bellingshausen viu em 28 de janeiro de 1820.', 'Para muitos historiadores, foi uma parede de gelo assim que a tripulação de Bellingshausen viu em 27 de janeiro de 1820 (28, na data comemorada na Rússia).'),
 'en': ("It was an ice wall like this that Bellingshausen's crew saw on 28 January 1820.", "For many historians, it was an ice wall like this that Bellingshausen's crew saw on 27 January 1820 (the 28th, the date marked in Russia)."),
 'es': ('Fue una pared de hielo así la que vio la tripulación de Bellingshausen el 28 de enero de 1820.', 'Para muchos historiadores, fue una pared de hielo así la que vio la tripulación de Bellingshausen el 27 de enero de 1820 (el 28, en la fecha que celebra Rusia).'),
 'fr': ('C’est une muraille de glace comme celle-ci que l’équipage de Bellingshausen vit le 28 janvier 1820.', 'Pour beaucoup d’historiens, c’est une muraille de glace comme celle-ci que l’équipage de Bellingshausen vit le 27 janvier 1820 (le 28, à la date que retient la Russie).')}

T = {}
T[B, 'pt'] = [
 ("comandou a expedição russa que, em 28 de janeiro de 1820, foi a primeira a avistar o continente antártico. Em dois anos e dois navios, deu a volta",
  "comandou a expedição russa apontada por muitos historiadores como a primeira a avistar o continente antártico, em 27 de janeiro de 1820 (28, na data comemorada na Rússia). Essa prioridade é discutida. Em dois anos e dois navios, ele deu a volta"),
 (">Primeiro a avistar o continente antártico, em 1820, e a dar a volta nele<", ">Um dos primeiros a avistar o continente antártico, em 1820, e a dar a volta nele<"),
 ("class='dw-nav-a'>A primeira vista do continente<", "class='dw-nav-a'>À vista do continente<"),
 ("<h2 class='dw-h2'>A primeira vista do continente</h2>", "<h2 class='dw-h2'>À vista do continente</h2>"),
 ("Em 28 de janeiro de 1820, a cerca de 69 graus de latitude sul, a tripulação viu à frente uma imensa parede de gelo que se estendia até o horizonte. Era a borda de uma plataforma de gelo presa ao continente, hoje chamada de plataforma Fimbul. Foi o primeiro registro de alguém que viu a Antártica, dois dias antes do britânico",
  "Em 27 de janeiro de 1820 (28, na data comemorada na Rússia), a cerca de 69 graus de latitude sul, a tripulação viu à frente um gelo que se estendia até o horizonte. Para muitos historiadores, era a borda de uma plataforma de gelo presa ao continente, hoje chamada de plataforma Fimbul, e a primeira vez que alguém viu a Antártica, três dias antes do britânico"),
 ("Edward Bransfield avistar a ponta da península.</p>", "Edward Bransfield avistar a ponta da península. Outros discordam: em 2019, o historiador Rip Bulkeley concluiu que os russos só viram a costa de gelo em meados de fevereiro. " + WAS['pt'] + "</p>"),
 ("com o ponto onde a tripulação avistou o continente pela primeira vez.", "com o ponto onde, para muitos historiadores, a tripulação avistou o continente pela primeira vez."),
 ("<h3 class='dw-card-h'>Primeira vista</h3><p class='dw-card-p'>Avistou o continente antártico em 28 de janeiro de 1820.</p>",
  "<h3 class='dw-card-h'>À vista da Antártica</h3><p class='dw-card-p'>Foi um dos primeiros a avistar o continente: para muitos historiadores, em 27 de janeiro de 1820 (28, na data comemorada na Rússia).</p>"),
 (">Avista o continente antártico em 28 de janeiro.<", ">Avista o continente antártico em 27 de janeiro, segundo muitos historiadores (a Rússia comemora no dia 28).<"),
 ("a primeira vista do continente passou a ser creditada a ele.", "a primeira vista do continente passou a ser creditada a ele por muitos historiadores."),
 ("foi o primeiro a ver o último continente", "foi um dos primeiros a ver o último continente"),
 ('"headline": "Fabian von Bellingshausen, o primeiro a avistar a Antártica"', '"headline": "Fabian von Bellingshausen, um dos primeiros a avistar a Antártica"')]
T[B, 'en'] = [
 ("led the Russian expedition that, on 28 January 1820, was the first to sight the Antarctic continent. In two years",
  "led the Russian expedition that many historians regard as the first to sight the Antarctic continent, on 27 January 1820 (the 28th, the date marked in Russia). That priority is disputed. In two years"),
 (">First to sight the Antarctic continent, in 1820, and to sail around it<", ">One of the first to sight the Antarctic continent, in 1820, and to sail around it<"),
 ("class='dw-nav-a'>First sight of the continent<", "class='dw-nav-a'>Within sight of the continent<"),
 ("<h2 class='dw-h2'>First sight of the continent</h2>", "<h2 class='dw-h2'>Within sight of the continent</h2>"),
 ("On 28 January 1820, at about 69 degrees south, the crew saw ahead of them a vast wall of ice stretching to the horizon. It was the edge of an ice shelf attached to the continent, now called the Fimbul Ice Shelf. It is the first record of anyone seeing Antarctica, two days before the Briton",
  "On 27 January 1820 (the 28th, the date marked in Russia), at about 69 degrees south, the crew saw ahead of them ice stretching to the horizon. For many historians, it was the edge of an ice shelf attached to the continent, now called the Fimbul Ice Shelf, and the first time anyone saw Antarctica, three days before the Briton"),
 ("Edward Bransfield sighted the tip of the peninsula.</p>", "Edward Bransfield sighted the tip of the peninsula. Others disagree: in 2019 the historian Rip Bulkeley concluded that the Russians saw the coast of ice only in mid-February. " + WAS['en'] + "</p>"),
 ("with the point where the crew first sighted the continent.", "with the point where, for many historians, the crew first sighted the continent."),
 ("<h3 class='dw-card-h'>First sight</h3><p class='dw-card-p'>Sighted the Antarctic continent on 28 January 1820.</p>",
  "<h3 class='dw-card-h'>Within sight of Antarctica</h3><p class='dw-card-p'>Was one of the first to sight the continent: for many historians, on 27 January 1820 (the 28th, the date marked in Russia).</p>"),
 (">Sights the Antarctic continent on 28 January.<", ">Sights the Antarctic continent on 27 January, according to many historians (Russia marks the 28th).<"),
 ("was the first sighting of the continent credited to him.", "was the first sighting of the continent credited to him by many historians."),
 ("was the first to see the last continent", "was one of the first to see the last continent"),
 ('"headline": "Fabian von Bellingshausen, the first to sight Antarctica"', '"headline": "Fabian von Bellingshausen, one of the first to sight Antarctica"')]
T[B, 'es'] = [
 ("dirigió la expedición rusa que, el 28 de enero de 1820, fue la primera en avistar el continente antártico. En dos años y con dos barcos dio la vuelta",
  "dirigió la expedición rusa que muchos historiadores señalan como la primera en avistar el continente antártico, el 27 de enero de 1820 (el 28, en la fecha que celebra Rusia). Esa prioridad se discute. En dos años y con dos barcos, él dio la vuelta"),
 (">Primero en avistar el continente antártico, en 1820, y en rodearlo<", ">Uno de los primeros en avistar el continente antártico, en 1820, y en rodearlo<"),
 ("class='dw-nav-a'>La primera vista del continente<", "class='dw-nav-a'>A la vista del continente<"),
 ("<h2 class='dw-h2'>La primera vista del continente</h2>", "<h2 class='dw-h2'>A la vista del continente</h2>"),
 ("El 28 de enero de 1820, a unos 69 grados de latitud sur, la tripulación vio delante una inmensa pared de hielo que se extendía hasta el horizonte. Era el borde de una plataforma de hielo unida al continente, hoy llamada plataforma Fimbul. Es el primer registro de alguien que vio la Antártida, dos días antes de que el británico",
  "El 27 de enero de 1820 (el 28, en la fecha que celebra Rusia), a unos 69 grados de latitud sur, la tripulación vio delante un hielo que se extendía hasta el horizonte. Para muchos historiadores, era el borde de una plataforma de hielo unida al continente, hoy llamada plataforma Fimbul, y la primera vez que alguien vio la Antártida, tres días antes de que el británico"),
 ("Edward Bransfield avistara la punta de la península.</p>", "Edward Bransfield avistara la punta de la península. Otros no están de acuerdo: en 2019, el historiador Rip Bulkeley concluyó que los rusos no vieron la costa de hielo hasta mediados de febrero. " + WAS['es'] + "</p>"),
 ("con el punto donde la tripulación avistó el continente por primera vez.", "con el punto donde, para muchos historiadores, la tripulación avistó el continente por primera vez."),
 ("<h3 class='dw-card-h'>Primera vista</h3><p class='dw-card-p'>Avistó el continente antártico el 28 de enero de 1820.</p>",
  "<h3 class='dw-card-h'>A la vista de la Antártida</h3><p class='dw-card-p'>Fue uno de los primeros en avistar el continente: para muchos historiadores, el 27 de enero de 1820 (el 28, en la fecha que celebra Rusia).</p>"),
 (">Avista el continente antártico el 28 de enero.<", ">Avista el continente antártico el 27 de enero, según muchos historiadores (Rusia celebra el día 28).<"),
 ("solo en el siglo XX se le atribuyó la primera vista del continente.", "solo en el siglo XX muchos historiadores le atribuyeron la primera vista del continente."),
 ("fue el primero en ver el último continente", "fue uno de los primeros en ver el último continente"),
 ('"headline": "Fabian von Bellingshausen, el primero en avistar la Antártida"', '"headline": "Fabian von Bellingshausen, uno de los primeros en avistar la Antártida"')]
T[B, 'fr'] = [
 ("commanda l’expédition russe qui, le 28 janvier 1820, fut la première à apercevoir le continent antarctique. En deux ans",
  "commanda l’expédition russe que beaucoup d’historiens considèrent comme la première à avoir aperçu le continent antarctique, le 27 janvier 1820 (le 28, à la date que retient la Russie). Cette priorité est discutée. En deux ans"),
 (">Premier à apercevoir le continent antarctique, en 1820, et à en faire le tour<", ">L’un des premiers à apercevoir le continent antarctique, en 1820, et à en faire le tour<"),
 ("class='dw-nav-a'>La première vue du continent<", "class='dw-nav-a'>En vue du continent<"),
 ("<h2 class='dw-h2'>La première vue du continent</h2>", "<h2 class='dw-h2'>En vue du continent</h2>"),
 ("Le 28 janvier 1820, vers 69 degrés de latitude sud, l’équipage vit devant lui une immense muraille de glace qui s’étendait jusqu’à l’horizon. C’était le bord d’une plate-forme de glace rattachée au continent, aujourd’hui appelée plate-forme de Fimbul. Ce fut le premier témoignage de quelqu’un ayant vu l’Antarctique, deux jours avant que le Britannique",
  "Le 27 janvier 1820 (le 28, à la date que retient la Russie), vers 69 degrés de latitude sud, l’équipage vit devant lui une glace qui s’étendait jusqu’à l’horizon. Pour beaucoup d’historiens, c’était le bord d’une plate-forme de glace rattachée au continent, aujourd’hui appelée plate-forme de Fimbul, et la première fois que quelqu’un voyait l’Antarctique, trois jours avant que le Britannique"),
 ("Edward Bransfield n’aperçoive la pointe de la péninsule.</p>", "Edward Bransfield n’aperçoive la pointe de la péninsule. D’autres ne sont pas d’accord : en 2019, l’historien Rip Bulkeley conclut que les Russes ne virent la côte de glace qu’à la mi-février. " + WAS['fr'] + "</p>"),
 ("avec le point où l’équipage aperçut le continent pour la première fois.", "avec le point où, pour beaucoup d’historiens, l’équipage aperçut le continent pour la première fois."),
 ("<h3 class='dw-card-h'>Première vue</h3><p class='dw-card-p'>Il aperçut le continent antarctique le 28 janvier 1820.</p>",
  "<h3 class='dw-card-h'>En vue de l’Antarctique</h3><p class='dw-card-p'>Il fut l’un des premiers à apercevoir le continent : pour beaucoup d’historiens, le 27 janvier 1820 (le 28, à la date que retient la Russie).</p>"),
 (">Aperçoit le continent antarctique le 28 janvier.<", ">Aperçoit le continent antarctique le 27 janvier, selon beaucoup d’historiens (la Russie retient le 28).<"),
 ("que la première vue du continent lui fut attribuée.", "que la première vue du continent lui fut attribuée par beaucoup d’historiens."),
 ("fut le premier à voir le dernier continent", "fut l’un des premiers à voir le dernier continent"),
 ('"headline": "Fabian von Bellingshausen, le premier à apercevoir l’Antarctique"', '"headline": "Fabian von Bellingshausen, l’un des premiers à apercevoir l’Antarctique"')]

T[E, 'pt'] = [
 ("<div class='dw-stat-n'>2 dias</div><div class='dw-stat-t'>depois da vista do gelo por Bellingshausen e Lazarev</div>",
  "<div class='dw-stat-n'>3 dias</div><div class='dw-stat-t'>depois da vista do gelo por Bellingshausen e Lazarev, pela conta mais usada</div>"),
 ("a resposta depende do que se conta como “ver”.</p>", "a resposta depende do que se conta como “ver”. " + WAS['pt'] + "</p>"),
 ("Em 28 de janeiro de 1820, dois dias antes, a expedição russa de Bellingshausen e Lazarev viu uma barreira de gelo presa ao continente. Muitos historiadores dão a eles a primeira vista; outros",
  "Em 27 de janeiro de 1820 (28, na data comemorada na Rússia), três dias antes, a expedição russa de Bellingshausen e Lazarev viu muito gelo. Para muitos historiadores, era a borda do continente, e a primeira vista é deles. Rip Bulkeley concluiu em 2019 que eles só viram a costa de gelo em fevereiro. Outros")]
T[E, 'en'] = [
 ("<div class='dw-stat-n'>2 days</div><div class='dw-stat-t'>after Bellingshausen and Lazarev saw the ice</div>",
  "<div class='dw-stat-n'>3 days</div><div class='dw-stat-t'>after Bellingshausen and Lazarev saw the ice, by the most common count</div>"),
 ("the answer depends on what counts as “seeing”.</p>", "the answer depends on what counts as “seeing”. " + WAS['en'] + "</p>"),
 ("On 28 January 1820, two days earlier, the Russian expedition of Bellingshausen and Lazarev saw an ice barrier attached to the continent. Many historians give them the first sighting; others",
  "On 27 January 1820 (the 28th, the date marked in Russia), three days earlier, the Russian expedition of Bellingshausen and Lazarev saw a great deal of ice. For many historians, it was the edge of the continent, and the first sighting is theirs. Rip Bulkeley concluded in 2019 that they saw the coast of ice only in February. Others")]
T[E, 'es'] = [
 ("<div class='dw-stat-n'>2 días</div><div class='dw-stat-t'>después de que Bellingshausen y Lázarev vieran el hielo</div>",
  "<div class='dw-stat-n'>3 días</div><div class='dw-stat-t'>después de que Bellingshausen y Lázarev vieran el hielo, según la cuenta más usada</div>"),
 ("la respuesta depende de qué se considere “ver”.</p>", "la respuesta depende de qué se considere “ver”. " + WAS['es'] + "</p>"),
 ("El 28 de enero de 1820, dos días antes, la expedición rusa de Bellingshausen y Lázarev vio una barrera de hielo unida al continente. Muchos historiadores les atribuyen el primer avistamiento; otros",
  "El 27 de enero de 1820 (el 28, en la fecha que celebra Rusia), tres días antes, la expedición rusa de Bellingshausen y Lázarev vio mucho hielo. Para muchos historiadores, era el borde del continente, y el primer avistamiento es suyo. Rip Bulkeley concluyó en 2019 que no vieron la costa de hielo hasta febrero. Otros")]
T[E, 'fr'] = [
 ("<div class='dw-stat-n'>2 jours</div><div class='dw-stat-t'>après la vue de la glace par Bellingshausen et Lazarev</div>",
  "<div class='dw-stat-n'>3 jours</div><div class='dw-stat-t'>après la vue de la glace par Bellingshausen et Lazarev, selon le calcul le plus courant</div>"),
 ("la réponse dépend de ce que l’on entend par « voir ».</p>", "la réponse dépend de ce que l’on entend par « voir ». " + WAS['fr'] + "</p>"),
 ("Le 28 janvier 1820, deux jours plus tôt, l’expédition russe de Bellingshausen et Lazarev vit une barrière de glace attachée au continent. Beaucoup d’historiens leur attribuent la première observation ; d’autres",
  "Le 27 janvier 1820 (le 28, à la date que retient la Russie), trois jours plus tôt, l’expédition russe de Bellingshausen et Lazarev vit beaucoup de glace. Pour beaucoup d’historiens, c’était le bord du continent, et la première observation leur revient. Rip Bulkeley conclut en 2019 qu’ils ne virent la côte de glace qu’en février. D’autres")]

itens = []
for i in sorted(json.load(open(ATUAL)), key=lambda x: (x['fieldData']['slug'] != B, list(LOC).index(x['cmsLocaleId']))):
    fd, l = i['fieldData'], LOC[i['cmsLocaleId']]; s = fd['slug']; tr = list(T[s, l]); novos = {}
    if s == B:
        novos = dict(CURTOS[l])
        a, d = FOTOS[l]; assert fd['fotos-das-secoes'].count(a) == 1, (l, 'legenda')
        novos['fotos-das-secoes'] = fd['fotos-das-secoes'].replace(a, d)
        velha, nova = (json.dumps(x.replace('\xa0', ' '), ensure_ascii=False) for x in (fd['descricao-seo'], novos['descricao-seo']))
        if l == 'fr': novos['descricao-seo'] = novos['descricao-seo'].replace(' :', '\xa0:').replace(' ?', '\xa0?')  # o campo francês usa espaço fixo; o JSON-LD, espaço comum
        tr.append(('"description": ' + velha, '"description": ' + nova))  # a descrição do JSON-LD é a mesma do campo
    itens.append({'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'slug': s, 'lingua': l,
        'antes_sha256': {c: h(fd[c]) for c in ['corpo', *novos]}, 'fieldData': novos, 'trocas': [{'antes': a, 'depois': d} for a, d in tr]})
aviso = ('Perfis de Bellingshausen e Bransfield de acordo com o caso do Tribunal da História who-saw-antarctica-first-1820. '
         'Gravar e publicar JUNTO com o caso: a ligação nova dá 404 enquanto ele não estiver no ar. Conferir antes: python3 ferramentas/tribunal/perfis-antartica/verifica.py. '
         'fotos-das-secoes vai inteiro em fieldData (o gravar.py só troca no corpo); só a legenda da plataforma Getz mudou.')
json.dump({'colecao': '6b0837c0a87db1ef502abe95', 'aviso': aviso, 'itens': itens}, open(SAIDA, 'w'), ensure_ascii=False, indent=1)
print('itens', len(itens), 'trocas', sum(len(x['trocas']) for x in itens))
