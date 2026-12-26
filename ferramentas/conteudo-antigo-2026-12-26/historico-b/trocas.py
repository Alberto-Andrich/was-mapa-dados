"""Trocas do lote 9, Histórico B: os Adventure Crossroads (26/12/2026). Cada mudança: (motivo, {língua: [(campo, antes, depois), ...]}).
Campo com '|' vale para os dois. P e H são os dois corpos: texto-principal (a página) e texto-html (o resumo da lista).
NENHUM número de edição foi mudado: ver NUMERACAO.md."""
P, H, PH, N, S = 'texto-principal', 'texto-html', 'texto-principal|texto-html', 'name', 'subtitulo'
IDS = {
 'was-realiza-primeiro-adventure-crossroads-em-parceria-com-adventure-sports-fair-em-sao-paulo': '64deae264b5dc28b31804779',
 'ii-adventure-crossroads-uma-celebracao-inesquecivel-da-aventura-e-exploracao': '64deae264b5dc28b318046ef',
 'iii-adventure-crossroads-um-marco-de-conhecimento-e-experiencia': '64deae264b5dc28b3180470d',
 'iv-adventure-crossroads-reunindo-pioneiros-da-aventura-em-prol-da-educacao-e-preservacao-ambiental': '64deae264b5dc28b318047b9',
 'v-adventure-crossroads-celebrando-a-diversidade-e-inclusao-no-mundo-da-aventura': '64deae264b5dc28b31804761',
 'vi-adventure-crossroads-versao-outdoor-na-pedra-bela-vista-um-marco-na-historia-da-world-adventure-society': '64deae264b5dc28b318047e9',
 'was-lanca-primeira-base-em-socorro-sp-e-realiza-vi-adventure-crossroads': '64deae264b5dc28b318047a6',
 'vii-adventure-crossroads-encontro-de-gigantes-da-aventura-em-sao-paulo': '64deae264b5dc28b31804781',
 'viii-adventure-crossroads-belo-horizonte-recebe-palestras-inspiradoras-de-leo-hipertensao-e-al-andrich': '64deae264b5dc28b31804795',
 'ix-adventure-crossroads-celebrando-a-aventura-com-palestrantes-experientes': '64deae264b5dc28b3180477f',
 'x-adventure-crossroads-academia-militar-agulhas-negras-aman-recebe-a-was-com-entusiasmo': '64deae264b5dc28b318046c9',
 'adventure-crossroads-x-celebracao-de-aventura-e-exploracao-em-vitoria-es': '64deae264b5dc28b31804717',
 'xi-adventure-crossroads-refletindo-sobre-o-encontro-inspirador-entre-aventura-e-conhecimento': '64deae264b5dc28b31804734',
 'xiii-adventure-crossroads-aconteceu-no-ultimo-fim-de-semana-em-curitiba': '64deae264b5dc28b31804770',
}
I1, I2, I3, I4, I5, I6, SOC, I7, I8, I9, AMAN, VIT, I11, I13 = IDS
TIT = {I1: 'Primeiro encontro, São Paulo (30/6/2016)', I2: 'II, São Paulo (21/7/2016)', I3: 'III, São Paulo (18/8/2016)', I4: 'IV (15/9/2016)',
 I5: 'V, Belo Horizonte (19/9/2016)', I6: 'VI, Socorro (29/10/2016)', SOC: 'Base de Socorro e VI (29/10/2016)', I7: 'VII, São Paulo (28/11/2016)',
 I8: 'VIII, Belo Horizonte (14/12/2016)', I9: 'IX, Belo Horizonte (10/2/2017)', AMAN: 'X, AMAN, Resende (9/3/2017)', VIT: 'X, Vitória (24/6/2017)',
 I11: 'XI, Lagoa dos Ingleses (11/11/2017)', I13: 'XIII, Curitiba (24/3/2018)'}
