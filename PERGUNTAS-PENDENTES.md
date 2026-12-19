# Perguntas pendentes para o Alberto

Este é o log de tudo o que ainda espera uma resposta do Alberto. Foi criado em 13/12/2026, às 13h40, a pedido dele: "nada vai poder ficar pendente nesse portal".

Como usar:
- Toda pergunta que ficar sem resposta entra aqui.
- Quando o Alberto pedir, as perguntas são feitas uma a uma.
- Respondida, a pergunta vai para "Respondidas", com a data e a decisão.

## Abertas

### Destinos
1. ~~Caribe~~: respondida, ver "Respondidas".
2. **Ártico:** criar uma aba "Ártico", ou deixar a Groenlândia e o resto onde estão? (13/12)
3. **México:** quais destinos do México e quando? (13/12)
4. **Próximo passo:** a série da América Central (7 países) acabou. Qual região ou país vem depois? (13/12)
5. **Antártida ou Antártica:** uniformizar a grafia no site todo? Qual das duas? (13/12)
6. ~~Foto da Ometepe~~: resolvida em 13/12, com foto diurna do Concepción inteiro (Ridiculopathy, CC0).
7. **Foto do Copán:** é um close da Escadaria Hieroglífica. Procurar uma vista ampla do sítio? (13/12)

8b. **Contagem dos destinos parada em 100:** é o limite do Webflow, de 100 itens por lista. A correção precisa de um passo no Designer: duplicar a lista `dst-list` dentro de `destinos-home`, na home, com a opção "Start at item 101". O Alberto faz esse passo, ou abre o Designer com o MCP Bridge para eu tentar? (13/12)
8c. **Link do menu:** "Territórios de Aventura" passa a se chamar "Destinos de Aventura"? (13/12)
8d. **Opção "América Central" no painel do CMS:** renomear para "América Central e Caribe"? É manual, no Designer; no site o nome já aparece certo. (13/12)

### Reportagens
8. **Reportagem dos continentes (/mundo-was/continentes):** pôr um destaque na página inicial? (13/12)
9. **Grandes reportagens:** criar uma página com a lista de todas elas? Hoje essa página não existe. (13/12)

### Monte sua jornada e IA
10. **Botão "Monte com a sua IA":** começar por ele? Ele abre o ChatGPT, o Claude, o Gemini ou o Grok com um pedido pronto, usando as páginas da WAS. (13/12)
11. **Servidor MCP da WAS:** fazer depois, como recurso avançado? (13/12)

### Tema claro
12. **Busca:** a faixa preta do título ficou estreita, com margens claras dos lados. Está bom assim? (13/12)
13. **Piscada escura:** no tema claro, a página pode aparecer escura por uma fração de segundo antes de clarear. Aceitável, ou vale investir para eliminar? (13/12)
14. **Abas e filtros selecionados:** agora ficam vermelhos cheios, como as abas do Radar. Está bom? (13/12)
15. **Mapa da aventura e Linha do tempo:** hoje ficam sempre escuros. Fazer uma versão clara deles depois? (13/12)

### Globo e Linha do tempo
16. **Rotas com dúvidas:** revisar a lista em `backup-webflow/rotas-mar-2026-12-12/DUVIDAS-PARA-REVISAR.md`. Os pontos são:
    - Rota Polar 2022: Arctic Bay e a quilometragem
    - Rasmussen: quilometragem
    - Frobisher em 1576
    - a regra das paradas biográficas
    - as viagens 2 e 3 de Cook
    - Scott, Humboldt e Beebe
    - Costa Rica 0-7
    - Cabrillo
    - os textos de Lewis & Clark
    - as categorias RM e RT

    (12/12)
17. **Aleixo Belov, 2025:** em 22/6/2025, o Fraternidade partiu de Murmansk ou chegou a Murmansk? (11/12)
18. **Aleixo Belov, 2014:** a tripulação do Fraternidade era mesmo de jovens? (11/12)
19. **Kotic ou Kotik:** o barco de apoio do Beto Pandiani e o do Igor Bely são o mesmo? As fontes escrevem Kotic. (11/12)
20. **Os ~20 fatos não pesquisados da Linha do tempo** (lista em `linha/verifica.txt`): conferir na web? (11/12)
21. **Tutorial da Linha do tempo:** acrescentar um passo sobre o botão que abre o mapa? (12/12)

