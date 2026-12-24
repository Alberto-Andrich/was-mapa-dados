# Segunda leitura, terceira rodada, primeira metade: 36 guias prontos para gravar (24/12/2026)

**Nada foi gravado no Webflow nem publicado.** São os 36 mais graves dos 72 guias novos de `ferramentas/destinos/conta2/segunda-leitura.md`, na ordem do arquivo.

| Fila (`ferramentas/cms/fila/`) | Guias |
|---|---|
| `seg-leitura2c-1.json` (48 itens) | kruger-national-park, cape-town, ojos-del-salado, aconcagua, toubkal-national-park, villarrica-volcano, mount-teide, atacama-desert, vatnajokull-national-park, hekla, mount-etna, stromboli |
| `seg-leitura2c-2.json` (48 itens) | fimmvorduhals-eyjafjallajokull, boiling-lake, yosemite-national-park, grand-canyon-national-park, la-soufriere-and-tobago-cays, kilauea, la-soufriere-guadeloupe, mount-pico, azores, mount-vesuvius, victoria-falls, fernando-de-noronha-marine-national-park |
| `seg-leitura2c-3.json` (48 itens) | pico-da-neblina-national-park, lencois-maranhenses-national-park, kakadu-national-park, great-barrier-reef-marine-park, the-baths, grace-bay, molinere-and-grand-etang, saba, sint-eustatius, bonaire-marine-park, trunk-bay, itatiaia-national-park |

## Antes de gravar
- **Ordem com a fila dos convites.** Estes guias também estão em filas de outro assistente, e juntei a mudança dele na minha:
  - `seg-convites-2.json`: aconcagua, atacama-desert
  - `seg-convites-3.json`: itatiaia-national-park, kilauea
  - `seg-convites-4.json`: ojos-del-salado, stromboli
  - `seg-convites-5.json`: vatnajokull-national-park
- Se a fila dos convites for gravada DEPOIS da minha, ela apaga as minhas correções nesses guias. Gravar a dele antes, ou tirar esses guias da dele. Se ele refizer a fila, rodar o `monta.py` de novo.
- A base foi lida do CMS na manhã de 24/12, só para leitura (`base-cms-c.json.gz`). Se alguém gravou um destes guias depois, a fila apaga a mudança.
- Mudam `corpo` e `atualizado-em`; também `resumo` em villarrica-volcano, mount-etna, pico-da-neblina-national-park; e `descricao-seo` em villarrica-volcano, boiling-lake. O JSON-LD não muda.
- Refazer: em `ferramentas/destinos/segunda-leitura-c/`, `python3 monta.py filas` e depois `python3 testa.py`.

## Vence logo: reler
- **villarrica-volcano:** nível do SERNAGEOMIN (último dado achado: 29/10) e regra da CONAF.
- **mount-etna, stromboli, kilauea, la-soufriere-guadeloupe, azores:** nível do vulcão.
- **vatnajokull:** fase de incerteza em Svínafellsheiði, desde 16/12.
- **boiling-lake:** reabertura da trilha.
- **kakadu:** boletim de acesso de 24/12.
- **yosemite e grand-canyon:** trilhas, água e pontes; o passe de 250 dólares muda em 1º de janeiro.
- **fernando-de-noronha:** taxa de 2027.
- **aconcagua:** subida só até 15 de fevereiro.
- **mount-vesuvius:** terremotos nos Campos Flégreos.

## Como foi feito
- 224 trocas nas 4 línguas e 41 ajustes meus (`ajustes.py`), quase todos para tirar contradições da mesma página.
- Li cada página em português depois das trocas. **Não reli:** a seção História, “Lugares parecidos”, legendas e rotas históricas.
- Inglês, espanhol e francês: um programa comparou números e negações dos trechos mudados com o português, e olhei as diferenças. Só parte desses trechos foi lida por inteiro.
- **Espanhol em “tú”:** 21 páginas estavam em “usted”. Revi as frases convertidas; a busca final não achou “usted” restante.
- Teste automático (`testa.py`): 144 itens, 36 guias, 0 erros. Não julga se o fato está certo.

## Fontes que eu reabri em 24/12/2026
A ferramenta de leitura muitas vezes entrega cópia guardada, de até alguns dias antes.

- **Confirmadas em página oficial:** África do Sul (Reino Unido e SARS); Svínafellsjökull (Defesa Civil da Islândia); Hekla (instituto meteorológico, página de 2016); Fimmvörðuháls (órgão de turismo da Islândia); Boiling Lake (Discover Dominica); Yosemite e Grand Canyon (NPS); La Soufrière de São Vicente (parques nacionais); Kīlauea (USGS) e altitude do Mauna Kea (Universidade do Havaí); Pico (Portaria 64/2023: resgate, avisos do IPMA, horário e GPS); Teide com neve (Tenerife ON); Vesúvio (parque); Stromboli (alerta amarelo, proibição de 2 milhas, dois toques de sirene); Noronha (avisos do parque e protocolo do capacete); fronteira do Brasil (EUA e Reino Unido); Itatiaia (norma do parque: corda, guia, horários); Kakadu (acesso de 24/12 e segurança); febre amarela na Austrália; Chile (Reino Unido, só a emergência em Cautín); Zimbábue, Zâmbia, Ilhas Virgens Britânicas e Granada (Reino Unido, entrada); Turks e Caicos (EUA e Reino Unido).
- **Confirmadas só por imprensa ou trecho de busca:** avalanche do Toubkal; datas do Aconcágua (Los Andes, 27/11); escala nova do Villarrica (La Tercera, 29/10); febre amarela em Sint Maarten, Statia e Bonaire (TravelHealthPro, no trecho da busca).
- **Procurei e não confirmei:** a fase do Etna depois de agosto em página oficial; o boletim de trilhas de Saba, que não abriu.

**Não reabri, vale a leitura da outra equipe:** mortes em The Baths, Grace Bay, Trunk Bay, Lençóis, Noronha, cataratas Vitória e Bonaire; Pafuri; Guadalupe (ordem da prefeitura e boletim); regra de guia fora do horário no Pico; níveis dos Açores; Campos Flégreos; Dominica e São Vicente (febre amarela); medusas da Austrália; minas no Atacama; vistos e taxas; avisos gerais dos EUA fora do Brasil e de Turks e Caicos.

