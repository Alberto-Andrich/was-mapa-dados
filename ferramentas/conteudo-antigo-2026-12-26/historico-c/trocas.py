"""Trocas do lote 10, Histórico C (26/12/2026). Cada mudança: (motivo, {língua: [(campo, antes, depois), ...]}).
Campo com '|' vale para os dois. P e H são os dois corpos: texto-principal (a página) e texto-html (o resumo da lista)."""
P, H, PH, N, S = 'texto-principal', 'texto-html', 'texto-principal|texto-html', 'name', 'subtitulo'
IDS = {
 'aventuras-pelo-mundo-was-realiza-exposicao-fotografica-no-metro-sp': '64deae264b5dc28b318047c3',
 'cacada-as-luzes-do-norte-a-jornada-de-marco-brotto-e-al-andrich-pelo-artico-inexplorado': '64deae264b5dc28b31804552',
 'crescimento-e-expansao-a-participacao-da-was-no-sport-expo-show-em-curitiba': '64deae264b5dc28b3180454e',
 'parceria-pelo-planeta-was-apoia-instituto-route-brasil-em-evento-de-limpeza-de-praia': '64deae264b5dc28b318047ea',
 'was-apoia-campeonato-nacional-de-boulde-na-india': '64deae264b5dc28b31804551',
 'was-inova-com-lives-inspiradoras-conectando-e-promovendo-a-aventura-responsavel': '64deae264b5dc28b318047ec',
 'was-marca-presenca-no-padi-dive-festival-2016': '64deae264b5dc28b31804704',
 'world-adventure-society-apoia-acao-de-remocao-de-lixo-do-monte-roraima': '64deae264b5dc28b318047ba'}
