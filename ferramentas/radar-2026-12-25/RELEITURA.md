# Radar WAS: releitura de 25/12/2026

Nada foi publicado nem gravado no CMS. Proposta para outra pessoa conferir.

## Resumo

Os 9 assuntos com data de 27/11/2026 foram relidos por inteiro em português e conferidos na internet. Os 9 continuam ativos e os 9 têm trocas de texto. Nenhum vai para "Em acompanhamento" ou "Arquivo" agora. O 9º assunto é antarctic-expedition-season-2026-27 (confirmado em v1/radar/radar-dados.json).

Prioridade para publicar: 1) Viajar em tempos de tensão; 2) Everest; 3) Coast to Coast; 4) Jubartes; depois os outros.

## Como a data e o texto são guardados

- Coleção "Radar WAS" no CMS: 6b0980a99af63138cccd2430 (site 5c8fb586e1e6032286bcf1ef). Um id por assunto, quatro línguas pelo cmsLocaleId: pt 64deae2f4b5dc28b318084c2, en 6b084c5316d65d07bf2c66dc, es 6b084c5316d65d07bf2c66dd, fr 6b0db0cbbd280a2da6c9d11f.
- Campos: corpo (HTML da matéria), resumo, descricao-seo, publicado-em, atualizado-em, revisar-ate, situacao, sinal, intensidade, ritmo-de-atualizacao.
- A data aparece em até quatro lugares: campo atualizado-em; dentro do corpo, na frase "Fatos conferidos em"; em quatro assuntos, também "Atualizado em" no alto do corpo; e no arquivo v1/radar/radar-dados.json, campo atu, que é o que as abas "Última semana" e "Último mês" usam.
- Origem do texto atual: backup-webflow/trafego-corpos-otimiza-2026-12-22-0144/6b0980a99af63138cccd2430.json.gz (corpos de 22/12, tirados antes da troca de endereços de fotos). Por isso nenhuma troca encosta em foto.

## Para gravar

1. trocas.json tem 288 trocas (72 por língua): 248 no corpo, 36 no atualizado-em, 4 na descricao-seo do Everest. Cada "antes" do corpo existe uma única vez no texto de 22/12; a sequência foi simulada com a mesma trava do ferramentas/cms/gravar.py, sem erro.
2. O gravar.py espera um item por assunto e língua, com a lista "trocas" (só do corpo) e fieldData com atualizado-em. É preciso agrupar antes de pôr na fila.
3. O "antes" do atualizado-em foi lido no CMS só para o Chiricahua. Para os outros oito, vem do campo atu de radar-dados.json. O "antes" da descricao-seo vem do índice da busca (v1/busca/indice.json).
4. Depois do CMS, em v1/radar/radar-dados.json: atu 2026-12-25 nos 9 slugs. Títulos e resumos não mudam, então radar-fr.json só precisa do campo base.
5. Se a gravação ficar para outro dia, a data certa continua 25/12/2026, o dia da releitura. No assunto "Viajar", reler alertas e aeroportos de novo se passar de dois ou três dias.
6. Sugestão: revisar-ate 2027-01-24 nos 9, para cumprir os 30 dias (no Chiricahua está 2027-03-31). Não está em trocas.json porque só vi o valor atual de um.

## Limites desta releitura

- As páginas foram lidas por ferramenta que resume o conteúdo, às vezes em cópia guardada de dias antes. Onde está escrito "só trecho na busca", a página não foi aberta.
- As traduções foram escritas junto com o português e relidas por amostra depois de aplicadas (viajar pt, everest fr, jubartes en, antártica es). Falta revisão das outras combinações.
- Não foi visto no navegador, nem em tema claro ou escuro. As trocas usam as mesmas classes que já estão na página.

## 1. Viajar para fora em tempos de tensão

- Endereço: /radar/travel-safely-in-tense-times
- Id: 6b0981a5bae6e2a2114dd9a1
- Veredito: ATIVO, muda texto. É o mais urgente: o alerta americano que a página cita (24/11) foi superado pelo de 22/12.
- Data de revisão: 27/11/2026 para 25/12/2026 (relido).