## Não casou de primeira
- Valor curto repetido na página (villarrica 2 e 8, boiling-lake 4, mount-pico 5): troquei só o elemento inteiro indicado em “Onde”.
- aconcagua 1: o texto antigo tinha meses em negrito, que saíram com ele.
- villarrica 1: o negrito passou para a primeira frase nova. villarrica 10: troca de texto e de link.
- fernando-de-noronha 11: acréscimo no meio de um valor do quadro.

## Decidir ou conferir
- **tassili-n-ajjer** não entrou: está com outro assistente.
- **“Até 24 (ou 72) horas antes”:** procurar a frase em outros guias da África do Sul e da Índia.
- **pico-da-neblina:** basta o alerta no topo, ou deve sair das sugestões de viagem?
- As fontes novas não entraram como links no fim das páginas, fora a do Villarrica.
- **Falta a segunda metade:** 36 guias, os menos graves.

## Por guia

### kruger-national-park (África do Sul)
- Troca 1 (GRAVE): não usar o portão Numbi (roteiro)
- Troca 2 (GRAVE): não usar Numbi (como chegar)
- Troca 3 (GRAVE): Pafuri: casal morto em maio de 2026
- Troca 4 (GRAVE): enchente em janeiro
- Troca 5 (leve): malária: começa em setembro
- Troca 6 (leve): emergência, aviso oficial e declaração
- Troca 7 (leve): atraso no portão
- **Ajustado depois das trocas (pt):**
  - Antes: Acima do rio Olifants, o Kruger tem menos gente, matas de mopane, baobás gigantes e a região de Pafuri, com florestas de rio, ruínas de Thulamela e algumas das aves mais procuradas do país. → Acima do rio Olifants, o Kruger tem menos gente, matas de mopane, baobás gigantes e a região de Pafuri, com florestas de rio, ruínas de Thulamela e algumas das aves mais procuradas do país. Antes de ir a Pafuri, leia o alerta na parte de Roteiros.
  - Antes: Todo viajante, também o turista, preenche a declaração aduaneira pela internet até 24 horas antes de embarcar para a África do Sul, em sars.gov.za/travellerdeclaration (regra desde 1º de julho de 2026). → Todo viajante, também o turista, preenche a declaração aduaneira pela internet nas 24 horas antes do último voo para a África do Sul, em sars.gov.za/travellerdeclaration (regra desde 1º de julho de 2026).
- **Decisão:** A declaração aduaneira se preenche nas 24 horas antes do último voo (SARS: “no more than 24 hours before departure”). Em português estava “até 24 horas antes”, que parece prazo. O cartão do norte agora aponta para o alerta de Pafuri.

### cape-town (África do Sul)
- Troca 1 (GRAVE): Lion’s Head ao nascer do sol e à noite: ataques com faca
- Troca 2 (GRAVE): título do cartão
- Troca 3 (GRAVE): roteiro ao entardecer
- Troca 4 (GRAVE): rota do aeroporto e GPS; entrada no país
- Troca 5 (GRAVE): montanha: grupo, calor, socorro
- Troca 6 (leve): mar: bandeiras e focas com raiva
- Troca 7 (leve): cidade, bairros e aviso oficial
- Troca 8 (leve): incêndio
- **Ajustado depois das trocas (pt):**
  - Antes: Lá em cima, o ponto mais alto é o Maclear's Beacon, a 1.086 m. → Lá em cima, o ponto mais alto é o Maclear's Beacon, a 1.086 m. A pé, vá de dia e em grupo de 4 ou mais: houve assaltos em trilhas da montanha em 2026.
  - Antes: Todo viajante, também o turista, preenche a declaração aduaneira pela internet até 24 horas antes de embarcar para a África do Sul, em sars.gov.za/travellerdeclaration (regra desde 1º de julho de 2026). → Todo viajante, também o turista, preenche a declaração aduaneira pela internet nas 24 horas antes do último voo para a África do Sul, em sars.gov.za/travellerdeclaration (regra desde 1º de julho de 2026).
  - Antes: Horários, preços e regras mudam: confirme antes de ir. → Horários, preços e regras mudam: confirme antes de ir. Avisos e regras de segurança conferidos em 24 de dezembro de 2026.
- **Decisão:** Mesma correção da declaração aduaneira. A trilha a pé da Table Mountain ganhou o aviso de ir em grupo.

### ojos-del-salado (Chile e Argentina)
- Troca 1 (GRAVE): roteiro sobe 4.000 m sem parada
- Troca 2 (GRAVE): ritmo de subida e sinais
- Troca 3 (leve): pedido à DIFROL agora usa ClaveÚnica
- Troca 4 (leve): cordas fixas velhas
- Troca 5 (leve): resgate de dezembro e aviso oficial
- **Ajustado depois das trocas (pt):**
  - Antes: De 4x4 até o Refúgio Atacama, a 5.200 metros. → De 4x4 até o Refúgio Atacama, a 5.200 metros. Só depois de dormir algumas noites na região de Laguna Verde sem sintomas.
  - Antes: Fiambalá, em Catamarca, e a Ruta 60 em direção ao Paso San Francisco. → Fiambalá, em Catamarca, e a Ruta 60 em direção ao Paso San Francisco. Aqui também, durma em etapas no caminho: não suba direto para dormir acima de 4.000 metros.
  - Antes: Copiapó e o Parque Nacional Nevado Tres Cruces. → Copiapó e o Parque Nacional Nevado Tres Cruces. Suba em etapas: não vá de Copiapó dormir direto perto de 4.000 metros.
- **Decisão:** Os roteiros pela Argentina e “sem ir ao cume” também subiam direto: agora mandam subir em etapas.
- **Sem confirmar, segundo a segunda leitura:** estado dos refúgios nesta temporada e lugar disponível: nada oficial; perguntar em Copiapó. Taxa local de US$ 150 a 200 em Copiapó: só um site de viagem, não entrou. Permissão do lado argentino: o guia já diz a dúvida.