### Radar e Ciência
22. **Radar:** os 4 itens novos ainda não foram criados. Agora eu consigo trazer as fotos do Wikimedia pelo processo automático. Posso criar os 4 itens com fotos? (12/12)
23. **Camada Ciência:** os 12 fatos novos estão sem foto. Posso procurar as fotos? (12/12)

### Configurações do site
24. **Brevo:** a chave já está no Cloudflare? Quem cola a chave é o Alberto. (pendente)
25. **Google Analytics:** qual é o ID do GA4? (pendente)
26. **Formulários do Webflow:** para qual e-mail vão as mensagens? (pendente)

28. **Tamanho do repositório:** o repositório tem 88 MB. Desses, cerca de 64 MB são 10 cópias de backup de `linha-do-tempo-detalhes.json`. Levar essas cópias para um repositório só de backups, sem apagar nada? Com isso o repositório fica abaixo de 50 MB, e o jsDelivr volta a aceitar arquivos novos. (13/12)

29. ~~Grupo de não exploradores~~: respondida.

30. ~~Lote A~~: respondida.
31. **Páginas duplas ou separadas?** Os casos são Piccard e Walsh, Catherwood e Stephens, Bougainville e Baret. (13/12)
32. **Conquistadores:** Pizarro e Cortés entram em Grandes exploradores? (13/12)
33. **Astronautas:** vão para "Aviação" ou para uma categoria nova, "Espaço"? (13/12)

34. **Contagens direto do CMS:** a proposta é que o Worker da Cloudflare consulte o CMS do Webflow com uma chave só de leitura. O próprio Alberto cola a chave no Cloudflare, como fez com a Brevo. Assim todos os totais saem do CMS e se atualizam sozinhos. A alternativa é duplicar a lista no Designer com "Start at item 101". Qual das duas? (13/12)

36. **Destinos novos fora das categorias de Guias de destino:** os 8 da América Central e os do Caribe. Fazer uma passada no CMS para ligá-los às categorias e corrigir os números, quando o Caribe terminar? (13/12)

37. ~~Descobertas novas~~: respondida.

38. ~~Perrengues novos~~: respondida.

39. **Neste dia:** [13/12 18h25: regra do Alberto = todo fato com imagem e texto contextualizado. Os 108 novos e 21 antigos sem foto saíram do ar (lista em backup-webflow/neste-dia-113-2026-12-13/PENDENTES-SEM-FOTO.md); hoje 759 fatos, 2 dias com 0 e 12 com 1. A FAZER: (a) achar fotos e completar textos desses 129; (b) nova busca de fatos para os ~315 dias com 2, já com foto e texto completo]  hoje são 780 fatos. Para ter pelo menos 3 por dia faltam 325. Há 113 candidatos prontos, que cobrem 88 dias (lista em `backup-webflow/neste-dia-cobertura-2026-12-13.md`). Incluir os 113 e pesquisar os ~237 dias restantes, mês a mês? (13/12) **RESPOSTA (14/12 14h40): sim.**

40. **30 Recordes e extremos novos** (lista em `backup-webflow/recordes-novos-2026-12-13.md`, com 7 reservas): criar todos? E criar a categoria nova "Mergulho e profundezas"? (13/12) **RESPOSTA (14/12 14h40): sim nas duas (30 recordes e categoria Mergulho e profundezas).**

41. **Linha do tempo, cerca de 56 fatos novos** (lista em `backup-webflow/linha-tempo-candidatos-2026-12-13.md`): incluir os grupos A a D já agora? O grupo E entra conforme os Perrengues e as Descobertas forem publicados. Isso exige uma nova versão dos dados e do globo. (13/12) **RESPOSTA (14/12 14h40): sim para A a D agora; E quando for possível (pendência).**

