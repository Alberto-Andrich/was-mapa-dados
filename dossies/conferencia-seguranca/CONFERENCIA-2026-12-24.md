# Conferência de segurança, 24/12/2026

Segunda leitura de /emergency-numbers, /travel-health e /adventure-calculators, por quem não escreveu as páginas. Nada foi alterado em `v1`.

**Como foi conferido.** As páginas oficiais foram abertas em 24/12/2026 pela ferramenta de leitura, que muitas vezes entrega uma cópia guardada. A data da cópia do gov.uk está na tabela. Nenhum número foi testado por ligação. Alguns pontos vieram do trecho mostrado na busca, sem abrir a página, e estão marcados com (busca).

## Resumo por gravidade

| Grau | Onde | O que está errado |
|---|---|---|
| Grave | Calculadora de altitude | Quem digita 3.650, 3,650 ou 3 650 recebe “Não precisa de escala” |
| Grave | Calculadora de trilha | Subida e descida de 1.200 viram 1,2 m: o tempo cai de 12 h 15 para 6 h 45 |
| Grave | Emergência, Canadá | “Províncias do Atlântico” inclui Terra Nova e Labrador, que tem outro número |
| Grave | Saúde | Não há nenhuma orientação sobre mordida de animal e raiva |
| Importante | Saúde, frio | Hipotermia com confusão não é tratada como emergência no texto principal |
| Importante | Saúde, calor | Falta o prazo de 30 minutos para chamar socorro |
| Importante | Emergência, Iêmen | A ambulância aparece como “sem número confirmado”, mas há dois números oficiais |
| Importante | Calculadora de altitude | Dá uma noite a 2.750 m; o guia do próprio site pede duas ou três |
| Importante | Calculadora de água | No calor forte falta avisar para não caminhar nas horas quentes, e a fonte citada não sustenta o número |
| Menor | Vários | Ver as partes 1, 2 e 3 |

---

## 1. Telefones de emergência

Dados: `v1/emergencia/paises-2.json`, lido por `emergencia-1.0.2.js`. Foram conferidos os 60 países com mais guias e mais um, a Coreia do Sul, empatada na última posição.

- **142 números** de polícia, ambulância, bombeiros e geral: todos batem com pelo menos uma fonte oficial.
- **53 números** de resgate no mar e na montanha: 50 confirmados e 3 sem confirmação oficial (Espanha 900 202 202, Turquia 158 e Itália 118 como resgate de montanha).
- Antártida: não há número, e a ficha diz isso.

### 1.1 Canadá: falta um número (grave)
Fonte: https://www.canada.ca/en/canadian-coast-guard/corporate/contact-us/emergency/report-search-rescue-incident.html (24/12/2026)

Terra Nova e Labrador usa **1 800 563 2444**, ou +1 709 772 5151 se a ligação gratuita falhar. A ficha manda ligar para 1 800 565 1582, que é de Nova Escócia, Novo Brunswick e Ilha do Príncipe Eduardo.

`resgate_mar` novo: `["1 800 565 1582", "1 800 563 2444", "1 800 463 4393", "1 800 267 7270", "1 800 567 5111"]`

Texto atual (PT): “No mar, o número muda com a região. Nesta ordem: províncias do Atlântico, Quebec, Ontário (Grandes Lagos) e Colúmbia Britânica (Pacífico). Pelo rádio, use o canal 16 de VHF.”

Texto novo:
- PT: No mar, o número muda com a região. Nesta ordem: Nova Escócia, Novo Brunswick e Ilha do Príncipe Eduardo; Terra Nova e Labrador; Quebec; Ontário (Grandes Lagos) e Ártico; Colúmbia Britânica (Pacífico). Pelo rádio, use o canal 16 de VHF.
- EN: At sea the number changes with the region. In this order: Nova Scotia, New Brunswick and Prince Edward Island; Newfoundland and Labrador; Quebec; Ontario (Great Lakes) and the Arctic; British Columbia (Pacific). By radio, use VHF channel 16.
- ES: En el mar, el número cambia según la región. En este orden: Nueva Escocia, Nuevo Brunswick e Isla del Príncipe Eduardo; Terranova y Labrador; Quebec; Ontario (Grandes Lagos) y Ártico; Columbia Británica (Pacífico). Por radio, usa el canal 16 de VHF.
- FR: En mer, le numéro change selon la région. Dans cet ordre : Nouvelle-Écosse, Nouveau-Brunswick et Île-du-Prince-Édouard ; Terre-Neuve-et-Labrador ; Québec ; Ontario (Grands Lacs) et Arctique ; Colombie-Britannique (Pacifique). Par radio, utilisez le canal 16 en VHF.

### 1.2 Iêmen: mostrar os números que existem (importante)
Fontes, 24/12/2026: gov.uk e smartraveller.gov.au (191); travel.state.gov e travel.gc.ca (199).

Atual: `ambulancia: null`, que aparece como “Sem número confirmado”. Novo: `["191", "199"]`. A observação atual já explica a divergência e pode ficar como está, nas 4 línguas.

### 1.3 Turquia: tirar o 158 (menor)
Fonte: https://www.hurriyet.com.tr/gundem/tum-acil-numaralar-112de-toplandi-41914102, de 2021, imprensa. O 158 foi reunido no 112, e a matéria não diz se ainda atende. Novo: `resgate_mar: "112"`. A observação atual já diz que o 112 reúne a guarda costeira.

### 1.4 Ordem dos números (menor)
Na Espanha e em Portugal, o campo do mar mostra só o número próprio. Pôr o 112 antes: `["112", "900 202 202"]` e `["112", "+351 214 401 919"]`. Na Itália, na montanha, `["112", "118"]`.