### aconcagua (Argentina)
- Troca 1 (GRAVE): datas da temporada 2026/27
- Troca 2 (GRAVE): a mesma data no quadro do topo
- Troca 3 (GRAVE): sinais de mal de altitude e ritmo
- Troca 4 (leve): seguro, custo do resgate e aviso oficial
- Troca 5 (leve): altura do seguro na tabela
- Troca 6 (leve): onde comprar
- Troca 7 (leve): preço normal confirmado
- Troca 8 (leve): Parede Sul proibida nesta época
- Troca 9 (leve): seguro para entrar na Argentina
- **Ajustado depois das trocas (pt):**
- **Decisão:** Na barra dos meses, março e novembro passaram a “evitar”, porque nesta temporada a subida só vale de 1/12 a 15/2. Rever para 2027/28.
- **Sem confirmar, segundo a segunda leitura:** exame médico como condição para comprar a permissão: nenhuma fonte de 2026 cita; o texto atual não afirma isso, pode ficar. Se 15 de fevereiro é o último dia de entrada ou de permanência: as fontes divergem, por isso a frase manda confirmar. Capacete obrigatório na Quebrada de Horcones por causa da neve: só um blog de agência (blog.aconcagua.co); perguntar ao parque. Nível dos rios: nada oficial achado.

### toubkal-national-park (Marrocos)
- Troca 1 (GRAVE): avalanche no inverno
- Troca 2 (leve): ritmo e sinais de mal de altitude
- Troca 3 (leve): aviso com nível, motivo e data
- **Sem confirmar, segundo a segunda leitura:** situação da neve hoje e das obras do terremoto de 2023: nada oficial recente. A frase atual sobre as vilas pode ficar.

### villarrica-volcano (Chile)
- Troca 1 (GRAVE): situação do vulcão no topo da página
- Troca 2 (GRAVE): número do topo (1.000 m)
- Troca 3 (GRAVE): legenda do número do topo
- Troca 4 (GRAVE): regra de fechamento
- Troca 5 (GRAVE): situação na tabela de custos, valor
- Troca 6 (leve): situação na tabela de custos, rótulo
- Troca 7 (GRAVE): linha do tempo, texto
- Troca 8 (leve): linha do tempo, data
- Troca 9 (leve): data da conferência
- Troca 10 (leve): fonte de 2017 sai da lista
- Troca 11 (leve): fontes da tabela
- Troca 12 (leve): aviso oficial e estado de emergência
- **Ajustado depois das trocas (pt):**
  - Antes: A descida, de cerca de 1h30, é em boa parte escorregando sentado em trenós de neve. → A descida, de cerca de 1h30, é em boa parte escorregando sentado em trenós de neve. Só saia se a CONAF confirmar no dia que a subida está aberta.
  - resumo: O vulcão nevado de Pucón, no Chile: subida com crampons até uma cratera com lava, a situação do vulcão em dezembro de 2026, termas, lagos e florestas.
  - descricao-seo: Como subir o Villarrica em 2026: situação do vulcão, guia obrigatório, preços em Pucón, melhor época, segurança na neve e o que fazer na região.
- **Decisão:** O resumo e a descrição de busca ainda falavam em “alerta amarelo”. O link da notícia de 2017 saiu da lista de fontes.
- **Sem confirmar, segundo a segunda leitura:** nível de hoje no site do SERNAGEOMIN: rnvv.sernageomin.cl abriu com erro de conexão; o último dado que achei é de 29/10/2026. Se a subida ao cume está aberta: as duas fontes de dezembro se contradizem, e o texto diz isso. A trilha do glaciar Pichillancahue está fechada até 31/12/2026 (CONAF); o guia não a cita.

### mount-teide (Espanha, Ilhas Canárias)
- Troca 1 (GRAVE): mergulho e altitude
- Troca 2 (leve): gelo e neve: quem pode entrar
- Troca 3 (leve): ETIAS ainda não começou
- Troca 4 (leve): aviso oficial
- **Sem confirmar, segundo a segunda leitura:** se há restrição por neve hoje: a página de alertas do Tenerife ON, aberta em 24/12/2026, não mostra uma, e a notícia mais recente que achei é de 5/11; por isso o texto manda ver no dia. Carros proibidos das 9h às 13h: não achei confirmação de que já vale; o guia já diz para conferir. A taxa vale das 9h às 18h.

### atacama-desert (Chile)
- Troca 1 (GRAVE): circuito para a Bolívia dorme muito alto
- Troca 2 (GRAVE): ritmo e sinais de mal de altitude
- Troca 3 (GRAVE): minas terrestres e aviso oficial
- Troca 4 (leve): entrada de El Tatio
- **Ajustado depois das trocas (pt):**
  - Antes: O vapor aparece melhor de manhã cedo, no frio. → O vapor aparece melhor de manhã cedo, no frio. Vá só depois de duas ou três noites em San Pedro.
  - Antes: Lagunas a cerca de 4.140 m na Reserva Nacional Los Flamencos, onde se reproduzem três espécies de flamingo. → Lagunas a cerca de 4.140 m na Reserva Nacional Los Flamencos, onde se reproduzem três espécies de flamingo. Vá só depois de duas ou três noites em San Pedro.
- **Decisão:** Os cartões de El Tatio e das lagunas não diziam para aclimatar antes.
- **Sem confirmar, segundo a segunda leitura:** quantas minas restam: o Chile anunciou o fim da limpeza em várias áreas, mas EUA e Reino Unido mantêm o alerta em 2026; por isso o texto cita os dois. Preço e reserva das lagunas Miscanti e Miñiques: só agências; o texto manda confirmar. O turismo oficial diz que El Tatio não recebe gestantes nem maiores de 70 anos; é um blog de 2024, não entrou.