42. **Igor Bely:** nasceu num veleiro na Ilha da Reunião e é francês. No perfil novo, os países estão como Brasil (principal) e França. Está certo assim? (13/12) **RESPOSTA (14/12 14h40): Igor Bely é cidadão francês. Feito: países = França (fr) no perfil de explorador, 4 línguas.**
43. **Beto Pandiani, Rota Polar:** o perfil antigo dele na WAS diz que ele "cruzou" a Passagem Noroeste. As fontes indicam que a expedição parou em Arctic Bay, a menos de 400 km do fim da passagem. Ajustar o perfil antigo? (13/12) **RESPOSTA (14/12 14h40): sim, "navegou pela Passagem Noroeste até Arctic Bay". A fazer no perfil de aventureiro do Beto, junto com as escalas.**
44. **Afirmações que vêm só dos próprios exploradores:** "primeiro a cruzar o Pacífico Sul sem cabine", do site do Beto, e as milhagens do Igor, de entrevistas. Confirmar com eles? (13/12) **RESPOSTA (14/12 14h40): sim, entram na lista de perguntas aos aventureiros (feito).**

### Projetos futuros
27. **Modelos 3D interativos,** como o do HMS Erebus: quando começar, e em quais páginas? (12/12)

35. **Vídeos tutoriais do portal:** um vídeo geral de 2 a 3 minutos mais um vídeo de 60 a 90 segundos por seção, nas 4 línguas e com legendas. Claude faz o roteiro e grava as telas; Alberto monta no DaVinci. Entram numa página "Comece aqui". Quando começar? A ideia é depois que o visual se estabilizar. (13/12)

## Respondidas

- 13/12, 15h14 — Criar os 30 Perrengues e as 20 Descobertas por Acaso novas. Criar os perfis dos protagonistas que faltam, aos poucos, em lotes.
- 13/12, 14h28 — O site passa a abrir no tema claro. O escuro continua disponível no botão.
- 13/12, 14h28 — A nova seção se chama "Heróis Invisíveis". Cada perfil tem pesquisa em fontes fidedignas e separa o que é confirmado, o que não é confirmado e o que é especulação; a especulação importante entra, marcada como tal.
- 13/12, 14h28 — Começar os Grandes exploradores do lote A pela ordem de citações (Weddell, Roosevelt, Bonpland, Johansen…). Auditar todas as contagens do site por causa do limite de 100 itens do CMS.
- 13/12, 14h02 — Caribe: uma região só, "América Central e Caribe", que junta os destinos das duas no site.
- 13/12, 12h01 — Tema claro: aprovado, com backup antes.
- 13/12, 13h21 — Título da reportagem: "A guerra silenciosa que desenhou o mapa do mundo". Entra no menu com o selo "novo".
- 13/12, 11h51 — Canal do Panamá: passou para a América Central. Os restos dos 2 mergulhadores ficam no texto do Great Blue Hole.

## 16/12, 13h07 — nomes que surgiram hoje (Alberto decide depois se entram na fila de perfis)
- Alonso de Ojeda: chegou a Aruba e Curaçao em 1499; ligaria aos destinos Arikok e Christoffelpark.
- Matthew Webb: primeiro a atravessar o Canal da Mancha a nado (1875); ligaria a Gertrude Ederle e Lynne Cox.
- Diana Nyad: nado Cuba–Flórida (2013); ligaria a Lynne Cox.
- Fanny Bullock Workman: alpinista, rival de Annie Smith Peck na disputa de altitude de 1908–1909.
- Tom Campbell Black, Bror Blixen, Denys Finch Hatton: ligados a Beryl Markham.

## 16/12, 13h09 — para o Alberto fazer depois
- Curaçao: apagar no CMS do Webflow (coleção de destinos) o item duplicado "DUPLICADO - Christoffelpark (nao usar)", id 6b22a83fc7efee5d42a1f266, slug christoffelpark-ccf89. Está em rascunho e nunca foi publicado. O destino certo é /destinations/christoffelpark (item 6b22a81a1952c5078fce6695).
- (16/12 13h30) Nomes citados no destino Sac Actun, sem perfil: Alberto Nava, Alejandro Álvarez, Franco Attolini (acharam Naia no Hoyo Negro, 2007), Robert Schmittner e Guillermo de Anda (Gran Acuífero Maya). Alberto decide se viram perfis (Heróis Invisíveis?).

## 17/12, 12h15 — para o Alberto fazer no Designer (a API não deixa)
- Imagem de compartilhamento (Open Graph) nos modelos de coleção: em Page settings de cada modelo, ligar "Open Graph image" ao campo "Foto principal". Faltam: Expedições históricas, Descobertas por Acaso, Perrengues da Aventura, Radar WAS e Filmes. (Grandes exploradores e Destinos já têm.) Fotos e Coleções da Filmoteca não têm título/descrição SEO ligados.

