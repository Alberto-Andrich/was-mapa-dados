# Radar WAS: segunda leitura de 25/12/2026

Nada foi publicado nem gravado no CMS. v1/ não foi tocado.

## Resultado

- Os 9 assuntos foram aprovados; 8 com alguma mudança de texto e 1 (alto-mar) só com fonte a mais.
- Eram 288 linhas em trocas.json; são 292 em trocas-final.json (73 por língua): 252 no corpo, 36 de data e 4 da descrição do Everest. As 4 novas são o aviso ao leitor nas regras de baleias.
- As versões en, es e fr das trocas foram lidas inteiras e recebem o mesmo conteúdo do português. Detalhe por língua em trocas-final.json.
- O texto anterior e as fontes da primeira leitura estão em RELEITURA.md. Onde os dois diferem, vale este arquivo e trocas-final.json.

## Arquivos

- ferramentas/cms/fila/radar-releitura-1.json: 20 itens (viajar, Everest, Coast to Coast, jubartes, Chiricahua, 4 línguas cada).
- ferramentas/cms/fila/radar-releitura-2.json: 16 itens (Antártica, alto-mar, áreas protegidas, trilhas).
- ferramentas/radar-2026-12-25/radar-dados-novo.json: dados das abas, prontos.
- ferramentas/radar-2026-12-25/trocas-final.json e montar-fila.py: a lista final e o programa que gera e prova tudo.

## Ordem para aplicar

1. Rodar o workflow "CMS gravar" com radar-releitura-1.json em modo teste e depois gravar. Repetir com a 2. O modo teste só lê e faz a cópia; a trava das trocas roda nos dois modos. Se algum "antes" não existir uma única vez no texto atual, nada é gravado.
2. Publicar só o espelho e olhar uns 2 ou 3 assuntos, no claro e no escuro, em pelo menos duas línguas.
3. Só depois copiar radar-dados-novo.json por cima de v1/radar/radar-dados.json. Antes, conferir que o atual ainda tem versao 2026-12-20; se outro já mexeu, rodar montar-fila.py de novo.
4. radar-fr.json não precisa mudar: títulos e resumos são os mesmos.
5. O índice da busca (v1/busca/indice.json) ainda diz 492 licenças no Everest, nas 4 línguas. Corrigir na próxima geração do índice.

radar-dados.json é arquivo VIVO: o endereço está fixo em radar-home-1.0.14.js e a rotina de 20/12 já o atualizou no lugar (ver backup-webflow/radar-rotina-2026-12-20/LEIA.md). Uma versão com outro nome não seria lida. Mudam só 9 datas e o campo versao.

Efeito nas abas: "Última semana" passa a mostrar os 9 assuntos relidos, mais o El Niño até 26/12.

## Como desfazer

- CMS: o workflow guarda a cópia de antes em backup-webflow/cms-gravar/radar-releitura-1-HHMM.json.gz (e -2). Essa cópia é uma lista: para gravar de volta, montar {"colecao": "6b0980a99af63138cccd2430", "itens": [...]} com id, cmsLocaleId e, em fieldData, só corpo, atualizado-em, revisar-ate e, no Everest, descricao-seo. Depois publicar o espelho.
- radar-dados.json: voltar o arquivo anterior pelo git.

## O que foi provado por script

- Cada "antes" existe uma única vez no texto guardado de 22/12, no original e na sequência das trocas.
- O texto novo é igual ao antigo com só os pedaços trocados: nada além muda, as fotos são as mesmas e as etiquetas HTML fecham igual.
- O próprio gravar.py rodou com um CMS de mentira: 36 itens gravados e conferidos iguais; com o texto alterado de propósito, a trava recusou tudo.
- Em radar-dados-novo.json, desfazendo as 9 datas e a versao, volta-se exatamente ao arquivo atual.

## Vereditos, assunto por assunto

As correções abaixo são as da segunda leitura, em português.

### 1. Viajar em tempos de tensão

/radar/travel-safely-in-tense-times

**APROVADO COM MUDANÇAS. Aplicar primeiro; se passar de 27/12, reler alerta e voos antes.**

