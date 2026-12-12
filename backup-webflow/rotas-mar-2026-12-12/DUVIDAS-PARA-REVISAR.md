# Rotas: dúvidas para revisar uma a uma com o Alberto
Aberto em 12/12/2026, 16h30 (Brasília). Nada daqui foi mudado ainda: cada item espera a decisão do Alberto.
Arquivo de traçados: v1/mapa-rotas.json (id da rota entre parênteses). Os dois mapas (geográfico e cronológico) usam o mesmo traçado.

## 1. Bellingshausen e Lazarev, 1819–1821 (bellingshausen / x-bellingshausen)
- Começo e fim: o traçado começa e termina no Rio de Janeiro ("Rio de Janeiro, ida e volta"). Historicamente a expedição saiu de Kronstadt em julho de 1819, passou por Copenhague e Portsmouth, chegou ao Rio em novembro de 1819, e voltou a Kronstadt em julho/agosto de 1821, de novo pelo Rio (e por Lisboa). O Rio foi escala na ida e na volta, não o ponto de partida.
  - Proposta: acrescentar o trecho Kronstadt → Copenhague → Portsmouth → Rio e a volta Rio → Lisboa → Kronstadt (ou deixar como "a parte antártica da viagem" e dizer isso no texto).
- Interrupções perto da Austrália e da Nova Zelândia: o traçado tem 3 partes que não se ligam em Sydney.
  - A 2ª parte (cruzeiro de inverno pelo Pacífico) começa no mar perto da Nova Zelândia (165° L, 36° S) e não em Sydney: falta o trecho Sydney → Nova Zelândia.
  - A 3ª parte (segunda temporada) começa ao sul da Tasmânia (156° L, 45° S) e não em Sydney: falta Sydney → ilha Macquarie.
  - Proposta: ligar as duas partes a Sydney pelo mar (Port Jackson: saída em 20/05/1820 para o inverno; volta em setembro de 1820; saída para o sul em 12/11/1820).
- Fontes: Te Ara (Dictionary of New Zealand Biography), Australian Dictionary of Biography, Polar Record (Cambridge), Wikipedia "First Russian Antarctic Expedition".

## 2. Belov 2025 (belov-2025)
- O texto diz "partiu de Murmansk" (22/6), o traçado começa e termina em Salvador. Pendente desde antes: partiu ou chegou a Murmansk em 22/6?
- Outras perguntas antigas: Belov 2014 (a tripulação era de jovens?) e a grafia Kotic ou Kotik.

## 3. Cook
- 2ª viagem (pa-james-cook-0-1): começa na Cidade do Cabo e termina na Geórgia do Sul; a viagem foi de Plymouth (1772) a Spithead (1775).
- 3ª viagem (pa-james-cook-0-2): começa na Tasmânia; a viagem saiu de Plymouth (1776).

## 4. Colombo
- 2ª viagem: as paradas dizem "Palos", mas saiu de Cádiz (1493).
- 3ª viagem: saiu de Sanlúcar de Barrameda (1498), não de Palos.
- "Jamaica: náufrago" é da 4ª viagem (1503–1504) e aparece numa viagem anterior.

## 5. Partidas e chegadas que não batem com o traçado
- pa-william-beebe-0-0: o texto fala da volta a Nova York, o traçado termina em Galápagos.
- hall-polaris: a parada diz New London; texto e traçado partem de Nova York.
- scott: a parada final é o "Polo Sul" (rever como mostrar ida e volta e o fim trágico na volta).
- Também conferir: pa-abel-tasman-0-0, pa-george-vancouver-0-0 / 0-1 / 0-3, pa-joseph-banks-0-2 / 0-3, pa-juan-rodriguez-cabrillo-0-0.

## 6. Rotas marcadas como marítimas (RM) que são por terra ou por rio
Livingstone 0-0 / 0-2 / 0-3, Ella Maillart 0-2, Jane Goodall, Hillary e Tenzing, Marco Polo 0-1, Fawcett 0-0, Villas-Bôas 0-1, Orellana 0-0, Gertrude Bell 0-1, Coudreau 0-5, Cousteau (Amazonas). Proposta: mudar a categoria para RT (terra) ou rio, conforme o caso.

## 7. Trechos mantidos de propósito (conferir)
- Istmo do Panamá por trem (muir-1868, mpt1).
- Suez–Nilo na Rota das Especiarias.
- Rios: São Lourenço (cartier), Hudson e Delaware (gabb), Gâmbia (Infante D. Henrique).
- Fiordes da Noruega (hudson-1609, Leif 0-2).

## 8. Camadas (da auditoria, para olhar depois)
- Duplicados (nada apagado): Capitulações de Santa Fé (n214/n240); 15 pares Radar × Linha do tempo (ex.: Everest 1953 r42/n300; Krakatoa r86/n481); rotas sobrepostas (Norge/Italia/n265; Kon-Tiki duas vezes; trechos de Magalhães e Elcano). Lista completa: backup-webflow/camadas-2026-12-12/LEIA.md.
- Decisões de Tragédias a confirmar: mortes individuais sem marca (Mermoz, desaparecimento de Amundsen, Mertz); perdas ambientais graduais em Natureza (dodô, pombo-passageiro, corais); eventos sem vítimas sem marca (Apollo 13, Hunga Tonga, Mary Celeste).
- Ciência: x-humboldt poderia ganhar também Ciência; Machu Picchu ficou em Terras.

## Como revisar
Para cada rota: ponto de partida, itinerário (escalas na ordem certa, por mar quando é navio) e ponto de chegada, conferidos em fonte. Correção no mapa-rotas.json com cópia antes, LEIA com "como desfazer", e regenerar o globo (ferramentas/globo_tempo.py) com DV novo.