### vatnajokull-national-park (Islândia)
- Troca 1 (GRAVE): Svínafellsjökull: não entrar
- Troca 2 (GRAVE): o mesmo nas dicas, com a onda de cheia
- Troca 3 (GRAVE): aviso curto e enchente glacial
- Troca 4 (leve): regras de entrada (bloco comum do país)
- Troca 5 (leve): avisos oficiais (bloco comum do país)
- **Sem confirmar, segundo a segunda leitura:** 1) Existe um Regulamento 266/2026 no diário oficial, ligado às taxas do parque; não abriu, e a página do parque ainda mostra os valores antigos. Rever em janeiro. 2) Nome das empresas: a página do parque estava sem a lista. 3) Grímsvötn: não achei notícia nem nível oficial de 2026. Bárðarbunga: tremor de 4,6 em 22/12/2026 (quakemap24, não oficial); não entrou no texto. 4) O estacionamento principal de Jökulsárlón teve fechamento temporário avisado em 01/10/2026; não sei se acabou.

### hekla (Islândia)
- Troca 1 (GRAVE): o aviso pode não vir
- Troca 2 (GRAVE): o que fazer se houver alerta
- Troca 3 (GRAVE): mesmo número no quadro de alertas
- Troca 4 (leve): aberto não é seguro
- Troca 5 (leve): regras de entrada (bloco comum do país)
- Troca 6 (leve): avisos oficiais (bloco comum do país)
- **Ajustado depois das trocas (pt):**
  - Antes: de aviso antes de erupções → de aviso antes de erupções, ou nenhum
  - Antes: Com tempo bom, a vista vai das geleiras ao litoral sul. → Com tempo bom, a vista vai das geleiras ao litoral sul. A descida leva horas, e o aviso de erupção pode ser de minutos ou não vir: leia a parte de segurança antes de decidir.
- **Decisão:** O número do topo e o cartão da subida davam a entender que sempre há aviso.
- **Sem confirmar, segundo a segunda leitura:** nível de alerta de hoje: não achei página oficial com o nível do Hekla. A lista de avisos do instituto não tinha nenhum do Hekla de novembro de 2024 a novembro de 2026 (iceland.org, 11/11/2026); isso não quer dizer que esteja calmo. Tempo e distância da subida (4 horas): sem fonte oficial.

### mount-etna (Itália)
- Troca 1 (GRAVE): crateras do cume fechadas
- Troca 2 (GRAVE): estado do vulcão hoje
- Troca 3 (GRAVE): regra das crateras
- Troca 4 (GRAVE): ver a lava de perto
- Troca 5 (GRAVE): gelo no inverno
- Troca 6 (leve): Silvestri agora é pago
- Troca 7 (leve): Silvestri agora é pago
- Troca 8 (leve): capacete
- Troca 9 (leve): regras de entrada (bloco comum do país)
- Troca 10 (leve): avisos oficiais (bloco comum do país)
- **Ajustado depois das trocas (pt):**
  - Antes: Dia 1: lado sul, com teleférico, 4x4 e crateras. → Dia 1: lado sul, com teleférico, 4x4 e crateras Silvestri; as do cume, só se estiverem abertas.
  - resumo: O vulcão mais ativo da Europa, na Sicília: crateras do cume com guia, quando abertas, teleférico, tubos de lava, vinho e roteiros com as Ilhas Eólias.
- **Decisão:** O resumo e o roteiro de três dias prometiam as crateras do cume. A fase de pré-alerta de 12/10 só foi achada em sites de operadores.
- **Sem confirmar, segundo a segunda leitura:** 1) Fase de HOJE: não achei aviso regional depois de 12/10/2026; o texto novo diz a data. Se um aviso mais novo voltar à fase de atenção, a troca 1 precisa mudar. 2) Nível nacional: a Proteção Civil mostrava amarelo em 24/10/2026; um operador diz verde. Não foi posto no texto. 3) Portaria de Nicolosi: o guia cita a n. 27 de 2023; os guias citam a n. 13 de 11/09/2025 e outro site a n. 3 de 2025. Confira no município antes de trocar. 4) Horário do teleférico no inverno: sites divergem.

### stromboli (Itália)
- Troca 1 (GRAVE): barco diante da Sciara
- Troca 2 (GRAVE): os dois toques de sirene
- Troca 3 (leve): limite de Ginostra
- Troca 4 (leve): nível de alerta e atividade recente
- Troca 5 (leve): regras de entrada (bloco comum do país)
- Troca 6 (leve): avisos oficiais (bloco comum do país)
- **Sem confirmar, segundo a segunda leitura:** trilha "Natura": a portaria 16 a fecha; um site de trilhas diz que a portaria 27 de 30/06/2025 a reabriu, mas não achei o documento. Deixar "fechada", que é o lado seguro. A sirene pede o ponto alto mais perto: a fonte não dá altura em metros.

### fimmvorduhals-eyjafjallajokull (Islândia)
- Troca 1 (GRAVE): o aviso é para não cruzar
- Troca 2 (GRAVE): o mesmo nas dicas
- Troca 3 (GRAVE): cabana sem água e fechada no inverno
- Troca 4 (leve): regras de entrada (bloco comum do país)
- Troca 5 (leve): avisos oficiais (bloco comum do país)
- **Sem confirmar, segundo a segunda leitura:** "trilha fechada" em 28/08/2026 vinha de um blog. A nota oficial não fala em fechamento formal, e sim em não cruzar; a troca 1 corrige. Um site de turismo relata desvio marcado em setembro de 2026 e alerta ainda no ar em outubro; não achei a confirmação na associação, por isso o desvio não entrou no texto.

### boiling-lake (Dominica)
- Troca 1 (GRAVE): trilha fechada em novembro e reabertura sem confirmação
- Troca 2 (GRAVE): certificado de febre amarela para quem vem do Brasil
- Troca 3 (leve): distância: a fonte oficial diz 9 km
- Troca 4 (leve): distância no quadro de números
- Troca 5 (leve): lago com nível baixo
- Troca 6 (leve): avisos oficiais com data
- **Ajustado depois das trocas (pt):**
  - Antes: A volta é pelo mesmo caminho. → A volta é pelo mesmo caminho. Confirme antes se ela reabriu: veja o aviso no começo da página.
  - descricao-seo: Guia do Boiling Lake, na Dominica: a trilha de 9 a 13 km pelo Vale da Desolação, guia, taxas, quando ir, segurança e a história da ilha que Colombo batizou em 1493.