- Alerta americano de 22/12: confirmado em quatro veículos, além da Gulf News (Geo News, Times of Oman, The News, Roya). Nível 3 para os seis países: The National de 24/12 (aberto) e páginas do travel.state.gov vistas em busca (Emirados, Catar, Kuwait e Omã, em versões de março).
- Itamaraty: a lista de dois níveis de julho segue sendo a última achada (repetida pelo Jornal Opção em 30/8). A página oficial não foi aberta. O texto diz isso.
- Retirado: "Dubai e Doha operavam perto do normal e Abu Dhabi tinha atrasos". Só o IBTimes dizia, e pode dar falsa segurança. Também saiu o Kuwait da lista de rotas suspensas: só uma fonte. Riade e Dammam têm duas (Khaleej Times de 12/12 e IBTimes de 24/12, abertos).
- Devolvido ao texto: os ataques no Bahrein, no Kuwait e na Arábia Saudita, que a primeira proposta tinha apagado e o alerta de 22/12 ainda cita.
- Filas no EES: as associações dizem que a espera PASSA de 60 a 90 minutos, não que fica nesse intervalo.
- ETIAS no 2º trimestre de 2027: confirmado (VisasNews, IMI Daily e Travel Tomorrow citam a nota do documento da Comissão de 1/12).

Mudanças em relação à primeira proposta:
- Primeira proposta: Na atualização de julho, o Itamaraty informou que, naquele momento, não havia restrições às conexões aéreas em Jordânia, Catar, Kuwait, Emirados, Bahrein e Arábia Saudita. Isso não garante o voo de hoje: no Natal de 2026, segundo a imprensa, Dubai e Doha operavam perto do normal e Abu Dhabi tinha atrasos, mas várias companhias mantinham suspensas rotas para Riade, Dammam e Kuwait. Até 25 de dezembro não achamos alerta mais novo do Itamaraty, e a página oficial não abriu para nós: confira lá a versão atual antes de comprar.
  - Ficou: Na atualização de julho, o Itamaraty informou que, naquele momento, não havia restrições às conexões aéreas em Jordânia, Catar, Kuwait, Emirados, Bahrein e Arábia Saudita. Isso não garante o voo de hoje: na semana do Natal de 2026, segundo a imprensa, Emirates, Etihad e outras companhias mantinham suspensos voos para Riade e Dammam, na Arábia Saudita, e havia rotas cortadas em outros países do Golfo. Confirme com a companhia antes de comprar e de novo antes de sair de casa. Até 25 de dezembro não achamos alerta mais novo do Itamaraty, mas não conseguimos abrir a página oficial: confira lá a versão atual.
- Primeira proposta: Em 22 de dezembro de 2026, os Estados Unidos publicaram novo alerta de segurança para o Oriente Médio. Pediram vigilância redobrada, por causa do risco maior de ataques armados dos houthis, apoiados pelo Irã, e de ações do Irã contra alvos do governo americano. Avisaram que a situação pode piorar depressa e que pode haver cancelamento de voos e fechamento de espaço aéreo. No sistema americano, em 24 de dezembro, Emirados, Catar, Kuwait, Bahrein, Arábia Saudita e Omã estavam no nível 3 de 4: reconsidere a viagem. Omã não aparece na lista do Itamaraty de julho.
  - Ficou: Em 22 de dezembro de 2026, os Estados Unidos publicaram novo alerta de segurança para o Oriente Médio. Pediram vigilância redobrada, por causa do risco maior de ataques armados dos houthis, apoiados pelo Irã, e de ações do Irã contra alvos do governo americano. O alerta cita ataques do Irã que afetaram bens americanos no Bahrein e no Kuwait e ataques dos houthis a estruturas civis na Arábia Saudita. Avisaram que a situação pode piorar depressa e que pode haver cancelamento de voos e fechamento de espaço aéreo. No sistema americano, em 24 de dezembro, Emirados, Catar, Kuwait, Bahrein, Arábia Saudita e Omã estavam no nível 3 de 4: reconsidere a viagem. Omã não aparece na lista do Itamaraty de julho.