Conferência:
- Itamaraty: a lista de dois níveis de 21/7/2026 foi confirmada por imprensa (CNN Brasil, Revista Oeste, Melhores Destinos). Buscas não acharam versão mais nova. A página oficial do Itamaraty pediu verificação humana (captcha) e NÃO foi aberta; não contornei. O texto novo diz isso ao leitor.
- EUA: alerta de 22/12 lido na Gulf News; níveis por país lidos no The National de 24/12. A página da embaixada americana recusou.
- Voos: situação dos aeroportos lida no IBTimes de 24/12. Muda todo dia: conferir de novo na hora de publicar.
- ETIAS: documento da Comissão Europeia de 1/12/2026 aberto; a nota 25 fala em segundo trimestre de 2027. O site oficial do ETIAS não abriu.
- EES: aviso das associações do setor aéreo, de 17/12, lido no Travel Tomorrow.
- NÃO reconferido em fonte aberta agora: lista de serviços consulares, 29 países e idade de 12 anos no EES, taxa e isenções do ETIAS (só vistas em trechos de busca), orientações em caso de ataque. A regra de exclusão de guerra no seguro foi vista em trecho da Revista Apólice, a mesma fonte da página.

Trocas em português (as quatro línguas, exatas, em trocas.json):
- Troca 1
  - Antes: ETIAS ainda sem data
  - Depois: ETIAS prevista para o 2º trimestre de 2027, sem dia marcado
- Troca 2
  - Antes: Na mesma atualização, o Itamaraty informou que, por ora, não havia restrições às conexões aéreas em Jordânia, Catar, Kuwait, Emirados, Bahrein e Arábia Saudita.
  - Depois: Na atualização de julho, o Itamaraty informou que, naquele momento, não havia restrições às conexões aéreas em Jordânia, Catar, Kuwait, Emirados, Bahrein e Arábia Saudita. Isso não garante o voo de hoje: no Natal de 2026, segundo a imprensa, Dubai e Doha operavam perto do normal e Abu Dhabi tinha atrasos, mas várias companhias mantinham suspensas rotas para Riade, Dammam e Kuwait. Até 25 de dezembro não achamos alerta mais novo do Itamaraty, e a página oficial não abriu para nós: confira lá a versão atual antes de comprar.
- Troca 3
  - Antes: Em 24 de novembro de 2026, o Departamento de Estado dos Estados Unidos renovou seu alerta para o Oriente Médio. Citou ameaça de ataques dos houthis, apoiados pelo Irã, ataques recentes a Kuwait e Bahrein e ataques a aeroportos civis da Arábia Saudita, e pediu que os viajantes estejam atentos a cancelamentos de voos, fechamento de espaço aéreo e interrupções de viagem.
  - Depois: Em 22 de dezembro de 2026, os Estados Unidos publicaram novo alerta de segurança para o Oriente Médio. Pediram vigilância redobrada, por causa do risco maior de ataques armados dos houthis, apoiados pelo Irã, e de ações do Irã contra alvos do governo americano. Avisaram que a situação pode piorar depressa e que pode haver cancelamento de voos e fechamento de espaço aéreo. No sistema americano, em 24 de dezembro, Emirados, Catar, Kuwait, Bahrein, Arábia Saudita e Omã estavam no nível 3 de 4: reconsidere a viagem. Omã não aparece na lista do Itamaraty de julho.
- Troca 4
  - Antes: A primeira passagem pelo sistema pode demorar mais: chegue com folga para conexões.
  - Depois: Conte com fila: em 17 de dezembro de 2026, associações de aeroportos e companhias aéreas falavam em 60 a 90 minutos de espera em grandes aeroportos e em mais de três horas em alguns. Deixe uma folga grande nas conexões.
- Troca 5
  - Antes: A data de início ainda não foi anunciada.
  - Depois: Um documento da Comissão Europeia de 1º de dezembro de 2026 prevê o início para o segundo trimestre de 2027; o dia exato ainda não foi anunciado.
- Fontes: troca a linha: Gulf News, 22/12/2026: alerta de segurança dos EUA para o Oriente Médio | The National, 24/12/2026: níveis de alerta para os países do Golfo | IBTimes, 24/12/2026: situação dos aeroportos do Golfo
- Fontes: acrescenta: Comissão Europeia, COM(2026) 682, 1/12/2026: previsão do ETIAS (nota 25) | Travel Tomorrow, 17/12/2026: filas no EES

Fontes:
- https://gulfnews.com/world/mena/us-urges-americans-travelling-to-and-from-middle-east-to-prepare-contingency-plans-1.500793146 (22/12/2026)
- https://www.thenationalnews.com/news/uae/2026/12/24/latest-advice-on-travel-to-uae-as-us-updates-guidance-over-regional-war/ (24/12/2026)
- https://www.ibtimes.com.au/gulf-airports-christmas-travel-flight-disruptions-1881738 (24/12/2026)
- https://home-affairs.ec.europa.eu/document/download/d918b3e6-038f-4746-994a-c01d8a9ee818_en (1/12/2026)
- https://traveltomorrow.com/european-airlines-and-airports-warn-of-three-hour-border-queues-ahead-of-christmas-travel-rush/ (17/12/2026)
- https://www.cnnbrasil.com.br/politica/itamaraty-desaconselha-viagens-ao-oriente-medio-veja-lista-de-paises/ (7/2026, só trecho na busca)