MET, CAC, CRE, PAR, BOU, LIV, PAD, ROR = IDS
MAI = 'Maiúsculas no meio da frase, só no português'
T = {}
T[MET] = [
(MAI + '; e o travessão do título vira dois-pontos, como nas outras línguas', {'pt': [
 (N, 'Aventuras pelo mundo – WAS realiza', 'Aventuras pelo mundo: WAS realiza'),
 (S, 'WAS Realiza Exposição Fotográfica no', 'WAS realiza exposição fotográfica no')]}),
('A legenda diz nove fotógrafos e o texto, dez. O próprio texto dá dez nomes, contando os dois do casal', {
 'pt': [(PH, 'pelas lentes de nove talentosos fotógrafos', 'pelas lentes de dez talentosos fotógrafos')],
 'fr': [(P, 'de neuf photographes talentueux', 'de dix photographes talentueux')]}),
('A mostra já acabou: a legenda vai para o passado e sai o convite', {
 'pt': [(PH, 'Aventuras Pelo Mundo é uma imersão visual', 'Aventuras Pelo Mundo foi uma imersão visual'),
        (PH, 'Uma mostra única que celebra a incrível', 'Uma mostra única que celebrou a incrível'),
        (PH, 'com o apoio de Instituto 77 e Go Produções. Venha e deixe-se inspirar!', 'com o apoio do Instituto 77 e da Go Produções.')],
 'fr': [(P, 'Une exposition unique qui célèbre l’incroyable', 'Une exposition unique qui a célébré l’incroyable'),
        (P, 'de l’Instituto 77 et de Go Produções. Venez vous laisser inspirer !', 'de l’Instituto 77 et de Go Produções.')]}),
('Vírgula entre sujeito e verbo, e verbo que não introduz fala', {'pt': [(PH, 'Fred Furtado, expressou:', 'Fred Furtado declarou:')]}),
('Concordância com "o casal" e repetição de "expedições"', {'pt': [
 (PH, 'Robert Ager, famosos por suas expedições ao redor do mundo, contribuíram com imagens de suas incríveis expedições', 'Robert Ager, famoso por suas expedições ao redor do mundo, contribuiu com imagens de suas incríveis viagens')]}),
('Vírgulas e maiúsculas; "da linha"', {'pt': [
 (PH, 'o caçador de Aurora Boreal, por sua vez proporcionou', 'o caçador de aurora boreal, por sua vez, proporcionou'),
 (PH, 'papéis especiais de linha Infinity', 'papéis especiais da linha Infinity')]}),
('Aspas coladas na frase errada, só no resumo da lista', {'pt': [(H, 'visitante da exposição. "As lentes', 'visitante da exposição." As lentes')]}),
]
T[CAC] = [
(MAI, {'pt': [(S, 'A Jornada de Marco Brotto e Alberto Andrich pelo Ártico Inexplorado', 'A jornada de Marco Brotto e Alberto Andrich pelo Ártico inexplorado')]}),
('A página é de maio de 2017 e falava do documentário como futuro. Vai para o passado, sem dizer se o filme saiu; "uma empolgante novo"', {
 'pt': [(PH, 'estão colaborando em uma empolgante novo documentário', 'colaboraram, em 2017, em um empolgante novo documentário'),
        (PH, 'em estado bruto, levará os espectadores a', 'em estado bruto, propunha levar os espectadores a'),
        (PH, 'O registro promete proporcionar', 'O registro prometia proporcionar')],
 'fr': [(PH, 'travaillent ensemble à un nouveau documentaire passionnant', 'ont travaillé ensemble, en 2017, à un nouveau documentaire passionnant'),
        (PH, 'ce projet emmènera les spectateurs', 'ce projet devait emmener les spectateurs'),
        (PH, 'Le film promet un regard', 'Le film promettait un regard')]}),
('Concordância; distância também em quilômetros, como já está no francês', {'pt': [
 (PH, 'das Luzes do Norte, também conhecida como a Aurora Boreal', 'das Luzes do Norte, também conhecidas como Aurora Boreal'),
 (PH, 'mais de 2.000 milhas na intempérie', 'mais de 2.000 milhas (cerca de 3.200 km) na intempérie'),
 (P, 'implacável de 2000 milhas', 'implacável de 2.000 milhas')]}),
('Grau Celsius e vírgula', {'pt': [(PH, 'despencando para -22ºC, e enfrentando', 'despencando para -22 °C e enfrentando')]}),
('Ponto antes da vírgula e "Nosso" com maiúscula', {'pt': [(PH, 'diante da natureza.", enquanto o Nosso presidente', 'diante da natureza", enquanto o nosso presidente')]}),
('Aspas dentro de aspas', {'fr': [(PH, 'la splendeur de la « chasse ». L’immensité', 'la splendeur de la “chasse”. L’immensité')]}),
]
T[CRE] = [
(MAI, {'pt': [(S, 'A Participação da WAS', 'A participação da WAS')]}),
('Vírgulas; "hospedou" um evento é inglês traduzido', {'pt': [
 (P, 'como podemos juntos, promover', 'como podemos, juntos, promover'), (P, 'hospedou o renomado evento', 'sediou o renomado evento')]}),
('"A WAS... a nossa participação": pessoa trocada na mesma frase', {'pt': [(PH, 'relembrar a nossa participação', 'relembrar a sua participação')]}),
('Os embaixadores entraram depois da feira de 2016: passado', {
 'pt': [(PH, 'Esses indivíduos trazem consigo', 'Eles trouxeram consigo'), (PH, 'que têm enriquecido nossa', 'que enriqueceram nossa')],
 'fr': [(PH, 'Ils apportent des compétences', 'Ils ont apporté des compétences')]}),
]
T[PAR] = [
(MAI, {'pt': [(S, 'em Evento de Limpeza de Praia', 'em evento de limpeza de praia')]}),
('Plural', {'pt': [(PH, 'coordenar os voluntário na seção', 'coordenar os voluntários na seção')]}),
('São duas praias', {'pt': [(P, 'na Praia da Barra e Recreio no Rio de Janeiro para mostrar', 'nas praias da Barra e do Recreio, no Rio de Janeiro, para mostrar')]}),
]
T[BOU] = [
(MAI, {'pt': [(S, 'Uma União de Esporte, Cultura e Preservação Ambiental', 'Uma união de esporte, cultura e preservação ambiental')]}),
('O lugar é Hanuwantiya, no distrito de Khandwa; o texto juntava os dois nomes', {
 'pt': [(PH, 'na ilha de Hanuvantiya Khandwa, um local famoso pela sua diversidade geográfica e terreno desafiador - perfeito para', 'na ilha de Hanuwantiya, no distrito de Khandwa, um local famoso pela diversidade geográfica e pelo terreno desafiador, perfeito para')],
 'fr': [(PH, 'sur l’île de Hanuvantiya,', 'sur l’île de Hanuwantiya,')]}),
('"Suportado" é inglês traduzido', {'pt': [(PH, 'Este evento foi suportado pela', 'Este evento teve o apoio da')]}),
('Frase truncada', {'pt': [(PH, 'O campeonato foi uma reunião competitiva de aproximadamente 140 atletas, inscritos de várias partes', 'O campeonato reuniu aproximadamente 140 atletas de várias partes')]}),
('Mesma pessoa com dois nomes: a assinatura diz Madhusudan e o texto, Deepak. Fica o nome inteiro, como no perfil dele no site', {
 'pt': [(PH, 'liderados por Deepak Patidar, o embaixador', 'liderados por Madhusudan Deepak Patidar, o embaixador')],
 'fr': [(PH, 'menés par Deepak Patidar, ambassadeur', 'menés par Madhusudan Deepak Patidar, ambassadeur')]}),
('Regência', {'pt': [(PH, 'estamos orgulhosos em ver', 'estamos orgulhosos de ver')]}),
]
T[LIV] = [
(MAI, {'pt': [(S, 'Conectando e Promovendo a Aventura Responsável', 'Conectando e promovendo a aventura responsável')]}),
('A primeira live foi em 13/5/2020, dois meses depois do começo da pandemia (11/3/2020), não "no início do lockdown"', {
 'pt': [(PH, 'no início do lockdown da pandemia de Covid-19', 'nos primeiros meses da pandemia de Covid-19')],
 'fr': [(P, 'au début du confinement de la pandémie de Covid-19', 'dans les premiers mois de la pandémie de Covid-19')]}),
('Fala do evento no passado (em português "continuamos" já serve para os dois tempos)', {
 'fr': [(P, 'nous continuons d’explorer, d’apprendre et de grandir', 'nous avons continué d’explorer, d’apprendre et de grandir')]}),
('Live já é virtual', {'pt': [(PH, 'uma série de lives virtuais, iniciativa essa que', 'uma série de lives, iniciativa que')],
 'fr': [(PH, 'une série de lives virtuels, une', 'une série de lives, une')]}),
('Vírgula', {'pt': [(PH, 'O presidente da WAS, Alberto Andrich comentou', 'O presidente da WAS, Alberto Andrich, comentou')]}),
]
T[PAD] = [
('Erro de digitação na legenda', {'pt': [(P, 'apersentam a WAS para público do mergulho', 'apresentam a WAS ao público do mergulho')]}),
('"Durante o vento"; e o festival não foi só em 9/10: correu junto com o São Paulo Boat Show, de 6 a 11/10/2016. Dia 9 foi a palestra. Entram o ano e a cidade', {
 'pt': [(PH, 'Ocorreu no dia 9 de outubro o PADI Dive Festival, evento no qual Alberto Andrich', 'No dia 9 de outubro de 2016, no PADI Dive Festival, em São Paulo, Alberto Andrich'),
        (PH, 'uma palestra conjunta durante o vento.', 'uma palestra conjunta.')],
 'en': [(PH, 'The PADI Dive Festival took place on October 9, and there Alberto Andrich', 'On October 9, 2016, at the PADI Dive Festival in São Paulo, Alberto Andrich')],
 'es': [(PH, 'El 9 de octubre se celebró el PADI Dive Festival, donde Alberto Andrich', 'El 9 de octubre de 2016, en el PADI Dive Festival, en São Paulo, Alberto Andrich')],
 'fr': [(PH, 'Le 9 octobre s’est tenu le PADI Dive Festival, où Alberto Andrich', 'Le 9 octobre 2016, au PADI Dive Festival, à São Paulo, Alberto Andrich')]}),
('"Reconhecido mundialmente" não tem fonte. A organização o anunciava como o maior da América Latina', {
 'pt': [(PH, 'é reconhecido mundialmente como um dos eventos mais prestigiados no campo do mergulho, atraindo a participação de entusiastas', 'era anunciado como o maior e mais completo evento de mergulho da América Latina e atraía entusiastas'),
        (PH, 'O festival, que abriga uma', 'O festival, que abrigava uma')],
 'en': [(PH, 'is recognized worldwide as one of the most prestigious events in diving, attracting enthusiasts', 'was billed as the largest and most complete diving event in Latin America, attracting enthusiasts'),
        (PH, 'The festival, which hosts a wide', 'The festival, which hosted a wide')],
 'es': [(PH, 'es reconocido en todo el mundo como uno de los eventos más prestigiosos del buceo y atrae a aficionados', 'se anunciaba como el mayor y más completo evento de buceo de América Latina y atraía a aficionados'),
        (PH, 'El festival, que ofrece una', 'El festival, que ofrecía una')],
 'fr': [(PH, 'est reconnu dans le monde entier comme l’un des événements les plus prestigieux de la plongée : il attire passionnés', 'était annoncé comme le plus grand et le plus complet événement de plongée d’Amérique latine : il attirait passionnés'),
        (PH, 'Le festival, qui propose une', 'Le festival, qui proposait une')]}),
('Vírgula', {'pt': [(PH, 'da WAS no dia 12 dentro da', 'da WAS, no dia 12, dentro da')]}),
('Uma missão e uma visão, como em inglês e espanhol', {
 'pt': [(PH, 'destacar as missões e visões da', 'destacar a missão e a visão da')],
 'fr': [(PH, 'présenter les missions et la vision', 'présenter la mission et la vision')]}),
('O site trata o leitor por "tú"', {'es': [(PH, 'Lo invitamos a seguir', 'Te invitamos a seguir')]}),
]
T[ROR] = [
(MAI, {'pt': [(S, 'Unem Forças para Preservar', 'unem forças para preservar')]}),
('A ação foi em junho de 2018 (data da página): "tem o privilégio" e "recentemente" vão para o passado', {
 'pt': [(PH, 'tem o privilégio de ajudar', 'teve o privilégio de ajudar'), (PH, 'Recentemente, a WAS empreendeu, junto da', 'Em 2018, a WAS empreendeu, junto com a')],
 'fr': [(PH, 'a le privilège d’aider', 'a eu le privilège d’aider'), (PH, 'Récemment, avec la', 'En 2018, avec la')]}),
('Parceria com a Força Aérea escrita como se valesse hoje; frase sem sujeito em português', {
 'pt': [(PH, 'atribui à WAS a possibilidade de beneficiar locais e comunidades remotas que de outra forma não seria possível', 'deu à WAS a possibilidade de beneficiar locais e comunidades remotas, o que de outra forma não teria sido possível')],
 'fr': [(PH, 'permet à la WAS d’aider des lieux et des communautés isolés qu’il serait impossible', 'a permis à la WAS d’aider des lieux et des communautés isolés qu’il aurait été impossible')]}),
('Paraitepui é a partida da caminhada, não de "todas" as expedições: pelo Brasil e pela Guiana sobem escaladores', {
 'pt': [(PH, 'ponto de partida para todas as expedições ao Monte', 'ponto de partida para as expedições a pé ao Monte')],
 'fr': [(PH, 'point de départ de toutes les expéditions au mont', 'point de départ des expéditions à pied au mont')]}),
('Legenda: erro de digitação e passado', {
 'pt': [(P, 'World Adventure Society apoia ação de remoção de resíduos sólidos no monte Roraima. Decathlon fornece 40 barracas para abrigar 100 volunátrios.', 'A World Adventure Society apoiou a ação de remoção de resíduos sólidos no Monte Roraima. A Decathlon forneceu 40 barracas para abrigar 100 voluntários.')],
 'fr': [(P, 'La World Adventure Society soutient une action de retrait des déchets solides sur le mont Roraima. Decathlon fournit 40 tentes', 'La World Adventure Society a soutenu une action de retrait des déchets solides sur le mont Roraima. Decathlon a fourni 40 tentes')]}),
('Nome do evento', {'pt': [(P, 'Advanture Sports Fair', 'Adventure Sports Fair')]}),
('Vírgula entre sujeito e verbo', {'pt': [
 (PH, 'uma equipe de 100 voluntários, dedicou-se', 'uma equipe de 100 voluntários dedicou-se'), (PH, 'Nossa parceira Decathlon, contribuiu', 'Nossa parceira Decathlon contribuiu')]}),
('Enumeração, sigla com travessão e maiúscula da região', {'pt': [
 (PH, 'seguiram para Brasília, Manaus e, finalmente, chegando a Boa Vista', 'seguiram para Brasília, Manaus e, finalmente, Boa Vista'),
 (PH, 'articulou com a FAB – Força Aérea Brasileira, a logística', 'articulou com a Força Aérea Brasileira (FAB) a logística'),
 (PH, 'na região sudeste do Brasil', 'na região Sudeste do Brasil')]}),
]