- **Decisão:** A descrição de busca dizia 13 km; agora 9 a 13.
- **Sem confirmar, segundo a segunda leitura:** reabertura da trilha depois de 03/12/2026 (texto diz a dúvida); guia "exigido na prática" (a fonte oficial só recomenda; pode ficar, porque erra para o lado seguro); visto de brasileiro, que só um site não oficial dá como dispensado por 90 dias (texto manda confirmar); a página inicial do Serviço Florestal ainda mostra US$ 5 e 12, valores antigos; risco de enxurrada em Titou Gorge, sem fonte oficial achada.

### yosemite-national-park (Estados Unidos)
- Troca 1 (GRAVE): Mist Trail fechada no inverno
- Troca 2 (GRAVE): Half Dome sem os cabos
- Troca 3 (GRAVE): roteiro pela Mist Trail
- Troca 4 (leve): poças proibidas entre as cachoeiras
- Troca 5 (leve): reserva de entrada em 2027
- Troca 6 (leve): passe de não residente em 2027
- Troca 7 (leve): avisos oficiais e entrada
- **Sem confirmar, segundo a segunda leitura:** regra de reserva em 2027 (texto diz a dúvida); exigência de correntes hoje (a página do parque não diz; o guia já manda levar).

### grand-canyon-national-park (Estados Unidos)
- Troca 1 (GRAVE): água desligada na South Kaibab
- Troca 2 (leve): gelo e situação atual na South Kaibab
- Troca 3 (leve): horas de calor
- Troca 4 (leve): Borda Norte: fechada até maio de 2027
- Troca 5 (leve): passe de não residente em 2027
- Troca 6 (leve): avisos oficiais e entrada
- **Sem confirmar, segundo a segunda leitura:** se haverá hotel ou camping na Borda Norte em 2027 (o parque não dá data; o texto fala só de 2026); estado da água depois de 11/12/2026 (texto manda conferir no dia).

### la-soufriere-and-tobago-cays (São Vicente e Granadinas)
- Troca 1 (GRAVE): 6 km é só a ida, não ida e volta
- Troca 2 (GRAVE): certificado de febre amarela para quem vem do Brasil
- Troca 3 (leve): guia obrigatório, taxa e horário
- Troca 4 (leve): nível de alerta
- Troca 5 (leve): taxa das Tobago Cays
- Troca 6 (leve): avisos oficiais com data
- **Sem confirmar, segundo a segunda leitura:** nível de alerta hoje (texto diz a dúvida); moeda da tabela das Cays, que o documento escreve só com $ (li como dólar do Caribe Oriental, porque bate com a boia de EC$ 60); data da página do órgão de parques, que pode ser de antes de 2021; visto de brasileiro em fonte oficial (texto manda confirmar).

### kilauea (Havaí, Estados Unidos)
- Troca 1 (GRAVE): Mauna Kea a 4.205 m sem aviso de altitude
- Troca 2 (leve): estado da erupção hoje
- Troca 3 (leve): chuva de fragmentos: o que levar
- Troca 4 (leve): centro de visitantes já reabriu
- Troca 5 (leve): centro de visitantes na linha do tempo
- Troca 6 (leve): dia gratuito não vale para estrangeiro
- Troca 7 (leve): avisos oficiais e entrada
- **Ajustado depois das trocas (pt):**
  - Antes: Em 23 de dezembro de 2026, a erupção estava em pausa, no nível de atenção (advisory, amarelo). O episódio 58 acabou em 14 de dezembro, e o USGS previa o próximo entre 26 de dezembro e 2 de janeiro. O nível sobe quando a lava volta: confira na página do USGS no dia. → A erupção vem em episódios de lava, com pausas entre um e outro. O episódio 58 acabou em 14 de dezembro de 2026, e em 23 de dezembro o vulcão estava em pausa, no nível de atenção (advisory, amarelo). O nível sobe quando a lava volta. O USGS publica as datas prováveis do próximo episódio: confira na página dele no dia.
  - Antes: O Mauna Kea tem observatórios no topo, acima das nuvens; o Mauna Loa entrou em erupção em 2022. → O Mauna Kea tem observatórios no topo, acima das nuvens; o Mauna Loa entrou em erupção em 2022. O topo do Mauna Kea passa de 4.200 m: leia os cuidados com a altitude no roteiro de uma semana.
  - Antes: Dias 5 a 7: Kona, com mergulho com raias-manta à noite. → Dias 5 a 7: Kona, com mergulho com raias-manta à noite. Se mergulhar com cilindro, espere pelo menos 18 horas antes de voar (DAN).
  - Antes: O topo, a mais de 4 mil metros, tem observatórios e um dos melhores céus do mundo. → O topo, a mais de 4 mil metros, tem observatórios e um dos melhores céus do mundo. Leia antes os cuidados com a altitude, no roteiro de uma semana.
- **Decisão:** O aviso previa o próximo episódio entre 26/12 e 2/1 e envelheceria em dias. Agora manda ver a data provável na página do USGS. O Mauna Kea aparecia em dois cartões sem aviso de altitude.
- **Sem confirmar, segundo a segunda leitura:** se Nāhuku e a trilha do Kīlauea Iki estão abertos hoje: as páginas do parque não listam fechamento, mas também não confirmam (o texto já manda ver os avisos do dia); a frase de sintomas e de descer na altitude é regra geral, não está na página da universidade.

### la-soufriere-guadeloupe (Guadalupe, França)
- Troca 1 (GRAVE): zona fechada a todos, mesmo com guia
- Troca 2 (GRAVE): certificado de febre amarela para quem vem do Brasil
- Troca 3 (leve): nível de alerta e risco sem aviso
- Troca 4 (leve): obras no Chemin des Dames
- Troca 5 (leve): avisos oficiais com data
- **Sem confirmar, segundo a segunda leitura:** nível de alerta de agosto a dezembro de 2026 (não achei boletim mais novo; o texto dá a data e manda conferir); texto da ordem de 22/07/2026, que não consegui abrir: os limites das zonas podem ter mudado; estado dos trechos em obras hoje; visto de brasileiro em fonte oficial (texto manda confirmar).

