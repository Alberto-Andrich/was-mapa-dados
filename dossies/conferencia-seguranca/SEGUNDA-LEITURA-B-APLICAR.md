# Segunda leitura, segunda rodada: 29 guias prontos para gravar (24/12/2026)

**Nada foi gravado no Webflow nem publicado.** São os 29 guias que entraram depois em `ferramentas/destinos/conta2/segunda-leitura.md`.

| Fila (`ferramentas/cms/fila/`) | Guias |
|---|---|
| `seg-leitura2b-1.json` (48 itens) | raja-ampat, mariposa-monarca, barranca-del-cobre, komodo-national-park, galapagos-national-park, bali, sri-lanka, manu-national-park, tsingy-de-bemaraha-national-park, lake-malawi-national-park, pico-cao-grande, maletsunyane-falls |
| `seg-leitura2b-2.json` (48 itens) | masai-mara-national-reserve, cherrapunji, ichkeul-national-park, gunung-mulu-national-park, kaziranga-national-park, loango-national-park, outamba-kilimi-national-park, djoudj-national-bird-sanctuary, abuko-nature-reserve, zona-colonial-santo-domingo, pitch-lake-caroni, laguna-san-ignacio |
| `seg-leitura2b-3.json` (20 itens) | hang-son-doong, port-royal, sac-actun, sotano-de-las-golondrinas, mlilwane-wildlife-sanctuary |

## Antes de gravar
- A fila troca o campo `corpo` inteiro. A base foi lida do CMS em 24/12, só para leitura (`base-cms-b.json.gz`). Nenhuma outra fila da pasta mexe nestes 29 guias (conferido em 24/12). Se alguém gravou um destes guias depois, a fila apaga a mudança. Últimas gravações vistas: 22/12.
- Mudam `corpo` e `atualizado-em`; em raja-ampat, mariposa-monarca, barranca-del-cobre, também `resumo`; em raja-ampat, também `descricao-seo`. O JSON-LD não muda.
- Refazer: em `ferramentas/destinos/segunda-leitura-b/`, `python3 monta.py filas` e depois `python3 testa.py`.

## Vence logo: reler
- **sri-lanka:** o governo prevê a linha de trem normal até 15/01/2027. Cota de combustível conferida em 23/12.
- **masai-mara:** fim do surto de ebola esperado para 23/12, sem confirmação achada.
- **komodo:** fechamento do porto depois de 23/12.
- **lake-malawi:** racionamento de combustível sem data para acabar.
- **galapagos:** estado de exceção em sete províncias da costa, 60 dias desde 15/12.
- **manu:** estado de emergência em Madre de Dios, prorrogado em junho por 60 dias; não achamos a situação atual.
- **hang-son-doong:** vagas e roteiro de teste de 2027.

## Como foi feito
- 133 trocas nas 4 línguas e 49 ajustes meus (`ajustes.py`), quase todos para tirar contradições da mesma página.
- Li cada página em português depois das trocas. **Não reli:** a seção História, “Lugares parecidos”, legendas e rotas históricas.
- Inglês, espanhol e francês: um programa comparou números e negações dos trechos mudados com o português, e olhei as diferenças. Só parte desses trechos foi lida por inteiro.
- **Espanhol em “tú”:** 23 páginas estavam em “usted”. Revi uma a uma as frases convertidas; a busca final não achou “usted” restante. Em bali e sri-lanka, só os botões estavam em “usted”.
- Teste automático (`testa.py`): 116 itens, 29 guias, 0 erros. Confere 4 línguas, tags fechadas, JSON-LD igual, texto antigo ausente e palavras novas com origem numa troca ou num ajuste. Não julga se o fato está certo.

## Fontes oficiais que eu reabri em 24/12/2026
A ferramenta de leitura muitas vezes entrega cópia guardada, de até alguns dias antes.

- **México:** avisos dos EUA (29/05/2026) e do Reino Unido (24/11/2026). Confirmados.
- **Equador:** EUA (18/08/2026) e Reino Unido, com seguro de saúde e reserva para Galápagos. Confirmados.
- **Indonésia:** Reino Unido (7/12/2026), com Papua, febre amarela e declaração All Indonesia; TravelHealthPro (certificado a partir de 9 meses). Wayag: operadoras, Greenpeace e imprensa; o aviso do governo aparece na busca, mas a página não abriu. Komodo: aviso do porto visto pela imprensa.
- **Sri Lanka:** Reino Unido (23/12/2026) e EUA (14/10/2025). Trens e deslizamentos: imprensa que cita o governo.
- **Peru:** EUA (04/09/2026). **Altitude:** CDC.
- **Madagascar:** EUA (05/12/2025) e Reino Unido. Faltava a RN34 na troca. Ataque de Bekopaka: imprensa local.
- **Malaui, Quênia, Índia, Tunísia, Malásia, Lesoto, São Tomé, Serra Leoa, República Dominicana, Senegal e Gâmbia:** entrada, saúde ou segurança, na página do Reino Unido, dos EUA ou do próprio país.
- **Gabão:** Reino Unido e EUA (nível 2, vistos suspensos para americanos).
- **Jamaica:** Reino Unido (entrada) e Ministério da Saúde jamaicano (Brasil na lista), este só no trecho mostrado pela busca.
- **Mergulho e voo:** DAN (12, 18 horas ou mais).

**Não reabri, vale a leitura da outra equipe:** avisos de segurança de Vietnã, Trinidad, Jamaica e Essuatíni; aviso dos EUA para Serra Leoa, Senegal, Gâmbia, Malásia e República Dominicana; aviso francês de pirataria no Gabão; Oxalis; furacão Melissa; norma mexicana das baleias; acidentes em Nusa Penida; regras do parque da Masai Mara; preços.