### 1.5 Tabela
A coluna “Fontes” lista o que foi aberto nesta conferência. Entre parênteses, depois do país, o número de guias.

| # | País | Polícia | Ambulância | Bombeiros | Geral | Resgate | Resultado | Fontes e notas |
|---|---|---|---|---|---|---|---|---|
| 1 | Brasil (33) | 190 | 192 | 193 | — | mar 185 | Igual | gov.uk/foreign-travel-advice/brazil/getting-help (cópia de 28/11); travel.gc.ca/destinations/brazil; Marinha 185: marinha.mil.br/salvamarbrasil/node/74. O Canadá também indica o 911. |
| 2 | Estados Unidos (27) | 911 | 911 | 911 | 911 | — | Igual | gov.uk/foreign-travel-advice/usa/getting-help (cópia de 17/12) |
| 3 | Rússia (12) | 102 | 103 | 101 | 112 | — | Igual | gov.uk/foreign-travel-advice/russia/getting-help (cópia de 20/12); 101, 102, 103 e 112: mos.ru/services/pereezd-v-moskve/adaptation/emergency/ |
| 4 | México (10) | 911 | 911 | 911 | 911 | — | Igual | gov.uk/foreign-travel-advice/mexico/getting-help (cópia de 15/12); travel.gc.ca/destinations/mexico |
| 5 | Itália (10) | 112 | 118 | 115 | 112 | montanha 118 / 112 · mar 1530 | Igual, com 1 ponto sem confirmação | gov.uk/foreign-travel-advice/italy/getting-help (cópia de 17/12); 1530: mit.gov.it (página de 2016) e campanha do ministério de 2021. O 118 como número de resgate em montanha não foi reconfirmado: o clube alpino alemão indica só o 112. O 112 deve vir primeiro. |
| 6 | Nepal (10) | 100 | 102 | 101 | — | — | Igual | gov.uk/foreign-travel-advice/nepal/getting-help (cópia de 23/12); travel.gc.ca/destinations/nepal |
| 7 | Peru (9) | 105 | 106 | 116 | — | — | Igual, com divergência já avisada | gov.uk/foreign-travel-advice/peru/getting-help (cópia de 22/12); travel.gc.ca/destinations/peru; Ambulância: 106 (Reino Unido e governo do Peru), 116 (Canadá), 117 (Austrália). O 911 segue em obras e testes: elperuano.pe, 8 e 9/12/2026. |
| 8 | Indonésia (9) | 110 | 119 / 118 | 113 / 112 | 112 | mar 115 | Igual, com divergência já avisada | gov.uk/foreign-travel-advice/indonesia/getting-help (cópia de 22/12); travel.gc.ca/destinations/indonesia; 115: basarnas.go.id e peraturan.go.id (norma 5/2025). Bombeiros 113 (Austrália) ou 112 (Reino Unido). |
| 9 | Chile (8) | 133 | 131 | 132 | — | mar 137 | Igual | gov.uk/foreign-travel-advice/chile/getting-help (cópia de 01/12); travel.gc.ca/destinations/chile; 137 no mar: Canadá. |
| 10 | Espanha (8) | 112 | 112 | 112 | 112 | montanha 112 / 062 · mar 900 202 202 | Igual, com 1 número sem confirmação oficial | gov.uk/foreign-travel-advice/spain/getting-help (cópia de 17/12); 900 202 202 (mar): achado só em páginas não oficiais; o site do Salvamento Marítimo não abriu. O 112 está confirmado e deve vir primeiro no mar. |
| 11 | Argentina (8) | 911 / 101 | 107 / 911 | 100 | — | mar 106 | Igual | gov.uk/foreign-travel-advice/argentina/getting-help (cópia de 18/12); travel.gc.ca/destinations/argentina; 106, 107, 100 e 911: argentina.gob.ar/tema/emergencias. O 101 vem do Reino Unido e do Canadá. |
| 12 | Antártida (7) | — | — | — | — | — | Igual (não há número) | travel.gc.ca/destinations/antarctica |
| 13 | Canadá (7) | 911 | 911 | 911 | 911 | mar 1 800 565 1582 / 1 800 463 4393 / 1 800 267 7270 / 1 800 567 5111 | **DIFERENTE**: falta Terra Nova e Labrador | gov.uk/foreign-travel-advice/canada/getting-help (cópia de 15/12); Ver item 1.1. canada.ca, página da guarda costeira. |
| 14 | Egito (6) | 122 | 123 | 180 | — | — | Igual | gov.uk/foreign-travel-advice/egypt/getting-help (cópia de 21/12); travel.gc.ca/destinations/egypt; O Canadá lista ainda 112 (ajuda geral) e 113 (médico); sem segunda fonte, não acrescentar. |
| 15 | Austrália (6) | 000 | 000 | 000 | 000 | mar 1800 641 792 / +61 2 6230 6811 | Igual | gov.uk/foreign-travel-advice/australia/getting-help (cópia de 04/12); amsa.gov.au/contact. O 112 em celular, citado na observação, não foi reaberto. |
| 16 | Grécia (6) | 112 | 112 | 112 | 112 | mar 108 | Igual | gov.uk/foreign-travel-advice/greece/getting-help (cópia de 17/12); 108: gov.gr |
| 17 | Índia (5) | 112 / 100 | 112 / 102 | 112 / 101 | 112 | mar 1554 | Igual | gov.uk/foreign-travel-advice/india/getting-help (cópia de 17/12); travel.gc.ca/destinations/india; 1554: indiancoastguard.gov.in. O 108 da observação não foi confirmado (a Austrália não o cita). |
| 18 | Nova Zelândia (5) | 111 | 111 | 111 | 111 | montanha 111 · mar 111 / 0508 472 269 / +64 4 577 8030 | Igual | gov.uk/foreign-travel-advice/new-zealand/getting-help (cópia de 19/11); 0508 472 269 e +64 4 577 8030: maritimenz.govt.nz |
| 19 | Paquistão (5) | 15 | 1122 / 115 | 1122 / 16 | — | — | Igual | gov.uk/foreign-travel-advice/pakistan/getting-help (cópia de 28/11); travel.gc.ca/destinations/pakistan |
| 20 | Tanzânia (5) | 112 | 112 / 115 | 112 / 114 | 112 | — | Igual | gov.uk/foreign-travel-advice/tanzania/getting-help (cópia de 17/11); travel.gc.ca/destinations/tanzania; 115 e 114: travel.state.gov, que avisa que a ambulância falta ou falha em quase todo o país. |
| 21 | Turquia (5) | 112 | 112 | 112 | 112 | mar 112 / 158 | Igual, com 1 número a tirar | gov.uk/foreign-travel-advice/turkey/getting-help (cópia de 17/12); travel.gc.ca/destinations/turkiye; 158 (mar): foi reunido no 112 em 2021 (Hürriyet). Não achei prova de que ainda atenda. Ver item 1.3. |
| 22 | Noruega (5) | 112 | 113 | 110 | — | montanha 112 · mar 112 / 120 | Igual | gov.uk/foreign-travel-advice/norway/getting-help (cópia de 13/12); 112: hovedredningssentralen.no; 120: kystverket.no |
| 23 | Reino Unido (5) | 999 / 112 | 999 / 112 | 999 / 112 | 999 / 112 | montanha 999 / 112 · mar 999 / 112 | Igual | gov.uk/guidance/999-and-112-the-uks-national-emergency-numbers; scottishmountainrescue.org |
| 24 | África do Sul (4) | 10111 | 10177 / 112 | 10177 / 112 | 112 | montanha +27 21 937 0300 · mar +27 87 094 9774 / 112 | Igual | gov.uk/foreign-travel-advice/south-africa/getting-help (cópia de 20/12); travel.gc.ca/destinations/south-africa; Montanha e mar confirmados na página do gov.uk. |
| 25 | China (4) | 110 | 120 | 119 | — | mar 12395 | Igual | gov.uk/foreign-travel-advice/china/getting-help (cópia de sem data); travel.gc.ca/destinations/china; 12395 no mar: gov.uk |
| 26 | Portugal (4) | 112 | 112 | 112 | 112 | mar +351 214 401 919 | Igual, com 1 fonte antiga | gov.uk/foreign-travel-advice/portugal/getting-help (cópia de 15/12); 214 401 919 (mar): folheto da Autoridade Marítima Nacional de 2017. O 112 deve vir primeiro. |
| 27 | Japão (4) | 110 | 119 | 119 | — | montanha 110 / 119 · mar 118 | Igual | gov.uk/foreign-travel-advice/japan/getting-help (cópia de 17/12); travel.gc.ca/destinations/japan; 118: kaiho.mlit.go.jp; montanha: fujisan-climb.jp |
| 28 | Islândia (4) | 112 | 112 | 112 | 112 | montanha 112 · mar 112 | Igual | gov.uk/foreign-travel-advice/iceland/getting-help (cópia de 14/11); 112.is/en/samstarfsadilar |
| 29 | Namíbia (4) | 10111 / 112 | 112 | 112 | 112 | — | Igual | gov.uk/foreign-travel-advice/namibia/getting-help (cópia de 27/11); travel.gc.ca/destinations/namibia; 10111: nampol.gov.na. O gov.uk aceita também o 999. O telefone de Windhoek não foi reaberto. |
| 30 | Marrocos (4) | 190 | 150 | 150 | — | — | Igual | gov.uk/foreign-travel-advice/morocco/getting-help (cópia de 23/12); travel.gc.ca/destinations/morocco; 19 e 15 do fixo, 190 e 150 do celular, 177: travel.state.gov. A Austrália indica o 190 para tudo. |
| 31 | França (4) | 17 | 15 | 18 | 112 | montanha 112 · mar 196 | Igual | gov.uk/foreign-travel-advice/france/getting-help (cópia de 17/12); 196: mer.gouv.fr; montanha 112: alpenverein.de |
| 32 | Bolívia (3) | 110 | 118 | 119 | — | — | Igual | gov.uk/foreign-travel-advice/bolivia/getting-help (cópia de 06/12); travel.gc.ca/destinations/bolivia; 165 em La Paz: Canadá e Austrália. |
| 33 | Equador (3) | 911 | 911 | 911 | 911 | — | Igual | gov.uk/foreign-travel-advice/ecuador/getting-help (cópia de 28/11); travel.gc.ca/destinations/ecuador |
| 34 | Países Baixos Caribenhos (3) | 911 | 911 | 911 | 911 | mar 913 | Igual | gov.uk/foreign-travel-advice/bonaire-st-eustatius-saba/getting-help (cópia de 27/10); travel.gc.ca/destinations/bonaire |
| 35 | Costa Rica (3) | 911 | 911 | 911 | 911 | — | Igual | gov.uk/foreign-travel-advice/costa-rica/getting-help (cópia de 05/12); 118 e 128: smartraveller.gov.au |
| 36 | Eslovênia (3) | 113 | 112 | 112 | 112 | montanha 112 · mar 112 / +386 5 663 2108 | Igual | gov.uk/foreign-travel-advice/slovenia/getting-help (cópia de 16/12); gov.si, página de acidentes no mar |
| 37 | Vietnã (3) | 113 | 115 | 114 | — | mar +84 24 3768 3050 | Igual | gov.uk/foreign-travel-advice/vietnam/getting-help (cópia de 22/12); travel.gc.ca/destinations/vietnam; +84 24 3768 3050: vmrcc.gov.vn. 112 busca e resgate: gov.uk |
| 38 | Jordânia (3) | 911 | 911 | 911 | 911 | — | Igual | gov.uk/foreign-travel-advice/jordan/getting-help (cópia de 02/12); travel.gc.ca/destinations/jordan |
| 39 | Etiópia (3) | 991 / 911 | 907 | 939 / 991 | — | — | Igual, com divergência já avisada | gov.uk/foreign-travel-advice/ethiopia/getting-help (cópia de 20/12); travel.gc.ca/destinations/ethiopia; 991: EUA, Canadá, Austrália. 911: Reino Unido. 939: ITU. |
| 40 | Colômbia (3) | 123 | 123 | 123 | 123 | — | Igual | gov.uk/foreign-travel-advice/colombia/getting-help (cópia de 17/12); travel.gc.ca/destinations/colombia; Bombeiros: 123 (Canadá) e 119 (Reino Unido). |
| 41 | Suíça (3) | 117 | 144 | 118 | 112 | montanha 1414 | Igual | gov.uk/foreign-travel-advice/switzerland/getting-help (cópia de 19/12); 1414: rega.ch; 144 no Valais: alpenverein.de |
| 42 | Curaçao (2) | 911 | 912 | 911 | — | mar 913 | Igual | gov.uk/foreign-travel-advice/curacao/getting-help (cópia de 04/12); travel.gc.ca/destinations/curacao |
| 43 | Guatemala (2) | 110 | 122 / 123 | 122 / 123 | — | — | Igual | gov.uk/foreign-travel-advice/guatemala/getting-help (cópia de 23/12); travel.gc.ca/destinations/guatemala |
| 44 | Iêmen (2) | 199 / 194 | — | 191 | — | — | **Igual, mas a ficha esconde a ambulância** | gov.uk/foreign-travel-advice/yemen/getting-help (cópia de 18/11); travel.gc.ca/destinations/yemen; 191 (Reino Unido, Austrália) e 199 (EUA, Canadá). Ver item 1.2. |
| 45 | Polinésia Francesa (2) | 17 | 15 | 18 | — | mar 16 | Igual | gov.uk/foreign-travel-advice/french-polynesia/getting-help (cópia de 08/11); 16 no mar: mer.gouv.fr e norma de 2024 |
| 46 | República Democrática do Congo (2) | 112 | — | 118 | — | — | Igual | gov.uk/foreign-travel-advice/democratic-republic-of-the-congo/getting-help (cópia de 21/12) |
| 47 | Uganda (2) | 999 / 112 | 999 / 112 | 999 / 112 | 999 / 112 | — | Igual, com divergência já avisada | gov.uk/foreign-travel-advice/uganda/getting-help (cópia de 03/12); travel.gc.ca/destinations/uganda; 999: Reino Unido, Canadá, Austrália. EUA: ambulância 911, bombeiros 112. |
| 48 | Venezuela (2) | 911 | 911 | 911 | 911 | — | Igual | gov.uk/foreign-travel-advice/venezuela/getting-help (cópia de 29/10); travel.gc.ca/destinations/venezuela |
| 49 | Suécia (2) | 112 | 112 | 112 | 112 | montanha 112 · mar 112 | Igual | gov.uk/foreign-travel-advice/sweden/getting-help (cópia de 20/12); transportstyrelsen.se e polisen.se |
| 50 | Botsuana (2) | 999 | 997 | 998 | — | — | Igual | gov.uk/foreign-travel-advice/botswana/getting-help (cópia de 16/12); travel.gc.ca/destinations/botswana |
| 51 | Paraguai (2) | 911 | 141 | 132 | — | — | Igual | gov.uk/foreign-travel-advice/paraguay/getting-help (cópia de 14/12); travel.gc.ca/destinations/paraguay |
| 52 | Guiana (2) | 911 | 913 | 912 | — | — | Igual | gov.uk/foreign-travel-advice/guyana/getting-help (cópia de 04/12); smartraveller.gov.au |
| 53 | Quênia (2) | 999 / 112 | 999 / 112 | 999 / 112 | 999 / 112 | mar +254 707 430 108 | Igual | gov.uk/foreign-travel-advice/kenya/getting-help (cópia de 22/12); travel.gc.ca/destinations/kenya; +254 707 430 108: kcgs.go.ke |
| 54 | Benin (2) | 117 | 112 | 118 | — | — | Igual | gov.uk/foreign-travel-advice/benin/getting-help (cópia de 24/12); travel.gc.ca/destinations/benin; 112 (SAMU): travel.state.gov e lista da ARCEP de junho de 2026. O Reino Unido indica o 118. |
| 55 | Finlândia (2) | 112 | 112 | 112 | 112 | mar +358 294 1000 | Igual | gov.uk/foreign-travel-advice/finland/getting-help (cópia de 14/11); 0294 1000: traficom.fi |
| 56 | Irlanda (2) | 112 / 999 | 112 / 999 | 112 / 999 | 112 / 999 | montanha 112 / 999 · mar 112 / 999 | Igual | gov.uk/foreign-travel-advice/ireland/getting-help (cópia de 03/12); gov.ie. A página não fala de resgate em montanha: esse uso não foi reconfirmado. |
| 57 | Montenegro (2) | 122 | 124 | 123 | 112 | montanha 112 · mar 129 | Igual | gov.uk/foreign-travel-advice/montenegro/getting-help (cópia de 07/11); 122, 123, 124, 112 e 129: ekip.me; 129: gov.me |
| 58 | Camboja (2) | 117 | 119 | 118 | — | — | Igual | gov.uk/foreign-travel-advice/cambodia/getting-help (cópia de 11/12); travel.gc.ca/destinations/cambodia |
| 59 | Uzbequistão (2) | 102 | 103 | 101 | 112 | — | Igual | gov.uk/foreign-travel-advice/uzbekistan/getting-help (cópia de 12/12); travel.gc.ca/destinations/uzbekistan |
| 60 | Filipinas (2) | 911 | 911 | 911 | 911 | — | Igual | gov.uk/foreign-travel-advice/philippines/getting-help (cópia de 01/12); travel.gc.ca/destinations/philippines |
| 61 | Coreia do Sul (2) | 112 | 119 | 119 | — | mar 119 | Igual | gov.uk/foreign-travel-advice/south-korea/getting-help (cópia de 21/12); travel.gc.ca/destinations/south-korea; 119 no mar: aim.koca.go.kr |