## 2. Everest mais caro e mais cheio

- Endereço: /radar/everest-costlier-crowded
- Id: 6b09896d46bc592a9d3549d4
- Veredito: ATIVO, muda texto. Três dados corrigidos (licenças, preço do cartão do Khumbu, agência e guia nas áreas restritas) e o projeto de lei explicado.
- Data de revisão: 27/11/2026 para 25/12/2026 (relido).

Conferência:
- Licenças: 492 era o número de 8/5. O Kathmandu Post de 22/5 dá 495, e Alan Arnette também. O Ratopati e a AFP citam 494. Fiquei com 495. A descrição para buscadores também cita 492 e está nas trocas.
- Cartão do Khumbu: 3 mil rupias desde julho de 2024 (Himal Press). A página dizia 2 mil. A Uncover Nepal (24/12/2026) confirma 3 mil hoje. O site da prefeitura local não foi aberto.
- Guia no Everest: a prefeitura diz que não é obrigatório, o Nepal Tourism Board mantém rotas do Everest na lista. O conflito não foi resolvido; o texto novo diz isso.
- Áreas restritas: o Kathmandu Post de 22/3/2026 diz que guia e agência continuam obrigatórios. A página não dizia, e quem lesse podia achar que dava para ir sozinho.
- Exigência de um pico de 7 mil metros: passou na câmara alta em fevereiro de 2026. Última notícia parlamentar achada é de julho a outubro de 2026; não achei aprovação final. Conferir no Departamento de Turismo em janeiro.
- Valores de US$ 15.000, 7.500 e 3.750 e 1 guia para 2 clientes: confirmados (Global Summit Guide, atualizado em 11/2026). Esse site trata o fim do solo como efeito da equipe mínima, não como proibição com esse nome; o Kathmandu Post fala em proibição. Texto mantido.

Trocas em português (as quatro línguas, exatas, em trocas.json):
- Troca 1
  - Antes: emitiu 492 licenças
  - Depois: emitiu 495 licenças
- Troca 2
  - Antes: 492 licenças na primavera de 2026
  - Depois: 495 licenças na primavera de 2026
- Troca 3
  - Antes: como exigir que o escalador tenha subido antes um pico de 7 mil metros no Nepal, ainda estão em discussão.
  - Depois: como exigir que o escalador tenha subido antes um pico de 7 mil metros no Nepal, ainda não são lei. Essa passou na Assembleia Nacional, a câmara alta, em fevereiro de 2026; até 25 de dezembro não achamos notícia de aprovação na Câmara dos Representantes.
- Troca 4
  - Antes: mediante um cartão próprio, de 2 mil rupias. Confirme se a regra continua valendo antes de viajar.
  - Depois: mediante um cartão próprio, que custa 3 mil rupias desde julho de 2024 (2 mil para cidadãos da China e dos países do sul da Ásia que formam a SAARC). Mas o Nepal Tourism Board mantém rotas do Everest na lista das que exigem guia, e as duas posições seguem em conflito. Confirme com os dois antes de viajar. Ir com guia licenciado é a escolha mais segura.
- Troca 5
  - Antes: que antes exigiam grupo de pelo menos duas pessoas.
  - Depois: que antes exigiam grupo de pelo menos duas pessoas. Guia licenciado e agência registrada continuam obrigatórios nessas áreas.
- Fontes: acrescenta: Kathmandu Post, 22/5/2026: 495 licenças no Everest | Himal Press, 23/7/2024: taxa de entrada na região do Everest | Uncover Nepal, 24/12/2026: a regra do guia e o Everest
- Troca 6 (descricao-seo)
  - Antes: Licença de US$ 15 mil na primavera, guia obrigatório, fim das expedições solo e 492 licenças em 2026. O que muda no Everest e no trekking ao campo-base.
  - Depois: Licença de US$ 15 mil na primavera, guia obrigatório, fim das expedições solo e 495 licenças em 2026. O que muda no Everest e no trekking ao campo-base.