# Segunda leitura (26/12/2026): inglês e espanhol dos 6 itens que faltavam, lidos no texto do CMS, para dizerem o mesmo que o português.
IGUAL = 'Segunda leitura: inglês e espanhol passam a dizer o mesmo que o português corrigido'
T[MET].append((IGUAL, {
 'en': [(P, 'Aventuras Pelo Mundo is a visual immersion', 'Aventuras Pelo Mundo was a visual immersion'),
        (P, 'the lenses of nine talented photographers', 'the lenses of ten talented photographers'),
        (P, 'Instituto 77 and Go Produções. Come and be inspired!', 'Instituto 77 and Go Produções.')],
 'es': [(P, 'Aventuras Pelo Mundo es una inmersión visual', 'Aventuras Pelo Mundo fue una inmersión visual'),
        (P, 'Una muestra única que celebra el increíble', 'Una muestra única que celebró el increíble'),
        (P, 'las lentes de nueve talentosos fotógrafos', 'las lentes de diez talentosos fotógrafos'),
        (P, 'del Instituto 77 y Go Produções. ¡Venga e inspírese!', 'del Instituto 77 y Go Produções.')]}))
T[CAC].append((IGUAL, {
 'en': [(PH, 'are working together on an exciting new documentary', 'worked together in 2017 on an exciting new documentary'),
        (PH, 'the project will take viewers', 'the project set out to take viewers'),
        (PH, 'The footage promises an intimate look', 'The footage promised an intimate look'),
        (PH, 'more than 2,000 miles exposed', 'more than 2,000 miles (about 3,200 km) exposed'),
        (PH, 'plunging to -22ºC', 'plunging to -22 °C')],
 'es': [(PH, 'trabajan juntos en un emocionante nuevo documental', 'trabajaron juntos, en 2017, en un emocionante nuevo documental'),
        (PH, 'el proyecto llevará al público', 'el proyecto se proponía llevar al público'),
        (PH, 'El registro promete ofrecer', 'El registro prometía ofrecer'),
        (PH, 'más de 2.000 millas a la intemperie', 'más de 2.000 millas (unos 3.200 km) a la intemperie'),
        (PH, 'bajaban a -22 ºC', 'bajaban a -22 °C')]}))