## Não casou de primeira
- Rótulos em negrito, cartões novos e a barra de meses pediram regra própria no programa.
- galapagos 2: em inglês, a frase antiga aparecia duas vezes; troquei só a do quadro, e o parágrafo ganhou uma frase com os documentos que faltavam.
- kaziranga 1: a troca não trazia título; usei “Avisos oficiais”.
- hang-son-doong 3: o negrito dos meses foi mantido.
- bali e sri-lanka: a linha de conferência tem outro texto; a data nova entrou no fim dela.

## Decidir ou conferir
- **Febre amarela na Indonésia:** estes três guias não falavam do certificado, exigido de quem chega do Brasil. Conferir os guias da Indonésia da primeira rodada (mount-bromo, mount-rinjani, krakatoa, kawah-ijen, carstensz-pyramid) e o resto do site.
- **mariposa-monarca e barranca-del-cobre:** basta o alerta no topo, ou devem sair das listas de sugestão?
- **“Até 72 horas antes”** (cartão da Índia, formulário de Serra Leoa) podia ser lido como prazo final. Aqui virou “nas 72 horas antes”. Conferir a mesma frase em outros guias.
- As fontes novas estão em `segunda-leitura.md`, mas não entraram como links no fim das páginas.
- A data do JSON-LD continua a antiga, como nos lotes anteriores.

## Por guia

### raja-ampat (Indonésia)
- Troca 1 (GRAVE): Wayag fechada
- Troca 2 (GRAVE): roteiro leva a Wayag
- Troca 3 (GRAVE): roteiro leva a Wayag
- Troca 4 (GRAVE): cruzeiro passa por Wayag
- Troca 5 (leve): brasileiro não precisa mais de visto
- Troca 6 (leve): malária: remédio preventivo
- Troca 7 (leve): crocodilos
- Troca 8 (leve): avisos oficiais (bloco comum da Indonésia, mais a frase da Papua)
- **Ajustado depois das trocas (pt):**
  - Antes: Desde 3 de julho de 2025, brasileiros entram na Indonésia sem visto por até 30 dias, sem prorrogação: confira as regras atuais. → Desde 3 de julho de 2025, brasileiros entram na Indonésia sem visto por até 30 dias, sem prorrogação: confira as regras atuais. Quem chega de país com risco de febre amarela, como o Brasil, precisa do certificado de vacina, a partir de 9 meses de idade. Preencha também a declaração All Indonesia, grátis, nas 72 horas antes de chegar.
  - Antes: 4 horas ou mais de barco → 4 horas ou mais de barco; fechada desde junho de 2025
  - resumo: O recife mais rico do planeta, no leste da Indonésia: mergulho e snorkel, o mirante de Piaynemo e as ilhas de Misool, vilas sobre a água e roteiros de 1 a 2 semanas.
  - descricao-seo: Como visitar Raja Ampat em 2026: melhores mergulhos, snorkel, Piaynemo e Misool, Wayag fechada, casas de hóspedes ou cruzeiro, taxas, melhor época, segurança e história.
- **Decisão:** Wayag segue fechada: a tabela de distâncias, o resumo e a descrição de busca ainda a ofereciam. Entrou o certificado de febre amarela, que faltava.
- **Sem confirmar, segundo a segunda leitura:** fechamento de Wayag hoje, por fonte oficial: o aviso do governo local de junho de 2025 (infopublik.id) não abriu, e a checagem mais nova é de julho de 2026, de operadoras; por isso o texto manda confirmar no escritório de turismo. As operadoras divergem no início do bloqueio (junho ou fim de julho de 2025). Neptune inclui Aljui no bloqueio. Câmara hiperbárica em Waisai ou Sorong: não achei prova de que funcione; o texto atual, prudente, pode ficar.

### mariposa-monarca (México)
- Troca 1 (GRAVE): aviso com nível, motivo e data
- Troca 2 (GRAVE): bases em Michoacán
- Troca 3 (GRAVE): cartão do El Rosario
- Troca 4 (leve): sinais de mal de altitude
- Troca 5 (leve): temporada e horário de 2026-2027
- **Ajustado depois das trocas (pt):**
  - Alerta novo no topo: Antes de tudo: El Rosario e Sierra Chincua, os santuários mais conhecidos, ficam em Michoacán. Os Estados Unidos dizem para não viajar a esse estado (nível 4, 29/05/2026) e o Reino Unido só aceita viagem essencial (24/11/2026). Prefira os santuários do Estado do México e leia a parte de Segurança antes de comprar.
  - Antes: A trilha é mais longa, mas mais plana: boa opção para famílias e para quem tem menos fôlego. → A trilha é mais longa, mas mais plana: boa opção para famílias e para quem tem menos fôlego. Vale o mesmo aviso de El Rosario: os Estados Unidos e o Reino Unido desaconselham o estado.
  - Antes: Dá para subir a cavalo. → Dá para subir a cavalo. O Cerro Pelón fica na divisa: suba só pelo lado do Estado do México.
  - resumo: Os EUA e o Reino Unido desaconselham Michoacán, onde fica parte dos santuários (dez. 2026). Bosques de oiamel a mais de 3.000 m onde milhões de borboletas-monarca chegam do Canadá e dos EUA para passar o inverno. Patrimônio Mundial da UNESCO desde 2008.
- **Decisão:** Alerta no começo da página e no resumo. O cartão de Sierra Chincua não trazia o aviso de Michoacán. Cerro Pelón fica na divisa: mandar subir só pelo lado do Estado do México é conselho nosso.
- **Sem confirmar, segundo a segunda leitura:** preços desta temporada (o texto já manda confirmar); quais partes exatas da reserva estão proibidas aos funcionários dos EUA (o aviso não lista). Cerro Pelón fica na divisa: subir só pelo lado do Estado do México.