MAI = 'Maiúsculas no meio da frase, só no português'
ANO = 'Faltava o ano, e a página é lida anos depois'
T = {}
T[I1] = [
('"As mesmas" no lugar do pronome', {'pt': [(PH, 'gerar conhecimento sobre as mesmas', 'gerar conhecimento sobre elas')]}),
]
T[I2] = [
('Maiúscula no meio da frase', {'pt': [(PH, 'do Adventure Crossroads, Apresentada pelo', 'do Adventure Crossroads, apresentada pelo')]}),
('"Acompañar" um evento é português traduzido', {'es': [(PH, 'para acompañar nuestros próximos eventos', 'para estar al tanto de nuestros próximos eventos')]}),
]
T[I3] = [
(MAI, {'pt': [(S, 'Um Marco de Conhecimento e Experiência', 'Um marco de conhecimento e experiência')]}),
('O texto dá quatro nomes, não três', {'pt': [(PH, 'três oradores notáveis - Renato', 'quatro oradores notáveis: Renato')]}),
('A morada no veleiro é daquela época; se ainda moram a bordo é pergunta do lote dos aventureiros', {
 'pt': [(PH, 'que há anos residem em um veleiro no Caribe', 'que viviam havia anos em um veleiro no Caribe')],
 'fr': [(PH, 'qui vivent depuis des années sur un voilier', 'qui vivaient depuis des années sur un voilier')]}),
('Termo em desuso; o francês já diz "en situation de handicap"', {'pt': [(PH, 'pessoas portadoras de deficiência', 'pessoas com deficiência')]}),
('Segunda leitura: inglês e espanhol passam a dizer o mesmo que o português: quatro palestrantes, e a morada no veleiro no passado', {
 'en': [(PH, 'welcoming three notable speakers', 'welcoming four notable speakers'), (PH, 'who have lived on a sailboat in the Caribbean for years', 'who had been living on a sailboat in the Caribbean for years')],
 'es': [(PH, 'contar con tres conferencistas destacados', 'contar con cuatro conferencistas destacados'), (PH, 'que viven desde hace años en un velero', 'que vivían desde hacía años en un velero')]}),
]
T[I4] = [
(MAI, {'pt': [(S, 'Reunindo Pioneiros da Aventura em Prol da Educação e Preservação Ambiental', 'Reunindo pioneiros da aventura em prol da educação e preservação ambiental')]}),
('"Cinematógrafo" em português é o aparelho; o francês já diz "directeur de la photographie"', {'pt': [
 (PH, 'cinegrafista da vida selvagem e cinematógrafo subaquático', 'cinegrafista de vida selvagem e diretor de fotografia subaquática')]}),
]
T[I5] = [
(MAI, {'pt': [(S, 'Celebrando a Diversidade e Inclusão no Mundo da Aventura', 'Celebrando a diversidade e inclusão no mundo da aventura')]}),
(ANO, {'pt': [(PH, 'no dia 19 de setembro em Belo Horizonte - MG,', 'no dia 19 de setembro de 2016 em Belo Horizonte (MG),')],
       'fr': [(PH, 'le 19 septembre à Belo Horizonte', 'le 19 septembre 2016 à Belo Horizonte')]}),
('Segunda leitura: inglês e espanhol passam a dizer o mesmo que o português: o ano', {
 'en': [(PH, 'on September 19 in Belo Horizonte', 'on September 19, 2016, in Belo Horizonte')],
 'es': [(PH, 'el 19 de septiembre en Belo Horizonte', 'el 19 de septiembre de 2016 en Belo Horizonte')]}),
]
T[I6] = [
('Travessão no título vira vírgula, como no francês', {'pt': [(N, 'Pedra Bela Vista – um marco', 'Pedra Bela Vista, um marco')]}),
(MAI, {'pt': [(S, 'Versão Outdoor na Pedra Bela Vista – Um Marco na História da', 'Versão outdoor na Pedra Bela Vista, um marco na história da')]}),
]
T[SOC] = [
('Colocação do pronome', {'pt': [(PH, 'que desde então tornou-se um', 'que desde então se tornou um')]}),
('Frase truncada', {'pt': [(PH, 'turistas que ali visitam para passar ver o belo pôr do sol', 'turistas que vão até ali ver o belo pôr do sol')]}),
('Evandro Duarte é escalador na outra página do mesmo dia, em inglês e em espanhol', {
 'pt': [(PH, 'um experiente alpinista com', 'um experiente escalador com')],
 'fr': [(PH, 'alpiniste expérimenté qui', 'grimpeur expérimenté qui')]}),
('Ordem das palavras', {'pt': [(PH, 'Para concluir a comemorativa noite,', 'Para concluir a noite comemorativa,')]}),
]
T[I7] = [
(MAI, {'pt': [(S, 'Encontro de Gigantes da Aventura em São Paulo', 'Encontro de gigantes da aventura em São Paulo')]}),
('Vírgulas que separavam o nome do evento', {'pt': [(PH, 'do prestigioso evento, Adventure Crossroads, teve lugar', 'do prestigioso evento Adventure Crossroads teve lugar')]}),
]
T[I8] = [
(MAI, {'pt': [(S, 'Belo Horizonte Recebe Palestras Inspiradoras de', 'Belo Horizonte recebe palestras inspiradoras de')]}),
('"Recente" era 2016: entra o ano', {
 'pt': [(PH, 'Na recente data de 14 de dezembro,', 'Em 14 de dezembro de 2016,')],
 'fr': [(PH, 'Le 14 décembre dernier,', 'Le 14 décembre 2016,')]}),
('"Hospedou" um evento é inglês traduzido', {'pt': [(PH, 'que hospedou o evento', 'que sediou o evento')]}),
('Fala da época, no passado', {'pt': [(PH, 'cotidiana", afirma Alberto', 'cotidiana", afirmou Alberto')], 'fr': [(PH, '», affirme Alberto', '», a affirmé Alberto')]}),
('Segunda leitura: inglês e espanhol passam a dizer o mesmo que o português: o ano, e a fala no passado', {
 'en': [(PH, 'On December 14, the', 'On December 14, 2016, the'), (PH, 'everyday lives," says Alberto', 'everyday lives," said Alberto')],
 'es': [(PH, 'El 14 de diciembre, la', 'El 14 de diciembre de 2016, la'), (PH, 'vida cotidiana", afirma Alberto', 'vida cotidiana", afirmó Alberto')]}),
]
T[I9] = [
(MAI, {'pt': [(S, 'Celebrando a Aventura com Palestrantes Experientes', 'Celebrando a aventura com palestrantes experientes')]}),
(ANO, {'pt': [(PH, 'No dia 10 de fevereiro, a', 'No dia 10 de fevereiro de 2017, a')], 'fr': [(PH, 'Le 10 février, la', 'Le 10 février 2017, la')]}),
# TIRADA na segunda leitura: a frase de "Travessias Extremas" (Antonio Fonseca). Só o blog da WAS sustenta; virou pergunta ao Alberto. O texto fica como estava.
('Segunda leitura: inglês e espanhol passam a dizer o mesmo que o português: o ano', {
 'en': [(PH, 'On February 10, the', 'On February 10, 2017, the')],
 'es': [(PH, 'El 10 de febrero, la', 'El 10 de febrero de 2017, la')]}),
]
T[AMAN] = [
('O nome oficial é Academia Militar das Agulhas Negras; e o travessão do título vira parênteses', {'pt': [
 (N, 'Academia Militar Agulhas Negras – AMAN recebe', 'Academia Militar das Agulhas Negras (AMAN) recebe'),
 (S, 'Academia Militar Agulhas Negras – AMAN recebe a WAS com Entusiasmo', 'Academia Militar das Agulhas Negras (AMAN) recebe a WAS com entusiasmo'),
 (PH, 'com a renomada AMAN - Academia Militar Agulhas Negras, o', 'com a renomada Academia Militar das Agulhas Negras (AMAN), o'),
 (PH, 'cadetes e oficiais da Academia Militar Agulhas Negras foi', 'cadetes e oficiais da Academia Militar das Agulhas Negras foi')]}),
('O sobrenome é Niclevicz, com "v"', {
 'pt': [(PH, 'Coronel Leite e Waldemar Niclewicz', 'Coronel Leite e Waldemar Niclevicz'), (PH, 'Waldemar Niclewicz, montanhista', 'Waldemar Niclevicz, montanhista')],
 'fr': [(PH, 'Coronel Leite et Waldemar Niclewicz', 'Coronel Leite et Waldemar Niclevicz'), (PH, 'Waldemar Niclewicz, alpiniste', 'Waldemar Niclevicz, alpiniste')]}),
('Segunda leitura: inglês e espanhol passam a dizer o mesmo que o português: Niclevicz com "v"', {
 'en': [(PH, 'Coronel Leite and Waldemar Niclewicz', 'Coronel Leite and Waldemar Niclevicz'), (PH, 'Waldemar Niclewicz, an experienced', 'Waldemar Niclevicz, an experienced')],
 'es': [(PH, 'Coronel Leite y Waldemar Niclewicz', 'Coronel Leite y Waldemar Niclevicz'), (PH, 'Waldemar Niclewicz, montañista', 'Waldemar Niclevicz, montañista')]}),
]
T[VIT] = [
('Legenda no passado', {
 'pt': [(P, 'Adventure Crossroads é sucesso em Vitória', 'Adventure Crossroads foi sucesso em Vitória')],
 'en': [(P, 'Adventure Crossroads is a success in', 'Adventure Crossroads was a success in')],
 'es': [(P, 'el Adventure Crossroads es un éxito en', 'el Adventure Crossroads fue un éxito en')],
 'fr': [(P, 'l’Adventure Crossroads est un succès à', 'l’Adventure Crossroads a été un succès à')]}),
('Evento passado no passado, e "Espírito Santos"', {
 'pt': [(PH, 'WAS realiza décima edição do', 'A WAS realizou a décima edição do'), (PH, 'no Espírito Santos, Vitor', 'no Espírito Santo, Vitor')],
 'fr': [(PH, 'La WAS organise la dixième', 'La WAS a organisé la dixième')]}),
(ANO + ' (texto e descrição)', {
 'pt': [(PH, 'O evento ocorreu dia 24 de junho,', 'O evento ocorreu no dia 24 de junho de 2017,'),
        (S, 'em 24 de junho: Alberto Andrich e Marco Brotto falam de', 'em 24 de junho de 2017: Alberto Andrich e Marco Brotto falaram de')],
 'en': [(PH, 'took place on June 24 in', 'took place on June 24, 2017, in'), (S, 'on June 24: Alberto', 'on June 24, 2017: Alberto')],
 'es': [(PH, 'tuvo lugar el 24 de junio en', 'tuvo lugar el 24 de junio de 2017 en'), (S, 'el 24 de junio: Alberto Andrich y Marco Brotto hablan de', 'el 24 de junio de 2017: Alberto Andrich y Marco Brotto hablaron de')],
 'fr': [(PH, 'a eu lieu le 24 juin, dans', 'a eu lieu le 24 juin 2017, dans'), (S, 'le 24 juin : Alberto Andrich et Marco Brotto parlent d’aurores', 'le 24 juin 2017 : Alberto Andrich et Marco Brotto ont parlé d’aurores')]}),
('Concordância e construção traduzida', {'pt': [
 (PH, 'e a aventura, uma que esperamos que continue', 'e a aventura, uma missão que esperamos que continue'),
 (PH, 'nossos próximos eventos e junte-se a nós', 'nossos próximos eventos e a se juntar a nós')]}),
]
T[I11] = [
('O texto ainda abria como anúncio de um evento por vir', {
 'pt': [(PH, 'anunciávamos a realização de um evento icônico', 'realizamos um evento icônico')],
 'en': [(PH, 'we announced an iconic event', 'we held an iconic event')],
 'es': [(PH, 'anunciamos la realización de un evento', 'realizamos un evento')],
 'fr': [(PH, 'nous annoncions la tenue d’un événement', 'nous avons organisé un événement')]}),
(ANO, {
 'pt': [(PH, 'no sábado, 11 de novembro, a partir das 17:00', 'no sábado, 11 de novembro de 2017, a partir das 17h,')],
 'en': [(PH, 'on Saturday, November 11, from', 'on Saturday, November 11, 2017, from')],
 'es': [(PH, 'el sábado 11 de noviembre, a', 'el sábado 11 de noviembre de 2017, a')],
 'fr': [(PH, 'le samedi 11 novembre, à', 'le samedi 11 novembre 2017, à')]}),
('Frase cortada por ponto no meio', {'pt': [
 (PH, 'Alberto Andrich: Como Presidente da World Adventure Society e também premiado fotógrafo e cineasta, especializado em produções de conteúdo. Andrich compartilhou',
      'Alberto Andrich: presidente da World Adventure Society e também premiado fotógrafo e cineasta, especializado em produção de conteúdo, Andrich compartilhou')]}),
]
T[I13] = [
('"Neste fim de semana" no título, oito anos depois', {
 'pt': [(N, 'aconteceu neste fim de semana em Curitiba', 'aconteceu em Curitiba em março de 2018')],
 'en': [(N, 'took place this weekend in Curitiba', 'took place in Curitiba in March 2018')],
 'es': [(N, 'se realizó este fin de semana en Curitiba', 'se realizó en Curitiba en marzo de 2018')],
 'fr': [(N, 'a eu lieu ce week-end à Curitiba', 'a eu lieu à Curitiba en mars 2018')]}),
(ANO, {
 'pt': [(PH, 'em Curitiba, no dia 24 de março, o XIII', 'em Curitiba, no dia 24 de março de 2018, o XIII')],
 'en': [(PH, 'in Curitiba on March 24, as part', 'in Curitiba on March 24, 2018, as part')],
 'es': [(PH, 'El 24 de marzo se realizó', 'El 24 de marzo de 2018 se realizó')],
 'fr': [(PH, 'à Curitiba le 24 mars, dans', 'à Curitiba le 24 mars 2018, dans')]}),
('Frase com "que" repetido e "Auroras Boreais" com maiúscula', {'pt': [
 (PH, 'o caçador de Auroras Boreais, e do casal', 'o caçador de auroras boreais, e do casal'),
 (PH, 'no projeto Mundo por Terra, que enriqueceram o evento', 'no projeto Mundo por Terra. Eles enriqueceram o evento')]}),
('Legenda: "o casal e Roy"', {'pt': [(P, 'levou para palestrar o casal e Roy Rudnick', 'levou para palestrar o casal Roy Rudnick'), (P, 'o caçador de Aurora Boreal.', 'o caçador de auroras boreais.')]}),
('O número do mercado é de 2018, não de hoje', {
 'pt': [(PH, 'vem ganhando notoriedade, impulsionando uma indústria global que movimenta anualmente', 'vinha ganhando notoriedade, impulsionando uma indústria global que movimentava anualmente')],
 'en': [(PH, 'has been gaining ground, driving a global industry worth about', 'was gaining ground, driving a global industry then worth about')],
 'es': [(PH, 'gana cada vez más notoriedad e impulsa una industria global que mueve', 'ganaba cada vez más notoriedad e impulsaba una industria global que movía')],
 'fr': [(PH, 'gagne en notoriété et alimente une industrie mondiale qui pèse', 'gagnait en notoriété et alimentait une industrie mondiale qui pesait')]}),
]
FONTES = '''## Fontes de fora (consultadas em 26/12/2026)
| O quê | Fonte | Como li |
|---|---|---|
| Datas, lugares, palestrantes e número de cada edição | [blog da WAS no Tumblr](https://www.tumblr.com/worldadventuresociety), posts citados em `NUMERACAO.md` | aberto. É da própria WAS, mas da época |
| III: 18/8/2016, São Paulo Expo, com a Adventure Sports Fair; Castanho, Falanghe, Zanardi, Albanez | [TMoto](https://tmoto.com.br/a-aventura-no-brasil-off-road-sobre-quatro-e-duas-rodas/) | aberta. É anúncio; cita também Thiago Salles, por vídeo |
| IX: Fonseca e Alberto em "Travessias Extremas"; mais de 100 pessoas; 165 km | [post da WAS](https://www.tumblr.com/worldadventuresociety/167288611697) | aberto |
| AMAN: 9/3/2017, 400 pessoas (estimativa), "Niclevicz" | [post da WAS](https://www.tumblr.com/worldadventuresociety/167213452532) | aberto |
| Nome da Academia Militar das Agulhas Negras | [Ministério da Defesa](https://www.gov.br/defesa/pt-br/arquivos/2017/pronunciamento/agosto/entregaa_dea_espadinsa_aman.pdf) | resumo da busca |
| Vitória: 24/6/2017, Casa Marlin, mesmos palestrantes | [post da WAS](https://www.tumblr.com/worldadventuresociety/167219177962/adventure-crossroads-x-%C3%A9-realizado-em-vit%C3%B3ria-es-a) | aberto. É anúncio |
| Fonseca e Coronel Leite no Crossroads de 2017, com "Travessias Extremas" | [Dialethos](https://www.dialethoseventos.com.br/palestrante/2808/antonio-fonseca) | aberta |
| Curitiba: sábado, 24/3/2018, Expo Renault Barigui, com Roy e Michelle | [Mundo por Terra](https://mundoporterra.com.br/novidades/palestra-mundo-por-terra-em-curitiba-neste-sabado/) | aberta. É anúncio; não dá número |
| Coronel Leite: "Desafio em Dose Dupla", unidade de resgate da Força Aérea | [Tribuna do Paraná](https://www.tribunapr.com.br/mais-pop/volta-dos-riscos-marca-desafio-em-dose-dupla/amp/) | resumo da busca |
| Lançamento da WAS em 12/10/2016, 17 dias antes da base de Socorro | [Mercado & Eventos](https://www.mercadoeeventos.com.br/?p=161534) | resumo da busca |
'''