T[CRE].append((IGUAL, {
 'en': [(PH, 'They bring a range of', 'They brought a range of'), (PH, 'passions that have enriched our', 'passions that enriched our')],
 'es': [(PH, 'Ellos aportan una variedad', 'Ellos aportaron una variedad'), (PH, 'pasiones que han enriquecido nuestra', 'pasiones que enriquecieron nuestra')]}))
T[BOU].append((IGUAL, {
 'en': [(PH, 'on the island of Hanuvantiya in Khandwa, a place', 'on the island of Hanuwantiya, in Khandwa district, a place'),
        (PH, 'led by Deepak Patidar, the', 'led by Madhusudan Deepak Patidar, the')],
 'es': [(PH, 'en la isla de Hanuvantiya, en Khandwa, un lugar', 'en la isla de Hanuwantiya, en el distrito de Khandwa, un lugar'),
        (PH, 'a cargo de Deepak Patidar, embajador', 'a cargo de Madhusudan Deepak Patidar, embajador')]}))
T[LIV].append((IGUAL, {
 'en': [(P, 'began at the start of the Covid-19 lockdown', 'began in the first months of the Covid-19 pandemic')],
 'es': [(P, 'nacieron al comienzo del confinamiento por la pandemia de Covid-19', 'nacieron en los primeros meses de la pandemia de Covid-19')]}))