### mount-pico (Portugal)
- Troca 1 (GRAVE): quando a montanha fecha
- Troca 2 (GRAVE): frio, neve e gelo no inverno
- Troca 3 (GRAVE): resgate
- Troca 4 (GRAVE): mergulho antes da subida
- Troca 5 (leve): portaria em vigor
- Troca 6 (leve): portaria na linha do tempo
- Troca 7 (leve): a pernoita soma à subida
- Troca 8 (leve): regras de entrada (bloco comum do país)
- Troca 9 (leve): avisos oficiais (bloco comum do país)
- **Sem confirmar, segundo a segunda leitura:** a Casa da Montanha passou a fechar em parte da noite em 2026 por falta de pessoal (Jornal Açores 9, 23/06/2026), e a portaria previa 24 horas no verão: confirme antes de subir à noite. Fechamento em 25/12 e 1º/1: só em guias de viagem, por isso o texto pede para confirmar.

### azores (Portugal)
- Troca 1 (GRAVE): esperar depois do mergulho
- Troca 2 (GRAVE): mar no inverno e correntes
- Troca 3 (leve): vulcões e sismos hoje
- Troca 4 (GRAVE): regras de subida ao Pico
- Troca 5 (leve): regras de entrada (bloco comum do país)
- Troca 6 (leve): avisos oficiais (bloco comum do país)
- **Sem confirmar, segundo a segunda leitura:** nível do CIVISA depois de setembro de 2026: não achei; o texto novo diz a data. Preço do passeio de baleias (70 euros) e regras de distância dos barcos: não reconferidos.

### mount-vesuvius (Itália)
- Troca 1 (GRAVE): Solfatara fechada e terremotos
- Troca 2 (leve): percurso atual
- Troca 3 (leve): última entrada e fechamento por mau tempo
- Troca 4 (leve): site oficial de venda
- Troca 5 (leve): regras de entrada (bloco comum do país)
- Troca 6 (leve): avisos oficiais (bloco comum do país)
- **Sem confirmar, segundo a segunda leitura:** o parque dá 11,68 euros na página em inglês e 10 euros na italiana; a diferença é a taxa de reserva. Fechamento em 25/12 e 1º/1: não achei. Não achei se os trens dos Campos Flégreos já voltaram.

### victoria-falls (Zâmbia e Zimbábue)
- Troca 1 (GRAVE): visto, KAZA e febre amarela
- Troca 2 (GRAVE): beira das quedas, Devil’s Pool, rafting
- Troca 3 (leve): animais e rio
- Troca 4 (leve): malária
- Troca 5 (leve): aviso oficial e emergência
- Troca 6 (leve): preço das entradas

### fernando-de-noronha-marine-national-park (Brasil)
- Troca 1 (GRAVE): Baía do Sueste: mar fechado
- Troca 2 (GRAVE): etiqueta do Sueste
- Troca 3 (GRAVE): regras do parque citam snorkel no Sueste
- Troca 4 (GRAVE): roteiro: Sueste só da areia
- Troca 5 (GRAVE): mergulho longe do voo, parte 1
- Troca 6 (GRAVE): mergulho longe do voo, parte 2
- Troca 7 (GRAVE): esperar antes de voar
- Troca 8 (GRAVE): temporada de ondas e afogamento
- Troca 9 (GRAVE): queda de pedras na Baía dos Porcos
- Troca 10 (leve): tubarão: caso de 2026
- Troca 11 (leve): taxa muda em janeiro
- Troca 12 (leve): aviso oficial e visto
- **Sem confirmar, segundo a segunda leitura:** datas dos avisos do site do parque (a página não mostra); TPA de 2027 (não achada: reler em janeiro). Horário da escada do Sancho: há hora de descer e hora de subir (protocolo de 2022), o visitante deve perguntar na entrada. Capacidade da câmara hiperbárica da ilha: não conferida.

### pico-da-neblina-national-park (Brasil)
- Troca 1 (GRAVE): aviso de não viajar
- Troca 2 (GRAVE): malária, vacinas e atestado
- Troca 3 (GRAVE): seguro com resgate e cobra
- Troca 4 (leve): situação em 2026
- **Ajustado depois das trocas (pt):**
  - Alerta novo no topo: Antes de tudo: os Estados Unidos dizem para não viajar a menos de 160 km das fronteiras do Brasil com a Venezuela e a Colômbia (31/08/2026), e o pico fica nessa faixa. O Reino Unido só aceita viagem essencial pelo rio Negro acima de Barcelos (23/12/2026). Leia a parte de Segurança antes de pagar.
  - resumo: Os EUA dizem para não viajar a esta faixa de fronteira, e o Reino Unido desaconselha o rio de acesso (dez. 2026). O ponto mais alto do Brasil, 2.995 m, na fronteira com a Venezuela: uma expedição de duas semanas guiada pelos Yanomami até o Yaripo.
- **Decisão:** Alerta no começo e no resumo, sem trocar o modelo da página.
- **Sem confirmar, segundo a segunda leitura:** preço de 2026/27 (só achamos R$ 23.000 numa página da Vivalá com datas de 2025; o texto já manda consultar); calendário de saídas; se estrangeiro precisa de autorização própria da Funai: a operadora deve responder. O TravelHealthPro (britânico) classifica a malária na Amazônia como risco baixo e não indica remédio a todos; o CDC indica. Por isso o texto manda falar com um médico.

### lencois-maranhenses-national-park (Brasil)
- Troca 1 (GRAVE): mergulho de cabeça e travessia a nado
- Troca 2 (leve): água na travessia a pé
- Troca 3 (leve): lagoas de 2027 podem encher menos
- Troca 4 (leve): avisos oficiais, visto, vacina e telefones (bloco comum do Brasil)
- **Sem confirmar, segundo a segunda leitura:** a proibição de "comer dentro das lagoas" não está na página do ICMBio; manter não traz risco. Se o guia é obrigatório para todos: o ICMBio só diz que passeio e transporte são com credenciados; o texto pode ficar, é a opção segura. Preços: só guias comerciais, não reconferidos hoje.