### barranca-del-cobre (México)
- Troca 1 (GRAVE): aviso com nível, motivo e data
- Troca 2 (GRAVE): convite a descer ao fundo dos cânions
- Troca 3 (GRAVE): ida às cachoeiras de Basaseachi
- Troca 4 (leve): Chepe Express não vai a Chihuahua; Los Mochis
- **Ajustado depois das trocas (pt):**
  - Alerta novo no topo: Antes de tudo: os Estados Unidos põem Chihuahua no nível 3, repense a viagem, e proíbem seus funcionários de ir às Barrancas del Cobre (29/05/2026). O Reino Unido só abre exceção para a linha do trem, Creel e poucos trechos (24/11/2026). Urique, Batopilas e Basaseachi ficam de fora. Leia a parte de Segurança antes de comprar.
  - Antes: A Piedra Volada cai 453 m, mas só corre na estação das chuvas. → A Piedra Volada cai 453 m, mas só corre na estação das chuvas. Fica fora das exceções do aviso do Reino Unido: leia “Como chegar” e “Segurança” antes.
  - Antes: O Divisadero fica a cerca de 48 km de Creel. → O Divisadero fica a cerca de 48 km de Creel. O aviso do Reino Unido abre exceção para a estrada de Chihuahua a Creel, mas não cita a de Creel ao Divisadero: nesse trecho, prefira o trem.
  - resumo: Os EUA pedem para repensar a viagem a Chihuahua e o Reino Unido desaconselha boa parte da serra (dez. 2026). Rede de cânions profundos na Sierra Tarahumara, no norte do México. A Barranca de Urique passa de 1.800 m de fundo. O trem Chepe cruza a serra, e o povo rarámuri vive na região.
- **Decisão:** Alerta no começo e no resumo. O aviso britânico não cita a estrada de Creel ao Divisadero entre as exceções: a página agora sugere o trem ali.
- **Sem confirmar, segundo a segunda leitura:** funcionamento do teleférico e do ZipRider hoje; situação semana a semana em Urique e Batopilas (achei só imprensa sem data). O texto novo diz a dúvida e manda perguntar. O espanhol da página usa "usted"; as trocas usam "tú", como pede o brief.

### komodo-national-park (Indonésia)
- Troca 1 (GRAVE): porto fecha a navegação na chuva
- Troca 2 (GRAVE): barcos: naufrágio e proibição de navegar à noite
- Troca 3 (leve): avião depois do mergulho e câmara
- Troca 4 (leve): terremoto e tsunami
- Troca 5 (leve): avisos oficiais (bloco comum da Indonésia)
- **Ajustado depois das trocas (pt):**
  - Antes: A estação seca vai de abril a novembro, com mar calmo no norte e as trilhas secas. → A estação seca vai de abril a novembro, com mar em geral mais calmo no norte e as trilhas secas.
  - Antes: De 21 a 24 de dezembro de 2026, Komodo e Padar ficaram fechadas aos barcos; só Rinca seguiu liberada. Pergunte à KSOP ou à operadora na véspera e tenha dias de folga. Agosto e julho são os meses mais cheios, e também houve fechamento em agosto de 2026. → Isso acontece em qualquer estação: em 2026 houve fechamentos em janeiro, fevereiro, julho, agosto, setembro e dezembro. No de 21 a 23 de dezembro, só Rinca seguiu liberada. Antes de sair, pergunte à KSOP ou à operadora se o porto está aberto e para quais ilhas, e tenha dias de folga. Agosto e julho são os meses mais cheios.
  - Antes: De Bali também há barcos de vários dias que passam por Lombok e Sumbawa. → De Bali também há barcos de vários dias que passam por Lombok e Sumbawa. Quem chega de país com risco de febre amarela, como o Brasil, precisa do certificado de vacina, a partir de 9 meses de idade. Preencha também a declaração All Indonesia, grátis, nas 72 horas antes de chegar.
- **Decisão:** O texto falava do fechamento de 21 a 24/12. O aviso da autoridade do porto que achamos cobre 21 a 23; o dia 24 só aparece numa notícia. Virou frase que não envelhece, com os meses de 2026 em que o porto fechou. “Mar calmo” virou “em geral mais calmo”, porque houve fechamento em julho, agosto e setembro.
- **Sem confirmar, segundo a segunda leitura:** se o fechamento de 23 e 24/12/2026 foi estendido: conferir na KSOP no dia de publicar. A distância de 5 m dos dragões e o aviso sobre menstruação não foram achados em fonte oficial; são prudentes e podem ficar. Estado de Kelimutu depois do terremoto não conferido.

### galapagos-national-park (Equador)
- Troca 1 (GRAVE): trânsito por Guayaquil
- Troca 2 (GRAVE): seguro, reserva de hotel e febre amarela
- Troca 3 (GRAVE): Tortuga Bay: praia proibida para nado
- Troca 4 (GRAVE): mergulho na véspera do voo
- Troca 5 (GRAVE): mergulho: nível, avião e câmara
- Troca 6 (GRAVE): Machalilla fica em província desaconselhada
- Troca 7 (leve): El Niño forte nesta estação
- Troca 8 (leve): lanchas entre as ilhas
- Troca 9 (leve): Sierra Negra: vulcão ativo
- Troca 10 (leve): avisos oficiais (bloco do Equador)
- **Ajustado depois das trocas (pt):**
  - Antes: Não nade na primeira praia, a Playa Brava: as correntes são fortes e o nado é proibido. → Não nade na primeira praia, a Playa Brava: as correntes são fortes e, segundo agências locais, o nado é proibido.
  - Antes: A bagagem passa por inspeção de biossegurança: é proibido levar frutas, sementes, plantas e animais. → A bagagem passa por inspeção de biossegurança: é proibido levar frutas, sementes, plantas e animais. Pedem também reserva de hotel ou carta de convite e seguro de saúde: veja o quadro abaixo.