Fontes:
- https://kathmandupost.com/money/2026/05/22/everest-sets-triple-record-in-permits-revenue-and-single-day-summits (22/5/2026)
- https://en.himalpress.com/entry-fee-to-everest-region-hiked-by-rs-1000/ (23/7/2024)
- https://uncovernepal.com/insights/solo-trekking-nepal-guide-rule/ (24/12/2026)
- https://kathmandupost.com/national/2026/03/22/immigration-eases-rules-for-solo-trekkers-in-restricted-areas (22/3/2026)
- https://globalsummitguide.com/everest-2026-new-rules-regulations/ (14/11/2026)
- https://kathmandupost.com/money/2026/07/22/lawmakers-seek-tougher-everest-climbing-rules-with-263-amendments-to-tourism-bill (22/7/2026, só trecho na busca)

## 3. Coast to Coast

- Endereço: /radar/coast-to-coast-national-trail
- Id: 6b09997289444fd1ab6929cf
- Veredito: ATIVO, muda texto por segurança: a página não avisa que o primeiro trecho está fechado.
- Data de revisão: 27/11/2026 para 25/12/2026 (relido).

Conferência:
- Falésia de St Bees: aviso oficial da Cumberland Council proíbe pedestres até 29/1/2028. O National Trails confirma o desvio. O aviso legal diz que não há rota alternativa adequada; a trilha tem desvio próprio sinalizado, e o texto manda seguir esse desvio.
- Anglers’ Crag: ordem do parque Lake District, cerca de seis semanas de obra entre meados de novembro de 2026 e o fim de março de 2027.
- Confirmados: 26/3/2026, 190 milhas, 5,5 milhões de libras, 6 mil pessoas por ano, 7 milhões de libras. O site oficial fala em 12 a 15 dias; a página diz 12 a 16 e fica (outra fonte fala em 16).
- Não reconferido: mais de um quarto dos caminhantes vem de fora (uma entrevista cita 44% de estrangeiros).

Trocas em português (as quatro línguas, exatas, em trocas.json):
- Troca 1
  - Antes: Reserve as pousadas
  - Depois: Desvio logo no começo: cerca de 3 km do caminho da falésia, entre St Bees South Head e Fleswick Bay, estão fechados desde dezembro de 2025 por desabamento, e a ordem de fechamento vale até 29 de janeiro de 2028. Siga o desvio sinalizado e não entre no trecho fechado. Obra em Ennerdale Water: até o fim de março de 2027, a trilha da margem sul em Anglers’ Crag pode fechar nos dias de trabalho. Nesses dias, vá pela margem norte. Antes de sair, veja os avisos em nationaltrail.co.uk. Reserve as pousadas
- Fontes: acrescenta: National Trails: informações e desvios da trilha | Cumberland Council, aviso de 24/6/2026: trecho de St Bees fechado | Lake District National Park, 29/10/2026: obra em Anglers’ Crag

Fontes:
- https://www.nationaltrail.co.uk/en_GB/trails/coast-to-coast/trail-information/ (lido em 25/12/2026)
- https://publicnoticeportal.uk/notice/traffic-and-roads/6a3bd04097cf651152090a33 (24/6/2026)
- https://lakedistrict.gov.uk/explore/plan-your-visit/rights-of-way-access/temporary-closures-of-rights-of-way/current-traffic-regulation-orders-and-notices/ (29/10/2026)
- https://walkcoasttocoast.co.uk/route (15/12/2026)
- https://www.gov.uk/government/news/wainwright-way-becomes-englands-newest-national-trail (26/3/2026, só trecho na busca)

## 4. Jubartes com poucos filhotes

- Endereço: /radar/humpback-whales-few-calves-2026
- Id: 6b09896d46bc592a9d3549cc
- Veredito: ATIVO, muda texto. As regras de distância estavam incompletas e a população dos anos 1980 não bate com o Instituto Baleia Jubarte. Sugestão para decidir na próxima revisão: a temporada acabou e só há fato novo em meados de 2027; pode ir para "Em acompanhamento" em janeiro.
- Data de revisão: 27/11/2026 para 25/12/2026 (relido).

Conferência:
- A portaria tem distâncias diferentes: 160 m da baleia-franca, 300 m para moto aquática e jato. Foi alterada pela Portaria 6, de 17/9/2026. O texto oficial no Diário Oficial NÃO foi aberto; usei duas matérias que concordam e trechos de outras.
- O ponto morto quando a baleia chega perto está na Costa Norte. O limite de dois barcos com o terceiro a 300 m está na Rota 55.
- População: a Forbes (2/11/2026), com dados do instituto, fala em cerca de 1,5 mil nos anos 1990 e 34,5 mil em 2022. "500 nos anos 1980" não apareceu em nenhuma fonte.
- Números de 2026 (3,35%, 9,98%, 16,69%, 42 em 431, 59 e 78 encalhes) confirmados em trechos da Agência Brasil. Nada novo desde novembro; o resultado do sobrevoo não saiu.

