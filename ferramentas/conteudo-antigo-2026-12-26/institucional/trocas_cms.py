"""Correções do Histórico A e dos autores (26/12/2026). Dados puros, usados por monta_cms.py.
TROCAS[(item, língua)][campo] = [(antes, depois)] ou (antes, depois, n vezes). Campo com '|' vale para os dois.
"Frase colada" depois do ponto (só em português) não está aqui: monta_cms.py resolve sozinho."""
COL_HIST, COL_AUT = '64deae254b5dc28b31804211', '64deae254b5dc28b318043d1'
LINGUAS = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
HIST = {
 'diretoria-da-world-adventure-society-assina-ata-constitutiva': '64deae264b5dc28b31804541',
 'edital-de-convocacao': '64deae264b5dc28b318047df',
 'lancamento-oficial-da-world-adventure-society-momento-memoravel': '64deae264b5dc28b318046cf',
 'mike-o-shea-embaixador-da-aventura-e-defensor-das-comunidades-dos-himalaias': '64deae264b5dc28b31804702',
 'prevencao-de-acidentes-em-aventuras-especialistas-se-reunem-para-dialogo-importante-na-world-adventure-society': '64deae264b5dc28b318046de',
 'sete-cumes-embaixador-da-was-na-india-busca-apoio-para-projeto': '64deae264b5dc28b31804745',
 'treinamento-was-no-nepal-embaixadores-was-de-nepal-e-singapura-colaboram-na-educacao-ambiental-para-criancas-e-jovens': '64deae264b5dc28b31804784',
 'was-completa-sua-primeira-expedicao-oficial-travessias-extremas-salar-de-uyuni': '64deae264b5dc28b318047ac',
 'was-inicia-filmagens-de-documentario-sobre-baleias-jubarte': '64deae264b5dc28b318047e4'}
DIR, EDI, LAN, MIK, PRE, SET, NEP, UYU, BAL = HIST
AUTORES = ('alvanir-jornada-oliveira', 'pedro-hauck', 'tatiana-zanardi', 'valter-patrial', 'varios-fotografos')
P, H, PH = 'texto-principal', 'texto-html', 'texto-principal|texto-html'