## 17/12, 12h15 — pergunta (fim da fila dos recordes)
- Recorde "O raio mais longo já medido" (829 km, EUA, 2017): não é lugar, pessoa nem expedição. Onde fica a página própria dele? Opções: (a) Destinos, como "Grandes Planícies dos EUA"; (b) uma página fixa nova em Mundo WAS sobre raios e tempestades; (c) Descobertas por Acaso não serve (não foi achado por acaso).

## 17/12, 12h20 — pauta pedida pelo Alberto (entra na fila, sem data)
- Grande reportagem: pessoas com deficiência física e intelectual e neurodivergentes (autismo, síndrome de Down e outras) e o que a aventura pode mudar na qualidade de vida delas.
  - Uma seção sobre Vicente Albanês e outras pessoas que dedicam a vida a dar mais qualidade de vida, no dia a dia, a pessoas com deficiência.
  - Pesquisa com dados públicos e fidedignos de instituições respeitáveis (pesquisas publicadas, com fonte), infográficos.
  - 4 línguas, como as outras grandes reportagens. Confirmar com o Alberto quem é Vicente Albanês (grafia, contato, o que pode ser publicado) antes de escrever sobre ele.

## 17/12, 12h22 — pedidos do Alberto para a fila (depois dos recordes e dos pares)
- Mais destinos no México (além de Sac Actun e Barrancas del Cobre).
- Destinos para as ilhas pequenas do Caribe sem página própria: São Bartolomeu, Saba, Santo Eustáquio, lado holandês de São Martinho (Sint Maarten) e outras que faltarem.
- América do Sul (levantamento de 17/12 12h30 pelo índice da busca): faltam Colômbia, Paraguai, Uruguai, Guiana, Suriname; territórios Guiana Francesa, Malvinas/Falklands e Geórgia do Sul. Bolívia ganha o Salar de Uyuni nesta leva dos recordes (antes não tinha nenhum).
- Para o Alberto fazer (lembrete): apagar o Curaçao duplicado (item 6b22a83fc7efee5d42a1f266) e o passo no Designer da contagem de destinos parada em 100.

## 17/12, 12h26 — pedido do Alberto: pelo menos 1 destino por país da África (fila)
- Levantamento (índice da busca de 17/12 15h20 UTC): 14 destinos em 8 países + Reunião (França).
  - Tanzânia 3 (kilimanjaro-national-park, serengeti-national-park, ol-doinyo-lengai); RD Congo 2 (mount-nyiragongo, virunga-national-park); África do Sul 2 (kruger-national-park, cape-town); Egito 2 (suez-canal, ss-thistlegorm); Uganda (bwindi-mountain-gorillas); Etiópia (erta-ale); Namíbia (etosha-national-park); Botsuana (moremi-game-reserve); Reunião/França (piton-de-la-fournaise).
- Faltam 46 países: Angola, Argélia, Benim, Burkina Faso, Burundi, Cabo Verde, Camarões, Chade, Comores, Congo, Costa do Marfim, Djibuti, Eritreia, Essuatíni, Gabão, Gâmbia, Gana, Guiné, Guiné-Bissau, Guiné Equatorial, Lesoto, Libéria, Líbia, Madagascar, Malawi, Mali, Marrocos, Mauritânia, Maurício, Moçambique, Níger, Nigéria, Quênia, República Centro-Africana, Ruanda, São Tomé e Príncipe, Senegal, Seicheles, Serra Leoa, Somália, Sudão, Sudão do Sul, Togo, Tunísia, Zâmbia, Zimbábue.
- Países em guerra ou com alerta máximo (Sudão, Sudão do Sul, Somália, Líbia, Mali, Níger, Burkina Faso, RCA, Chade e outros): seguir o modelo do destino Iêmen (situação atual, sem incentivar a viagem, alternativas seguras).
- Obs.: Canárias, Madeira e Açores estão como Europa no site; Santa Helena, Mayotte e Saara Ocidental ficam como opcionais (perguntar ao Alberto).
- (12h29) Alberto decidiu: Santa Helena, Mayotte e Saara Ocidental também entram na fila da África ("somos exploradores e aventureiros").