Trocas em português (as quatro línguas, exatas, em trocas.json):
- Troca 1
  - Antes: passou de cerca de 500 animais nos anos 1980 para dezenas de milhares hoje.
  - Depois: passou de cerca de 1,5 mil animais no início dos anos 1990 para cerca de 34,5 mil em 2022, segundo o Instituto Baleia Jubarte.
- Troca 2
  - Antes: 100 metros de distância e no máximo 2 barcos
  - Depois: 100 metros de distância (160 da baleia-franca) e no máximo 2 barcos
- Troca 3
  - Antes: de 7 de agosto de 2026, atualizou
  - Depois: de 7 de agosto de 2026, alterada em 17 de setembro, atualizou
- Troca 4
  - Antes: Distância mínima de 100 metros das baleias.
  - Depois: Barco com motor engrenado: no mínimo 100 metros das jubartes e 160 metros das baleias-francas. Caiaque, prancha, nado e mergulho: no mínimo 100 metros. Moto aquática e barco a jato: no mínimo 300 metros. Velocidade máxima de 5 nós durante a observação.
- Troca 5
  - Antes: No máximo 2 embarcações ao mesmo tempo perto do mesmo grupo.
  - Depois: No máximo 2 embarcações ao mesmo tempo perto do mesmo grupo. A terceira espera a 300 metros.
- Fontes: acrescenta: Rota 55, 11/2026: as distâncias da Portaria 4, alterada pela Portaria 6 | Costa Norte, 9/2026: as novas regras para ver cetáceos | Forbes Brasil, 11/2026: a população de jubartes em três décadas

Fontes:
- https://www.rota55.com.br/brasil/2026/11/dia-mundial-contra-a-caca-as-baleias-reforca-importancia-da-protecao-dos-cetaceos-em-caraguatatuba/ (11/2026)
- https://costanorte.com.br/mundoanimal/5-nos-100-metros-e-ate-60-minutos-veja-as-novas-regras-para-avistar-cetaceos-no-brasil.html (9/2026)
- https://forbes.com.br/forbes-esg/2026/11/populacao-de-baleias-jubarte-sobe-de-15-mil-para-35-mil-em-tres-decadas/ (2/11/2026)
- https://agenciabrasil.ebc.com.br/meio-ambiente/noticia/2026-10/temporada-das-baleias-jubarte-termina-com-menos-filhotes (só trecho na busca)

## 5. Temporada antártica 2026-27 (o 9º assunto)

- Endereço: /radar/antarctic-expedition-season-2026-27
- Id: 6b09896d46bc592a9d3549d0
- Veredito: ATIVO, muda texto. A temporada está no meio: rever em janeiro, quando os esquiadores devem chegar ao Polo.
- Data de revisão: 27/11/2026 para 25/12/2026 (relido).

Conferência:
- "Mais de 100 mil devem desembarcar" estava errado: em 2025-26 foram 113.518 visitantes, mas só 85.195 desembarcaram. O site da IAATO abriu sem números; usei um escritório de advocacia (desembarques) e um guia de cruzeiros (total).
- Meghan Buchanan vai em grupo de três, não sozinha (nota dela, 28/11). Lucas Czarnecki não está na lista da ALE nem no boletim de 18/12.
- Voos ao Polo da ALE: mesmo preço, as três saídas lotadas. Último grau: US$ 84.475 e datas confirmados em trecho da Adventure Consultants.
- NÃO achei situação atual de Garnett, Gogineni, Antarctic Valkyries, trenó a vela e caiaque. O texto avisa que a situação é dada "quando conhecida".
- Não reconferidos: navio Magellan Discoverer a partir de 15/12 e peso do trenó de 75 kg.

Trocas em português (as quatro línguas, exatas, em trocas.json):
- Troca 1
  - Antes: devem desembarcar no continente.
  - Depois: devem visitar o continente, a maioria de navio.
- Troca 2
  - Antes: 5 esquiadores saem de Hercules Inlet, a cerca de 1.130 km do Polo
  - Depois: pelo menos 3 esquiadores na rota de Hercules Inlet, a cerca de 1.130 km do Polo
- Troca 3
  - Antes: a partir de US$ 66.750 por pessoa
  - Depois: a partir de US$ 66.750 por pessoa; saídas de 2026-27 lotadas
- Troca 4
  - Antes: 118.491 na temporada 2024-25
  - Depois: 113.518 na temporada 2025-26 (número preliminar)
- Troca 5
  - Antes: Segundo o levantamento do site ExplorersWeb, estas são algumas das tentativas do verão:
  - Depois: Estas são algumas das tentativas do verão, segundo o levantamento do site ExplorersWeb, a lista da operadora ALE e o boletim At the Edge of the Map. A situação é a de 18 de dezembro, quando conhecida:
