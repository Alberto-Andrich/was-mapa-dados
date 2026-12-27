# Mapa da aventura: as outras camadas contra os guias

Fechado em 25/12/2026, 14h59 (Brasília). **Nada foi gravado: nenhum JSON, js ou CMS foi tocado.** Quem conferir não pode ser quem escreveu.

"aberta" = li a página pela ferramenta de leitura, que muitas vezes entrega cópia guardada, de 20 a 25/12. "busca" = só vi o trecho do resultado. As traduções são minhas e pedem segunda leitura.

## Resumo
- **15 fichas para mudar já (A)** e **13 com regra ou fechamento que falta (B)**.
- Dos itens 1 a 14 da releitura de 24/12: 12 aplicados, 1 aplicado com outro texto (12, Piton de la Fournaise) e 1 não aplicado (14, opcional).
- El Salvador: a 58ª prorrogação saiu. O guia não precisa mudar.
- Sequoia: não achei notícia da tempestade. O guia já tem a frase sem data.

| # | Ficha | Onde | Mudança |
|---|---|---|---|
| A1 | Borboletas-monarca de Michoacán | `mapa-fauna-ativ-v3`, `FA`[28] | vira aviso (`al`) |
| A2 | Glaciar Baltoro e campo-base do K2 | `mapa-mergulho-trekking-v2`, `trek`[16] | vira aviso (`al`) |
| A3 | Rodovia do Karakoram | `mapa-camadas2-v2`, `B2`[6] | vira aviso (`al`) |
| A4 | Israel National Trail | `mapa-camadas2-v2`, `L`[8] | vira aviso (`al`) |
| A5 | Isla de la Plata | `mapa-baleias-v1`, `pontos`[5] | vira aviso (`al`) |
| A6 | Sipadan | `mapa-mergulho-trekking-v2`, `merg`[19] | vira aviso (`al`) |
| A7 | Malpelo | `mapa-mergulho-trekking-v2`, `merg`[10] | vira aviso (`al`) |
| A8 | Rodovia do Pamir | `mapa-camadas2-v2`, `B2`[2] | troca `fazer` |
| A9 | Parque Nacional do Grand Canyon | `mapa-destaques-v3`, `lista`[16] | troca `fazer` |
| A10 | Huascarán | `mapa-cumes-v3`, `pontos`[28] | troca `fazer` |
| A11 | Alpamayo | `mapa-cumes-v3`, `pontos`[27] | troca `fazer` |
| A12 | Cenotes de Yucatán | `mapa-mergulho-trekking-v2`, `merg`[6] | troca `fazer` |
| A13 | Lobo-etíope nas Montanhas Bale | `mapa-fauna-ativ-v3`, `FA`[18] | troca `fazer` |
| A14 | Tubbataha | `mapa-mergulho-trekking-v2`, `merg`[20] | troca `fazer` |
| A15 | Nuquí e Bahía Solano | `mapa-baleias-v1`, `pontos`[6] | troca `fazer` |
| B1 | Jebel Toubkal | `mapa-cumes-v3`, `pontos`[35] | troca `fazer` |
| B2 | Monte Fuji | `mapa-cumes-v3`, `pontos`[34] | troca `fazer` |
| B3 | Parque Nacional de Yosemite | `mapa-destaques-v3`, `lista`[15] | troca `fazer` |
| B4 | Reserva de Caça de Moremi | `mapa-destaques-v3`, `lista`[28] | troca `fazer` |
| B5 | Campo-base do Everest | `mapa-mergulho-trekking-v2`, `trek`[14] | troca `fazer` |
| B6 | Circuito do Annapurna | `mapa-mergulho-trekking-v2`, `trek`[15] | troca `fazer` |
| B7 | Parque Nacional Sagarmatha | `mapa-destaques-v3`, `lista`[29] | troca `fazer` |
| B8 | Manaslu | `mapa-cumes-v3`, `pontos`[14] | troca `fazer` |
| B9 | Ilha de Guadalupe | `mapa-mergulho-trekking-v2`, `merg`[12] | vira aviso (`al`) |
| B10 | Ursos-polares em Kaktovik | `mapa-fauna-ativ-v3`, `FA`[0] | troca `fazer` |
| B11 | Navio de Navagio | `mapa-naufragios-v2`, `NF`[14] | troca `fazer` |
| B12 | Bisões de Białowieża | `mapa-fauna-ativ-v3`, `FA`[33] | troca `fazer` |
| B13 | Parque Nacional Vatnajökull | `mapa-destaques-v3`, `lista`[20] | troca `fazer` |

---

# 1. Itens 1 a 14 da releitura de 24/12

**Que mapa está no ar.** `mapa-aventura-v100.js` carrega: vulcoes-v4, cumes-v3, mergulho-trekking-v2, camadas2-v2, fauna-ativ-v3, cavernas-v4, naufragios-v2, destaques-v3, baleias-v1, castelos-v3, `v1/mapa-expedicoes-was.json`, `v1/mapa-rotas.json`, `guias-1-*` e as traduções `dados-v3-*`. PENDENTES registra a v100 publicada em 25/12, 8h38 e 8h40, e aprovada por ele às 9h57.

**Como provei a gravação no CMS.** O programa `ferramentas/cms/gravar.py` guarda uma cópia antes de escrever: `backup-webflow/cms-gravar/avisos-abertura-1-2303.json.gz` e `avisos-abertura-2-dia26-1330.json.gz`. PENDENTES diz "9 guias, 36 conferidos" (24/12, 20h10) e "conferido igual" para o Japão (25/12, 10h35). Que a página pública mostra o texto: **não dá para saber pelo repo**; há registro de publicações do site inteiro depois das duas gravações.

| # | Item | Situação | Prova |
|---|---|---|---|
| 1 | Bromo | aplicado | `mapa-vulcoes-v4.json`: "Não suba a escada da cratera", carregado pela v100 |
| 2 | Acatenango e Fuego | aplicado | v4: virou aviso, sem "como fazer" e sem meses |
| 3 | Krakatoa, Fimmvörðuháls, Stromboli, Yasur, Paricutín | aplicado | v4: Krakatoa e Stromboli com texto novo; os outros três viraram aviso |
| 4 | Galápagos | aplicado | fila `avisos-abertura-1`: El Niño, emergência de 90 dias, sem "mar calmo". No filtro, `v1/quando/meses-3-*` já diz "mais chuva" nas 4 línguas, e `quando-1.0.1.js` o lê. Se a página usa o 1.0.1: não dá para saber pelo repo |
| 5 | Manu | aplicado | mesma fila: emergência sem data, também no card |
| 6 | Semeru | aplicado | mesma fila: fecha "a partir de 31 de dezembro de 2026" |
| 7 | Santa Ana | aplicado | mesma fila: "renovado a cada 30 dias" |
| 8 | Fuji, Kyoto e Nara, Kumano Kodo | aplicado | fila `avisos-abertura-2-dia26` |
| 9 | Havana | aplicado | `avisos-abertura-1` |
| 10 | Bwindi e Rwenzori | aplicado | `avisos-abertura-1` |
| 11 | Sequoia | aplicado | `avisos-abertura-1`: frase sem data |
| 12 | Piton de la Fournaise | aplicado com outro texto | fila `seg-leitura2c-6`: "Situação conferida em 24 de dezembro de 2026: o último aviso que encontramos é de 26 de outubro". Reler em 30/12 |
| 13 | Marajó | aplicado | `avisos-abertura-1`: frase nova que ainda cita 25/12 e 1º/1. Em 2/1, tirar as datas |
| 14 | Villarrica e Antigua (opcionais) | **não aplicados** | as filas mais novas (`seg-leitura2c-1` e `e278`/`lote10-2`) mantêm a frase antiga; a de Antigua diz "renovado em 17 de dezembro por 30 dias" e vence por volta de 16/1 |

A falha anotada em 24/12, de o cartão do guia (K2, Yasur e outros) não mostrar aviso, foi tratada na v99 (`ferramentas/mapa/versao_99.py`, linha 17: o cartão herda o aviso da ficha ligada) e está na v100. **Falta ver na tela.**

---

# 2. Fichas que contradizem os guias ou os avisos

**Como comparei.** 454 fichas de 8 arquivos, todas as camadas com "como fazer" menos vulcões (castelos não tem "como fazer"). 22 já têm aviso. 193 foram postas ao lado do guia mais próximo (até 25 km nos cumes, 60 no mergulho, 40 no resto), na versão mais nova da fila; 3 têm guia, mas sem o texto na fila. 236 não têm guia por perto: li todas, e pesquisei só as que ficam em lugar com aviso conhecido ou que me pareceram duvidosas. Do guia li as frases de proibição, fechamento, aviso oficial e morte, separadas por programa, não o guia inteiro.

**Lembrete técnico.** Todo texto "Atual" abaixo é chave em `v1/i18n/dados-v3-en.json`, `-es` e `-fr` (conferi por programa). Se o português mudar sem a tradução nova, as outras línguas mostram português. Portanto: versão nova de cada JSON do mapa, `dados-v4-*` com as chaves novas, e JS novo apontando para tudo, no mesmo envio. O `al` não passa pelo dicionário: leva as 4 línguas dentro dele, no formato `{cc:"", d:"2026-12-25", t:{pt,en,es,fr}, f:[[nome, endereço]]}`. Modelo pronto: `ferramentas/mapa/aviso_fichas.py` e `vulcoes_v4.py`. O mini-mapa (destinos-v82, v138, reportagens-v2) lê parte destes arquivos: ver se também precisa trocar.

