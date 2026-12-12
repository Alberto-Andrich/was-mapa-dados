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

## Atualização da revisão rota a rota (12/12/2026, noite)
Já resolvidos (detalhes em REVISAO-ROTA-A-ROTA.md):
- 1. Bellingshausen: refeita, de Kronstadt a Kronstadt.
- 4. Colombo: as paradas da 2ª e da 3ª viagem estavam copiadas da 1ª; agora começam em Cádiz (1493) e em Sanlúcar (1498), e Jamaica (1494) é uma escala.
- 5 (em parte): Tasman 0-0, Vancouver 0-0 / 0-1 / 0-3 e Banks 0-2 / 0-3 tiveram as paradas de partida e chegada acertadas.

Continuam pendentes: 2 (Belov 2025), 3 (Cook, 2ª e 3ª viagens), Beebe 0-0, Polaris (New London), Scott, e os itens 6 e 7.

Novos:
- **pa-costa-rica-0-7** (Camino de Costa Rica): o texto diz de Barra de Pacuare a Quepos; o traçado vai de perto de Tortuguero só até Cartago. Precisa de traçado novo (fonte: site oficial do Camino de Costa Rica).
- **lc-lewis** e **lc-clark**: o texto é o resumo geral da expedição, não o do trecho de volta de cada um.
- **pa-joseph-banks-0-1**: a chegada "Kew" fica a 87 km do fim do traçado (The Downs/Deal). Mover o marcador ou deixar?
- **humboldt**: a parada Washington fica a 123 km do traçado.
- **frobisher-1578**: o traçado começa no estreito de Hudson; a viagem saiu de Harwich.

## Segunda passada com fontes web (lotes 4 e 5)
Resolvidos com fonte (detalhes e URLs em REVISAO-ROTA-A-ROTA.md):
- 2. Belov 2025: o Fraternidade saiu de Salvador em 12/4/2025, estava em Murmansk em 24/6 e partiu de lá em 15/7/2025 (Sociedade Geográfica Russa, MMBI). Texto e parada corrigidos.
- hall-polaris: o Polaris saiu do Brooklyn em 29/6/1871, parou em New London e partiu de lá em 3/7. A parada em New London está certa; nada mudado.

Novos:
- **rotapolar** (Pandiani e Bely, 2022): o ExplorersWeb diz que a dupla parou em Arctic Bay, a menos de 400 km de Pond Inlet (o fim da Passagem Noroeste), e percorreu cerca de 2.500 km. O texto diz "atravessaram a Passagem Noroeste" e "cerca de 3.100 km". O relato do próprio Pandiani (revista Unquiet) dá a partida em 20/7; o texto diz 19/7. Decidir a forma de dizer (ex.: "até Arctic Bay, na saída da Passagem").
- **frobisher-1576**: a parada final é a ilha Kodlunarn ("minas de 1577–1578"); na 1ª viagem Frobisher não minerou ali e voltou a Londres em out. 1576. Talvez terminar na baía de Frobisher, ou acrescentar a volta.
- **Kotik / Kotic**: as fontes (Latitude 38, 2003; Yachting Monthly) escrevem "Kotic" para o barco de Oleg Bely.

## Segunda passada web (lote 6)
- **Paradas "da vida" fora do traçado da viagem.** Algumas rotas pa-* têm paradas biográficas que não ficam no caminho daquela viagem:
  - pa-alberto-santos-dumont-0-1: o voo do Prêmio Deutsch tem também Saint-Cyr (Demoiselle, 1909), Bagatelle (14-bis, 1906) e Paris.
  - pa-candido-rondon-0-0: Mimoso (nascimento, 1865), cerca de 80 km ao sul de Cuiabá.
  - No lote 4, tirei a parada "Basileia, nascimento 1884" do voo de Piccard de 1932, porque ficava longe do traçado. Ela pode voltar a partir de `revisao-lote4-antes/`.
  - Decidir uma regra para todas: (a) manter as paradas biográficas, (b) tirar, ou (c) passar para um tipo de marcador diferente.
- Mais paradas biográficas fora do traçado: pa-gertrude-bell-0-0 tem Jerusalém (1899–1900) e Babilônia (1909) na viagem Damasco–Ha’il–Bagdá de 1913–1914.
- **pa-knud-rasmussen-0-1**: a parada de Nome diz "cerca de 18 mil km em 16 meses, desde a baía de Hudson". Kenn Harper (Nunatsiaq News) dá cerca de 6.000 km de trenó desde a ilha Danish em 15 meses. Os "18.000" aparecem como milhas do total da 5ª expedição Thule. Precisa de fonte para decidir o número.

## Segunda passada web (lote 8)
- Mais paradas biográficas: em pa-joseph-banks-0-1 (volta do Endeavour, 1771), a última parada é "Kew 1773–1820". O navio chegou às Downs (Deal) em julho de 1771.
- Nas rotas pa-james-cook-0-1 e 0-2 há paradas de outras viagens, por exemplo "Taiti: trânsito de Vênus, 1769" na 2ª e na 3ª viagem. Isso se soma à dúvida antiga sobre o ponto de partida (Plymouth).