## 17/12, 12h29 — levantamento da Europa (pedido de relatório; fila: 1 destino por país, como na África)
- Hoje: 21 destinos em 10 países. Itália 5 (mount-etna, mount-vesuvius, stromboli, blue-grotto-capri, frasassi-caves); Islândia 3 (fimmvorduhals-eyjafjallajokull, hekla, vatnajokull-national-park); Espanha 3 (mount-teide, timanfaya-national-park, caves-of-drach); Portugal 2 (azores, mount-pico); Eslovênia 2 (postojna-cave, skocjan-caves); Rússia 2 (mount-elbrus, murmansk); Áustria (eisriesenwelt); Croácia (plitvice-lakes-national-park); Grécia (santorini-volcano); Suécia (sarek-national-park).
- Faltam 35 países: Albânia, Alemanha, Andorra, Bélgica, Bielorrússia, Bósnia e Herzegovina, Bulgária, Dinamarca, Eslováquia, Estônia, Finlândia, França, Hungria, Irlanda, Kosovo, Letônia, Liechtenstein, Lituânia, Luxemburgo, Macedônia do Norte, Malta, Moldávia, Mônaco, Montenegro, Noruega, Países Baixos, Polônia, Reino Unido, República Tcheca, Romênia, San Marino, Sérvia, Suíça, Ucrânia, Vaticano.
- Territórios sem destino: Svalbard, Ilhas Faroé, Gibraltar, Ilha de Man, Ilhas do Canal, Åland, Madeira, Jan Mayen.
- Fronteira Europa/Ásia (a decidir com o Alberto): Turquia (Capadócia está como Ásia), Chipre, Geórgia, Armênia, Azerbaijão.

## 17/12, 12h34 — decisões e pedidos do Alberto
- Europa: incluir todos os destinos levantados (35 países + territórios) na fila.
- Países transcontinentais (Turquia, Chipre, Geórgia, Armênia, Azerbaijão): aparecem nos dois continentes, com uma nota explicando que o país pode ser encontrado na Europa e na Ásia.
- Destinos com conflito armado, guerra, revoltas ou revoluções (Ucrânia, Bielorrússia, Rússia e outros): sempre com alerta e um símbolo de alerta no destino.
- **PRIORIDADE (em breve):** seção "Alerta WAS", que pode ir para a Home: áreas em alerta por guerras, revoluções e conflitos e também por desastres naturais (terremotos, vulcões em erupção, tempestades, furacões, tornados etc.). Precisa de fontes oficiais e atualizadas (avisos de governos, USGS, Smithsonian GVP, NOAA/NHC, GDACS e similares) e de um jeito de manter atualizado (a decidir com o Alberto).

## 17/12, 12h40 — levantamento da Ásia (fila: 1 destino por país)
- Hoje (índice da busca): 31 destinos com continente Ásia em 13 países. Nepal 9 (annapurna-i, dhaulagiri, manaslu, sagarmatha-national-park, e divididos com a China/Índia: mount-everest, cho-oyu, lhotse, makalu, kangchenjunga); Paquistão 4 (k2, broad-peak, gasherbrum-i, nanga-parbat; os 3 primeiros divididos com a China); China 1 só dela (zhangjiajie-national-forest-park) + 7 divididos; Indonésia 6 (bali, kawah-ijen, komodo-national-park, krakatoa, mount-bromo, mount-rinjani; carstensz-pyramid e raja-ampat estão como Oceania); Rússia asiática 3 (wrangel-island, cape-chelyuskin, northeast-passage); Índia 1 (kaziranga-national-park) + Kangchenjunga; Vietnã (hang-son-doong); Malásia (gunung-mulu-national-park); Japão (sakurajima); Sri Lanka (sri-lanka); Iêmen (yemen); Jordânia (wadi-rum-protected-area); Turquia (cappadocia-hot-air-balloons). Irã entra agora com o Deserto de Lut; Baikal (Rússia) e Mar Morto (Israel, Jordânia, Cisjordânia) vêm nesta leva dos recordes.
- Faltam 31: Afeganistão, Arábia Saudita, Bahrein, Bangladesh, Brunei, Butão, Camboja, Catar, Cazaquistão, Coreia do Norte, Coreia do Sul, Emirados Árabes Unidos, Filipinas, Iraque, Israel, Kuwait, Laos, Líbano, Maldivas, Mongólia, Myanmar, Omã, Palestina, Quirguistão, Singapura, Síria, Tailândia, Tajiquistão, Timor-Leste, Turcomenistão, Uzbequistão. Mais os transcontinentais (Armênia, Azerbaijão, Geórgia, Chipre). Territórios: Hong Kong, Macau, Taiwan.