## A. Mudar já

### A1. Borboletas-monarca de Michoacán
- **Onde:** `v1/mapa-aventura/mapa-fauna-ativ-v3.json`, chave `FA`, item 28 (contando do zero). Campo `fazer` vira texto vazio, `meses` vira lista vazia, e o texto novo entra em `al`.
- **Atual:** Santuários como El Rosario e Sierra Chincua, com trilha a pé ou a cavalo até as colônias, a mais de 3.000 m.
- **Problema:** o guia `mariposa-monarca` diz que não explica como chegar lá; a ficha ensina a chegar. O Paricutín, no mesmo estado, já virou aviso.
- **Nova:**
  - pt: Não vá aos santuários de Michoacán, como El Rosario e Sierra Chincua. Os Estados Unidos dizem para não viajar a esse estado, por terrorismo e crime, e proíbem seus funcionários de ir a partes da reserva. O Reino Unido só aceita viagem essencial, e os santuários não estão entre as exceções. Se quiser ver as borboletas, prefira os santuários do Estado do México, como Piedra Herrada, e confira o aviso do seu governo antes de pagar.
  - en: Do not go to the sanctuaries in Michoacán, such as El Rosario and Sierra Chincua. The United States says not to travel to that state, because of terrorism and crime, and bars its employees from parts of the reserve. The United Kingdom accepts only essential travel, and the sanctuaries are not among the exceptions. If you want to see the butterflies, choose the sanctuaries in the State of Mexico, such as Piedra Herrada, and check your government’s advice before you pay.
  - es: No vayas a los santuarios de Michoacán, como El Rosario y Sierra Chincua. Estados Unidos pide no viajar a ese estado, por terrorismo y delincuencia, y prohíbe a sus empleados ir a partes de la reserva. El Reino Unido solo acepta viajes esenciales, y los santuarios no están entre las excepciones. Si quieres ver las mariposas, elige los santuarios del Estado de México, como Piedra Herrada, y consulta el aviso de tu gobierno antes de pagar.
  - fr: N’allez pas dans les sanctuaires du Michoacán, comme El Rosario et Sierra Chincua. Les États-Unis demandent de ne pas se rendre dans cet État, à cause du terrorisme et de la criminalité, et interdisent à leurs agents certaines parties de la réserve. Le Royaume-Uni n’admet que les voyages essentiels, et les sanctuaires ne font pas partie des exceptions. Pour voir les papillons, préférez les sanctuaires de l’État de Mexico, comme Piedra Herrada, et consultez l’avis de votre gouvernement avant de payer.
- **Fonte:** Estados Unidos, Michoacán nível 4, 29/05/2026, https://travel.state.gov/en/international-travel/travel-advisories/mexico.html (aberta); Reino Unido, 24/11/2026, em vigor em 24/12, https://www.gov.uk/foreign-travel-advice/mexico (aberta). A escolha do Estado do México vem do guia; o nível desse estado não foi reaberto por mim.

### A2. Glaciar Baltoro e campo-base do K2
- **Onde:** `v1/mapa-aventura/mapa-mergulho-trekking-v2.json`, chave `trek`, item 16 (contando do zero). Campo `fazer` vira texto vazio, `meses` vira lista vazia, e o texto novo entra em `al`.
- **Atual:** Expedição com carregadores baltis e acampamento sobre o gelo. Exige licença e boa aclimatação.
- **Problema:** é a trilha do K2. A ficha do cume já tem o aviso; a da trilha, no mesmo lugar, convida sem aviso. O texto novo é o do K2, já revisto nas 4 línguas (as traduções já estão na ficha do K2).
- **Nova:**
  - pt: Não vá por terra pela estrada do Caracórum entre Mansehra e Chilas: o Reino Unido e o Canadá desaconselham qualquer viagem nesse trecho. Os Estados Unidos pedem para reconsiderar a ida ao Paquistão. Há voos até Skardu, mas os horários mudam sem aviso. Escalar, e também caminhar pela geleira do Baltoro, exige licença, e alpinistas experientes já morreram nestas montanhas. Confira o aviso do seu governo e a licença com uma agência registrada antes de pagar.
  - en: Do not travel overland on the Karakoram Highway between Mansehra and Chilas: the United Kingdom and Canada advise against all travel on that stretch. The United States says to reconsider travel to Pakistan. There are flights to Skardu, but schedules change at short notice. Climbing, and also trekking on the Baltoro Glacier, requires a permit, and skilled climbers have died in these mountains. Check your government’s advice, and the permit with a registered agency, before you pay.
  - es: No vayas por tierra por la carretera del Karakórum entre Mansehra y Chilas: el Reino Unido y Canadá desaconsejan todo viaje por ese tramo. Estados Unidos pide reconsiderar el viaje a Pakistán. Hay vuelos a Skardu, pero los horarios cambian sin aviso. Escalar, y también caminar por el glaciar Baltoro, exige permiso, y alpinistas expertos han muerto en estas montañas. Consulta el aviso de tu gobierno y el permiso con una agencia registrada antes de pagar.
  - fr: N’empruntez pas la route du Karakoram entre Mansehra et Chilas : le Royaume-Uni et le Canada déconseillent tout voyage sur ce tronçon. Les États-Unis demandent de reconsidérer tout voyage au Pakistan. Il y a des vols pour Skardu, mais les horaires changent sans prévenir. L’ascension, et aussi la marche sur le glacier du Baltoro, exige un permis, et des alpinistes expérimentés sont morts dans ces montagnes. Consultez l’avis de votre gouvernement, et vérifiez le permis auprès d’une agence enregistrée, avant de payer.
- **Fonte:** Reino Unido, Paquistão, atualizado em 23/12/2026, em vigor em 24/12, https://www.gov.uk/foreign-travel-advice/pakistan (aberta). Estados Unidos, nível 3, 16/06/2026, e Canadá: conferidos em 24/12, não reabri.

### A3. Rodovia do Karakoram
- **Onde:** `v1/mapa-aventura/mapa-camadas2-v2.json`, chave `B2`, item 6 (contando do zero). Campo `fazer` vira texto vazio, `meses` vira lista vazia, e o texto novo entra em `al`.
- **Atual:** Trecho mais pedalado: vale do Hunza, com vista para picos de mais de 7.000 m.
- **Problema:** o guia `hunza-valley` diz que o Reino Unido é contra toda viagem nesse trecho; a ficha apresenta os 1.300 km como passeio de bicicleta.
- **Nova:**
  - pt: Não pedale nem viaje entre Mansehra e Chilas: o Reino Unido desaconselha qualquer viagem nesse trecho da estrada. Os Estados Unidos pedem para reconsiderar a ida ao Paquistão e para não viajar à província de Khyber Pakhtunkhwa, por onde a estrada passa. O vale do Hunza, mais ao norte, não está na lista britânica, mas o caminho por terra desde Islamabad cruza a província. Confira o aviso do seu governo antes de comprar.
  - en: Do not cycle or travel between Mansehra and Chilas: the United Kingdom advises against all travel on that stretch of the road. The United States says to reconsider travel to Pakistan and not to travel to Khyber Pakhtunkhwa, the province the road runs through. The Hunza Valley, farther north, is not on the British list, but the overland route from Islamabad crosses the province. Check your government’s advice before you buy.
  - es: No pedalees ni viajes entre Mansehra y Chilas: el Reino Unido desaconseja todo viaje por ese tramo de la carretera. Estados Unidos pide reconsiderar el viaje a Pakistán y no viajar a la provincia de Khyber Pakhtunkhwa, por donde pasa la carretera. El valle de Hunza, más al norte, no está en la lista británica, pero el camino por tierra desde Islamabad cruza la provincia. Consulta el aviso de tu gobierno antes de comprar.
  - fr: Ne roulez pas à vélo et ne voyagez pas entre Mansehra et Chilas : le Royaume-Uni déconseille tout voyage sur ce tronçon de la route. Les États-Unis demandent de reconsidérer tout voyage au Pakistan et de ne pas se rendre dans la province de Khyber Pakhtunkhwa, que la route traverse. La vallée de Hunza, plus au nord, n’est pas sur la liste britannique, mais la route depuis Islamabad traverse la province. Consultez l’avis de votre gouvernement avant d’acheter.
- **Fonte:** Reino Unido, Paquistão, atualizado em 23/12/2026, em vigor em 24/12, https://www.gov.uk/foreign-travel-advice/pakistan (aberta). Estados Unidos, 16/06/2026: do guia, não reabri.