- **Decisão:** A proibição de nadar na Playa Brava vem de agências locais, não do parque: o texto agora diz isso.
- **Sem confirmar, segundo a segunda leitura:** não achei taxa nova para 2027: a tabela de 2024 segue no site oficial, e o texto pode ficar. A proibição de nadar na Playa Brava vem de agência, não do parque. O seguro obrigatório vem do governo britânico; a página da TCT no gob.ec não o cita. Subida ao cume do Cotopaxi hoje: não achei fonte de dezembro de 2026; o cartão poderia dizer "confirme se o cume está aberto".

### bali (Indonésia)
- Troca 1 (GRAVE): Nusa Penida: corrente e barco
- Troca 2 (leve): avião e vulcão depois do mergulho
- Troca 3 (leve): Batur e Agung: nível e guia obrigatório
- Troca 4 (leve): moto: permissão internacional e seguro
- Troca 5 (leve): raiva: lavar e vacinar
- Troca 6 (leve): metanol: o que é e quando correr
- Troca 7 (leve): valor e endereço da taxa
- Troca 8 (leve): brasileiro não precisa mais de visto
- Troca 9 (leve): data do Nyepi em 2027
- Troca 10 (leve): avisos oficiais (bloco comum da Indonésia)
- **Ajustado depois das trocas (pt):**
  - Antes: Lá de cima se vê o lago da caldeira, o Agung e, em dias limpos, o Rinjani em Lombok. → Lá de cima se vê o lago da caldeira, o Agung e, em dias limpos, o Rinjani em Lombok. Vá com guia licenciado e veja antes o nível de alerta do vulcão.
  - Antes: Use o colete no barco e desista se o mar estiver alto. → Use o colete no barco e desista se o mar estiver alto. Depois de mergulhar com cilindro, espere pelo menos 18 horas antes de voar (DAN).
  - Antes: Do Brasil, a ligação costuma passar pelo Oriente Médio, por Singapura ou por Jacarta. → Do Brasil, a ligação costuma passar pelo Oriente Médio, por Singapura ou por Jacarta. Quem chega de país com risco de febre amarela, como o Brasil, precisa do certificado de vacina, a partir de 9 meses de idade. Preencha também a declaração All Indonesia, grátis, nas 72 horas antes de chegar.
  - Antes: Horários, preços e regras mudam: confirme antes de ir. → Horários, preços e regras mudam: confirme antes de ir. Avisos e regras de segurança conferidos em 24 de dezembro de 2026.
- **Sem confirmar, segundo a segunda leitura:** nível do Agung hoje: não achei página oficial aberta, por isso o texto manda ver a MAGMA. Nível do Batur vem de um blog que cita a MAGMA. Idade mínima e preço da subida do Batur não entram. Não achei fechamento do mar de Bali para hoje; há avisos frequentes da BMKG em dezembro.

### sri-lanka (Sri Lanka)
- Troca 1 (GRAVE): deslizamentos nas montanhas em dezembro
- Troca 2 (GRAVE): linha Kandy–Ella interrompida; não se pendurar na porta
- Troca 3 (GRAVE): roteiro que depende do trem
- Troca 4 (leve): trens em Como chegar
- Troca 5 (leve): ETA obrigatória antes de chegar
- Troca 6 (leve): dengue com número e raiva
- Troca 7 (leve): aviso com nível, motivo e data
- **Ajustado depois das trocas (pt):**
  - Antes: Conte com uma média de 40 km por hora e deixe os trechos longos para o trem. → Conte com uma média de 40 km por hora e não conte só com o trem: a linha das montanhas está em conserto.
  - Antes: taxa de entrada e jipe com guia obrigatórios → taxa de entrada; nos parques de safári, jipe com guia. Em Horton Plains a visita é a pé
  - Antes: Horários, preços e regras mudam: confirme antes de ir. → Horários, preços e regras mudam: confirme antes de ir. Avisos e regras de segurança conferidos em 24 de dezembro de 2026.
- **Decisão:** A página ainda mandava deixar os trechos longos para o trem. O jipe obrigatório não vale para Horton Plains, que se visita a pé.
- **Sem confirmar, segundo a segunda leitura:** quais trechos entre Gampola e Nanu Oya têm trem local hoje. Em 05/12/2026 a linha até Badulla ainda não estava normal, com previsão de 15/01/2027 (Daily FT): reler esta troca depois dessa data. O trem até a estação de Kandy também estava parado em outubro. Valor da ETA para brasileiros: a página oficial aberta não mostra. "Jipe com guia obrigatórios" nos parques não vale para Horton Plains, que se faz a pé (o próprio guia diz isso): ajustar quando mexer na página.

### manu-national-park (Peru)
- Troca 1 (GRAVE): o que fazer com sinais de mal de altitude
- Troca 2 (leve): vacina, malária e leishmaniose
- Troca 3 (leve): setores que fecham por causa de povos isolados, e aviso oficial
- Troca 4 (leve): estado de emergência no caminho de Puerto Maldonado
- **Ajustado depois das trocas (pt):**
  - Antes: Outra grande reserva amazônica, perto de Puerto Maldonado, com collpas de araras e lagos com ariranhas. → Outra grande reserva amazônica, perto de Puerto Maldonado, com collpas de araras e lagos com ariranhas. Em junho de 2026 o distrito estava em estado de emergência: veja o aviso no roteiro até Puerto Maldonado.