TROCAS = {
 (DIR, 'pt'): {PH: [
  ('esportes de aventura e da exploração foi marcado', 'esportes de aventura e da exploração, foi marcado'),
  ('antropologia e outros em nível mundial', 'antropologia e outros, em nível mundial'),
  ('Exploradores profissionais', 'exploradores profissionais'),
  ('com objetivo de gerar conteúdo técnico, cientifico, histórico', 'com o objetivo de gerar conteúdo técnico, científico, histórico')]},
 (LAN, 'pt'): {'subtitulo': [('Momento Memorável', 'Momento memorável')], PH: [
  ('realiza atividade de aventuras na natureza desenvolve um respeito e sentido de proteção', 'realiza atividades de aventura na natureza desenvolve um respeito e um sentido de proteção'),
  ('nas áreas científica, de sustentabilidade, turismo, esportes, e outros desenvolvendo produtos', 'nas áreas científica, de sustentabilidade, de turismo, de esportes e outras, desenvolvendo produtos')],
  H: [('da aventura."Nossa', 'da aventura. "Nossa'), ('homem-natureza."Temos', 'homem-natureza. "Temos')]},
 (MIK, 'pt'): {
  'name': [('defensor das comunidades dos Himalaias', 'defensor das comunidades do Himalaia')],
  'subtitulo': [('Embaixador da Aventura e Defensor das Comunidades dos Himalaias', 'Embaixador da aventura e defensor das comunidades do Himalaia')],
  P: [('casca grossa', 'casca-grossa'), ('bem estar', 'bem-estar')],
  PH: [
  ('do Nepal que guiou muitas expedições pelos Himalayas, quando pode sentir por ele mesmo e entender', 'do Nepal, que guiou muitas expedições pelo Himalaia, quando pôde sentir por si mesmo e entender'),
  ('por conta própria e o projeto é grandemente agradecido pela iniciativa', 'por conta própria, e o projeto é muito grato pela iniciativa'),
  ('na Irlanda e é embaixador', 'na Irlanda, e é embaixador'),
  (' em conjunto com Clare O’Leary que tem o objetivo de atravessar todas as maiores superfícies geladas da terra', ', em conjunto com Clare O’Leary: o objetivo é atravessar todas as maiores superfícies geladas da Terra'),
  ('norte da Patagonia, o lago baikal', 'norte da Patagônia, o lago Baikal')]},
 (PRE, 'pt'): {
  'subtitulo': [('Especialistas se Reúnem para Diálogo Importante na', 'Especialistas se reúnem para diálogo importante na')],
  P: [('Força Aérea Brasileira - todos detentores', 'Força Aérea Brasileira, todos detentores'),
   ('cobertura mediática', 'cobertura midiática'), ('O consenso unânime, enfatizado', 'O consenso, enfatizado')],
  H: [('do Corpo de Bombeiros de MG e Coronel Leite', 'do Corpo de Bombeiros de MG, e Coronel Leite'),
   ('interessadas nesse assunto que ganhou', 'interessadas nesse assunto, que ganhou'),
   ('foi a afirmativa unânime de todos que o mais importante é planejar para previnir', 'foi a afirmativa unânime de que o mais importante é planejar para prevenir'),
   ('A capacitação e treinamento (atividade ministrada pelos profissionais que formaram a mesa) é o caminho mais certo', 'A capacitação e o treinamento (atividades ministradas pelos profissionais que formaram a mesa) são o caminho mais certo'),
   ('pré hospitalar', 'pré-hospitalar'), ('de qualidade” afirmou', 'de qualidade”, afirmou'),
   ('oferece um cursos de sobrevivência através de seu site', 'oferece cursos de sobrevivência através de seu site'),
   ('ATAC Treinamentos :http', 'ATAC Treinamentos: http')]},
 (NEP, 'pt'): {
  'name': [('Embaixadores WAS de Nepal e Singapura', 'embaixadores WAS do Nepal e de Singapura')],
  'subtitulo': [('Embaixadores WAS de Nepal e Singapura', 'Embaixadores WAS do Nepal e de Singapura')],
  P: [('Kathmandu, Nepal', 'Katmandu, Nepal'),
   ('e um de Cingapura uniram', 'e um de Singapura uniram'),
   ('princípios fundamentais de Leave No Trace', 'princípios fundamentais do Leave No Trace'),
   ('Sunil Chandra Sharma do Nepal, juntamente com Jia Jian Koh de Singapura, planejaram', 'Sunil Chandra Sharma, do Nepal, juntamente com Jia Jian Koh, de Singapura, planejaram'),
   ('para alunos dos sétimo e oitavo anos', 'para alunos do sétimo e do oitavo ano'),
   ('hinos nacionais de Nepal e Singapura', 'hinos nacionais do Nepal e de Singapura'),
   ('ativamente no assunto impressionou os embaixadores', 'ativamente no assunto impressionaram os embaixadores'),
   ('uma demonstração positiva do impacto e imagem positiva', 'uma demonstração do impacto e da imagem positiva'),
   ('embaixadores do Nepal e Cingapura', 'embaixadores do Nepal e de Singapura')],
  H: [('Kathmandu, Nepal', 'Katmandu, Nepal'), ('e um de Cingapura planejaram', 'e um de Singapura planejaram'),
   ('Escola Secundária Sudesha localizada em', 'Escola Secundária Sudesha, localizada em'),
   ('alunos do sétimo e oitavo anos', 'alunos do sétimo e do oitavo ano'),
   ('Ambas as Sessões', 'Ambas as sessões'), ('Os Embaixadores tiveram', 'Os embaixadores tiveram'),
   ('hinos nacionais de Nepal e Singapura antes iniciar', 'hinos nacionais do Nepal e de Singapura antes de iniciar')]},
 (UYU, 'pt'): {'subtitulo': [('pelo Majestoso Salar', 'pelo majestoso Salar')],
  PH: [('tal adversidade.", enquanto', 'tal adversidade", enquanto')]},
 (BAL, 'pt'): {
  'name': [('baleias jubarte', 'baleias-jubarte')],
  'nome-curto-bem-curto': [('Baleias Jubarte', 'Baleias-Jubarte')],
  PH: [
  ('baleias jubarte', 'baleias-jubarte', 3), ('baleia jubarte', 'baleia-jubarte'),
  ('trabalhar com baleias, e hoje realiza', 'trabalhar com baleias e hoje realiza'),
  ('do ciclone bomba que dificultou nossos trabalhos em Ilhabela e o fechamento', 'do ciclone bomba, que dificultou nossos trabalhos em Ilhabela, e o fechamento'),
  ('golfinhos pintados do Atlântico', 'golfinhos-pintados-do-atlântico')]},
 (MIK, 'es'): {PH: [('Guió muchas expediciones', 'Guio muchas expediciones'), ('Conozca su', 'Conoce su'), ('Haga clic aquí', 'Haz clic aquí')]},
 (PRE, 'en'): {PH: [('The unanimous consensus, stressed', 'The consensus, stressed')]},
 (PRE, 'es'): {PH: [('El consenso unánime, subrayado', 'El consenso, subrayado')]},
 (BAL, 'es'): {PH: [('se estrene antes de 2025', 'se estrene a más tardar en 2025')]},
 ('alvanir-jornada-oliveira', 'pt'): {'sobre-o-autor': [('Jornada Submarina tendo, formado mais de 3500 novos', 'Jornada Submarina, tendo formado mais de 3.500 novos')]},
 ('pedro-hauck', 'pt'): {'sobre-o-autor': [('Em 2002 , fundou', 'Em 2002, fundou'), ('em geografia física, montanhista desde 1998', 'em geografia física e montanhista desde 1998')]},
 ('tatiana-zanardi', 'pt'): {'sobre-o-autor': [('documentar as ilhas a vida marinha', 'documentar as ilhas e a vida marinha'), ('num catamaran', 'num catamarã')]},
 ('valter-patrial', 'pt'): {'sobre-o-autor': [('Valter Patrial, é fotógrafo', 'Valter Patrial é fotógrafo'), ('onça pintada', 'onça-pintada')]},
 ('varios-fotografos', 'en'): {'name': [('Vários fotógrafos', 'Various photographers')]},
 ('varios-fotografos', 'es'): {'name': [('Vários fotógrafos', 'Varios fotógrafos')], 'sobre-o-autor': [('Por favor, verifique los', 'Por favor, verifica los')]},
}