---

## 2. Saúde do viajante

Dados: `v1/saude/guias.json`, lido por `saude-1.0.5.js`. Li os guias de altitude, malária, água, frio, calor e mergulho nas 4 línguas. As traduções dizem o mesmo que o português.

### 2.1 Raiva: não existe guia (grave)
A página só fala de raiva na lista de vacinas (“pergunte ao médico sobre…”). Quem for mordido não acha o que fazer. Depois que os sintomas aparecem, a doença é quase sempre fatal.

Fontes: OMS, https://www.who.int/news-room/fact-sheets/detail/rabies (17/09/2026); CDC, https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/rabies.html; TravelHealthPro, https://travelhealthpro.org.uk/disease-details.php?dis=148 (busca).

Guia novo sugerido, “Mordida de animal e raiva”:
- PT
  - Mordida, arranhão ou saliva na ferida, de cachorro, gato, macaco, morcego ou outro mamífero: lave na hora com água e sabão por 15 minutos.
  - Vá ao médico no mesmo dia, mesmo que a ferida seja pequena. Não espere sintomas nem a volta para casa: depois que a raiva aparece, quase sempre mata.
  - Quem já tomou a vacina antes da viagem também precisa de novas doses.
  - Contato com morcego na pele pede médico mesmo sem marca visível.
  - Se o hospital não tiver vacina ou soro, pergunte onde há e avise o seguro: pode ser preciso ir a outra cidade ou país.