- **Decisão:** Tres Cruces aparece com 3.800 m e, na dica, “perto de 4.000”. Não achamos altitude oficial: ficou assim.
- **Sem confirmar, segundo a segunda leitura:** taxa do SERNANP (só portal de trâmites, 29/07/2026); estado da estrada Paucartambo–Pilcopata hoje (não achei boletim); validade atual do estado de emergência. O texto dá Tres Cruces ora com 3.800 m, ora "perto de 4.000": unificar em "cerca de 3.800 metros" quando houver fonte oficial.

### tsingy-de-bemaraha-national-park (Madagascar)
- Troca 1 (GRAVE): assalto armado na estrada de Bekopaka
- Troca 2 (GRAVE): hoje é estação de chuva; novembro já é risco; ciclone
- Troca 3 (leve): não ir na chuva: estrada cortada e ciclone
- Troca 4 (leve): malária, peste e hospital longe
- Troca 5 (GRAVE): aviso oficial, política, entrada e emergência
- Troca 6 (leve): barra de meses e quadro “Época”
- **Ajustado depois das trocas (pt):**
  - Alerta novo no topo: Antes de tudo: bandidos armados já atacaram comboios de turistas na estrada até Bekopaka, e de dezembro a abril a chuva corta o acesso e o parque costuma fechar. Leia “Quando ir” e “Segurança” antes de comprar.
  - Antes: O caminho clássico vai pela costa oeste, a partir de Morondava. → O caminho clássico vai pela costa oeste, a partir de Morondava. A estrada principal do interior até Morondava, a RN34, tem um trecho no nível 3 dos Estados Unidos, reconsidere a viagem: pergunte à operadora como chegar de avião a Morondava.
  - Antes: O nível 3, reconsidere, vale para a região de Menabe ao sul de Morondava e para a estrada de Tsiroanomandidy a Maintirano: não use essas rotas. → O nível 3, reconsidere, vale para a região de Menabe ao sul de Morondava, para a RN34 entre Miandrivazo e Malaimbandy, no caminho para Morondava, e para a estrada de Tsiroanomandidy a Maintirano: não use essas rotas.
- **Decisão:** Faltava a RN34 entre Miandrivazo e Malaimbandy, a estrada principal para Morondava, que os EUA põem no nível 3. Entrou alerta no começo. Na barra dos meses, abril passou a “evitar”, maio e novembro a “possível”.

### lake-malawi-national-park (Malaui)
- Troca 1 (GRAVE): visto e febre amarela
- Troca 2 (GRAVE): falta de combustível
- Troca 3 (leve): esquistossomose: certeza, não hipótese
- Troca 4 (GRAVE): mergulho no lago, altitude e voo
- Troca 5 (leve): crocodilo e hipopótamo
- Troca 6 (leve): aviso oficial e socorro
- **Ajustado depois das trocas (pt):**
  - Antes: A poucos metros da praia de Cape Maclear, o lago Malawi parece um aquário, com montanhas verdes em volta e barcos de pesca na areia. → A poucos metros da praia de Cape Maclear, o lago Malawi parece um aquário, com montanhas verdes em volta e barcos de pesca na areia. Mas a água tem um risco sério, a esquistossomose, e os órgãos de saúde aconselham não entrar: leia Segurança antes de decidir.
  - Antes: O vento forte do sul, o mwera, vira barcos pequenos: se houver alerta, não saia. → O vento forte do sul, o mwera, vira barcos pequenos: se houver alerta, não saia. Antes de entrar na água, leia sobre a esquistossomose, os hipopótamos e os crocodilos na parte de Segurança.
  - Antes: De caiaque ou barco, as ilhas Thumbi West e outras ficam perto da praia, com pedras para pular na água e peixes em volta. → De caiaque ou barco, as ilhas Thumbi West e outras ficam perto da praia, com pedras para pular na água e peixes em volta. Antes de entrar na água, leia sobre a esquistossomose, os hipopótamos e os crocodilos na parte de Segurança.
- **Decisão:** A abertura e o cartão do caiaque convidavam a entrar na água sem falar da esquistossomose.

### pico-cao-grande (São Tomé e Príncipe)
- Troca 1 (GRAVE): cobra-preta venenosa; socorro
- Troca 2 (GRAVE): vacina na entrada, visto, avisos com data
- Troca 3 (leve): escalada: licença, chuva, resgate
- **Sem confirmar, segundo a segunda leitura:** órgão que dá a autorização de escalada e o preço: só achei fonte de escaladores (Mountain Project). Soro contra a cobra-preta e estatística de picadas: nada confirmado; o texto diz a dúvida. Os 450 m são o comprimento da via; a altura da parede segue 370 m, sem contradição.

### maletsunyane-falls (Lesoto)
- Troca 1 (GRAVE): estrada: noite, neve, assalto
- Troca 2 (leve): rapel: véspera, cancelamento, preço
- Troca 3 (leve): descida ao cânion: guia, cheia, raio
- Troca 4 (GRAVE): aviso oficial, entrada pela África do Sul (febre amarela) e socorro

### masai-mara-national-reserve (Quênia)
- Troca 1 (GRAVE): eTA, seguro obrigatório e febre amarela
- Troca 2 (leve): aviso oficial, ebola e telefone de emergência
- Troca 3 (leve): malária: risco alto
- Troca 4 (leve): taxa de 2027, validade de 12 horas e pagamento
- Troca 5 (leve): sair do carro só em ponto autorizado; 25 m dos animais; cheias
- Troca 6 (leve): balão: o que perguntar
- **Ajustado depois das trocas (pt):**
  - Antes: Desde outubro de 2026 o pedido inclui um seguro de saúde obrigatório. → Desde outubro de 2026 o pedido inclui um seguro de saúde obrigatório, que tem de ser o do governo do Quênia: apólice de outro país não vale para isso. Leve também o seu seguro de viagem.