- Primeira proposta: Conte com fila: em 17 de dezembro de 2026, associações de aeroportos e companhias aéreas falavam em 60 a 90 minutos de espera em grandes aeroportos e em mais de três horas em alguns. Deixe uma folga grande nas conexões.
  - Ficou: Conte com fila: em 17 de dezembro de 2026, associações de aeroportos e companhias aéreas disseram que a espera passa com frequência de 60 a 90 minutos em muitos grandes aeroportos e chega a mais de três horas em alguns. Deixe uma folga grande nas conexões.
- Fontes a mais: [Khaleej Times, 12/12/2026: voos entre os Emirados e a Arábia Saudita](https://www.khaleejtimes.com/world/mena/uae-saudi-flights-some-airlines-resume-services-as-cancellations-continue) | [Geo News, 12/2026: o que cita o alerta americano de 22/12](https://www.geo.tv/latest/696196-us-issues-fresh-security-alert-for-middle-east-warns-of-possible-attacks-flight-cancellations)

### 2. Everest

/radar/everest-costlier-crowded

**APROVADO COM MUDANÇAS.**

- 495 licenças: confirmado pelo Departamento de Turismo no fechamento da temporada (Nepal News, 10/6/2026) e por Alan Arnette. 492 era a parcial de 8/5.
- Cartão do Khumbu: 3 mil rupias em Himal Press, Nepal Mother House e Uncover Nepal; mas o eKantipur de 2/2025 e vários guias ainda dizem 2 mil. O texto agora avisa e manda contar com o valor maior.
- Guia no Khumbu: a disputa é de 2023 (Kathmandu Post) e não há decisão que a encerre. "Seguem em conflito" virou "não achamos decisão que resolva".
- Áreas restritas, guia e agência obrigatórios: confirmado em Himalayan Times, myRepublica e Kathmandu Post.
- Pico de 7 mil metros: passou na câmara alta em 9/2/2026; em julho foi para a comissão da outra câmara. Sem aprovação final achada.

Mudanças em relação à primeira proposta:
- Primeira proposta: mediante um cartão próprio, que custa 3 mil rupias desde julho de 2024 (2 mil para cidadãos da China e dos países do sul da Ásia que formam a SAARC). Mas o Nepal Tourism Board mantém rotas do Everest na lista das que exigem guia, e as duas posições seguem em conflito. Confirme com os dois antes de viajar. Ir com guia licenciado é a escolha mais segura.
  - Ficou: mediante um cartão próprio. Desde julho de 2024 ele custa 3 mil rupias, ou 2 mil para cidadãos da China e dos países da SAARC, no sul da Ásia. Alguns guias ainda citam 2 mil para todos: conte com o valor maior. Já o Nepal Tourism Board incluiu trilhas da região na lista das que exigem guia, e não achamos decisão que resolva o conflito entre os dois. Confirme com ambos antes de viajar. Ir com guia licenciado é a escolha mais segura.
- Fontes a mais: [Kathmandu Post, 3/4/2023: a disputa sobre o guia na região do Everest](https://kathmandupost.com/money/2023/04/03/everest-region-nepal-tourism-board-dispute-over-solo-trek-ban-heats-up)

### 3. Coast to Coast

/radar/coast-to-coast-national-trail

**APROVADO COM MUDANÇAS.**

- St Bees: a ordem até 29/1/2028 está no aviso oficial da Cumberland Council (aberto); 3 km e desvio disponível em Cumbria Crack (13/5/2026) e Wainwright Society (7/2026).
- "Siga o desvio sinalizado" virou "siga o desvio oficial, no mapa do site": só um morador, num fórum (Rick Steves), diz que há placas. A National Trails manda ver o mapa.
- Anglers’ Crag: o parque (página aberta) fala em cerca de seis semanas de fechamento, com placa no local; não em "dias de trabalho". Margem norte é a alternativa oficial.
- Acrescentado: a travessia da rodovia A19. A National Trails (página aberta) diz que a rota oficial não a cruza a pé perto de Ingleby Arncliffe e dá um desvio sinalizado. É uma via de pista dupla, com quatro faixas, e a página não falava dela.

Mudanças em relação à primeira proposta:
- Primeira proposta: Desvio logo no começo: cerca de 3 km do caminho da falésia, entre St Bees South Head e Fleswick Bay, estão fechados desde dezembro de 2025 por desabamento, e a ordem de fechamento vale até 29 de janeiro de 2028. Siga o desvio sinalizado e não entre no trecho fechado. / Obra em Ennerdale Water: até o fim de março de 2027, a trilha da margem sul em Anglers’ Crag pode fechar nos dias de trabalho. Nesses dias, vá pela margem norte. / Antes de sair, veja os avisos em nationaltrail.co.uk. / Reserve as pousadas
  - Ficou: Desvio logo no começo: cerca de 3 km do caminho da falésia, entre St Bees South Head e Fleswick Bay, estão fechados desde dezembro de 2025 por desabamento, e a ordem de fechamento vale até 29 de janeiro de 2028. Não entre no trecho fechado: siga o desvio oficial, que aparece no mapa do site nationaltrail.co.uk. / Obra em Ennerdale Water: a trilha da margem sul, em Anglers’ Crag, deve fechar por cerca de seis semanas, em algum período entre meados de novembro de 2026 e o fim de março de 2027. A sinalização no local avisa se ela está aberta. Se estiver fechada, vá pela margem norte. / Rodovia A19: a rota oficial não atravessa a pista a pé perto de Ingleby Arncliffe. Use o desvio sinalizado pela ponte Black Swan. / Antes de sair, veja os avisos em nationaltrail.co.uk. / Reserve as pousadas

### 4. Jubartes

/radar/humpback-whales-few-calves-2026

**APROVADO COM MUDANÇAS.**

- 100 m, 160 m (franca), 300 m (hidrojato), 100 m (caiaque, nado, mergulho), 5 nós, 60 e 30 minutos: iguais em três matérias abertas (Atlas Público, Costa Norte, Rota 55). O texto oficial não foi achado; a página agora diz isso ao leitor.
- Retirada a data "17 de setembro" da Portaria 6: não está na matéria citada nem em outra fonte. Ficou "alterada depois pela Portaria Conjunta nº 6/2026" (só Rota 55).
- Retirado "a terceira espera a 300 metros": só a Rota 55 diz. Ficou "espere de longe", que é seguro de qualquer jeito.
- População: Agência Brasil fala em 1,5 mil a 2 mil no começo dos anos 1990; 34,5 mil em 2022 já estava na página. "500 nos anos 1980" não apareceu em lugar nenhum.

Mudanças em relação à primeira proposta:
- Primeira proposta: de 7 de agosto de 2026, alterada em 17 de setembro, atualizou
  - Ficou: de 7 de agosto de 2026, alterada depois pela Portaria Conjunta nº 6/2026, atualizou
- Primeira proposta: No máximo 2 embarcações ao mesmo tempo perto do mesmo grupo. A terceira espera a 300 metros.
  - Ficou: No máximo 2 embarcações ao mesmo tempo perto do mesmo grupo. Se já houver duas, espere de longe até uma delas sair.
- Fontes a mais: [Atlas Público: as distâncias e os tempos da Portaria Conjunta nº 4/2026](https://atlaspublico.com.br/noticias/ibama-e-icmbio-editam-nova-regra-para-observacao-de-78988)
- Primeira proposta: (não havia; troca nova sobre "até ela se afastar.")
  - Ficou: até ela se afastar. / Estas regras vêm de reportagens sobre a portaria: não conseguimos abrir o texto oficial. Parques como o de Abrolhos podem ter regras próprias. Confirme com o ICMBio ou com o operador antes de sair.

### 5. Chiricahua

/radar/chiricahua-new-national-park

**APROVADO COM MUDANÇAS.**

- 19.467 visitantes em novembro, recorde do mês: confirmado (Yahoo/USA Today, aberto). A mesma matéria diz que não é certo quanto disso vem do novo nome; por isso saiu "o novo nome já atrai".
- Retirado "estacionamento cheio já às 9h": não achei na matéria do Yahoo. Entrou o que o parque diz (página oficial, cópia de 24/12). O link da Axios saiu porque não a abri e nada mais depende dela.
- Limite de 24 pés e proibição de reboque depois do camping: confirmado na regra oficial do parque.

Mudanças em relação à primeira proposta:
- Primeira proposta: O novo nome já atrai muito mais gente: novembro de 2026 teve quase 20 mil visitantes, recorde para o mês. Também abre um debate
  - Ficou: O movimento já cresceu muito: novembro de 2026 teve quase 20 mil visitantes, recorde para o mês. Também abre um debate
- Primeira proposta: Vá em dia de semana e chegue cedo: há relatos de estacionamento cheio já às 9h.
  - Ficou: Vá em dia de semana e chegue cedo: segundo o parque, é difícil estacionar em fins de semana e feriados de outubro a abril.
- Fontes retiradas ou renomeadas: [Axios, 11/12/2026: movimento e dinheiro no novo parque](https://www.axios.com/local/boulder/2026/12/11/arizona-chiricahua-national-park-tourism-funding)

### 6. Antártica

/radar/antarctic-expedition-season-2026-27

**APROVADO COM MUDANÇAS PEQUENAS.**

- Esquiadores, datas e quilômetros: iguais ao boletim de 18/12 (aberto). Voos da ALE: três saídas, US$ 66.750, todas lotadas (página aberta).
- 85.195 mais 27.217 não soma 113.518: os outros cerca de 1.100 são visitantes do interior. O texto agora diz.
- Meghan Buchanan em grupo de três: só a nota dela mesma; o texto atribui.

Mudanças em relação à primeira proposta:
- Primeira proposta: Nathan Lumb, Neeraj Choudhary e Dirk Langer estão no gelo. Choudhary tinha feito 467 km e Lumb, 373 km. / Na mesma rota, em grupo de três: Meghan Buchanan. Lucas Czarnecki anunciou a travessia solo, mas não achamos confirmação de que tenha começado.
  - Ficou: Nathan Lumb, Neeraj Choudhary e Dirk Langer estão no gelo. Choudhary tinha feito 467 km e Lumb, 373 km. / Na mesma rota, em grupo de três: Meghan Buchanan, segundo o anúncio da própria expedição. Lucas Czarnecki anunciou a travessia solo, mas não achamos confirmação de que tenha começado.
- Primeira proposta: Na temporada 2025-26, a IAATO, associação dos operadores de turismo antártico, contou 113.518 visitantes, em número preliminar: 85.195 desembarcaram e 27.217 só viram o continente do navio. Na temporada anterior foram 118.491.
  - Ficou: Na temporada 2025-26, a IAATO, associação dos operadores de turismo antártico, contou 113.518 visitantes, em número preliminar: 85.195 desembarcaram, 27.217 só viram o continente do navio e os demais foram ao interior. Na temporada anterior foram 118.491.

### 7. Tratado do alto-mar

/radar/high-seas-treaty-in-force

**APROVADO SEM MUDANÇA DE TEXTO.**

- 137 partes e conferência de 11 a 22/1/2027 em Nova York: confirmado no Earth Negotiations Bulletin (IISD), mais Pew e UNEP FI para as datas. Entrou como fonte.

Mudanças em relação à primeira proposta:
- Fontes a mais: [Earth Negotiations Bulletin (IISD): a primeira conferência e as 137 partes](https://enb.iisd.org/marine-biodiversity-beyond-national-jurisdiction-bbnj-cop1)

### 8. Áreas protegidas

/radar/new-protected-areas-brazil-2026

**APROVADO, com ajuste de língua.**

- Quatro reservas (8/9), 12 reservas particulares e mosaico de 51 áreas (9/12): confirmados em várias fontes (Agência Brasil, Canal Rural, decretos).
- Albardão: ICMBio (página aberta, atualizada em 26/10/2026) confirma trânsito na praia permitido até o plano de manejo e pesca proibida no parque; Agência Brasil confirma os projetos no Congresso e a previsão de 2029-2030.
- Um caderno do ICMBio de 16/12/2026 parece somar 18 unidades e 2,52 milhões de hectares de 2023 a 2026 (contando ampliações). Vi só em trecho de busca, por isso não entrou. Conferir na próxima revisão.

Mudanças em relação à primeira proposta:
- Fontes a mais: [ICMBio, atualizado em 26/10/2026: principais dúvidas sobre o Albardão](https://www.gov.br/icmbio/pt-br/assuntos/noticias/ultimas-noticias/icmbio-responde-as-principais-duvidas-sobre-o-albardao)
- Fontes retiradas ou renomeadas: [ICMBio: principais dúvidas sobre o Albardão](https://www.gov.br/icmbio/pt-br/assuntos/noticias/ultimas-noticias/icmbio-responde-as-principais-duvidas-sobre-o-albardao)

### 9. Sistema Nacional de Trilhas

/radar/brazil-national-trails-system

**APROVADO COM MUDANÇA.**

- 205 trilhas, 41,5 mil e 16,2 mil km: Agência Gov. Mais de 7 mil km sinalizados: Panrotas e Diário do Turismo.
- Mil quilômetros sinalizados até os Lençóis: só a nota do ministério, republicada pela Sou News. Em 22/9 o Ministério do Turismo ainda falava em 468 km. Quem caminha pode confiar em placa que não existe: o texto agora mostra os dois números e manda confirmar.

Mudanças em relação à primeira proposta:
- Primeira proposta: e o app eTrilhas ajuda na navegação. Em julho de 2026, o Ministério do Meio Ambiente informou que a sinalização já soma cerca de mil quilômetros, de Belém ao Parque Nacional dos Lençóis Maranhenses.
  - Ficou: e o app eTrilhas ajuda na navegação. Em julho de 2026, uma nota do Ministério do Meio Ambiente falava em cerca de mil quilômetros sinalizados, de Belém ao Parque Nacional dos Lençóis Maranhenses. Em setembro, porém, o Ministério do Turismo ainda divulgava só os 468 km do Pará: confirme no eTrilhas antes de seguir pelo Maranhão.
- Fontes a mais: [Agência Gov, 22/9/2026: os 468 km da Trilha Amazônia Atlântica no Pará](https://agenciagov.ebc.com.br/noticias/202609/trilha-amazonia-atlantica-impulsiona-ecoturismo-no-para-em-corredor-que-liga-belem-a-serra-do-piria)

## wildlife-comebacks-2026: sem troca

O corpo guardado em 20 e em 22/12 é o de novembro: diz "conferidos em 27 de novembro" e não fala da baleia-sei nem do órix-da-arábia. Em 12/12 só mudou o resumo do cartão, em radar-dados.json. Não há sinal de que os fatos da página foram relidos, então a data do corpo está certa e fica como está. O cartão é que promete uma notícia que a página não traz.

O fato do cartão é verdadeiro: a IUCN anunciou em 3/12/2026 a baleia-sei como "vulnerável" e o órix-da-arábia como "quase ameaçado" (https://iucn.org/node/48190). Falta pôr isso no corpo, nas 4 línguas, e reler a página inteira. Só então a data muda.

## Fontes da segunda leitura (vistas em 25/12/2026)

Abertas (às vezes em cópia guardada de dias antes):
- https://www.thenationalnews.com/news/uae/2026/12/24/latest-advice-on-travel-to-uae-as-us-updates-guidance-over-regional-war/ (24/12/2026)
- https://www.ibtimes.com.au/gulf-airports-christmas-travel-flight-disruptions-1881738 (24/12/2026)
- https://www.khaleejtimes.com/world/mena/uae-saudi-flights-some-airlines-resume-services-as-cancellations-continue (12/12/2026)
- https://uncovernepal.com/insights/solo-trekking-nepal-guide-rule/ (24/12/2026)
- https://publicnoticeportal.uk/notice/traffic-and-roads/6a3bd04097cf651152090a33 (24/6/2026)
- https://www.nationaltrail.co.uk/en_GB/trails/coast-to-coast/trail-information/ (cópia de 25/12)
- https://lakedistrict.gov.uk/explore/plan-your-visit/rights-of-way-access/temporary-closures-of-rights-of-way/current-traffic-regulation-orders-and-notices/ (29/10/2026)
- https://atlaspublico.com.br/noticias/ibama-e-icmbio-editam-nova-regra-para-observacao-de-78988 (sobre o Diário Oficial de 11/8/2026)
- https://costanorte.com.br/mundoanimal/5-nos-100-metros-e-ate-60-minutos-veja-as-novas-regras-para-avistar-cetaceos-no-brasil.html (12/9/2026)
- https://www.rota55.com.br/brasil/2026/11/dia-mundial-contra-a-caca-as-baleias-reforca-importancia-da-protecao-dos-cetaceos-em-caraguatatuba/ (8/11/2026)
- https://www.nps.gov/chir/faqs.htm (cópia de 24/12) e https://www.nps.gov/chir/learn/management/lawsandpolicies.htm (regra de 9/1/2026, cópia de 5/11)
- https://www.yahoo.com/news/us/articles/visitors-flock-nations-newest-national-100310521.html (13/12/2026)
- https://theedgeofthemap.substack.com/p/antarctic-skiers-push-towards-south (18/12/2026)
- https://antarctic-logistics.com/trip/south-pole-flights/
- https://www.gov.br/icmbio/pt-br/assuntos/noticias/ultimas-noticias/icmbio-responde-as-principais-duvidas-sobre-o-albardao (atualizada em 26/10/2026)
- https://agenciabrasil.ebc.com.br/meio-ambiente/noticia/2026-11/parque-do-albardao-de-cemiterio-marinho-esperanca-de-santuario (17/11/2026)
- https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12868.htm (6/3/2026)

Só em trecho de busca:
- https://www.geo.tv/latest/696196-us-issues-fresh-security-alert-for-middle-east-warns-of-possible-attacks-flight-cancellations (alerta de 22/12/2026)
- https://timesofoman.com/article/180720-us-urges-heightened-vigilance-for-americans-in-middle-east-amid-tensions (23/12/2026)
- https://visasnews.com/en/european-commission-now-plans-to-launch-etias-between-april-and-june-2027/ (21/12/2026)
- https://skift.com/2026/12/17/airlines-and-airports-warn-europes-border-crisis-is-far-from-over/ (17/12/2026)
- https://english.nepalnews.com/?p=218802 (10/6/2026: 495 licenças)
- https://en.himalpress.com/?p=65567 (23/7/2024)
- https://kathmandupost.com/money/2023/04/03/everest-region-nepal-tourism-board-dispute-over-solo-trek-ban-heats-up (3/4/2023)
- https://thehimalayantimes.com/nepal/solo-trekkers-allowed-in-restricted-areas-with-new-permit-rules (3/2026)
- https://cumbriacrack.com/2026/05/13/council-working-to-reopen-cumbrian-coastal-path-after-landslips/ (13/5/2026)
- https://www.wainwright.org.uk/navigation-news/ (7/2026)
- https://jornalgrandebahia.com.br/2026/11/baleias-jubarte-passam-de-15-mil-para-35-mil-no-brasil-mas-queda-de-filhotes-em-2026-preocupa-pesquisadores/ (11/2026)
- https://enb.iisd.org/marine-biodiversity-beyond-national-jurisdiction-bbnj-cop1 (sem data visível)
- https://travelbinger.com/5-things-polar-travelers-should-know-as-antarctic-ice-grows (números da IAATO)
- https://www.canalrural.com.br/politica/icmbio-cria-12-novas-rppns-e-amplia-protecao-sobre-53-mil-hectares/ (12/2026)
- https://agenciagov.ebc.com.br/noticias/202609/trilha-amazonia-atlantica-impulsiona-ecoturismo-no-para-em-corredor-que-liga-belem-a-serra-do-piria (22/9/2026)
- https://iucn.org/node/48190 (3/12/2026)

## O que NÃO foi conferido

- A página oficial do Itamaraty e o texto oficial das Portarias 4 e 6 no Diário Oficial.
- O texto atual do CMS: a prova usou a cópia de 22/12. Se o corpo mudou desde então num trecho trocado, a trava recusa e é só refazer.
- O valor atual de revisar-ate em 8 assuntos (só o do Chiricahua foi visto: 31/3/2027). O campo existe na coleção.
- Fatos antigos que as trocas não mudam: serviços consulares, exclusões do seguro, idade de 12 anos no EES, taxa e isenções do ETIAS, preço do último grau, navio Magellan Discoverer, 26,7% de mar protegido, quilometragem das cinco trilhas.
- Aparência no navegador, claro e escuro. As trocas usam só classes que a página já tem.
