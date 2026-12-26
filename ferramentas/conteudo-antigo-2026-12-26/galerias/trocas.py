"""Correções das 18 galerias antigas (26/12/2026). Dados puros, usados por monta.py.
COLADAS: pares de palavras que devem ter UM espaço entre si (todas as ocorrências; se já houver espaço, nada muda).
TROCAS: (antes, depois). Cada "antes" tem de existir UMA vez no campo, depois de resolvidas as coladas. (antes, depois, n) = n vezes. ¦ = com ou sem espaço."""
IDS = {  # do backup de 15/12 (tags-antes.json, mesma ordem de titulos-antes.json); monta.py confere o slug de cada um
 'salar-de-uyuni': '64deae264b5dc28b318046f7', 'campanha-adventure-sports-fair-2013': '64deae264b5dc28b318046c6',
 'roy-rudnick-e-michelle-weiss-russia': '64deae264b5dc28b318046b9', 'roy-rudnick-e-michelle-weiss-afeganistao': '64deae264b5dc28b318046dc',
 'mike-oshea-explorador-polar': '64deae264b5dc28b318046e0', 'monte-aconcagua-aereo': '64deae264b5dc28b318046ce',
 'alberto-andrich-a-beleza-oculta-da-natureza': '64deae264b5dc28b318047e2', 'alexandre-socci-caiaques-no-artico': '64deae264b5dc28b318046ca',
 'ruver-bandeira-abismo-anhumas': '64f3a28e3a3dc9a344d9e389',
 'alberto-andrich-santorini': None,  # id não está no repositório: ver LEIA.md
 'alexandre-socci-svalbard': '64deae264b5dc28b3180470f', 'arthur-simoes-pedal-pelo-mundo': '64deae264b5dc28b318046c8',
 'arthur-simoes-pedal-pelo-mundo-ii': '64deae264b5dc28b318046ba', 'jalapao': '64deae264b5dc28b318046bf',
 'roy-rudnick-e-michelle-weiss-manguistau': '64deae264b5dc28b318046cb', 'valter-patrial': '64deae264b5dc28b318047d6',
 'valter-patrial-onca-pintada': '64deae264b5dc28b318046f8', 'valter-patrial-patagonia': '64deae264b5dc28b318046e6'}
LINGUAS = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
CAMPOS = ('descricao-rte', 'descricao-html')