- EN: “Animal bites and rabies”
  - A bite, a scratch or saliva on a wound from a dog, cat, monkey, bat or other mammal: wash at once with soap and water for 15 minutes.
  - See a doctor the same day, even if the wound is small. Do not wait for symptoms or for your return home: once rabies appears, it almost always kills.
  - If you were vaccinated before the trip, you still need more doses.
  - Contact with a bat on your skin needs a doctor even if you see no mark.
  - If the hospital has no vaccine or immunoglobulin, ask where to find them and call your insurer: you may have to go to another city or country.
- ES: “Mordeduras de animales y rabia”
  - Mordedura, arañazo o saliva en una herida, de perro, gato, mono, murciélago u otro mamífero: lava enseguida con agua y jabón durante 15 minutos.
  - Ve al médico el mismo día, aunque la herida sea pequeña. No esperes a tener síntomas ni a volver a casa: cuando la rabia aparece, casi siempre mata.
  - Si te vacunaste antes del viaje, también necesitas nuevas dosis.
  - El contacto de un murciélago con la piel exige ir al médico aunque no veas marca.
  - Si el hospital no tiene vacuna o inmunoglobulina, pregunta dónde hay y avisa a tu seguro: quizá tengas que ir a otra ciudad o país.
- FR : « Morsures d’animaux et rage »
  - Morsure, griffure ou salive sur une plaie, par un chien, un chat, un singe, une chauve-souris ou un autre mammifère : lavez aussitôt à l’eau et au savon pendant 15 minutes.
  - Consultez un médecin le jour même, même si la plaie est petite. N’attendez ni les symptômes ni le retour : une fois déclarée, la rage est presque toujours mortelle.
  - Si vous avez été vacciné avant le voyage, il vous faut quand même de nouvelles doses.
  - Le contact d’une chauve-souris avec la peau impose de consulter, même sans marque visible.
  - Si l’hôpital n’a ni vaccin ni immunoglobulines, demandez où en trouver et prévenez votre assurance : il faudra peut-être aller dans une autre ville ou un autre pays.