- Troca 6
  - Antes: Nathan Lumb, Neeraj Choudhary, Lucas Czarnecki, Meghan Buchanan e Dirk Langer.
  - Depois: Nathan Lumb, Neeraj Choudhary e Dirk Langer estão no gelo. Choudhary tinha feito 467 km e Lumb, 373 km. Na mesma rota, em grupo de três: Meghan Buchanan. Lucas Czarnecki anunciou a travessia solo, mas não achamos confirmação de que tenha começado.
- Troca 7
  - Antes: Max Worsley e Martin Nesse.
  - Depois: Max Worsley e Martin Nesse saíram em 16 de novembro e já tinham passado da metade do caminho.
- Troca 8
  - Antes: saindo de Punta Arenas via Union Glacier.
  - Depois: saindo de Punta Arenas via Union Glacier. As três saídas de 2026-27 estão lotadas.
- Troca 9
  - Antes: Na temporada 2024-25, a IAATO, associação dos operadores de turismo antártico, registrou 118.491 visitantes. Foi mais uma temporada acima de 100 mil.
  - Depois: Na temporada 2025-26, a IAATO, associação dos operadores de turismo antártico, contou 113.518 visitantes, em número preliminar: 85.195 desembarcaram e 27.217 só viram o continente do navio. Na temporada anterior foram 118.491.
- Fontes: acrescenta: At the Edge of the Map, 18/12/2026: onde estão os esquiadores | ALE: lista de expedições de 2026 | EIN Presswire, 28/11/2026: a expedição de Meghan Buchanan
- Fontes: acrescenta: Holland & Knight, 10/2026: desembarques e regras de 2025-26 | Cruises in Antarctica, 10/2026: total preliminar da IAATO

Fontes:
- https://theedgeofthemap.substack.com/p/antarctic-skiers-push-towards-south (18/12/2026)
- https://antarctic-logistics.com/2026-expedition-roster/ (lido em 25/12/2026)
- https://antarctic-logistics.com/trip/south-pole-flights/ (lido em 25/12/2026)
- https://explorersweb.com/antarctica-2026-2027-expedition-roundup/ (15/11/2026)
- https://www.einnews.com/pr_news/958977559/meghan-buchanan-begins-700-mile-unsupported-antarctic-ski-to-raise-awareness-for-neurodivergence (28/11/2026)
- https://www.hklaw.com/en/insights/publications/2026/10/the-regulatory-landscape-of-antarctic-cruising-what-operators (10/2026)
- https://cruisesinantarctica.com/guides/can-you-visit-antarctica/ (10/2026)
- https://en.mercopress.com/2026/05/03/another-antarctica-season-of-over-100.000-visitors-according-to-iaato (3/5/2026)

## 6. Tratado do alto-mar

- Endereço: /radar/high-seas-treaty-in-force
- Id: 6b0998caf486fdd4ae940394
- Veredito: ATIVO, muda texto. Próxima revisão logo depois de 22/1/2027, fim da primeira conferência.
- Data de revisão: 27/11/2026 para 25/12/2026 (relido).

Conferência:
- 137 partes em 14/12/2026 (Monaco Life, citando a ONU; um levantamento de dados da ONU mostra 18 entradas entre 8 e 15/12, e 119 + 18 = 137). A página da ONU não foi aberta.
- A primeira conferência é de 11 a 22/1/2027, em Nova York. Não se espera criar santuário nela, como a página já dizia.
- Estados Unidos: assinaram e não ratificaram, confirmado.

Trocas em português (as quatro línguas, exatas, em trocas.json):
- Troca 1
  - Antes: e em junho elas já eram 89.
  - Depois: e em 14 de dezembro de 2026 já eram 137 partes.
- Troca 2
  - Antes: 89 em junho de 2026
  - Depois: 137 partes em 14/12/2026
- Troca 3
  - Antes: primeira conferência das partes; santuários
  - Depois: primeira conferência das partes, em Nova York, de 11 a 22/1/2027; santuários
- Troca 4
  - Antes: a primeira conferência das partes precisa montar
  - Depois: a primeira conferência das partes, de 11 a 22 de janeiro de 2027, em Nova York, precisa montar
- Fontes: acrescenta: Monaco Life, 24/12/2026: 137 partes e a primeira conferência | High Seas Alliance, 10/12/2026: datas da COP1