- **Decisão:** O seguro exigido desde outubro de 2026 tem de ser o do governo do Quênia; o texto da troca não dizia que apólice de fora não serve.

### cherrapunji (Índia)
- Troca 1 (GRAVE): guia registrado obrigatório nas trilhas
- Troca 2 (GRAVE): visto, vacina e avisos oficiais com data
- Troca 3 (leve): queda e poços das cachoeiras
- Troca 4 (leve): estrada Guwahati a Shillong: disputa de táxis
- **Ajustado depois das trocas (pt):**
  - Antes: A descida sai de Tyrna e tem cerca de 3.000 a 3.500 degraus. → A descida sai de Tyrna e tem cerca de 3.000 a 3.500 degraus. Vá com guia registrado: o distrito exige desde julho de 2025.
  - Antes: Preencha também o cartão de chegada pela internet, até 72 horas antes. → Preencha também o cartão de chegada pela internet, nas 72 horas antes de chegar.
- **Decisão:** O guia obrigatório só aparecia em Custos; entrou no cartão da ponte de raízes.
- **Sem confirmar, segundo a segunda leitura:** se a regra do guia é cobrada em todas as trilhas hoje: só achei imprensa, sem a ordem oficial, e um blog de 2026 que a repete. Permissão especial de área: não achei exigência para Meghalaya. Situação da estrada em dezembro de 2026: sem notícia nova; o texto manda perguntar. Malária: a TravelHealthPro põe esta parte da Índia em risco baixo.

### ichkeul-national-park (Tunísia)
- Troca 1 (GRAVE): autorização prévia obrigatória
- Troca 2 (leve): avisos oficiais com data; telefones
- **Ajustado depois das trocas (pt):**
  - Antes: O parque é pequeno e se visita em um dia, de carro, a partir de Bizerte ou de Túnis. → O parque é pequeno e se visita em um dia, de carro, a partir de Bizerte ou de Túnis. Peça a autorização de visita pelo menos 7 dias antes: veja Custos.
- **Decisão:** A página abria com visita simples de um dia; agora avisa ali mesmo da autorização com 7 dias.
- **Sem confirmar, segundo a segunda leitura:** se a regra vale do mesmo jeito para estrangeiros e os e-mails da DGF e do CRDA: as notícias não dizem. Não achei nota que cancele a regra. Não reabri as fontes de área, aves e datas históricas. No verão, há parque vizinho fechado por risco de fogo (Zaghouan, maio a outubro de 2026); para Ichkeul, um visitante relatou o mesmo em 2023: vale perguntar.

### gunung-mulu-national-park (Malásia)
- Troca 1 (GRAVE): febre amarela, cartão de chegada e passaporte
- Troca 2 (leve): enchente também em caverna aberta ao público
- Troca 3 (leve): leptospirose e malária
- Troca 4 (leve): Pináculos: idade, água e hora de voltar
- Troca 5 (leve): avisos oficiais
- **Sem confirmar, segundo a segunda leitura:** fechamento do parque hoje: não achei nenhum. Quais voos de Mulu foram cortados: as notícias não dizem. O corte de frequências valia até 24/10/2026. Preço dos Pináculos: o próprio site do parque traz RM 451, 465 e 500; fora do texto. Alguém que não vem de país com risco não precisa do certificado.

### kaziranga-national-park (Índia)
- Troca 1 (GRAVE): visto, vacina e avisos oficiais com data (item novo; título: Avisos oficiais / Official advice / Avisos oficiales / Conseils officiels)
- Troca 2 (leve): ficar sentado no jipe
- **Ajustado depois das trocas (pt):**
  - Antes: Preencha também o cartão de chegada pela internet, até 72 horas antes. → Preencha também o cartão de chegada pela internet, nas 72 horas antes de chegar.
- **Sem confirmar, segundo a segunda leitura:** preço oficial: um guia de 2026 que copia a tabela oficial dá 650 rúpias de entrada para estrangeiros e jipe de 2.200 a 3.200; outro site dá 7.700 por jipe. O texto diz "cerca de" e manda confirmar: pode ficar. Dia exato de fechamento em 2027: não publicado; a página de turismo fala em fechamento de 1º de maio a 31 de outubro. Tensão em Karbi Anglong, ao sul: as notícias que achei são de dezembro de 2025.

### loango-national-park (Gabão)
- Troca 1 (GRAVE): visto antes de embarcar; vacina para todos
- Troca 2 (leve): água doce, hipopótamo na praia, barco
- Troca 3 (leve): avisos oficiais com data; mar; voo interno; telefone
- **Ajustado depois das trocas (pt):**
  - Antes: De julho a setembro, baleias-jubarte passam pela costa e podem ser vistas de barco; golfinhos aparecem o ano todo. → De julho a setembro, baleias-jubarte passam pela costa e podem ser vistas de barco; golfinhos aparecem o ano todo. A França desaconselha fortemente a navegação de lazer no mar do Gabão, por pirataria: leia Segurança antes de reservar.
  - Antes: Fale com a embaixada ou veja o portal evisa.dgdi.ga, e só compre a passagem depois. → Fale com a embaixada ou veja o portal evisa.dgdi.ga, e só compre a passagem depois. O governo dos Estados Unidos informa que o Gabão suspendeu os vistos para cidadãos americanos (2 de abril de 2026).