### 2.2 Frio, item 3: pode atrasar o socorro (importante)
Atual (PT): “Tremor, mãos desajeitadas e confusão são hipotermia chegando. Abrigue a pessoa, tire a roupa molhada e aqueça.”

Confusão não é hipotermia “chegando”: já é emergência. Faltam o sinal de que o tremor parou e o que não fazer. Fontes: https://www.nhs.uk/conditions/hypothermia (busca), https://nidirect.gov.uk/node/11474 (busca) e CDC, https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/heat-and-cold-illness-in-travelers.html.

- PT: Tremor forte, mãos desajeitadas, fala enrolada e confusão são hipotermia: chame socorro. Abrigue a pessoa, troque a roupa molhada por seca e cubra com cobertores. Não esfregue a pele, não dê álcool e não use banho quente. Se o tremor parar e a pessoa ficar sonolenta, o caso piorou.
- EN: Strong shivering, clumsy hands, slurred speech and confusion are hypothermia: call for help. Get the person to shelter, swap wet clothes for dry ones and cover them with blankets. Do not rub the skin, give alcohol or use a hot bath. If shivering stops and the person gets drowsy, it is getting worse.
- ES: Temblor fuerte, manos torpes, habla pastosa y confusión son hipotermia: pide ayuda. Lleva a la persona a un refugio, cámbiale la ropa mojada por seca y cúbrela con mantas. No le frotes la piel, no le des alcohol y no uses un baño caliente. Si deja de temblar y se queda somnolienta, está empeorando.
- FR: Forts frissons, gestes maladroits, élocution difficile et confusion : c’est une hypothermie, appelez les secours. Mettez la personne à l’abri, remplacez les vêtements mouillés par des secs et couvrez-la. Ne frottez pas la peau, ne donnez pas d’alcool et n’utilisez pas de bain chaud. Si les frissons cessent et qu’elle somnole, son état s’aggrave.