### A4. Israel National Trail
- **Onde:** `v1/mapa-aventura/mapa-camadas2-v2.json`, chave `L`, item 8 (contando do zero). Campo `fazer` vira texto vazio, `meses` vira lista vazia, e o texto novo entra em `al`.
- **Atual:** No deserto do Negev é preciso deixar água escondida antes. Fora dele, há vilas e anfitriões voluntários.
- **Problema:** não há guia desta trilha; o alerta de país da própria WAS (`v1/alerta/alertas.json`, item il) já avisa, e a ficha não.
- **Nova:**
  - pt: Não comece a trilha agora. O ponto de partida, Dan, e o norte de Israel ficam na área a que o Reino Unido desaconselha qualquer viagem. Os Estados Unidos pedem para reconsiderar a ida ao país e para não chegar perto da fronteira com o Egito, fora da passagem de Taba. Há risco de foguetes e drones em todo o país. Confira o aviso do seu governo antes de planejar qualquer trecho.
  - en: Do not start this trail now. The starting point, Dan, and northern Israel lie in the area where the United Kingdom advises against all travel. The United States says to reconsider travel to the country and to stay away from the border with Egypt, except at the Taba crossing. There is a risk of rockets and drones throughout the country. Check your government’s advice before you plan any section.
  - es: No empieces el sendero ahora. El punto de partida, Dan, y el norte de Israel están en la zona a la que el Reino Unido desaconseja todo viaje. Estados Unidos pide reconsiderar el viaje al país y no acercarse a la frontera con Egipto, salvo en el paso de Taba. Hay riesgo de cohetes y drones en todo el país. Consulta el aviso de tu gobierno antes de planificar cualquier tramo.
  - fr: Ne commencez pas ce sentier maintenant. Le point de départ, Dan, et le nord d’Israël se trouvent dans la zone où le Royaume-Uni déconseille tout voyage. Les États-Unis demandent de reconsidérer tout voyage dans le pays et de ne pas s’approcher de la frontière avec l’Égypte, sauf au passage de Taba. Il existe un risque de roquettes et de drones dans tout le pays. Consultez l’avis de votre gouvernement avant de prévoir une étape.
- **Fonte:** Reino Unido, 01/12/2026, em vigor em 25/12, https://www.gov.uk/foreign-travel-advice/israel (aberta: norte das estradas 89 e 91 e da linha de Dalton). Que Dan fica nessa área é leitura minha do mapa: a página não cita Dan. Estados Unidos, nível 3: só busca; a página nova não abriu.

### A5. Isla de la Plata
- **Onde:** `v1/mapa-aventura/mapa-baleias-v1.json`, chave `pontos`, item 5 (contando do zero). Campo `fazer` vira texto vazio, `meses` vira lista vazia, e o texto novo entra em `al`.
- **Atual:** Barcos saem de Puerto López para ver as jubartes no caminho até a Isla de la Plata, onde também há atobás-de-pés-azuis.
- **Problema:** os guias `cotopaxi-volcano` e `galapagos-national-park` avisam das sete províncias da costa; a ficha manda sair de Puerto López.
- **Nova:**
  - pt: Adie esta viagem. Os barcos saem de Puerto López, em Manabí, província da costa à qual o Reino Unido só aceita viagem essencial, por violência de gangues. Manabí está em estado de exceção desde 15 de dezembro de 2026, por 60 dias, e o Equador declarou emergência nacional pelo El Niño. Confira o aviso do seu governo antes de pagar.
  - en: Postpone this trip. Boats leave from Puerto López, in Manabí, a coastal province where the United Kingdom accepts only essential travel, because of gang violence. Manabí has been under a state of exception since December 15, 2026, for 60 days, and Ecuador has declared a national emergency over El Niño. Check your government’s advice before you pay.
  - es: Aplaza este viaje. Los barcos salen de Puerto López, en Manabí, provincia de la costa a la que el Reino Unido solo acepta viajes esenciales, por la violencia de las bandas. Manabí está en estado de excepción desde el 15 de diciembre de 2026, por 60 días, y Ecuador declaró emergencia nacional por El Niño. Consulta el aviso de tu gobierno antes de pagar.
  - fr: Reportez ce voyage. Les bateaux partent de Puerto López, dans le Manabí, province côtière où le Royaume-Uni n’admet que les voyages essentiels, à cause de la violence des gangs. Le Manabí est en état d’exception depuis le 15 décembre 2026, pour 60 jours, et l’Équateur a déclaré l’urgence nationale à cause d’El Niño. Consultez l’avis de votre gouvernement avant de payer.
- **Fonte:** Reino Unido, 16/12/2026, https://www.gov.uk/foreign-travel-advice/ecuador/regional-risks (aberta: Manabí na lista, sem exceção). Decreto 558, com Manabí na lista: Primicias, 14/12/2026, https://www.primicias.ec/politica/daniel-noboa-decreto558-estado-excepcion-ecuador-guayas-manabi-esmeraldas-139406/ (busca).

### A6. Sipadan
- **Onde:** `v1/mapa-aventura/mapa-mergulho-trekking-v2.json`, chave `merg`, item 19 (contando do zero). Campo `fazer` vira texto vazio, `meses` vira lista vazia, e o texto novo entra em `al`.
- **Atual:** Licenças diárias limitadas, reservadas com antecedência. A base fica nas ilhas vizinhas de Mabul ou Kapalai.
- **Problema:** o guia `gunung-mulu-national-park` já cita o alerta de sequestro no leste de Sabah; a ficha do próprio lugar não.
- **Nova:**
  - pt: O Reino Unido só aceita viagem essencial às ilhas e aos pontos de mergulho do leste de Sabah, de Sandakan a Tawau, por risco de sequestro. Sipadan, Mabul e Kapalai ficam nessa faixa. Os Estados Unidos pedem mais cautela no mesmo mar, pelo mesmo motivo. Leia o aviso do seu governo e veja se o seguro vale ali antes de pagar. As licenças de mergulho são diárias e limitadas.
  - en: The United Kingdom accepts only essential travel to the islands and dive sites off eastern Sabah, from Sandakan to Tawau, because of the risk of kidnapping. Sipadan, Mabul and Kapalai are in that stretch. The United States asks for increased caution in the same waters, for the same reason. Read your government’s advice and check that your insurance is valid there before you pay. Dive permits are daily and limited.
  - es: El Reino Unido solo acepta viajes esenciales a las islas y los puntos de buceo del este de Sabah, de Sandakan a Tawau, por riesgo de secuestro. Sipadan, Mabul y Kapalai están en esa franja. Estados Unidos pide más precaución en el mismo mar, por el mismo motivo. Lee el aviso de tu gobierno y comprueba que tu seguro sea válido allí antes de pagar. Los permisos de buceo son diarios y limitados.
  - fr: Le Royaume-Uni n’admet que les voyages essentiels vers les îles et les sites de plongée de l’est du Sabah, de Sandakan à Tawau, à cause du risque d’enlèvement. Sipadan, Mabul et Kapalai se trouvent dans cette zone. Les États-Unis demandent une prudence accrue dans les mêmes eaux, pour la même raison. Lisez l’avis de votre gouvernement et vérifiez que votre assurance y est valable avant de payer. Les permis de plongée sont quotidiens et limités.
- **Fonte:** Reino Unido, 18/11/2026, https://www.gov.uk/foreign-travel-advice/malaysia/regional-risks (aberta); Estados Unidos, nível 2 nessa área, 22/02/2026, https://travel.state.gov/en/international-travel/travel-advisories/malaysia.html (aberta). Os avisos divergem: a Malásia diz que não há sequestro desde 2020 (Bernama, 16/06/2026, busca).

### A7. Malpelo
- **Onde:** `v1/mapa-aventura/mapa-mergulho-trekking-v2.json`, chave `merg`, item 10 (contando do zero). Campo `fazer` vira texto vazio, `meses` vira lista vazia, e o texto novo entra em `al`.
- **Atual:** Só por barco-hotel, com cerca de 36 horas de navegação a partir de Buenaventura. Mar aberto e correntes exigem muita experiência.
- **Problema:** sem guia; o aviso de país da WAS (co) fala de partes do país, e a ficha manda embarcar numa delas.
- **Nova:**
  - pt: Os barcos saem de Buenaventura, no Valle del Cauca. Os Estados Unidos dizem para não viajar a esse departamento, fora a cidade de Cali, e o Reino Unido só aceita viagem essencial a Buenaventura. O risco está no caminho por terra e no porto, não na ilha. Leia os avisos e pergunte à operadora como é o traslado antes de pagar. O mar é aberto, com correntes fortes: só para mergulhador muito experiente.
  - en: Boats leave from Buenaventura, in Valle del Cauca. The United States says not to travel to that department, except the city of Cali, and the United Kingdom accepts only essential travel to Buenaventura. The risk is on the road and in the port, not on the island. Read the advice and ask the operator about the transfer before you pay. This is open sea with strong currents: for very experienced divers only.
  - es: Los barcos salen de Buenaventura, en el Valle del Cauca. Estados Unidos pide no viajar a ese departamento, salvo la ciudad de Cali, y el Reino Unido solo acepta viajes esenciales a Buenaventura. El riesgo está en el camino por tierra y en el puerto, no en la isla. Lee los avisos y pregunta al operador cómo es el traslado antes de pagar. Es mar abierto, con corrientes fuertes: solo para buceadores muy expertos.
  - fr: Les bateaux partent de Buenaventura, dans le Valle del Cauca. Les États-Unis demandent de ne pas se rendre dans ce département, sauf dans la ville de Cali, et le Royaume-Uni n’admet que les voyages essentiels à Buenaventura. Le risque est sur la route et dans le port, pas sur l’île. Lisez les avis et demandez à l’opérateur comment se fait le transfert avant de payer. C’est la pleine mer, avec de forts courants : réservé aux plongeurs très expérimentés.