- **Decisão:** O cartão das baleias ganhou o aviso francês de pirataria. Entrou a suspensão de vistos para americanos, que abri no Departamento de Estado.
- **Sem confirmar, segundo a segunda leitura:** não achei página do parque (ANPN) com preço, licença ou lugar aberto em dezembro de 2026. O guia já manda confirmar com a operadora: manter. Os EUA dizem que o Gabão anunciou em 18/12/2025 a suspensão de vistos para americanos; quem tem esse passaporte deve falar com a embaixada.

### outamba-kilimi-national-park (Serra Leoa)
- Troca 1 (GRAVE): vacina obrigatória, visto, formulário de saúde; Lassa
- Troca 2 (leve): canoa e hipopótamos
- Troca 3 (leve): avisos com data; estrada de dia; fronteira; telefone
- **Ajustado depois das trocas (pt):**
  - Antes: Guias levam os visitantes de canoa pelo rio Little Scarcies em busca de hipopótamos, garças e martins-pescadores. → Guias levam os visitantes de canoa pelo rio Little Scarcies em busca de hipopótamos, garças e martins-pescadores. Só entre com guia do parque e colete salva-vidas.
  - Antes: Para entrar, Serra Leoa exige o certificado de vacina contra a febre amarela, visto e um formulário de saúde preenchido até 72 horas antes em poep.npha.gov.sl. → Para entrar, Serra Leoa exige o certificado de vacina contra a febre amarela, visto e um formulário de saúde preenchido nas 72 horas antes da viagem em poep.npha.gov.sl.
- **Sem confirmar, segundo a segunda leitura:** preço, canoa e cabanas funcionando em dezembro de 2026: sem página oficial atual. O guia manda confirmar com a autoridade: manter. Febre de Lassa: a fonte diz que é endêmica no país e que o risco do turista é muito baixo; não achei dado do distrito do parque. O local exato da prisão de fevereiro é disputado (a Guiné diz que foi em seu território). O visto na chegada custa 80 dólares em dinheiro para britânicos; outros passaportes, confirmar.

### djoudj-national-bird-sanctuary (Senegal)
- Troca 1 (leve): água, crocodilo, rio de fronteira
- Troca 2 (GRAVE): saúde: malária, febre do Vale do Rift, febre amarela
- Troca 3 (leve): avisos oficiais com data; lei; telefones
- **Sem confirmar, segundo a segunda leitura:** preço. O Au-Sénégal dá 2.000 F de entrada, 5.000 F por carro e 4.000 F de piroga, 8h às 18h, passeio de cerca de 1h30, sem data; leitores citam valores maiores: não pôr no texto. A frase "a duração é de algumas horas" pode virar "cerca de 1h30, segundo um guia local". Surto de Rift em 2026: não achei boletim novo.

### abuko-nature-reserve (Gâmbia)
- Troca 1 (GRAVE): febre amarela, visto e taxa do aeroporto
- Troca 2 (leve): avisos oficiais com data; guia; lei; telefones
- **Sem confirmar, segundo a segunda leitura:** preço e horário oficiais. Birdingplaces dá 35 dalasis e 6h30 às 18h, mas não é fonte oficial: não pôr no texto. Situação atual do orfanato de animais: sem fonte recente; trocar "tem também" por "teve, segundo as fontes" se quiserem ser estritos. Os EUA publicam outros números de emergência; usei os do repositório.

### zona-colonial-santo-domingo (República Dominicana)
- Troca 1 (leve): aviso com nível, motivo e data
- Troca 2 (leve): táxi: não parar na rua
- Troca 3 (GRAVE): e-ticket e febre amarela
- **Sem confirmar, segundo a segunda leitura:** guia obrigatório, preço e abrigo do Pico Duarte hoje: não achei página atual do Ministério do Ambiente. O texto já manda confirmar. Telefone da polícia de turismo: os EUA dão 809-222-2026 e o paises-2.json traz 809-200-3500; conferir na próxima revisão do arquivo. O quadro de saúde do repositório resume a exigência de febre amarela como "de país de risco" e cita malária em partes da capital; o TravelHealthPro fala só de quatro estados do Brasil e diz que Santo Domingo não tem malária.

### pitch-lake-caroni (Trinidad e Tobago)
- Troca 1 (leve): aviso com nível, motivo, data e áreas a evitar
- Troca 2 (leve): febre amarela, dengue e colete
- **Sem confirmar, segundo a segunda leitura:** crime em La Brea e em San Fernando: nenhum dos dois governos cita. Tensão com a Venezuela: os alertas que achei são de outubro de 2025; as páginas atuais dos EUA e do Reino Unido não falam disso. Não pus no texto. Visto para brasileiros: só achei sites comerciais; o quadro automático deve tratar disso.

### laguna-san-ignacio (México)
- Troca 1 (leve): temporada 2026-2027
- Troca 2 (leve): temporada 2026-2027
- Troca 3 (leve): autorização do barco, nado e caiaque
- Troca 4 (leve): voo a partir de Tijuana
- Troca 5 (leve): avisos oficiais com data
- **Ajustado depois das trocas (pt):**
  - Antes: Caiaque e passeios a pé completam os dias. → Passeios a pé e caiaque, só fora da área das baleias, completam os dias.
  - Antes: Guerrero Negro, ao norte, e Loreto, ao sul, têm aeroportos com voos regionais. → Guerrero Negro, ao norte, e Loreto, ao sul, têm aeroportos com voos regionais. Quem vem do norte atravessa o estado da Baixa Califórnia, que os Estados Unidos põem no nível 3, reconsidere a viagem (29/05/2026).