### 2.3 Frio, item 4 e alerta 2: congelamento (importante)
O texto diz quando descongelar, mas não como, e o alerta fala só de pele que “continua dormente”. O NHS (busca) manda procurar ajuda já na suspeita. Fontes: https://www.nhs.uk/conditions/frostbite/ (busca) e CDC, mesma página de 2.2.

Acrescentar ao item 4:
- PT: Descongele em água morna, de 37 a 39 °C, nunca em fogo ou aquecedor, e não esfregue. Procure um médico assim que puder: alguns tratamentos só funcionam nos primeiros dois dias.
- EN: Thaw it in warm water at 37 to 39 °C, never with a fire or heater, and do not rub it. See a doctor as soon as you can: some treatments only work in the first two days.
- ES: Descongela en agua tibia, de 37 a 39 °C, nunca con fuego ni calefactor, y no frotes. Ve al médico cuanto antes: algunos tratamientos solo funcionan en los dos primeros días.
- FR: Réchauffez-la dans de l’eau tiède, de 37 à 39 °C, jamais avec un feu ou un radiateur, et ne frottez pas. Consultez dès que possible : certains traitements n’agissent que dans les deux premiers jours.

### 2.4 Calor, item 5: falta o prazo (importante)
Atual (PT): “Fraqueza, dor de cabeça, tontura e enjoo pedem parada: sombra, descanso e líquido com um pouco de sal e açúcar.”

Fonte: https://www.nhs.uk/conditions/heat-exhaustion-and-heatstroke/ (busca). Acrescentar:
- PT: Se não melhorar em 30 minutos, chame socorro.
- EN: If there is no improvement in 30 minutes, call for help.
- ES: Si no mejora en 30 minutos, pide ayuda.
- FR: Sans amélioration en 30 minutes, appelez les secours.

### 2.5 Calor, alerta 2: resfriar mais depressa (importante)
O texto indica água, vento e gelo, que está certo. Falta dizer que a imersão em água fria é o que esfria mais rápido e que não se dá bebida a quem está confuso. Fonte: CDC, mesma página de 2.2. Acrescentar:
- PT: Se houver como, ponha a pessoa em água fria, sempre segurando e com a cabeça fora da água: é o que esfria mais rápido. Não dê bebida a quem está confuso ou desmaiado.
- EN: If you can, put the person in cold water, always holding them with the head above water: nothing cools faster. Do not give drinks to someone who is confused or has passed out.
- ES: Si es posible, mete a la persona en agua fría, sujetándola siempre y con la cabeza fuera: es lo que enfría más rápido. No des de beber a quien está confuso o desmayado.
- FR: Si possible, plongez la personne dans l’eau froide en la tenant toujours, la tête hors de l’eau : c’est ce qui refroidit le plus vite. Ne donnez pas à boire à une personne confuse ou évanouie.

### 2.6 Altitude, item 5: falta quando desistir (importante)
O texto manda descer se os sintomas piorarem. Falta o caso de quem não melhora. Fonte: https://travelhealthpro.org.uk/factsheet/26/altitude-illness (cópia de 24/12/2026).

Trocar “se piorarem com descanso, desça” por:
- PT: se piorarem, ou se não passarem em um ou dois dias de descanso, desça.
- EN: if they get worse, or have not gone after a day or two of rest, go down.
- ES: si empeoran, o si no se van tras uno o dos días de descanso, baja.
- FR: s’ils s’aggravent, ou s’ils persistent après un ou deux jours de repos, redescendez.

O resto do guia bate com CDC e TravelHealthPro: 2.500 m, duas ou três noites entre 2.450 e 2.750 m, 500 m por noite, descanso a cada 1.000 m e 48 horas sem álcool.

### 2.7 Água, item 4: ferver não resolve tudo (importante)
O texto dá os tempos certos (1 minuto; 3 minutos acima de 2.000 m). Falta dizer que ferver ou tratar não tira produto químico. Fonte: https://www.cdc.gov/drinking-water/prevention/water-treatment-hiking-camping-traveling.html (cópia de 23/12/2026). Acrescentar:
- PT: Ferver ou tratar não tira produtos químicos nem toxinas: não use água de perto de mina, indústria ou lavoura.
- EN: Boiling or treating does not remove chemicals or toxins: do not use water from near mines, factories or farmland.
- ES: Hervir o tratar no elimina productos químicos ni toxinas: no uses agua de cerca de minas, industrias o cultivos.
- FR: Faire bouillir ou traiter n’élimine ni les produits chimiques ni les toxines : n’utilisez pas l’eau proche d’une mine, d’une usine ou de cultures.

A lista de lugares (mina, indústria, lavoura) é minha, para dar exemplo; o CDC fala só em água contaminada.

### 2.8 Água, alerta 3: “alguns dias” é vago (menor)
Fonte: https://www.cdc.gov/food-safety/signs-symptoms/index.html (busca), que usa mais de 3 dias. Texto novo:
- PT: A diarreia passa de 3 dias. Em bebê ou criança pequena, procure o médico logo: eles desidratam mais depressa.
- EN: The diarrhoea lasts more than 3 days. For a baby or small child, see a doctor early: they dehydrate faster.
- ES: La diarrea dura más de 3 días. Si es un bebé o un niño pequeño, ve pronto al médico: se deshidratan más rápido.
- FR: La diarrhée dure plus de 3 jours. Pour un bébé ou un jeune enfant, consultez vite : ils se déshydratent plus rapidement.