## 17/12, 13h44 — Alerta WAS (acréscimo) e levantamento da Oceania
- Alerta WAS também cobre epidemias e doenças, e tudo o que peça ao viajante conferir duas vezes antes de embarcar (além de guerras, revoltas, terremotos, vulcões, tempestades, furacões, tornados).
- Primeiro uso do símbolo de alerta: Lago Baikal (Rússia), caixa "⚠ Alerta de viagem" no topo da página (classe ds-alerta, estilo inline âmbar, funciona nos dois temas). Quando a seção Alerta WAS existir, padronizar a caixa (classe no CSS do site) e ligar à seção.
- Oceania hoje (índice da busca, 169 destinos): 15 destinos.
  - Austrália 5: great-barrier-reef-marine-park, kakadu-national-park, uluru-kata-tjuta-national-park, mount-kosciuszko, torres-strait.
  - Nova Zelândia 3: fiordland-national-park, milford-track, waitomo-caves.
  - Vanuatu 1: mount-yasur.
  - Indonésia (Nova Guiné ocidental) 2: carstensz-pyramid, raja-ampat. País transcontinental: entra na Ásia e na Oceania com nota.
  - Territórios: Polinésia Francesa 2 (tahiti, marquesas-islands), Nova Caledônia 1 (new-caledonia), Havaí/EUA 1 (kilauea).
  - Sem destino, países (11): Papua-Nova Guiné, Fiji, Ilhas Salomão, Samoa, Tonga, Kiribati, Tuvalu, Nauru, Micronésia, Ilhas Marshall, Palau.
  - Sem destino, territórios: Guam, Ilhas Marianas do Norte, Samoa Americana (EUA); Ilhas Cook, Niue, Tokelau (Nova Zelândia); Pitcairn (Reino Unido); Wallis e Futuna (França); Ilha Norfolk (Austrália); Ilha de Páscoa/Rapa Nui (Chile, na Polinésia).
  - A decidir com o Alberto: fila de 1 destino por país e por território, como na África e na Europa.

## 17/12, 13h50 — decisões do Alberto
- Oceania: entra na fila pelo menos 1 destino por país (os 11 que faltam) e por território, exceto onde não houver destino bom de verdade.
- Pedido: lista de outros territórios do mundo que não são países. Proposta enviada às 14h05 (abaixo), aguardando escolha.
  - Atlântico: Bermudas; Saint-Pierre e Miquelon (França); Ascensão e Tristão da Cunha (junto com Santa Helena); Sandwich do Sul (junto com Geórgia do Sul); Ilha Bouvet (Noruega, desabitada).
  - Índico e Antártico: Zanzibar (Tanzânia); Socotra (Iêmen, com alerta); Rodrigues (Maurício); Chagos (Reino Unido/Maurício, acordo de 2025); Ilha Christmas e Ilhas Cocos (Austrália); Kerguelen, Crozet e Amsterdã (França); Heard e McDonald (Austrália, desabitadas).
  - Pacífico e Américas: Clipperton (França); Juan Fernández (Chile); Midway e outras ilhas remotas dos EUA (quase todas fechadas).
  - Europa e Ásia: Monte Athos (Grécia); Tibete como região (Lhasa, Kailash); Akrotiri e Dhekelia (bases britânicas em Chipre).
  - Status disputado (nota neutra com todas as posições + alerta): Kosovo, Palestina (Cisjordânia e Gaza), Somalilândia, Abecásia, Ossétia do Sul, Transnístria, Norte de Chipre, Caxemira.