# PROPOSTA PARA O DONO: Sete Cumes sem o pedido de contribuição. Nunca entra na fila principal, nem a trava.
# O subtítulo ficou de fora: o de 26/12 já conta a história no passado.
PROPOSTA = {
 'pt': {
  'name': [('Embaixador da WAS na Índia busca apoio para projeto', 'o projeto do embaixador da WAS na Índia')],
  'tags': [('#ApoieAExploração ', ''), ('#SuporteMadhusudan ', '')],
  P: [('Agora pretende fazer os outros cumes mais altos de cada continente.', 'Na época, pretendia escalar também os pontos mais altos dos outros continentes.')],
  PH: [
  ('É com grande orgulho que apresentamos a você o projeto audacioso do nosso estimado embaixador na Índia, Madhusudan Patidar.', 'Em 2017, foi com grande orgulho que apresentamos o projeto audacioso do nosso estimado embaixador na Índia, Madhusudan Patidar.'),
  ('Patidar iniciou uma campanha de financiamento coletivo na plataforma Crowdera. Com sua contribuição, você terá a oportunidade de fazer parte deste incrível projeto, apoiando Madhusudan em sua busca para conquistar os picos mais desafiadores do mundo.', 'Patidar iniciou naquele ano uma campanha de financiamento coletivo na plataforma Crowdera, já encerrada.'),
  ('Este ano, Madhusudan já alcançou o cume', 'Naquele ano, Madhusudan já havia alcançado o cume'),
  ('Ao apoiar Madhusudan, você não apenas contribui para um feito histórico na exploração de montanhas, mas também ajuda a reforçar a missão da WAS de encorajar a exploração e celebração de nosso mundo. Convidamos você a se juntar a nós e Madhusudan nesta jornada emocionante e única. Faça uma contribuição e seja parte desta aventura extraordinária!', 'Com o projeto, Madhusudan buscava um feito histórico na exploração de montanhas e reforçava a missão da WAS de encorajar a exploração e a celebração do nosso mundo.')]},
 'en': {
  'name': [('WAS ambassador in India seeks support for his project', 'the project of the WAS ambassador in India')],
  'tags': [('#SupportExploration ', ''), ('#SupportMadhusudan ', '')],
  P: [('He now plans to climb the highest peaks on every other continent.', 'At the time, he also planned to climb the highest peaks on every other continent.')],
  PH: [
  ('We are very proud to present the bold project', 'In 2017 we were very proud to present the bold project'),
  ('Patidar has launched a crowdfunding campaign on the Crowdera platform. With your contribution, you can be part of this incredible project, supporting Madhusudan in his quest to conquer the world\'s most challenging peaks.', 'Patidar launched a crowdfunding campaign that year on the Crowdera platform, now closed.'),
  ('has taken on the monumental mission', 'took on the monumental mission'),
  ('This year Madhusudan has already reached the summit', 'That year Madhusudan had already reached the summit'),
  ('By supporting Madhusudan, you not only contribute to a historic feat of mountain exploration but also help strengthen the WAS mission of encouraging the exploration and celebration of our world. We invite you to join us and Madhusudan on this exciting, one-of-a-kind journey. Make a contribution and be part of this extraordinary adventure!', 'With the project, Madhusudan was pursuing a historic feat of mountain exploration and strengthening the WAS mission of encouraging the exploration and celebration of our world.')]},
 'es': {
  'name': [('el embajador de la WAS en la India busca apoyo para su proyecto', 'el proyecto del embajador de la WAS en la India')],
  'tags': [('#ApoyaLaExploración ', ''), ('#ApoyoAMadhusudan ', '')],
  P: [('Ahora quiere subir las cumbres más altas de los demás continentes.', 'En aquel momento, quería subir también las cumbres más altas de los demás continentes.')],
  PH: [
  ('Con gran orgullo le presentamos el audaz proyecto', 'En 2017 presentamos con gran orgullo el audaz proyecto'),
  ('Patidar lanzó una campaña de financiamiento colectivo en la plataforma Crowdera. Con su aporte, usted podrá ser parte de este increíble proyecto y apoyar a Madhusudan en su búsqueda por conquistar las cumbres más desafiantes del mundo.', 'Patidar lanzó ese año una campaña de financiamiento colectivo en la plataforma Crowdera, ya cerrada.'),
  ('Este año Madhusudan ya alcanzó la cumbre del Everest, lo que consolida', 'Ese año Madhusudan ya había alcanzado la cumbre del Everest, lo que consolidó'),
  ('Al apoyar a Madhusudan, usted no solo contribuye a una hazaña histórica de la exploración de montaña, sino que también ayuda a reforzar la misión de la WAS de fomentar la exploración y la celebración de nuestro mundo. Lo invitamos a acompañarnos a nosotros y a Madhusudan en este viaje emocionante y único. ¡Haga su aporte y sea parte de esta aventura extraordinaria!', 'Con el proyecto, Madhusudan buscaba una hazaña histórica de la exploración de montaña y reforzaba la misión de la WAS de fomentar la exploración y la celebración de nuestro mundo.')]},
 'fr': {
  'name': [('l’ambassadeur de la WAS en Inde cherche des soutiens pour son projet', 'le projet de l’ambassadeur de la WAS en Inde')],
  'tags': [('#SoutenezLExploration ', ''), ('#SoutienMadhusudan ', '')],
  P: [('Il veut maintenant atteindre les autres plus hauts sommets de chaque continent.', 'À l’époque, il voulait aussi atteindre les plus hauts sommets des autres continents.')],
  PH: [
  ('C’est avec une grande fierté que nous vous présentons le projet audacieux', 'En 2017, c’est avec une grande fierté que nous avons présenté le projet audacieux'),
  ('Patidar a lancé une campagne de financement participatif sur la plateforme Crowdera. Grâce à votre contribution, vous pourrez prendre part à ce projet incroyable et soutenir Madhusudan dans sa quête des sommets les plus exigeants du monde.', 'Patidar a lancé cette année-là une campagne de financement participatif sur la plateforme Crowdera, aujourd’hui terminée.'),
  ('Cette année, Madhusudan a déjà atteint le sommet de l’Everest, ce qui confirme', 'Cette année-là, Madhusudan avait déjà atteint le sommet de l’Everest, ce qui confirmait'),
  ('En soutenant Madhusudan, vous contribuez non seulement à un exploit historique de l’exploration en montagne, mais vous aidez aussi à renforcer la mission de la WAS : encourager l’exploration et célébrer notre monde. Nous vous invitons à vous joindre à nous et à Madhusudan dans ce voyage passionnant et unique. Faites une contribution et prenez part à cette aventure extraordinaire !', 'Avec ce projet, Madhusudan visait un exploit historique de l’exploration en montagne et renforçait la mission de la WAS : encourager l’exploration et célébrer notre monde.')]},
}