### 2.9 Malária (menor)
O alerta está certo: médico no mesmo dia, até um ano depois. A OMS diz que a forma mais grave pode matar em 24 horas. Falta o aviso para grávidas e crianças pequenas. Fonte: https://travelhealthpro.org.uk/factsheet/52/malaria. Acrescentar ao item 2:
- PT: Grávidas devem evitar áreas com malária sempre que puderem, e crianças pequenas correm mais risco.
- EN: Pregnant women should avoid malaria areas whenever they can, and small children are at higher risk.
- ES: Las embarazadas deben evitar las zonas con malaria siempre que puedan, y los niños pequeños corren más riesgo.
- FR: Les femmes enceintes devraient éviter les zones de paludisme autant que possible, et les jeunes enfants courent plus de risques.

### 2.10 Mergulho (menor)
Os prazos de 12, 18 e 24 a 48 horas, o limite de 600 m e o telefone da DAN batem com CDC e DAN. Falta o oxigênio, que o CDC manda dar o quanto antes. Fonte: https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/scuba-diving-decompression-illness-and-other-dive-related-injuries.html. A DAN tem linha em português, +55 11 3042 1157, e em espanhol, +52 557 100 0540: https://world.dan.org/about-dan/contact/ (cópia de 23/12/2026).

Acrescentar ao alerta 3:
- PT: Enquanto espera, dê oxigênio a 100% se o barco tiver. A DAN atende em português no +55 11 3042 1157.
- EN: While you wait, give 100% oxygen if the boat carries it.
- ES: Mientras esperas, da oxígeno al 100 % si el barco lo lleva. DAN atiende en español en el +52 557 100 0540.
- FR: En attendant, donnez de l’oxygène à 100 % si le bateau en a.

---

## 3. Calculadoras

Arquivo: `v1/calculadoras/calculadoras-1.0.0.js`. Rodei as fórmulas publicadas fora do navegador, com valores normais e extremos.

### 3.1 Número com ponto, vírgula ou espaço de milhar (grave)
A função `v()` troca a vírgula por ponto e usa `parseFloat`. Assim 3.650 vira 3,65 m. A própria página escreve “3.650 m” nos botões, o que convida a digitar assim.

| Digitado | O que a página responde | O certo |
|---|---|---|
| Dormir em 3650 | Chegar na 3ª noite, com aviso | Igual |
| Dormir em 3.650, 3,650 ou 3 650 | “Não precisa de escala” | 3ª noite, com aviso |
| Dormir em 6.000 | “Não precisa de escala” | Aviso de expedição |
| 20 km, subida e descida de 1200 | 12 h 15 min | Igual |
| 20 km, subida e descida de 1.200 | 6 h 45 min | 12 h 15 min |

Correção, só para os campos em metros (`su`, `de`, `a0`, `a1`); o campo de km continua aceitando decimal:

```js
function vm(id) { var x = parseInt(String(q('#cc-' + id).value).trim().replace(/[\s.,'’](?=\d{3}(?!\d))/g, ''), 10); return isNaN(x) ? 0 : Math.max(0, x); }
```

O limite do evento `change` também usa `v()` e precisa da mesma troca. Vale mostrar a altitude lida junto do resultado:
- PT: Altitude usada na conta: %m
- EN: Altitude used in this result: %m
- ES: Altitud usada en la cuenta: %m
- FR: Altitude utilisée pour ce calcul : %m

### 3.2 Aclimatação
A regra básica está certa: até 2.750 m na primeira noite, 500 m por noite e noite extra a cada 1.000 m. Para 5.000 m saindo do mar dá 8 noites. Acima de 5.500 m a página recusa a conta e avisa. O aviso de sintomas aparece sempre.

**Importante: uma noite só a 2.750 m.** O CDC diz que duas ou três noites entre 2.450 e 2.750 m antes de seguir protegem bastante, e o guia de altitude do site repete isso. A calculadora dá uma. Sugiro repetir a noite de 2.750 m quando a pessoa vem de menos de 2.450 m: Cusco e La Paz passam da 3ª para a 4ª noite. Se a conta não mudar, pôr abaixo do resultado:
- PT: Este é o ritmo mínimo. Duas ou três noites entre 2.450 e 2.750 m antes de seguir protegem mais.
- EN: This is the minimum pace. Two or three nights between 2,450 and 2,750 m before going higher protect you more.
- ES: Este es el ritmo mínimo. Dos o tres noches entre 2.450 y 2.750 m antes de seguir protegen más.
- FR: C’est le rythme minimal. Deux ou trois nuits entre 2 450 et 2 750 m avant de continuer protègent davantage.

**Importante: título tranquilo demais.** De 2.450 a 2.750 m a página diz “Não precisa de escala” em letra grande, e o cuidado vem embaixo. Nessa faixa o CDC já vê risco. Título novo:
- PT: Dá para ir em um dia, com cuidado
- EN: You can go in one day, with care
- ES: Se puede ir en un día, con cuidado
- FR: Possible en un jour, avec prudence

**Menor: aviso de sintomas.** Trocar “Se piorar, desça” por:
- PT: Se piorar, ou se não passar em um ou dois dias, desça.
- EN: If it gets worse, or has not gone in a day or two, go down.
- ES: Si empeora, o si no se pasa en uno o dos días, baja.
- FR: Si cela empire, ou persiste après un ou deux jours, descendez.

**Menor: viagem direta.** O aviso sobre avião ou carro só aparece para quem dorme abaixo de 2.750 m. Deve aparecer sempre que houver mais de uma noite.