- **Fonte:** Estados Unidos, 31/03/2026, https://travel.state.gov/en/international-travel/travel-advisories/colombia.html (aberta); Reino Unido, 18/12/2026, https://www.gov.uk/foreign-travel-advice/colombia/regional-risks (aberta). Saída por Buenaventura: operadoras (busca).

### A8. Rodovia do Pamir
- **Onde:** `v1/mapa-aventura/mapa-camadas2-v2.json`, chave `B2`, item 2 (contando do zero). Campo `fazer`.
- **Atual:** Bike carregada, autonomia e boa aclimatação. Permissão especial para a região do Gorno-Badakhshan.
- **Problema:** sem guia; a ficha só fala de aclimatação e permissão, e quem pedala acampa fora da estrada.
- **Nova:**
  - pt: Antes de planejar, leia os avisos. Os Estados Unidos pedem para reconsiderar a ida ao Gorno-Badakhshan, a região do Pamir, por risco de conflito armado, e à fronteira com o Afeganistão, por terrorismo. O Reino Unido avisa de tiroteios em Darvoz e de campos minados, alguns sem placa: nunca saia da estrada, nem para acampar. É preciso ter permissão especial, autonomia e boa aclimatação.
  - en: Read the advice before you plan. The United States says to reconsider travel to Gorno-Badakhshan, the Pamir region, because of the risk of armed conflict, and to the Afghan border, because of terrorism. The United Kingdom warns of shooting in Darvoz and of minefields, some unmarked: never leave the road, not even to camp. You need a special permit, self-sufficiency and good acclimatization.
  - es: Lee los avisos antes de planificar. Estados Unidos pide reconsiderar el viaje a Gorno-Badajshán, la región del Pamir, por riesgo de conflicto armado, y a la frontera con Afganistán, por terrorismo. El Reino Unido avisa de tiroteos en Darvoz y de campos minados, algunos sin señalizar: nunca salgas de la carretera, ni para acampar. Hace falta un permiso especial, autonomía y buena aclimatación.
  - fr: Lisez les avis avant de planifier. Les États-Unis demandent de reconsidérer tout voyage au Haut-Badakhchan, la région du Pamir, à cause du risque de conflit armé, et à la frontière afghane, à cause du terrorisme. Le Royaume-Uni signale des tirs au Darvoz et des champs de mines, parfois non signalés : ne quittez jamais la route, même pour camper. Il faut un permis spécial, de l’autonomie et une bonne acclimatation.
- **Fonte:** Estados Unidos, 04/09/2026, https://travel.state.gov/en/international-travel/travel-advisories/tajikistan.html (aberta); Reino Unido, em vigor em 23/12/2026, https://www.gov.uk/foreign-travel-advice/tajikistan/regional-risks (aberta). O conselho de não acampar fora da estrada é nosso, a partir do aviso de minas.

### A9. Parque Nacional do Grand Canyon
- **Onde:** `v1/mapa-aventura/mapa-destaques-v3.json`, chave `lista`, item 16 (contando do zero). Campo `fazer`.
- **Atual:** Descida a pé até o rio pela Bright Angel, rafting de vários dias no Colorado, travessia Rim to Rim.
- **Problema:** o guia diz que as pontes estão fechadas e que não dá para atravessar; a ficha manda fazer a travessia Rim to Rim. O rafting de vários dias saiu da frase porque a parada em Phantom Ranch está fechada; pode voltar.
- **Nova:**
  - pt: Mirantes da Borda Sul e trilha Bright Angel até onde der para voltar com folga: o parque desaconselha ir ao rio e subir no mesmo dia. Não há travessia Rim to Rim por enquanto: as duas pontes sobre o rio, a North Kaibab Trail e Phantom Ranch estão fechadas desde a enxurrada de 29 de agosto de 2026, sem data para reabrir. Confira em nps.gov/grca.
  - en: South Rim viewpoints and the Bright Angel Trail, only as far as you can comfortably climb back: the park advises against hiking to the river and back in one day. There is no Rim to Rim crossing for now: both bridges over the river, the North Kaibab Trail and Phantom Ranch have been closed since the flash flood of August 29, 2026, with no reopening date. Check nps.gov/grca.
  - es: Miradores del Borde Sur y sendero Bright Angel hasta donde puedas volver con holgura: el parque desaconseja bajar al río y subir en el mismo día. Por ahora no hay travesía Rim to Rim: los dos puentes sobre el río, el North Kaibab Trail y Phantom Ranch están cerrados desde la crecida del 29 de agosto de 2026, sin fecha de reapertura. Consulta nps.gov/grca.
  - fr: Belvédères de la rive sud et sentier Bright Angel, seulement aussi loin que vous pouvez remonter sans peine : le parc déconseille de descendre au fleuve et de remonter dans la journée. Pas de traversée Rim to Rim pour l’instant : les deux ponts sur le fleuve, le North Kaibab Trail et Phantom Ranch sont fermés depuis la crue du 29 août 2026, sans date de réouverture. Consultez nps.gov/grca.
- **Fonte:** Serviço de Parques, 08/12/2026, https://www.nps.gov/grca/northrimstatus.htm (aberta), e 11/12/2026, https://home.nps.gov/grca/planyourvisit/key-messages.htm (aberta). Não ir ao rio e voltar no mesmo dia: guia.

### A10. Huascarán
- **Onde:** `v1/mapa-aventura/mapa-cumes-v3.json`, chave `pontos`, item 28 (contando do zero). Campo `fazer`.
- **Atual:** Expedição de uma semana a partir de Huaraz, com gretas e seracs no caminho. Fica dentro do Parque Nacional Huascarán.
- **Problema:** o guia `huascaran-cordillera-blanca` avisa do fechamento; a ficha não. Os meses da ficha (junho a agosto) estão certos.
- **Nova:**
  - pt: Fechado: de 14 de dezembro de 2026 a 31 de março de 2027 o parque proíbe subir todos os nevados, por chuva, El Niño e gelo instável. Expedição de uma semana a partir de Huaraz, com gretas e seracs no caminho. Fica dentro do Parque Nacional Huascarán.
  - en: Closed: from December 14, 2026 to March 31, 2027 the park bans climbing on all its snow peaks, because of rain, El Niño and unstable ice. A one-week expedition from Huaraz, with crevasses and seracs along the way. It lies within Huascarán National Park.
  - es: Cerrado: del 14 de diciembre de 2026 al 31 de marzo de 2027 el parque prohíbe subir a todos los nevados, por lluvia, El Niño y hielo inestable. Expedición de una semana desde Huaraz, con grietas y seracs en el camino. Está dentro del Parque Nacional Huascarán.
  - fr: Fermé : du 14 décembre 2026 au 31 mars 2027, le parc interdit l’ascension de tous les sommets enneigés, à cause de la pluie, d’El Niño et de la glace instable. Expédition d’une semaine au départ de Huaraz, avec crevasses et séracs sur le parcours. Il se trouve dans le parc national Huascarán.
- **Fonte:** Diário oficial El Peruano, 10/12/2026, https://elperuano.pe/noticia/310731-sernanp-restringe-ingreso-de-turistas-a-nevados-de-la-cordillera-blanca-hasta-marzo-de-2027 (aberta). Tirar a frase em 1º/4/2027.

### A11. Alpamayo
- **Onde:** `v1/mapa-aventura/mapa-cumes-v3.json`, chave `pontos`, item 27 (contando do zero). Campo `fazer`.
- **Atual:** Expedição de cerca de dez dias a partir de Huaraz, com escalada em gelo íngreme na face sudoeste. O trekking de Santa Cruz passa perto da base.
- **Problema:** o guia `huascaran-cordillera-blanca` avisa do fechamento; a ficha não. Os meses da ficha (junho a agosto) estão certos.
- **Nova:**
  - pt: Fechado: de 14 de dezembro de 2026 a 31 de março de 2027 o parque proíbe subir todos os nevados, por chuva, El Niño e gelo instável. Expedição de cerca de dez dias a partir de Huaraz, com escalada em gelo íngreme na face sudoeste. O trekking de Santa Cruz passa perto da base.
  - en: Closed: from December 14, 2026 to March 31, 2027 the park bans climbing on all its snow peaks, because of rain, El Niño and unstable ice. A roughly ten-day expedition from Huaraz, with steep ice climbing on the southwest face. The Santa Cruz trek passes near its base.
  - es: Cerrado: del 14 de diciembre de 2026 al 31 de marzo de 2027 el parque prohíbe subir a todos los nevados, por lluvia, El Niño y hielo inestable. Expedición de unos diez días desde Huaraz, con escalada en hielo empinado en la cara suroeste. El trekking de Santa Cruz pasa cerca de la base.
  - fr: Fermé : du 14 décembre 2026 au 31 mars 2027, le parc interdit l’ascension de tous les sommets enneigés, à cause de la pluie, d’El Niño et de la glace instable. Expédition d’environ dix jours au départ de Huaraz, avec escalade en glace raide sur la face sud-ouest. Le trek de Santa Cruz passe près de sa base.