## 17/12, 14h25 — CANCELADO às 14h27: agendamento da busca (não entra no dossiê)
- 14h27: o Alberto desistiu. A atualização a cada 3 horas e a cada registro de conteúdo já basta; não criar conferência diária.
- O Alberto quer uma conferência diária da busca interna, feita pela outra conta (a conta principal) como tarefa agendada. Esta conta não cria o agendamento.
- O que a tarefa deve fazer (proposta das 14h30):
  - Ver as últimas rodadas do workflow "Índice da busca" e ler o log se alguma falhar.
  - Conferir se as páginas registradas em ENTRADAS-NO-SITE.md nas últimas 48 h estão no v1/busca/indice.json, com foto.
  - Se faltar algo, ou se a última rodada boa tiver mais de 6 h, disparar uma rodada (gh workflow run busca-indice.yml).
  - Relatar o total do índice e quantas páginas estão sem foto por seção.
- Horário sugerido: 19h43 de Brasília. Não editar o Webflow nem publicar.
- Já feito hoje nesta conta (LEIA de recordes-paginas-2026-12-17, seção "Busca interna"): o workflow espera 4 min nas rodadas disparadas por registro, a publicação não falha mais por conflito e o gerador aceita mais formatos de foto.

## 17/12, 17h39 — ordem da fila (Alberto)
- Ordem combinada:
  1. Terminar as páginas próprias dos recordes (6 destinos, 8 perfis, 3 expedições e a passada de links).
  2. Alerta WAS (prioridade).
  3. Duplas.
  4. As 43 sugestões.
  5. Itens técnicos.
- As filas grandes de destinos por país e território entram no dossiê de retorno como fila organizada. As que derem tempo, faço antes.
- Decisões do Alerta WAS (17h45):
  - Lugar: faixa curta na Home com os alertas mais graves, mais a página própria /alerta-was com todos.
  - Atualização: automática a partir de fontes oficiais (avisos de viagem, USGS, vulcões, furacões, OMS), várias vezes ao dia. Os textos de conflito são revisados pela WAS.
  - Símbolo: ⚠ também nos cards (mapa, listas, busca), além da caixa dentro da página.

## 18/12, 05h40 — respostas do Alberto (antes do dossiê de retorno)
- RESPONDIDA: a grafia é **Vicente Albanez** (com Z). O que pode ser publicado sobre ele continua aberto.
- RESPONDIDA: o Radar fica só no menu Serviços (já é assim desde o menu 3.27).
- ABERTA: quais das 10 ideias de serviço entram na fila (janela de clima; permissões e burocracia; saúde do viajante; plano "se eu não voltar"; diretório de resgate; checklists; calculadoras; parceiros verificados; mural de expedições e companheiros; diário e rastreamento ao vivo). Sugestão enviada: 2 e 3 primeiro, depois 4 e 10.
- ABERTA: onde fica a página própria do recorde do megaflash (destino nas Grandes Planícies dos EUA ou página fixa nova sobre raios e tempestades em Mundo WAS).

## 18/12, 20h20 — chat WAS Inicial 21: a lista das 43 sugestões não está no repositório
- ABERTA: a fila manda fazer "as 43 sugestões aprovadas", mas a lista dos 43 nomes não foi gravada em nenhum arquivo (repo inteiro, 2.244 commits, e Claude Docs conferidos). O que existe: a lista de 28 do Alberto (todos feitos, mais Gabeira, Harila, Tenjen, Eustace e as duplas) e os 5 nomes da pergunta "Nomes novos para perfis" (Ojeda, Webb, Nyad, Bullock Workman, Campbell Black/Blixen/Finch Hatton). A lista foi montada em 16/12 entre 06h42 e 07h00, provavelmente no chat da outra conta. Pedido: colar a lista (ou dizer em que chat está). Enquanto isso, o item foi para o fim da fila e o trabalho seguiu nos itens técnicos.
- RESPONDIDA 18/12 21h11: o Alberto não sabe de que lista das 43 se trata (nunca foi gravada). O item saiu da fila; se ele quiser, monta-se uma lista nova para aprovar.
- RESPONDIDAS 18/12 21h15: 22 (301: ele faz no computador; tutorial na seção 6 do dossiê 2047; lembrar), 23 (Antártica só Hillary e Yellowstone só Clark: ok). 21: montar lista nova de perfis → 42 sugestões em backup-webflow/exploradores-novos-2026-12-16/lista-sugestoes-2026-12-18.md, aguardando aprovação.

- 18/12 21h46 (chat WAS Inicial 22): Spitsbergen no perfil de Irvine ficou sem link (não há destino Svalbard). Quer um destino Svalbard/Spitsbergen na fila de destinos?