Fontes:
- https://monacolife.net/the-high-seas-treaty-faces-its-first-major-test-as-governments-prepare-for-historic-cop/ (24/12/2026)
- https://highseasalliance.org/2026/12/10/bbnj-cop-1-is-coming-up/ (10/12/2026)
- https://3news.com/news/world/ghana-high-seas-treaty-ratification-africa (8/12/2026)

## 7. Chiricahua

- Endereço: /radar/chiricahua-new-national-park
- Id: 6b0997e9f486fdd4ae93a4a4
- Veredito: ATIVO, muda texto: a página promete trilhas vazias, e o parque bateu recorde de visitas.
- Data de revisão: 27/11/2026 para 25/12/2026 (relido).

Conferência:
- Novembro de 2026: 19.467 visitantes, recorde para o mês (USA Today no Yahoo). O parque prevê lotação no fim de dezembro e em todo o mês de março.
- Limite de 24 pés e proibição de reboque depois do camping: regra oficial do parque.
- Confirmados: 20/10/2026, 64º parque, 12 mil acres, limites e regras iguais, sem verba própria.

Trocas em português (as quatro línguas, exatas, em trocas.json):
- Troca 1
  - Antes: É uma boa notícia para quem procura trilhas com pouca gente. Também abre um debate
  - Depois: O novo nome já atrai muito mais gente: novembro de 2026 teve quase 20 mil visitantes, recorde para o mês. Também abre um debate
- Troca 2
  - Antes: só um camping pequeno.
  - Depois: só um camping pequeno. Depois do camping, a estrada não aceita reboques nem veículos com mais de 7,3 metros (24 pés).
- Troca 3
  - Antes: Primavera e outono são as melhores épocas.
  - Depois: Primavera e outono são as melhores épocas. Mas o parque prevê estacionamentos e trilhas lotados no fim de dezembro e em todo o mês de março.
- Troca 4
  - Antes: Vá em dia de semana para pegar as trilhas mais vazias enquanto o novo status ainda é novidade.
  - Depois: Vá em dia de semana e chegue cedo: há relatos de estacionamento cheio já às 9h.
- Fontes: acrescenta: National Park Service: perguntas frequentes, com previsão de lotação | National Park Service: limites de veículos | Yahoo News, 13/12/2026: recorde de visitas em novembro | Axios, 11/12/2026: movimento e dinheiro no novo parque

Fontes:
- https://www.nps.gov/chir/faqs.htm (lido em 25/12/2026, cópia de 24/12)
- https://www.nps.gov/chir/learn/management/lawsandpolicies.htm (cópia de 5/11/2026)
- https://www.yahoo.com/news/us/articles/visitors-flock-nations-newest-national-100310521.html (13/12/2026)
- https://www.axios.com/local/boulder/2026/12/11/arizona-chiricahua-national-park-tourism-funding (11/12/2026)

## 8. Novas áreas protegidas no Brasil

- Endereço: /radar/new-protected-areas-brazil-2026
- Id: 6b09997642f9aaefbbd64f80
- Veredito: ATIVO, muda texto, com notícia boa de dezembro.
- Data de revisão: 27/11/2026 para 25/12/2026 (relido).

Conferência:
- Os 13 e 1,8 milhão de hectares são de junho de 2026. Depois vieram quatro reservas no Amazonas (8/9) e, em 9/12, 12 reservas particulares e o mosaico Veadeiros-Paranã.
- Albardão: conselho em formação, plano de manejo só em 2029 ou 2030, cinco projetos na Câmara e um no Senado contra o decreto (Agência Brasil, 17/11).
- Trânsito na praia: permitido até o plano de manejo, segundo o ICMBio. A página é de março de 2026 e não achei aviso mais novo.
- Áreas de Sete Cidades e Serra das Confusões confirmadas. Não reconferido: 26,7% da zona marinha protegida.

Trocas em português (as quatro línguas, exatas, em trocas.json):
- Troca 1
  - Antes: Entre 2023 e 2026, o país criou 13 unidades de conservação, com cerca de 1,8 milhão de hectares.
  - Depois: De 2023 a junho de 2026, o governo federal criou 13 unidades de conservação, com cerca de 1,8 milhão de hectares. Em setembro vieram mais quatro reservas no Amazonas. Em 9 de dezembro, foram reconhecidas 12 reservas particulares e o mosaico Veadeiros-Paranã, que reúne 51 áreas protegidas em Goiás, entre elas o Parque Nacional da Chapada dos Veadeiros.
- Troca 2
  - Antes: e as regras de uso ainda estão sendo definidas.
  - Depois: e há projetos no Congresso para anular o decreto. A pesca é proibida dentro do parque. As regras de visita dependem do plano de manejo, que o ICMBio prevê para 2029 ou 2030.