### kakadu-national-park (Austrália)
- Troca 1 (GRAVE): crocodilo e banho
- Troca 2 (GRAVE): fechado hoje
- Troca 3 (GRAVE): calor
- Troca 4 (GRAVE): visto
- Troca 5 (leve): roteiro só na seca
- Troca 6 (leve): aviso e entrada (bloco comum da Austrália)
- **Ajustado depois das trocas (pt):**
  - Antes: Só se chega de 4x4 na estação seca, e o acesso pode ficar fechado em alguns anos. → Só se chega de 4x4 na estação seca, e o acesso pode ficar fechado em alguns anos. Fechado durante todo o ano de 2026: veja o boletim de acesso do parque.
  - Antes: Nadar aqui é proibido por causa dos crocodilos. → Nadar aqui é proibido por causa dos crocodilos. Fechado durante todo o ano de 2026: veja o boletim de acesso do parque.
  - Antes: No sul do parque, uma trilha íngreme sobe ao alto da cachoeira, onde há piscinas naturais com vista para o vale. → No sul do parque, uma trilha íngreme sobe ao alto da cachoeira, onde há piscinas naturais com vista para o vale. Estava fechado em 24 de dezembro de 2026: veja o boletim de acesso do parque. Não entre na água.
  - Antes: Uma caminhada pela mata de monção leva a um poço escuro no fundo de um desfiladeiro, com uma cachoeira na parede. → Uma caminhada pela mata de monção leva a um poço escuro no fundo de um desfiladeiro, com uma cachoeira na parede. Estava fechado em 24 de dezembro de 2026: veja o boletim de acesso do parque. Não entre na água.
  - Antes: Veja só da plataforma. → Veja só da plataforma. Na estação das chuvas a plataforma também pode fechar.
  - Antes: Dia 2: Cahills Crossing, Burrungkuy e Bowali, o centro de visitantes. → Dia 2: Cahills Crossing, se a plataforma estiver aberta, Burrungkuy e Bowali, o centro de visitantes.
- **Decisão:** Os cartões de Gunlom, Maguk, Jim Jim e Twin Falls convidavam a ir sem dizer que estão fechados.
- **Sem confirmar, segundo a segunda leitura:** o que acontece sem o certificado de febre amarela: a ficha do governo diz que a entrada não é recusada, mas o viajante passa pelo agente de biossegurança; por isso o texto diz "declarar" e "levar", não "exigido". Data de reabertura de Gunlom e Maguk: não publicada. O serviço de meteorologia (BOM, 22/12/2026) acompanha possível formação de ciclone no Golfo de Carpentária e na costa do Kimberley; não pus no texto porque muda em dias.

### great-barrier-reef-marine-park (Austrália)
- Troca 1 (GRAVE): visto
- Troca 2 (GRAVE): irukandji também nos recifes, e a rede não a segura
- Troca 3 (GRAVE): o que fazer numa picada
- Troca 4 (GRAVE): voo panorâmico depois de mergulho
- Troca 5 (GRAVE): voo para as Whitsunday depois de mergulho
- Troca 6 (leve): a espera vale para voo panorâmico
- Troca 7 (leve): crocodilo sem placa
- Troca 8 (leve): aviso e entrada (bloco comum da Austrália)
- **Sem confirmar, segundo a segunda leitura:** o que acontece sem o certificado de febre amarela: a ficha do governo diz que a entrada não é recusada, mas o viajante passa pelo agente de biossegurança; por isso o texto diz "declarar" e "levar", não "exigido". Preço de passeios: não conferi.

### the-baths (Ilhas Virgens Britânicas)
- Troca 1 (GRAVE): mortes no mar e significado das bandeiras
- Troca 2 (GRAVE): visto americano, cartão de entrada e taxa
- Troca 3 (leve): avisos oficiais, câmara e voo
- **Ajustado depois das trocas (pt):**
  - Antes: Praia calma no fim da trilha, boa para nadar e fazer snorkel, com guarda-sóis. → Praia calma no fim da trilha, boa para nadar e fazer snorkel, com guarda-sóis. No inverno o mar pode virar, e já houve mortes aqui: olhe a bandeira antes de entrar.
  - Antes: Na praia de The Baths há banheiros, chuveiros, lanchonete e aluguel de equipamento de snorkel. → Na praia de The Baths há banheiros, chuveiros, lanchonete e aluguel de equipamento de snorkel. Com mar agitado, não entre.
  - Antes: Preencha o cartão de entrada em bviedcard.gov.vg até 72 horas antes. → Preencha o cartão de entrada em bviedcard.gov.vg nas 72 horas antes de chegar.
  - Antes: Do barco, nada-se até a praia. → Do barco até a praia, vá de bote ou nade com colete, acompanhado e só com mar calmo.
- **Decisão:** A página dizia “do barco, nada-se até a praia”, e um homem morreu assim em 2025. O cartão de entrada virou “nas 72 horas antes de chegar”.
- **Sem confirmar, segundo a segunda leitura:** causa médica das mortes de 2023 (a polícia tratou como afogamento, antes da autópsia). Aviso de ondas para hoje, 24/12/2026: não achei; conferir em bviddm.com.

### grace-bay (Ilhas Turks e Caicos)
- Troca 1 (GRAVE): ataques de tubarão
- Troca 2 (leve): visto, munição, crime e avisos oficiais
- Troca 3 (leve): mergulho: espera para voar e câmara
- **Ajustado depois das trocas (pt):**
  - Antes: Na Bight Beach, os bancos de capim marinho podem ter tartarugas, raias e estrelas-do-mar. → Na Bight Beach, os bancos de capim marinho podem ter tartarugas, raias e estrelas-do-mar. Leia antes sobre tubarões, na parte de Segurança.
  - Antes: Perto de Turtle Cove, cabeças de coral ficam a poucos metros da areia, em vários tipos de fundo. → Perto de Turtle Cove, cabeças de coral ficam a poucos metros da areia, em vários tipos de fundo. Leia antes sobre tubarões, na parte de Segurança.
- **Decisão:** Os dois cartões de snorkel agora apontam para o aviso de tubarões.
- **Sem confirmar, segundo a segunda leitura:** taxa de US$ 5 em Little Water Cay (o texto já manda confirmar); limite de 15 milhas por hora não conferido em fonte aberta hoje.