- **Fonte:** Diário oficial El Peruano, 10/12/2026, https://elperuano.pe/noticia/310731-sernanp-restringe-ingreso-de-turistas-a-nevados-de-la-cordillera-blanca-hasta-marzo-de-2027 (aberta). Tirar a frase em 1º/4/2027.

### A12. Cenotes de Yucatán
- **Onde:** `v1/mapa-aventura/mapa-mergulho-trekking-v2.json`, chave `merg`, item 6 (contando do zero). Campo `fazer`.
- **Atual:** Mergulho de caverna guiado a partir de Tulum, em cenotes como Dos Ojos, sempre com guia certificado em cavernas. Quem não mergulha pode fazer snorkel.
- **Problema:** a ficha oferece "mergulho de caverna guiado" e deixa entender que basta o guia ser certificado; o guia `sac-actun` diz que o mergulhador também precisa ser.
- **Nova:**
  - pt: Mergulho guiado na zona de luz, a partir de Tulum, em cenotes como Dos Ojos: sempre à vista da luz do dia, a no máximo 60 metros da saída, com até quatro mergulhadores por guia. Passar dali é mergulho em caverna: só com a sua própria certificação de caverna, mesmo com guia. Gente experiente já morreu perdida nas galerias. Quem não mergulha pode fazer snorkel.
  - en: Guided diving in the daylight zone, from Tulum, in cenotes such as Dos Ojos: always within sight of daylight, no more than 60 meters from the exit, with up to four divers per guide. Going farther is cave diving: only with your own cave certification, even with a guide. Experienced divers have died lost in the passages. If you do not dive, you can snorkel.
  - es: Buceo guiado en la zona de luz, desde Tulum, en cenotes como Dos Ojos: siempre a la vista de la luz del día, a no más de 60 metros de la salida, con hasta cuatro buceadores por guía. Ir más allá es buceo en cueva: solo con tu propia certificación de cueva, incluso con guía. Buceadores expertos han muerto perdidos en las galerías. Quien no bucea puede hacer snorkel.
  - fr: Plongée guidée dans la zone de lumière, depuis Tulum, dans des cenotes comme Dos Ojos : toujours en vue de la lumière du jour, à 60 mètres au plus de la sortie, avec quatre plongeurs au maximum par guide. Aller plus loin, c’est de la plongée souterraine : seulement avec votre propre certification, même avec un guide. Des plongeurs expérimentés sont morts perdus dans les galeries. Si vous ne plongez pas, vous pouvez faire du snorkeling.
- **Fonte:** regra das certificadoras, não de governo: PADI, https://www.padi.com/blog/must-dive-cenotes-for-open-water-divers/ (busca), e DAN Europe, https://alertdiver.eu/en_US/articles/cult-dive-cenote-dos-ojos/ (busca). Não achei norma mexicana.

### A13. Lobo-etíope nas Montanhas Bale
- **Onde:** `v1/mapa-aventura/mapa-fauna-ativ-v3.json`, chave `FA`, item 18 (contando do zero). Campo `fazer`.
- **Atual:** Estrada de Goba ou de Dinsho até o planalto, com caminhadas e cavalgadas com guias locais.
- **Problema:** o guia `simien-mountains` e o alerta do país avisam; a ficha indica a estrada.
- **Nova:**
  - pt: Não vá por estrada desde Adis Abeba: o caminho cruza zonas da Oromia que os Estados Unidos e o Reino Unido desaconselham, como Arsi e West Arsi. O parque em si fica fora da área que os Estados Unidos mandam evitar, mas o país está no nível 3, reconsidere a viagem. Leia os avisos e fale com o parque antes de planejar. No planalto de Sanetti, as saídas são com guia local.
  - en: Do not go by road from Addis Ababa: the route crosses parts of Oromia that the United States and the United Kingdom advise against, such as Arsi and West Arsi. The park itself is outside the area the United States says to avoid, but the country is at level 3, reconsider travel. Read the advice and contact the park before you plan. On the Sanetti Plateau, outings are with a local guide.
  - es: No vayas por carretera desde Adís Abeba: el camino cruza zonas de Oromía que Estados Unidos y el Reino Unido desaconsejan, como Arsi y West Arsi. El parque en sí queda fuera del área que Estados Unidos pide evitar, pero el país está en el nivel 3, reconsiderar el viaje. Lee los avisos y habla con el parque antes de planificar. En la meseta de Sanetti, las salidas son con guía local.
  - fr: N’y allez pas par la route depuis Addis-Abeba : le trajet traverse des zones de l’Oromia que les États-Unis et le Royaume-Uni déconseillent, comme l’Arsi et le West Arsi. Le parc lui-même est hors de la zone que les États-Unis demandent d’éviter, mais le pays est au niveau 3, reconsidérez le voyage. Lisez les avis et contactez le parc avant de planifier. Sur le plateau de Sanetti, les sorties se font avec un guide local.
- **Fonte:** Estados Unidos, 27/08/2026, https://travel.state.gov/en/international-travel/travel-advisories/ethiopia.html (aberta: exceção para o parque); Reino Unido, 23/12/2026, https://www.gov.uk/foreign-travel-advice/ethiopia/regional-risks (aberta). As duas estradas, por Asela ou por Shashemene, passam por essas zonas: guias de viagem (busca). Há voo de Adis Abeba a Robe, perto de Goba, mas não confirmei a operação de hoje.

### A14. Tubbataha
- **Onde:** `v1/mapa-aventura/mapa-mergulho-trekking-v2.json`, chave `merg`, item 20 (contando do zero). Campo `fazer`.
- **Atual:** Só por barco-hotel saindo de Puerto Princesa, e apenas de meados de março a meados de junho, quando o mar fica calmo.
- **Problema:** o guia avisa; a ficha não. O aviso americano hoje diz "southern Sulu Sea"; o guia fala no mar de Sulu inteiro e explica a dúvida.
- **Nova:**
  - pt: Só por barco-hotel saindo de Puerto Princesa, e apenas de meados de março a meados de junho, quando o mar fica calmo. Leia os avisos antes de pagar: os Estados Unidos dizem para não viajar ao arquipélago de Sulu e ao sul do mar de Sulu, por sequestro, e não dizem se o recife fica dentro da área.
  - en: Liveaboard only from Puerto Princesa, and only from mid-March to mid-June, when the sea is calm. Read the advice before you pay: the United States says not to travel to the Sulu Archipelago and the southern Sulu Sea, because of kidnapping, and does not say whether the reef is inside that area.
  - es: Solo en barco vivienda desde Puerto Princesa, y únicamente de mediados de marzo a mediados de junio, cuando el mar está en calma. Lee los avisos antes de pagar: Estados Unidos pide no viajar al archipiélago de Sulu ni al sur del mar de Sulu, por secuestros, y no dice si el arrecife queda dentro de esa zona.
  - fr: Uniquement en croisière plongée au départ de Puerto Princesa, et seulement de mi-mars à mi-juin, quand la mer est calme. Lisez les avis avant de payer : les États-Unis demandent de ne pas se rendre dans l’archipel de Sulu ni dans le sud de la mer de Sulu, à cause des enlèvements, et ne précisent pas si le récif se trouve dans cette zone.
- **Fonte:** Estados Unidos, 01/09/2026, https://travel.state.gov/en/international-travel/travel-advisories/philippines.html (aberta).

### A15. Nuquí e Bahía Solano
- **Onde:** `v1/mapa-aventura/mapa-baleias-v1.json`, chave `pontos`, item 6 (contando do zero). Campo `fazer`.
- **Atual:** Pousadas comunitárias na costa do Chocó organizam saídas de barco curtas. A selva chega até o mar e as baleias passam bem perto da praia.
- **Problema:** sem guia; a ficha não diz que só a vila está liberada.
- **Nova:**
  - pt: Pousadas comunitárias na costa do Chocó organizam saídas de barco curtas. A selva chega até o mar e as baleias passam bem perto da praia. Vá e volte só de avião e não saia da vila por terra, nem para o interior nem pela costa: o Reino Unido desaconselha o resto do Chocó, por grupos armados.
  - en: Community-run lodges on the Chocó coast organize short boat trips. The jungle reaches the sea and the whales pass very close to the beach. Travel in and out only by air, and do not leave the town overland, either inland or along the coast: the United Kingdom advises against the rest of Chocó, because of armed groups.
  - es: Posadas comunitarias en la costa del Chocó organizan salidas cortas en barco. La selva llega hasta el mar y las ballenas pasan muy cerca de la playa. Ve y vuelve solo en avión y no salgas del pueblo por tierra, ni hacia el interior ni por la costa: el Reino Unido desaconseja el resto del Chocó, por grupos armados.
  - fr: Des auberges communautaires de la côte du Chocó organisent de courtes sorties en bateau. La jungle descend jusqu’à la mer et les baleines passent tout près de la plage. Arrivez et repartez seulement en avion, et ne quittez pas le village par voie terrestre, ni vers l’intérieur ni le long de la côte : le Royaume-Uni déconseille le reste du Chocó, à cause de groupes armés.
- **Fonte:** Reino Unido, 18/12/2026, https://www.gov.uk/foreign-travel-advice/colombia/regional-risks (aberta). A página diz para não ir ao interior nem pela costa fora da vila; "por terra" é leitura minha, porque a própria página cita as vilas como lugar de ver baleias. Quem conferir decide.