- **Decisão:** O cartão das aves oferecia caiaque, proibido na área das baleias. Quem vem de carro do norte cruza a Baixa Califórnia, nível 3 dos EUA.
- **Sem confirmar, segundo a segunda leitura:** limite de 16 pangas e taxa de acesso de 2027: não achei documento oficial desta temporada; o aviso da Semarnat lido não traz o número. Estado da estrada hoje: nada encontrado, e o texto já manda confirmar. A NOM-131 lida está incompleta: distâncias não entram no texto.

### hang-son-doong (Vietnã)
- Troca 1 (leve): roteiro novo o ano todo
- Troca 2 (leve): roteiro novo o ano todo
- Troca 3 (leve): esgotada em 2027 e 2028
- Troca 4 (leve): fechada, com a exceção nova
- Troca 5 (leve): licenças
- Troca 6 (leve): o rio e a época
- Troca 7 (leve): idade, saúde e teste físico
- Troca 8 (leve): avisos oficiais e explosivos de guerra
- **Decisão:** A expedição clássica e o roteiro de teste de 2 dias ficaram separados em todos os trechos.
- **Sem confirmar, segundo a segunda leitura:** preço do roteiro de 2 dias: não publicado nas páginas lidas; o texto não cita. Esse roteiro é teste, com acordo "em princípio" da província: por isso "previsto". Preço de 2027 da expedição clássica: a página mostra um só valor, sem ano.

### port-royal (Jamaica)
- Troca 1 (leve): Holywell e Portland Gap depois do furacão
- Troca 2 (leve): estrada e trilha do pico depois do furacão
- Troca 3 (leve): aviso com nível, motivo e data; estrada do aeroporto
- Troca 4 (leve): forte e museu: confirmar se abrem
- **Ajustado depois das trocas (pt):**
  - Antes: Nos muros de tijolo, as baterias de canhões olham para a entrada do porto; o jovem Horatio Nelson serviu ali em 1779. → Nos muros de tijolo, as baterias de canhões olham para a entrada do porto; o jovem Horatio Nelson serviu ali em 1779. Confirme antes se está aberto.
  - Antes: Com céu limpo, veem-se as duas costas da ilha. → Com céu limpo, veem-se as duas costas da ilha. Pergunte antes se a estrada e a trilha estão abertas: veja “Como chegar”.
  - Antes: A área recreativa do parque, a 1.000 m de altitude, com trilhas curtas na floresta de neblina, mirantes sobre Kingston e cabanas para dormir. → A área recreativa do parque, a 1.000 m de altitude, com trilhas curtas na floresta de neblina, mirantes sobre Kingston e cabanas para dormir. As cabanas sofreram com o furacão Melissa, de outubro de 2025: confirme antes de contar com elas.
  - Antes: Para as Blue Mountains, a estrada sai de Papine, no norte da capital; de Mavis Bank a Penlyne o caminho é de terra e muito íngreme, e o melhor é contratar um transfer 4x4. → Para as Blue Mountains, a estrada sai de Papine, no norte da capital; de Mavis Bank a Penlyne o caminho é de terra e muito íngreme, e o melhor é contratar um transfer 4x4. Quem chega de país com risco de febre amarela, como o Brasil, precisa do certificado de vacina, a partir de 1 ano de idade.
- **Decisão:** Os cartões do forte, do pico e das cabanas de Holywell não avisavam da dúvida. Entrou o certificado de febre amarela, que faltava.
- **Sem confirmar, segundo a segunda leitura:** estrada e trilha do pico hoje: o turismo oficial diz que as Blue Mountains estão abertas (página sem data, início de 2026), e o governo fala de trilhas afetadas (03/10/2026). Se a WAS achar notícia de Fort Charles fechado, a troca 4 vira GRAVE. Febre amarela: a Jamaica exige certificado de quem vem de país com risco, Brasil incluído, a partir de 1 ano de idade (Jamaica 2026, https://cwa2026.caricom.org/wp-content/uploads/2026/06/International-Travel-Health_Jamaica-2026.pdf). O quadro automático tem essa regra; conferir se aparece na página.

### sac-actun (México)
- Troca 1 (leve): limites do mergulho na zona de luz
- Troca 2 (leve): avião depois do mergulho
- Troca 3 (leve): avisos oficiais
- **Sem confirmar, segundo a segunda leitura:** preço de 2026 do Gran Cenote e do Dos Ojos: só achei guias de viagem, e o texto atual já diz a dúvida. Limite de 60 m e quatro por guia: revista e escola de mergulho, não norma do governo. Acesso ao Hoyo Negro: a imprensa de 2026 fala de danos feitos por mergulhadores; não conferi se está fechado, e o guia não convida a ir lá.

### sotano-de-las-golondrinas (México)
- Troca 1 (leve): aviso com nível, motivo, data e estrada
- Troca 2 (leve): época e horário da descida de corda
- **Sem confirmar, segundo a segunda leitura:** fechamento oficial da descida: há uma notícia de suspensão (Líder Empresarial), mas a página não abriu. Em julho de 2026 a chuva fechou Tamul e El Jabalí, em Aquismón (ADN40, 16/07/2026); o Sótano não foi citado. Preço e horário: o texto já manda confirmar.

### mlilwane-wildlife-sanctuary (Essuatíni)
- Troca 1 (leve): hipopótamo, crocodilo e registro
- Troca 2 (leve): registro antes da trilha e raio
- Troca 3 (GRAVE): febre amarela (entrada no país), malária e estrada
- Troca 4 (leve): aviso oficial e emergência
- **Ajustado depois das trocas (pt):**
  - Antes: Sem grandes predadores, é um lugar raro onde se pode caminhar, pedalar e andar a cavalo entre os animais. → Com poucos grandes predadores, é um lugar raro onde se pode caminhar, pedalar e andar a cavalo entre os animais.
- **Decisão:** “Sem grandes predadores” contradizia a dica sobre leopardos.