Fontes: CDC, https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html (cópia de 24/12/2026); TravelHealthPro, a mesma de 2.6.

### 3.3 Água
Conta: 0,5, 0,75 ou 1 litro por hora. Seis horas de calor forte dão 6 litros. O valor é razoável: a NIOSH, do governo dos EUA, indica de 0,7 a 1 litro por hora no calor e no máximo 1,4 (https://stacks.cdc.gov/view/cdc/45851, busca). O texto avisa que água demais pode matar, e está certo.

Problemas:
- **Fonte (importante).** A NOLS sustenta só o meio litro por hora. As páginas do parque Grand Canyon não dão a quantidade de 1 litro; uma delas diz que se pode perder de 1 a 2 litros por hora. Trocar a fonte do número alto pela NIOSH.
- **Calor (importante).** Falta mandar evitar as horas quentes. O parque pede para não caminhar das 10h às 16h no verão (https://home.nps.gov/grca/planyourvisit/hike-smart.htm). Levar a água da conta não basta.
- **Criança e idoso (importante).** Não há aviso. A OMS põe os maiores de 65 anos entre os mais vulneráveis e pede cuidado com crianças pequenas no calor.
- **“Leve menos” (menor).** Com 6 litros no calor forte, a página ainda sugere levar menos se houver onde reabastecer. No calor forte, essa frase deve sair ou pedir que se confirme antes se a fonte tem água.

Aviso novo, quando a opção for “Muito quente”:
- PT: Com muito calor, água não basta. Não caminhe das 10h às 16h, leve uma reserva e confirme antes se há água no caminho. Crianças pequenas e quem tem mais de 65 anos passam mal mais depressa: escolha outro dia ou um passeio curto.
- EN: In strong heat, water is not enough. Do not walk between 10 am and 4 pm, carry a reserve and check beforehand that there is water on the way. Small children and people over 65 fall ill faster: choose another day or a short outing.
- ES: Con mucho calor, el agua no basta. No camines de 10 a 16 h, lleva una reserva y confirma antes que hay agua en el camino. Los niños pequeños y los mayores de 65 años enferman más rápido: elige otro día o una salida corta.
- FR: Par forte chaleur, l’eau ne suffit pas. Ne marchez pas entre 10 h et 16 h, emportez une réserve et vérifiez à l’avance qu’il y a de l’eau en chemin. Les jeunes enfants et les plus de 65 ans tombent malades plus vite : choisissez un autre jour ou une sortie courte.

### 3.4 Tempo de trilha
A conta segue a DNT (https://www.dnt.no/en/Trips/Tips-and-tricks/articles/calculate-walking-time-on-a-mountain-hike/, cópia de 23/12/2026): 3,5 km por hora, 15 minutos por 100 m de subida, 30 minutos por 400 m de descida, 1 hora de parada a cada 5, e 1,5 ou 2 vezes o tempo com crianças. É mais cautelosa que Naismith.

- **Dia longo demais (importante).** 12 km com 600 m e criança menor de 10 anos dão 13 h 20 min, com chegada às 21h25, e a página só manda comparar com o pôr do sol. Acima de 8 horas, pôr:
  - PT: É um dia muito longo. Encurte o passeio ou divida em dois dias, ainda mais com crianças.
  - EN: This is a very long day. Shorten the trip or split it over two days, especially with children.
  - ES: Es un día muy largo. Acorta la salida o divídela en dos días, sobre todo con niños.
  - FR: C’est une très longue journée. Raccourcissez la sortie ou répartissez-la sur deux jours, surtout avec des enfants.
  - O limite de 8 horas é sugestão minha. A DNT pede mais paradas acima de 7 horas.
- **“Dia seguinte” errado (menor).** 300 km dão 313 horas, e a página diz “no dia seguinte”. Acima de 24 horas, mostrar só o total e a frase de dividir em mais dias.
- **Idoso e altitude (menor).** Não há aviso. A Ramblers diz que a altitude acima de uns 2.000 a 2.500 m deixa o passo mais lento. Acrescentar à nota:
  - PT: Idade, falta de costume e altitude acima de 2.000 m também pedem mais tempo.
  - EN: Age, lack of practice and altitude above 2,000 m also call for more time.
  - ES: La edad, la falta de costumbre y la altitud por encima de 2.000 m también piden más tiempo.
  - FR: L’âge, le manque d’habitude et l’altitude au-dessus de 2 000 m demandent aussi plus de temps.
  - A parte sobre idade é bom senso; não achei fonte com número.

---

## 4. O que não confirmei
- Espanha 900 202 202: só fontes não oficiais.
- Turquia 158: não sei se ainda atende.
- Itália 118 para resgate de montanha.
- Irlanda: 112 e 999 estão confirmados, mas não o uso para montanha.
- Portugal +351 214 401 919: a fonte oficial achada é de 2017.
- Nas observações: Índia 108, telefone de Windhoek (Namíbia) e o 112 em celular na Austrália.
- As fichas de malária e febre amarela por país e as altitudes por destino não faziam parte desta tarefa e não foram conferidas.
- Os outros países da página de emergência não foram conferidos.
- UIAA não foi consultada; usei CDC e TravelHealthPro.

## 5. Ordem sugerida
1. Calculadoras: versão nova do script com a leitura de números corrigida (3.1). Até lá, considerar tirar a calculadora de altitude do ar.
2. Emergência: arquivo novo de países com Canadá, Iêmen, Turquia, Espanha, Portugal e Itália.
3. Saúde: arquivo novo de guias com raiva, frio, calor, altitude, água, malária e mergulho.
4. Calculadoras: avisos de calor, noites a 2.750 m e dia longo.