T[ROR].append((IGUAL, {
 'en': [(PH, 'has the privilege of helping', 'had the privilege of helping'), (PH, 'Recently, together with the', 'In 2018, together with the'),
        (PH, 'gives WAS the ability to help remote places and communities that it could not otherwise reach', 'gave WAS the ability to help remote places and communities that it could not otherwise have reached'),
        (PH, 'the starting point for every expedition to Mount', 'the starting point for expeditions on foot to Mount'),
        (P, 'The World Adventure Society supports a solid-waste removal action on Mount Roraima. Decathlon provides 40 tents', 'The World Adventure Society supported a solid-waste removal action on Mount Roraima. Decathlon provided 40 tents')],
 'es': [(PH, 'tiene el privilegio de ayudar', 'tuvo el privilegio de ayudar'), (PH, 'Recientemente, junto con la', 'En 2018, junto con la'),
        (PH, 'da a la WAS la posibilidad de ayudar a lugares y comunidades remotas a los que de otro modo no podría llegar', 'dio a la WAS la posibilidad de ayudar a lugares y comunidades remotas a los que de otro modo no habría podido llegar'),
        (PH, 'punto de partida de todas las expediciones al monte', 'punto de partida de las expediciones a pie al monte'),
        (P, 'La World Adventure Society apoya una acción de retiro de residuos sólidos en el monte Roraima. Decathlon aporta 40 carpas', 'La World Adventure Society apoyó una acción de retiro de residuos sólidos en el monte Roraima. Decathlon aportó 40 carpas')]}))