COLADAS = {
 'salar-de-uyuni': [('expedição', 'Travessias'), ('capturar', 'as nuances'), ('tem', 'a oferecer'),
  # estas só estão coladas em descricao-rte, que é o texto da página
  ('Considero estas', 'fotos'), ('beleza', 'surreal'), ('As', 'fotografias retratam'), ('branco puro da', 'superfície'),
  ('Cada', 'foto é um convite'), ('maravilhas naturais', 'deste'), ('cantos mais', 'remotos'), ('rachaduras', 'do sal'), ('Esse lugar', 'me remete'),
  ('brincar com a', 'imaginação'), ('reverência', 'pela Terra'), ('Esta galeria', 'me inspira'), ('que a', 'natureza oferece'), ('e dos', 'aventureiros'),
  ('simples registro', 'visual'), ('todos nós a', 'importância')],
 'campanha-adventure-sports-fair-2013': [('Adventure', 'Sports')],
 'mike-oshea-explorador-polar': [('Mike', "O'Shea")],
 'monte-aconcagua-aereo': [('ajustar', 'a câmera'), ('testemunhar', 'a majestade')],
 'alberto-andrich-a-beleza-oculta-da-natureza': [('testemunhar', 'a beleza'), ('estruturas, o', 'que nos permite')],
 'alexandre-socci-caiaques-no-artico': [('Fotografia', 'Extrema'), ('homem e', 'o meio ambiente')],
 'ruver-bandeira-abismo-anhumas': [('cerca de', '18 graus')],
 'valter-patrial-patagonia': [('da', 'Patagônia')],
}
_PEDAL = [
 ('aventura são raras, as poucas', 'aventura são raras; as poucas'),
 ('vivia e conforme a viagem acontecia se tornou', 'vivia e, conforme a viagem acontecia, se tornou'),
 ('entre eu e o mundo', 'entre mim e o mundo'),
 ('Eu que saí do Brasil com poucas noções de fotografia e aos poucos, durante', 'Saí do Brasil com poucas noções de fotografia e, aos poucos, durante'),
 ('mundo e de poder vivenciar', 'mundo, e poder vivenciar'),
 ('Pedalando eu viajava', 'Pedalando, eu viajava'),
 ('Com a bicicleta ficava', 'Com a bicicleta, ficava'),
 ('por dia, assim geralmente levava', 'por dia; assim, geralmente levava'),
]
TROCAS = {
 ('salar-de-uyuni', 'pt'): [
  ('Acredito que conseguiu¦transmitir', 'Acredito que consegui transmitir'),
  ('Me esforcei para', 'Esforcei-me para')],
 ('campanha-adventure-sports-fair-2013', 'pt'): [
  ('inspirar a todos a explorar novos desafios e viverem experiências', 'inspirar todos a explorar novos desafios e viver experiências')],
 ('roy-rudnick-e-michelle-weiss-russia', 'pt'): [
  ('sendo uma em cada continente', 'sendo um em cada continente'),
  ('do quão ao Norte encontra-se essa linha, se transferida ao Sul cobre grande parte da Antártica e nós', 'de quão ao norte se encontra essa linha, se transferida ao sul ela cobre grande parte da Antártica, e nós'),
  ('pois para alcança-la não haviam estradas', 'pois, para alcançá-la, não havia estradas'),
  ('de até (menos) -55°C', 'de até -55 °C'),
  ('A investida ao Norte iniciou quando', 'A investida ao norte começou quando'),
  ('em 13 dias e desse total, 900', 'em 13 dias e, desse total, 900'),
  ('chegamos no povoado', 'chegamos ao povoado')],
 ('roy-rudnick-e-michelle-weiss-afeganistao', 'pt'): [
  ('nossas cabeças sentido Norte', 'nossas cabeças no sentido norte'),
  ('pessoas e, se mesmo em meio a instabilidade, haveria uma vida descente', 'pessoas e se, mesmo em meio à instabilidade, haveria uma vida decente'),
  ('E no momento que entramos no Afeganistão, imergimos', 'E, no momento em que entramos no Afeganistão, imergimos')],
 ('mike-oshea-explorador-polar', 'pt'): [
  ('extensões congeladas, essas imagens nos revelam', 'extensões congeladas, e essas imagens nos revelam'),
  ('necessidade urgente de preservá-las', 'necessidade urgente de preservá-la'),
  ('perceba o quão surpreendente e frágeis podem esses ambientes', 'perceba quão surpreendentes e frágeis podem ser esses ambientes')],
 ('monte-aconcagua-aereo', 'pt'): [
  ('-20ºC', '-20 °C'),
  ('instante mágico, onde a tensão', 'instante mágico, em que a tensão')],
 ('monte-aconcagua-aereo', 'en'): [('-20ºC', '-20°C')],
 ('monte-aconcagua-aereo', 'es'): [('-20 ºC', '-20 °C'), ('la belleza intachable', 'la belleza impecable')],
 ('alberto-andrich-a-beleza-oculta-da-natureza', 'pt'): [
  ('de suas espécies mesmo quando', 'de suas espécies, mesmo quando'),
  ('diversidade e singularidade encontrada em', 'diversidade e singularidade encontradas em')],
 ('alexandre-socci-caiaques-no-artico', 'pt'): [
  ('Alexandre Socci que clicou', 'Alexandre Socci, que clicou'),
  ('Pedro Oliva –¦essa jornada', 'Pedro Oliva –, essa jornada'),
  ('nessas latitudes extremas realizando saltos de cachoeiras', 'nessas latitudes extremas, com saltos de cachoeiras')],
 ('alexandre-socci-caiaques-no-artico', 'en'): [('who shot the fearless team', 'who photographed the fearless team')],
 ('ruver-bandeira-abismo-anhumas', 'pt'): [
  ('situado no centro-Oeste do Brasil abriga', 'situado no Centro-Oeste do Brasil, abriga'),
  ('Campo Grande localizada', 'Campo Grande, localizada'),
  ('Sobre sua economia as principais', 'Sobre sua economia, as principais'),
  ('turismo sustentável que vem anualmente atraindo', 'turismo sustentável, que vem anualmente atraindo'),
  ('Abismo Anhumas situado a 23 km do centro de Bonito e que somente foi descoberto na década de 1970 após um incêndio', 'Abismo Anhumas, situado a 23 km do centro de Bonito e que somente foi descoberto na década de 1970, após um incêndio'),
  ('fazenda Anhumas onde se encontra o mesmo', 'fazenda Anhumas, onde ele fica'),
  ('Após o incêndio percebeu-se que havia um buraco e quando foram investigar mais a fundo descobriram', 'Após o incêndio, percebeu-se que havia um buraco e, quando foram investigar mais a fundo, descobriram'),
  ('magnifica caverna cujo', 'magnífica caverna, cujo'),
  ('nem se imaginava do poder turístico', 'nem se imaginava o poder turístico'),
  ('chegar ao lago é necessário', 'chegar ao lago, é necessário'),
  ('realmente incrível quando, na medida que você vai descendo, vai vendo', 'realmente incrível: à medida que você vai descendo, vai vendo'),
  ('O salão fica melhor iluminado', 'O salão fica mais bem iluminado'),
  ('18 metros onde podemos', '18 metros, onde podemos'),
  ('Para concluir podemos', 'Para concluir, podemos')],
 ('ruver-bandeira-abismo-anhumas', 'fr'): [
  ('La salle n’est le mieux éclairée naturellement qu’entre décembre et début février.', 'C’est seulement entre décembre et début février que la salle est le mieux éclairée naturellement.')],
 ('alberto-andrich-santorini', 'pt'): [('esculpidas pela natureza e história', 'esculpidas pela natureza e pela história')],
 ('arthur-simoes-pedal-pelo-mundo', 'pt'): _PEDAL,
 ('arthur-simoes-pedal-pelo-mundo-ii', 'pt'): _PEDAL,
 ('jalapao', 'pt'): [
  ('simples registros, elas contam', 'simples registros: elas contam'),
  ('exuberante e inspirá-los a cuidar e respeitar nosso precioso planeta', 'exuberante e de inspirá-los a cuidar do nosso precioso planeta e respeitá-lo'),
  ('espero que elas inspirem outros', 'espero que ela inspire outros')],
 ('roy-rudnick-e-michelle-weiss-manguistau', 'pt'): [
  ('de longas datas', 'de longa data'),
  ('as duas paginas', 'as duas páginas'),
  ('Enquanto eu folhava', 'Enquanto eu folheava'),
  ('uma paixão se aflorava', 'uma paixão aflorava'),
  ('Ok Roy, mas', 'Ok, Roy, mas'),
  ('De volta em São Bento', 'De volta a São Bento'),
  ('a única forma dela ver', 'a única forma de ela ver'),
  ('pela internet, mas para minha infelicidade, o livro', 'pela internet, mas, para minha infelicidade, o livro'),
  ('uma fatura de 100% do seu valor de imposto; livro é isento', 'uma fatura de imposto de 100% do seu valor, embora livro seja isento'),
  ('Achei injusto e devolvi o pacote e solicitei', 'Achei injusto, devolvi o pacote e solicitei'),
  ('um vale livro', 'um vale-livro'),
  ('assistíamos um programa', 'assistíamos a um programa'),
  ('a reportagem de um brasileiro', 'uma reportagem sobre um brasileiro'),
  ('a prova de que se realmente queremos algo', 'a prova de que, se realmente queremos algo'),
  ('do Cazaquistão - o Mangistau -, no', 'do Cazaquistão, o Mangistau, no')],
 ('roy-rudnick-e-michelle-weiss-manguistau', 'en'): [('when I met Michelle', 'when I saw Michelle')],
 ('roy-rudnick-e-michelle-weiss-manguistau', 'fr'): [('En le feuilletant, une passion naissait', 'Pendant que je le feuilletais, une passion naissait')],
 ('valter-patrial-onca-pintada', 'pt'): [
  ('onça pintada, capturadas pelo', 'onça-pintada, registrada pelo'),
  ('Preparem-se para serem cativados e maravilhados', 'Prepare-se para ser cativado e maravilhado'),
  ('onça pintada', 'onça-pintada', 4),
  ('Pantanal Matogrossense', 'Pantanal Mato-Grossense', 2)],
 ('valter-patrial-patagonia', 'pt'): [
  ('Sejam transportados para', 'Deixe-se transportar para'),
  ('mudanças climáticas rápidas', 'mudanças de tempo rápidas')],
}

# (slug, língua, campo): acertos de um campo só, para os dois campos dizerem o mesmo
SO_CAMPO = {
 ('salar-de-uyuni', 'pt', 'descricao-rte'): [('Essa¦coleção de fotografias', 'Essa coleção de fotografias')],
 ('salar-de-uyuni', 'pt', 'descricao-html'): [('Esse ensaio fotográfico sobre o Salar', 'Essa coleção de fotografias do Salar')],
 ('alberto-andrich-santorini', 'pt', 'descricao-html'): [('cartão-postal.¦Essa coleção', 'cartão-postal. Pequenas vilas de pescadores, como Ammoudi, preservam o charme autêntico de Santorini, com suas tavernas à beira-mar, barcos coloridos e a serenidade das águas cristalinas do Egeu. Essa coleção')],
 ('arthur-simoes-pedal-pelo-mundo', 'fr', 'descricao-html'): [('¦Voir la galerie de photos « Le tour du monde à vélo II »', '')],
 ('arthur-simoes-pedal-pelo-mundo-ii', 'fr', 'descricao-html'): [('¦Voir la galerie de photos « Le tour du monde à vélo I »', '')],
}