## B. Falta uma regra ou um fechamento

### B1. Jebel Toubkal
- **Onde:** `v1/mapa-aventura/mapa-cumes-v3.json`, chave `pontos`, item 35 (contando do zero). Campo `fazer`.
- **Atual:** Trekking de dois dias a partir de Imlil, a uma hora e meia de Marrakech, com noite no refúgio. No inverno vira subida de neve com grampões.
- **Problema:** o guia diz que o guia local é obrigatório; a ficha não.
- **Nova:**
  - pt: Trekking de dois dias a partir de Imlil, a uma hora e meia de Marrakech, com noite no refúgio. É obrigatório ir com guia local, e há controle de passaporte na trilha. No inverno há neve dura, gelo e avalanche: só com grampões, piolet e experiência.
  - en: Two-day trek from Imlil, an hour and a half from Marrakech, with a night in the hut. A local guide is mandatory, and passports are checked on the trail. In winter there is hard snow, ice and avalanche danger: only with crampons, an ice axe and experience.
  - es: Trekking de dos días desde Imlil, a una hora y media de Marrakech, con noche en el refugio. Es obligatorio ir con guía local, y hay control de pasaportes en el sendero. En invierno hay nieve dura, hielo y aludes: solo con crampones, piolet y experiencia.
  - fr: Trek de deux jours depuis Imlil, à une heure et demie de Marrakech, avec une nuit au refuge. Le guide local est obligatoire, et les passeports sont contrôlés sur le sentier. En hiver, il y a de la neige dure, de la glace et des avalanches : seulement avec crampons, piolet et expérience.
- **Fonte:** imprensa, só busca: allAfrica, 12/08/2025 (postos de controle e guia credenciado), e Médias24, 22/01/2026 (três mortos em avalanche). Não achei texto oficial.

### B2. Monte Fuji
- **Onde:** `v1/mapa-aventura/mapa-cumes-v3.json`, chave `pontos`, item 34 (contando do zero). Campo `fazer`.
- **Atual:** Caminhada de uma noite pela trilha Yoshida, com cabanas no caminho e chegada ao topo para ver o sol nascer. A temporada oficial vai de julho a setembro.
- **Problema:** o guia diz para não subir direto à noite nem fora da temporada; a ficha diz "caminhada de uma noite" e temporada "até setembro".
- **Nova:**
  - pt: Só na temporada, do começo de julho a 10 de setembro: fora dela as trilhas fecham e subir é proibido e perigoso. Na trilha Yoshida, durma numa cabana no caminho e chegue ao topo para ver o sol nascer. Não suba direto, sem dormir.
  - en: Only in season, from early July to September 10: outside it the trails are closed, and climbing is forbidden and dangerous. On the Yoshida Trail, sleep in a hut on the way and reach the top for sunrise. Do not climb straight through without sleeping.
  - es: Solo en temporada, de principios de julio al 10 de septiembre: fuera de ella los senderos cierran, y subir está prohibido y es peligroso. En el sendero Yoshida, duerme en una cabaña del camino y llega a la cima para ver el amanecer. No subas de un tirón, sin dormir.
  - fr: Seulement en saison, de début juillet au 10 septembre : en dehors, les sentiers sont fermés, et l’ascension est interdite et dangereuse. Sur le sentier Yoshida, dormez dans un refuge en chemin et arrivez au sommet pour le lever du soleil. Ne montez pas d’une traite, sans dormir.
- **Fonte:** site oficial da subida, https://www.fujisan-climb.jp/en/ (aberta: fechado, fim em 10/9). Multa e prisão: guia.

### B3. Parque Nacional de Yosemite
- **Onde:** `v1/mapa-aventura/mapa-destaques-v3.json`, chave `lista`, item 15 (contando do zero). Campo `fazer`.
- **Atual:** Escalada em big wall em El Capitan, trilha do Half Dome, Mist Trail, John Muir Trail.
- **Problema:** o guia diz para não tentar o Half Dome fora da época; a ficha oferece as três trilhas sem ressalva.
- **Nova:**
  - pt: Mist Trail e John Muir Trail, com trechos fechados no inverno por gelo. Half Dome só com permissão e com os cabos montados, em geral do fim de maio ao começo de outubro: fora disso, não tente. Escalada em big wall em El Capitan, só para escaladores experientes.
  - en: Mist Trail and John Muir Trail, with sections closed in winter because of ice. Half Dome only with a permit and with the cables up, usually from late May to early October: outside that period, do not try it. Big wall climbing on El Capitan, for experienced climbers only.
  - es: Mist Trail y John Muir Trail, con tramos cerrados en invierno por hielo. Half Dome solo con permiso y con los cables montados, en general de fines de mayo a principios de octubre: fuera de esas fechas, no lo intentes. Escalada en big wall en El Capitan, solo para escaladores expertos.
  - fr: Mist Trail et John Muir Trail, avec des tronçons fermés en hiver à cause de la glace. Half Dome seulement avec un permis et quand les câbles sont en place, en général de fin mai à début octobre : en dehors, n’essayez pas. Escalade en big wall sur El Capitan, réservée aux grimpeurs expérimentés.
- **Fonte:** Serviço de Parques, 13/12/2026, https://www.nps.gov/yose/planyourvisit/conditions.htm (aberta), e 12/11/2026, https://www.nps.gov/yose/planyourvisit/halfdome.htm (aberta).

### B4. Reserva de Caça de Moremi
- **Onde:** `v1/mapa-aventura/mapa-destaques-v3.json`, chave `lista`, item 28 (contando do zero). Campo `fazer`.
- **Atual:** Passeio de mokoro (canoa tradicional) pelos canais, safári de barco e a pé.
- **Problema:** o guia diz que caminhar é proibido dentro de Moremi; a ficha manda fazer safári a pé.
- **Nova:**
  - pt: Safári de carro de dia, com 4x4, e passeio de barco ou mokoro (canoa tradicional) onde a água permite. Safári a pé e à noite não é permitido dentro da reserva: só nas concessões vizinhas, como Khwai, com guia. Confira se as pistas estão abertas depois das cheias.
  - en: Daytime game drives in a 4x4, and boat or mokoro (traditional canoe) trips where the water allows. Walking and night safaris are not allowed inside the reserve: only in neighboring concessions, such as Khwai, with a guide. Check whether the tracks are open after the floods.
  - es: Safari en 4x4 de día, y paseo en barco o en mokoro (canoa tradicional) donde el agua lo permite. El safari a pie y el nocturno no están permitidos dentro de la reserva: solo en las concesiones vecinas, como Khwai, con guía. Comprueba si las pistas están abiertas después de las crecidas.
  - fr: Safari en 4x4 de jour, et sortie en bateau ou en mokoro (pirogue traditionnelle) là où l’eau le permet. Le safari à pied et le safari de nuit ne sont pas autorisés dans la réserve : seulement dans les concessions voisines, comme Khwai, avec un guide. Vérifiez si les pistes sont ouvertes après les crues.
- **Fonte:** operadoras, só busca: https://www.expertafrica.com/area/Moremi_Game_Reserve.htm. O regulamento de Botsuana (FAOLEX bot66252) não foi lido.

### B5. Campo-base do Everest
- **Onde:** `v1/mapa-aventura/mapa-mergulho-trekking-v2.json`, chave `trek`, item 14 (contando do zero). Campo `fazer`.
- **Atual:** Voo até Lukla e caminhada pelas vilas sherpas, com dias de aclimatação em Namche Bazar e Dingboche. Muitos sobem o Kala Patthar para ver o Everest.
- **Problema:** os guias do Nepal avisam da regra; a ficha não.
- **Nova:**
  - pt: Voo até Lukla e caminhada pelas vilas sherpas, com dias de aclimatação em Namche Bazar e Dingboche. Muitos sobem o Kala Patthar para ver o Everest. Estrangeiro que caminha sem grupo precisa contratar guia local licenciado, segundo os Estados Unidos.
  - en: Fly to Lukla and walk through Sherpa villages, with acclimatization days in Namche Bazaar and Dingboche. Many climb Kala Patthar for a view of Everest. Foreigners trekking on their own must hire a licensed local guide, according to the United States.
  - es: Vuelo a Lukla y caminata por las aldeas sherpas, con días de aclimatación en Namche Bazar y Dingboche. Muchos suben al Kala Patthar para ver el Everest. Los extranjeros que caminan por su cuenta deben contratar un guía local licenciado, según Estados Unidos.
  - fr: Vol jusqu’à Lukla et marche à travers les villages sherpas, avec des jours d’acclimatation à Namche Bazar et Dingboche. Beaucoup montent au Kala Patthar pour voir l’Everest. Les étrangers qui marchent sans groupe doivent engager un guide local agréé, selon les États-Unis.
- **Fonte:** Estados Unidos, 04/09/2026, https://travel.state.gov/en/international-travel/travel-advisories/nepal.html (aberta). Não citei o Reino Unido: a segunda leitura de 24/12 anotou que ele fala em "guia ou carregador", e os guias do Nepal ainda o citam junto. O Khumbu contestou a regra em 2023.