### molinere-and-grand-etang (Granada)
- Troca 1 (GRAVE): mergulho de manhã e montanha à tarde
- Troca 2 (GRAVE): febre amarela e visto
- Troca 3 (GRAVE): Bianca C: só com formação técnica
- Troca 4 (GRAVE): Bianca C: etiqueta do cartão
- Troca 5 (leve): Kick ’em Jenny: distância e nível
- Troca 6 (leve): taxas da área marinha
- Troca 7 (leve): avisos oficiais
- **Sem confirmar, segundo a segunda leitura:** visto de brasileiro em fonte oficial de Granada (só guia comercial). O turismo oficial dá 5 km para a trilha das Seven Sisters; o guia fala em cerca de 2 horas ida e volta: vale perguntar no centro de visitantes. Estado das trilhas hoje não achado. Pedido dos EUA para instalar radar em Granada (outubro de 2025): sem efeito sobre turistas nos avisos lidos; voos foram cancelados em 03/01/2026.

### saba (Saba, Países Baixos Caribenhos)
- Troca 1 (GRAVE): febre amarela, visto e formulário de Sint Maarten
- Troca 2 (GRAVE): não subir a montanha nem voar logo depois de mergulhar
- Troca 3 (GRAVE): trecho final do cume fechado
- Troca 4 (leve): barco: só o Makana
- Troca 5 (leve): avisos oficiais (bloco comum de Saba e Sint Eustatius)
- **Ajustado depois das trocas (pt):**
  - Antes: Os degraus foram feitos à mão por moradores no fim dos anos 1960. → Os degraus foram feitos à mão por moradores no fim dos anos 1960. O ponto mais alto estava fechado em novembro de 2026: pare na placa da escada e leia a parte de Segurança.
- **Decisão:** O cartão levava “até o cume”, com o ponto mais alto fechado.
- **Sem confirmar, segundo a segunda leitura:** taxa de US$ 3 por mergulho (a página do parque não foi reaberta hoje) e taxa da trilha: o texto já manda confirmar. Horários do Makana em dezembro de 2026. O nível de alerta do vulcão não foi achado em página do KNMI com data de 2026.

### sint-eustatius (Sint Eustatius, Países Baixos Caribenhos)
- Troca 1 (GRAVE): febre amarela, visto e formulário de Sint Maarten
- Troca 2 (GRAVE): mergulho, vulcão, voo e falta de câmara hiperbárica
- Troca 3 (leve): resgates no The Quill
- Troca 4 (leve): taxa das trilhas é obrigatória
- Troca 5 (leve): avisos oficiais (bloco comum de Saba e Sint Eustatius)
- **Sem confirmar, segundo a segunda leitura:** se a Crater Trail está aberta hoje: o site da STENAPA não carregou, e uma notícia sem data fala em fechamento por abelhas. O texto já manda perguntar à STENAPA; manter. Também não achei boletim do vulcão com data de 2026.

### bonaire-marine-park (Bonaire, Países Baixos Caribenhos)
- Troca 1 (GRAVE): febre amarela, visto e taxa de entrada
- Troca 2 (GRAVE): corrente forte e espera para voar
- Troca 3 (leve): valor da taxa de turismo
- Troca 4 (leve): avisos oficiais e Venezuela
- **Sem confirmar, segundo a segunda leitura:** se a SCTLD ainda fecha Klein Bonaire à tarde (o texto já diz que a fonte é a Wikipedia; não achei na STINAPA; pode sair). O endereço do hospital da câmara não apareceu. A página do governo de Bonaire diz que é seguro viajar, mas é de dezembro de 2025, anterior ao ataque; não usar.

### trunk-bay (Ilhas Virgens Americanas, EUA)
- Troca 1 (GRAVE): visto dos EUA
- Troca 2 (GRAVE): ondas de inverno e bandeiras
- Troca 3 (leve): avisos oficiais
- **Ajustado depois das trocas (pt):**
  - Antes: Outras praias e ruínas do parque ficam a poucos minutos pela costa norte. → Outras praias e ruínas do parque ficam a poucos minutos pela costa norte. No inverno, ondas perigosas podem chegar: olhe a bandeira antes de entrar.
- **Decisão:** A parte “O que fazer” dizia só “água calma”.
- **Sem confirmar, segundo a segunda leitura:** câmara do hospital Schneider, em St. Thomas: última notícia achada é de 2022, por isso o texto não a cita. Comprimento da trilha subaquática: a página de snorkel do parque fala em cerca de 300 pés (90 m) num trecho; o guia diz 200 m; não mudei. Em janeiro de 2026 um tubarão matou uma banhista em St. Croix, outra ilha; ficou fora do texto. Alertas do parque hoje não abriram.

### itatiaia-national-park (Brasil)
- Troca 1 (GRAVE): verão e banho nos poços
- Troca 2 (GRAVE): Lago Azul e cabeça d’água
- Troca 3 (leve): sinais de cabeça d’água
- Troca 4 (leve): raio
- Troca 5 (leve): guia nos cumes: recomendado, não obrigatório
- Troca 6 (leve): etiqueta das Agulhas Negras
- Troca 7 (leve): etiqueta das Prateleiras
- Troca 8 (leve): guia em Custos
- Troca 9 (GRAVE): equipamento e hora-limite dos cumes
- Troca 10 (leve): Travessia Rui Braga
- Troca 11 (leve): hipotermia
- Troca 12 (leve): cobra, aviso oficial, visto e vacina
- **Ajustado depois das trocas (pt):**
  - Antes: Centro de Visitantes, Véu de Noiva, Itaporani e banho no Lago Azul. → Centro de Visitantes, Véu de Noiva, Itaporani e banho no Lago Azul, só se não choveu na serra.
- **Decisão:** O roteiro de dois dias punha banho no Lago Azul sem condição.
- **Sem confirmar, segundo a segunda leitura:** norma de visitação mais nova que a de 2024: não achamos; ingresso de 2027. No verão o sol se põe perto do horário de fechar a parte alta (18h): quem quer o pôr do sol no Rebouças deve perguntar na portaria ou dormir lá.