# Links do Monte Roraima que passavam por t.umblr.com. True = destino aberto e confirmado em 26/12/2026; False = não confirmado, fica só o texto.
LINKS = {
 'https://www.curtlo.com.br': True, 'http://www.velodrome.com.br': True, 'https://www.tocadomergulhador.com.br': True,
 'http://www.jornadasub.com.br/': True, 'http://www.decathlon.com.br': True, 'https://www.jaspermnt.com.br': True,
 'https://www.dreampass.com.br': False, 'https://serraadventure.com.br': False, 'http://www.emilitar.com.br': False,
 'https://www.facebook.com/sbrcafe/': False, 'http://www.roraima-brasil.com.br': False, 'https://www.ontherocksaventuras.com.br': False}

FONTES = """
## Fontes de fora (consultadas em 26/12/2026)
| O quê | Fonte | Como li |
|---|---|---|
| PADI Dive Festival de 2016 junto com o São Paulo Boat Show, 6 a 11/10, no São Paulo Expo; "maior e mais completo evento de mergulho da América Latina" | [Brasil Engenharia, 3/8/2016](https://brasilengenharia.com/portal/eventos/16961-sao-paulo-boat-show-estreia-no-novo-sao-paulo-expo-recheado-de-lancamentos-nauticos-de-6-a-11-de-outubro?format=pdf) | aberta. É anúncio antes do evento |
| Adventure Sports Fair de 12 a 16/10/2016 (o lançamento da WAS foi no dia 12) | [Mercado & Eventos](https://www.mercadoeeventos.com.br/?p=153486) | resumo da busca |
| Jal Mahotsav de 15/12/2016 a 15/1/2017, em Hanuwantiya, distrito de Khandwa | [Media India](https://mediaindia.eu/?p=15181) | aberta. Não cita o campeonato |
| Hanuwantiya é ilha | [Outlook Traveller](https://www.outlookindia.com/traveller/destinations/water-festival-in-madhya-pradesh/) | resumo da busca |
| O campeonato nacional da federação indiana foi em Bengaluru e acabou em 20/12/2016; boulder no dia 18 | [Ekalavyas](https://www.ekalavyas.com/p/22nd-national-sport-climbing-championship-concludes-in-bengaluru) | aberta. Ver `PERGUNTAS.md` |
| Aquele Abraço em 8/6/2019, na Barra, Reserva e Recreio | [Multiplan](https://www2.multiplan.com.br/en/node/1424), aberta; [Earth Day](https://www.earthday.org/?p=13817), resumo da busca | confere com o texto |
| Pandemia declarada em 11/3/2020 | [OPAS](https://www.paho.org/pt/news/11-3-2020-who-characterizes-COVID-19-pandemic) | resumo da busca |
| Monte Roraima: a pé pela aldeia; pelo Brasil e pela Guiana, só alpinistas experientes | [Planeta Terra, julho de 2011](https://documentacao.socioambiental.org/noticias/anexo_noticia/20721_20110726_174601.pdf) | resumo da busca |
| Nome inteiro de Madhusudan Deepak Patidar, "chamado de Deepak" | perfil dele no site da WAS | cópia de 22/12 |
"""