### B6. Circuito do Annapurna
- **Onde:** `v1/mapa-aventura/mapa-mergulho-trekking-v2.json`, chave `trek`, item 15 (contando do zero). Campo `fazer`.
- **Atual:** Hospedagem em casas de chá. O ponto crítico é o passo Thorong La, com 5.416 m, cruzado de madrugada.
- **Problema:** os guias do Nepal avisam da regra; a ficha não.
- **Nova:**
  - pt: Hospedagem em casas de chá. O ponto crítico é o passo Thorong La, com 5.416 m, cruzado de madrugada. Estrangeiro que caminha sem grupo precisa contratar guia local licenciado, segundo os Estados Unidos.
  - en: Lodging in teahouses. The crux is Thorong La pass, at 5,416 m, crossed before dawn. Foreigners trekking on their own must hire a licensed local guide, according to the United States.
  - es: Alojamiento en casas de té. El punto crítico es el paso Thorong La, de 5.416 m, que se cruza de madrugada. Los extranjeros que caminan por su cuenta deben contratar un guía local licenciado, según Estados Unidos.
  - fr: Hébergement en lodges. Le point critique est le col de Thorong La, à 5 416 m, franchi avant l’aube. Les étrangers qui marchent sans groupe doivent engager un guide local agréé, selon les États-Unis.
- **Fonte:** Estados Unidos, 04/09/2026, https://travel.state.gov/en/international-travel/travel-advisories/nepal.html (aberta). Não citei o Reino Unido: a segunda leitura de 24/12 anotou que ele fala em "guia ou carregador", e os guias do Nepal ainda o citam junto. O Khumbu contestou a regra em 2023.

### B7. Parque Nacional Sagarmatha
- **Onde:** `v1/mapa-aventura/mapa-destaques-v3.json`, chave `lista`, item 29 (contando do zero). Campo `fazer`.
- **Atual:** Trekking ao Campo Base do Everest, circuito dos Três Passos, lagos de Gokyo, expedição ao Everest.
- **Problema:** os guias do Nepal avisam da regra; a ficha não.
- **Nova:**
  - pt: Trekking ao Campo Base do Everest, circuito dos Três Passos, lagos de Gokyo, expedição ao Everest. Estrangeiro que caminha sem grupo precisa contratar guia local licenciado, segundo os Estados Unidos.
  - en: Everest Base Camp trek, the Three Passes circuit, Gokyo Lakes, Everest expeditions. Foreigners trekking on their own must hire a licensed local guide, according to the United States.
  - es: Trekking al Campo Base del Everest, circuito de los Tres Pasos, lagos de Gokyo, expedición al Everest. Los extranjeros que caminan por su cuenta deben contratar un guía local licenciado, según Estados Unidos.
  - fr: Trek au camp de base de l’Everest, circuit des Trois Cols, lacs de Gokyo, expédition à l’Everest. Les étrangers qui marchent sans groupe doivent engager un guide local agréé, selon les États-Unis.
- **Fonte:** Estados Unidos, 04/09/2026, https://travel.state.gov/en/international-travel/travel-advisories/nepal.html (aberta). Não citei o Reino Unido: a segunda leitura de 24/12 anotou que ele fala em "guia ou carregador", e os guias do Nepal ainda o citam junto. O Khumbu contestou a regra em 2023.

### B8. Manaslu
- **Onde:** `v1/mapa-aventura/mapa-cumes-v3.json`, chave `pontos`, item 14 (contando do zero). Campo `fazer`.
- **Atual:** Expedição de cerca de seis semanas no outono. O circuito do Manaslu, trekking de duas semanas ao redor da montanha, é uma alternativa sem cume.
- **Problema:** o guia `manaslu` diz isso; a ficha oferece o circuito como "alternativa sem cume", sem a regra.
- **Nova:**
  - pt: Expedição de cerca de seis semanas no outono. O circuito do Manaslu, trekking de duas semanas ao redor da montanha, é uma alternativa sem cume. O circuito fica em área restrita: é obrigatório ir com guia licenciado e agência registrada.
  - en: A roughly six-week expedition in autumn. The Manaslu Circuit, a two-week trek around the mountain, is an alternative without a summit. The circuit is in a restricted area: a licensed guide and a registered agency are mandatory.
  - es: Expedición de unas seis semanas en otoño. El circuito del Manaslu, un trekking de dos semanas alrededor de la montaña, es una alternativa sin cumbre. El circuito está en una zona restringida: es obligatorio ir con guía licenciado y agencia registrada.
  - fr: Expédition d’environ six semaines en automne. Le tour du Manaslu, trek de deux semaines autour de la montagne, est une alternative sans sommet. Le circuit se trouve en zone restreinte : un guide agréé et une agence enregistrée sont obligatoires.
- **Fonte:** só o guia da WAS. Não abri fonte oficial.

### B9. Ilha de Guadalupe
- **Onde:** `v1/mapa-aventura/mapa-mergulho-trekking-v2.json`, chave `merg`, item 12 (contando do zero). Campo `fazer` vira texto vazio, `meses` vira lista vazia, e o texto novo entra em `al`.
- **Atual:** Barco-hotel de cerca de cinco dias a partir de Ensenada. Nas gaiolas de superfície não é preciso credencial de mergulho.
- **Problema:** sem guia; a ficha vende um passeio proibido.
- **Nova:**
  - pt: Fechada ao mergulho com tubarões. Desde janeiro de 2023, o México proíbe ver tubarões-brancos nesta reserva, inclusive de gaiola, e não achamos aviso de reabertura. Não pague a quem oferecer a viagem.
  - en: Closed to shark diving. Since January 2023, Mexico has banned white shark viewing in this reserve, including from cages, and we found no notice of reopening. Do not pay anyone who offers the trip.
  - es: Cerrada al buceo con tiburones. Desde enero de 2023, México prohíbe la observación de tiburones blancos en esta reserva, también en jaula, y no encontramos aviso de reapertura. No pagues a quien ofrezca el viaje.
  - fr: Fermée à la plongée avec les requins. Depuis janvier 2023, le Mexique interdit l’observation des requins blancs dans cette réserve, même en cage, et nous n’avons trouvé aucun avis de réouverture. Ne payez personne qui propose ce voyage.
- **Fonte:** imprensa que cita o Diário Oficial mexicano, só busca: https://www.tvazteca.com/aztecanoticias/prohiben-observacion-recreativa-tiburon-blanco-isla-guadalupe-cra e https://mexiconewsdaily.com/news/isla-guadalupe-waters-closed-to-shark-diving/. O ato oficial não foi achado.

### B10. Ursos-polares em Kaktovik
- **Onde:** `v1/mapa-aventura/mapa-fauna-ativ-v3.json`, chave `FA`, item 0 (contando do zero). Campo `fazer`.
- **Atual:** Voo até Fairbanks e depois avião pequeno até Kaktovik. Passeios de barco com guias inupiat licenciados, em setembro e outubro.
- **Problema:** sem guia; a ficha vende um passeio parado.
- **Nova:**
  - pt: Não conte com o passeio de barco: o governo americano suspendeu essas saídas em 2021, e em abril de 2026 a vila ainda negociava a volta, talvez em 2027. Confirme com a vila e com o refúgio antes de comprar. Não ande sozinho nem procure os ursos por conta própria.
  - en: Do not count on the boat tour: the US government halted these trips in 2021, and in April 2026 the village was still negotiating their return, perhaps in 2027. Confirm with the village and the refuge before you buy. Do not walk alone or look for the bears on your own.
  - es: No cuentes con el paseo en barco: el gobierno de EE. UU. suspendió estas salidas en 2021, y en abril de 2026 el pueblo aún negociaba su regreso, quizá en 2027. Confirma con el pueblo y con el refugio antes de comprar. No camines solo ni busques a los osos por tu cuenta.
  - fr: Ne comptez pas sur la sortie en bateau : le gouvernement américain a suspendu ces sorties en 2021, et en avril 2026 le village négociait encore leur retour, peut-être en 2027. Vérifiez auprès du village et du refuge avant d’acheter. Ne marchez pas seul et ne cherchez pas les ours par vous-même.
- **Fonte:** imprensa, só busca: Associated Press, 24/04/2026, https://www.ksat.com/news/national/2026/04/24/a-tiny-arctic-village-in-alaska-is-trying-to-revive-its-polar-bear-tourism-industry/, e Alaska Public Media, 19/03/2026. Não achei a situação depois de abril.

### B11. Navio de Navagio
- **Onde:** `v1/mapa-aventura/mapa-naufragios-v2.json`, chave `NF`, item 14 (contando do zero). Campo `fazer`.
- **Atual:** Vê-se do mirante no alto da falésia e em passeios de barco a partir de Porto Vromi ou da vila de Zakynthos. Depois de deslizamentos de pedra, o desembarque na praia costuma ser proibido.
- **Problema:** sem guia; a ficha oferece o passeio de barco e diz só que o desembarque "costuma ser proibido".
- **Nova:**
  - pt: Veja só do mirante oficial, no alto da falésia, sem passar da cerca. Em 2026 a Grécia proibiu o acesso à praia e às águas em volta até 31 de outubro, por risco de queda de pedras. Não achamos a regra de 2027: pergunte à guarda costeira de Zakynthos antes de pagar por um barco.
  - en: See it only from the official viewpoint at the top of the cliff, and stay behind the fence. In 2026 Greece banned access to the beach and the waters around it until October 31, because of falling rock. We have not found the rule for 2027: ask the Zakynthos coast guard before you pay for a boat.
  - es: Míralo solo desde el mirador oficial, en lo alto del acantilado, sin pasar la valla. En 2026 Grecia prohibió el acceso a la playa y a las aguas de alrededor hasta el 31 de octubre, por riesgo de caída de rocas. No encontramos la regla de 2027: pregunta a la guardia costera de Zakynthos antes de pagar un barco.
  - fr: Regardez-le seulement depuis le belvédère officiel, en haut de la falaise, sans franchir la clôture. En 2026, la Grèce a interdit l’accès à la plage et aux eaux autour jusqu’au 31 octobre, à cause des chutes de pierres. Nous n’avons pas trouvé la règle de 2027 : demandez aux garde-côtes de Zakynthos avant de payer un bateau.