- Troca 3
  - Antes: e respeite as áreas de aves e de desova.
  - Depois: e respeite as áreas de aves e de desova. Segundo o ICMBio, o trânsito na praia continua permitido até sair o plano de manejo; confirme antes de ir.
- Fontes: acrescenta: Agência Brasil, 17/11/2026: como está o parque do Albardão | ICMBio: principais dúvidas sobre o Albardão | Conexão Planeta, 9/2026: quatro reservas no Amazonas | Conexão Planeta, 11/12/2026: 12 reservas particulares e mosaico Veadeiros-Paranã

Fontes:
- https://agenciabrasil.ebc.com.br/meio-ambiente/noticia/2026-11/parque-do-albardao-de-cemiterio-marinho-esperanca-de-santuario (17/11/2026)
- https://www.gov.br/icmbio/pt-br/assuntos/noticias/ultimas-noticias/icmbio-responde-as-principais-duvidas-sobre-o-albardao (3/2026)
- https://conexaoplaneta.com.br/blog/lula-cria-quatro-reservas-no-amazonas-e-amplia-parque-nacional-no-piaui/ (9/9/2026)
- https://conexaoplaneta.com.br/blog/tres-biomas-brasileiros-ganham-protecao-integral-com-12-novas-reservas-particulares/ (11/12/2026)

## 9. Sistema Nacional de Trilhas

- Endereço: /radar/brazil-national-trails-system
- Id: 6b099858f5b13c39fef47092
- Veredito: ATIVO, muda texto. Não houve fato novo do sistema desde 27/11; são dois acertos.
- Data de revisão: 27/11/2026 para 25/12/2026 (relido).

Conferência:
- São 205 trilhas planejadas, não prontas. O Meio Ambiente fala em mais de 16 mil km implantados; o Turismo fala em mais de 7 mil km sinalizados. Quem caminha precisa saber que nem tudo está marcado.
- Trilha Amazônia Atlântica: nota do ministério de 2/7/2026 fala em cerca de mil km sinalizados até os Lençóis. Em setembro, o Ministério do Turismo ainda usava 468 km (trecho do Pará). Os dois números ficam no texto.
- O resumo do cartão diz "mais de 16 mil km abertos". Não mudei; se quiserem, "implantados" é a palavra do governo.
- Não reconferidos: quilometragem das cinco trilhas da lista e a caminhada do Chuí ao Oiapoque.

Trocas em português (as quatro línguas, exatas, em trocas.json):
- Troca 1
  - Antes: A rede reúne cerca de 205 trilhas, com 41,5 mil km planejados e 16,2 mil km já implantados. Todas usam a mesma sinalização: uma pegada
  - Depois: A rede prevê cerca de 205 trilhas, com 41,5 mil km planejados e 16,2 mil km já implantados, segundo o Ministério do Meio Ambiente. Nem todo trecho está marcado: o Ministério do Turismo fala em mais de 7 mil km sinalizados. A marca é a mesma em todo o país: uma pegada
- Troca 2
  - Antes: e o app eTrilhas ajuda na navegação.
  - Depois: e o app eTrilhas ajuda na navegação. Em julho de 2026, o Ministério do Meio Ambiente informou que a sinalização já soma cerca de mil quilômetros, de Belém ao Parque Nacional dos Lençóis Maranhenses.
- Fontes: acrescenta: Panrotas, 6/2026: quilômetros sinalizados | Sou News, com nota do ministério, 2/7/2026: mil quilômetros na Amazônia Atlântica

Fontes:
- https://www.gov.br/icmbio/pt-br/assuntos/noticias/ultimas-noticias/governo-federal-institui-sistema-nacional-de-trilhas-e-transforma-rede-em-politica-publica-permanente (11/6/2026)
- https://www.panrotas.com.br/mercado/economia-e-politica/2026/06/governo-cria-sistema-nacional-de-trilhas-para-fortalecer-o-ecoturismo_229382.html (12/6/2026)
- https://sounews.com.br/trilha-amazonia-atlantica-passa-a-contar-com-1-000-quilometros-totalmente-sinalizados-entre-o-para-e-o-maranhao/ (2/7/2026)

## Vistos de passagem, fora da tarefa

- wildlife-comebacks-2026 tem atu 12/12 em radar-dados.json, mas o corpo de 22/12 ainda diz "Fatos conferidos em 27 de novembro de 2026". Conferir se foi mesmo relido em 12/12; se não foi, está na mesma situação dos 9.
- himalaya-trekking-disasters-2026 (5/12) e bird-flu-subantarctic-wildlife (6/12) vencem em 4 e 5/1/2027.