- **Fonte:** imprensa que cita a decisão ministerial, só busca: https://www.tovima.com/2026/06/02/society/zakynthos-navagio-beach-access-curbs-extended-through-2026/. As fontes divergem sobre barcos a cerca de 50 m.

### B12. Bisões de Białowieża
- **Onde:** `v1/mapa-aventura/mapa-fauna-ativ-v3.json`, chave `FA`, item 33 (contando do zero). Campo `fazer`.
- **Atual:** Saídas com guia de madrugada a partir de Białowieża. A zona estrita do parque só se visita com guia.
- **Problema:** o guia avisa da zona proibida; a ficha dá "Polônia e Belarus" como lugar e não avisa. Pensar em deixar só "Polônia" no campo `pais`.
- **Nova:**
  - pt: Saídas com guia de madrugada a partir de Białowieża. A zona estrita do parque só se visita com guia. Fique só no lado polonês e fora da faixa fechada junto à fronteira com Belarus, proibida até 27 de fevereiro de 2027 e sempre prorrogada.
  - en: Guided outings at dawn from Białowieża. The park's strict reserve can only be visited with a guide. Stay on the Polish side and out of the closed strip along the Belarus border, off limits until February 27, 2027 and repeatedly extended.
  - es: Salidas con guía de madrugada desde Białowieża. La zona estricta del parque solo se visita con guía. Quédate en el lado polaco y fuera de la franja cerrada junto a la frontera con Bielorrusia, prohibida hasta el 27 de febrero de 2027 y siempre prorrogada.
  - fr: Sorties guidées à l’aube depuis Białowieża. La zone strictement protégée du parc ne se visite qu’avec un guide. Restez du côté polonais et hors de la bande fermée le long de la frontière biélorusse, interdite jusqu’au 27 février 2027 et sans cesse prolongée.
- **Fonte:** Ministério do Interior polonês, citado em https://www.prawo.pl/biznes/strefa-buforowa-przy-granicy-z-bialorusia,527405.html e RMF24, 28/11/2026 (busca). O guia ainda cita a prorrogação de junho: pode atualizar.

### B13. Parque Nacional Vatnajökull
- **Onde:** `v1/mapa-aventura/mapa-destaques-v3.json`, chave `lista`, item 20 (contando do zero). Campo `fazer`.
- **Atual:** Caminhada sobre o glaciar, cavernas de gelo no inverno, subida ao Hvannadalshnúkur, trilhas de Skaftafell.
- **Problema:** o guia manda não ir à Svínafellsjökull e só andar no gelo com guia; a ficha oferece o glaciar sem dizer.
- **Nova:**
  - pt: Caminhada sobre o glaciar e cavernas de gelo, só com guia de geleira; subida ao Hvannadalshnúkur, com guia; trilhas de Skaftafell. Não vá à geleira Svínafellsjökull: desde 16 de dezembro de 2026 a Defesa Civil pede que ninguém entre, por risco de um grande deslizamento.
  - en: Glacier walks and ice caves, only with a glacier guide; the climb of Hvannadalshnúkur, with a guide; Skaftafell trails. Do not go to the Svínafellsjökull glacier: since December 16, 2026 Civil Protection has asked everyone to stay off it, because of the risk of a large landslide.
  - es: Caminata sobre el glaciar y cuevas de hielo, solo con guía de glaciar; subida al Hvannadalshnúkur, con guía; senderos de Skaftafell. No vayas al glaciar Svínafellsjökull: desde el 16 de diciembre de 2026 Protección Civil pide que nadie entre, por riesgo de un gran deslizamiento.
  - fr: Marche sur le glacier et grottes de glace, seulement avec un guide de glacier ; ascension du Hvannadalshnúkur, avec un guide ; sentiers de Skaftafell. N’allez pas sur le glacier Svínafellsjökull : depuis le 16 décembre 2026, la Protection civile demande à tous de ne pas s’y rendre, à cause du risque d’un grand glissement de terrain.
- **Fonte:** Defesa Civil islandesa citada em https://www.thecooldown.com/outdoors/svinafellsjokull-glacier-rockslide-warning-unstable-hillside/ (busca). Página oficial de dezembro não aberta.

## C. Vi e não propus frase
- **Aviso de país que a ficha não repete, sem o lugar estar desaconselhado:** Masai Mara (Quênia, EUA nível 3), Gorilas no Parque dos Vulcões (Ruanda, EUA nível 3; o parque fica fora da faixa de 10 km), Wadi Rum e Jordan Trail (Jordânia, EUA nível 3; o Reino Unido só desaconselha 3 km da Síria). O Jordan Trail começa em Um Qais, perto da fronteira: não sei a distância exata, vale conferir.
- **Ciudad Perdida:** a ficha diz que fecha "todo mês de setembro"; o guia diz que o mês muda (setembro em 2024, outubro em 2025).
- **Fernando de Noronha (destaques):** a ficha fala de "surfe no inverno"; o guia diz dezembro a março. Também não cita os trechos fechados da Baía do Sancho.
- **SS Maheno (K'gari):** a ficha não contradiz o guia, mas não avisa de maré nem do mar perigoso. O embarque em Inskip tem alerta de erosão grave até 30/1/2027: https://parks.qld.gov.au/park-alerts/26370 (busca).
- **Cotopaxi:** o guia exige guia certificado para o cume; a ficha não diz. **Dedo de Deus e Kilimanjaro:** nada que contradiga.
- **Guia `tubbataha-reefs-natural-park`:** diz que os EUA põem o mar de Sulu no nível 4; a página de hoje fala em "southern Sulu Sea".
- **Fichas dos parques** (`v1/fichas/*.json`, 238 países e territórios): listam atrações, não ensinam a fazer. Não comparei. Vale ver se os parques de países em nível 4 mostram algum aviso.

---

# 3. Releituras de 27/12

**El Salvador: a 58ª prorrogação saiu.** A Assembleia aprovou mais 30 dias, de 27/12/2026 a 25/1/2027, com 57 votos a favor e um contra: https://www.eldiariodehoy.com/noticias/nacionales/congreso-aprueba-prorroga-regimen-de-excepcion/104849/2026/ (busca; imprensa). A frase do guia `santa-ana-volcano` continua certa e não vence. **No dia 27:** só confirmar que nada foi revogado e reler Canadá e Reino Unido. Próxima data: 25/1/2027.

**Sequoia: sem notícia da tempestade de 24 a 26/12.** A página de estradas do parque é de 20/12/2026 e mostra a Generals Highway aberta, com correntes exigidas com frequência, sem aviso de tempestade: https://www.nps.gov/seki/planyourvisit/road-conditions.htm (aberta, cópia de 25/12). A página de condições respondeu com erro. Cuidado com dois resultados que enganam: o comunicado "Winter storm expected ... during holiday week" é de dezembro de 2025, e a notícia de trecho fechado entre Wuksachi e Montecito é de 19/11/2026. **No dia 27:** reler estradas e condições e ver se o trecho entre Wuksachi e Montecito fechou. A frase do guia serve nos dois casos.

---

# 4. O que não foi conferido
- A tela: ninguém viu estas fichas no mapa.
- Se o site público já mostra os textos dos itens 4 a 13.
- Fonte oficial de Toubkal, Moremi, Guadalupe, Kaktovik, Navagio, Białowieża, Vatnajökull, Cenotes e Manaslu: só imprensa, operadoras, certificadoras ou o próprio guia. Pela regra da casa, conferir antes de gravar ou dizer a dúvida.
- Aviso americano de Israel: a página nova não abriu.
- Itamaraty: não tentei; em 24/12 recusou leitura automática.
- 35 das 50 cavernas têm página própria (campo `pag`) cujo texto não está na fila: li a ficha, não comparei com a página.
- Textos dos guias sem versão na fila: Chimborazo, Grytviken e outros 10.

---

# Releitura feita em 27/12/2026, ~1h10
- **El Salvador: nada muda.** A própria Assembleia confirma a 58ª prorrogação, de 27/12/2026 a 25/1/2027 (https://www.asamblea.gob.sv/node/14253, em busca). Canadá: grau alto de cautela, estado de exceção segue (página de 17/12). Reino Unido: segue (5/11). As duas são cópias guardadas de 26/12. Próxima data: 25/1/2027.
- **Sequoia: a frase já está no passado ("havia aviso de 24 a 26") e serve.** A página de condições do parque deu erro 503 de novo: NÃO se sabe se o trecho Wuksachi–Montecito fechou. Reler em 30/12.
