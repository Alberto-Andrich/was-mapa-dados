# Releitura de avisos, 25/12/2026 à noite

**Nada foi gravado, nenhuma fila foi criada e `v1` não mudou.** Falta segunda leitura. Trocas prontas nas 4 línguas em `releitura-2026-12-25-noite.json`.
"Abri" = li pela ferramenta, que muitas vezes entrega cópia guardada (data entre colchetes). "Busca" = só o trecho do resultado.

| Item | Veredito | Reler | Por quê |
|---|---|---|---|
| Radar: himalaya-trekking-disasters-2026 | **MUDAR JÁ** | 2/1/2027 | Número de mortos velho, início da trilha de Langtang mudou, Tsum reabriu, falta o "não viaje" dos EUA |
| hunza-valley | **MUDAR JÁ** (acréscimo) | 30/12 | Não fala de neve, deslizamento e avalanche na estrada dentro de Hunza |
| kgari | CERTO até 29/12; trocar em **30/12** | 30/12 | O alerta das marés vai de 23 a 29/12 |
| mount-fuji, kyoto-nara, kumano-kodo | CERTO, já aplicado | sem data | O alerta acabou |
| santa-ana-volcano | CERTO, já aplicado | 25/1/2027 | A 58ª prorrogação saiu; a frase não tem data |
| sequoia-kings-canyon | CERTO, já aplicado | sem data | A frase não vence; há neve nestes dias |
| kilauea | CERTO | 31/12, de manhã | Episódio 59 previsto entre 26/12 e 2/1 |
| saqqara e saqqara-khaemwaset | CERTO | 30/12 | Poço ainda fechado, sem data |
| mount-bromo (Semeru) | CERTO | 30/12 e 2/1 | Fontes divergem sobre a reabertura |
| piton-de-la-fournaise | CERTO, com ressalva | 30/12 | Nenhum boletim de dezembro achado |

## O que já estava aplicado (não refazer)
- `avisos-abertura-2-dia26` (Japão): backup das 13h30 UTC de 25/12; `PENDENTES-ALBERTO.md` registra a publicação.
- `avisos-abertura-1` (El Salvador, Sequoia, Semeru): backup das 23h03; registrado como salvo e conferido.
- `avisos-gilgit-2026-12-25` (Hunza): aviso do Canadá, já aplicado.
- Himalaia: nenhuma fila mexeu no corpo. A base é `backup-webflow/trafego-corpos-otimiza-2026-12-22-0144`, anterior à troca de endereço das imagens. O texto deve ser igual, mas não li o CMS: rodar em `teste` antes.

## Fontes e achados

### Himalaia
- **Mortos:** o governo declarou mortos os 3.915 desaparecidos, 623 deles estrangeiros. Annapurna Express, 2/12/2026, https://theannapurnaexpress.com/story/69266/ (abri). O total varia: 5.366, 5.372 ou 5.379 (busca e título). Por isso, "mais de 5.300".
- **Início da trilha:** Dhunche ou Thulo Syabru. Access Nepal Tour, 15/12/2026, https://accessnepaltour.com/langtang-trek-after-flood (abri; agência, não órgão oficial).
- **Ponte de Syabrubesi:** em obras, com promessa de sete dias. Departamento de Estradas, no Ratopati, 24/12/2026, https://english.ratopati.com/story/92024/preparations-to-open-remaining-tracks-of-syafrubesi-rasuwagadhi-road-section-within-seven-days (abri). É o motivo de reler em 2/1.
- **Tsum:** reaberto em 25/10. https://manaslucircuittreks.com/tsum-valley-trekking-route-reopens/ (abri; agência que cita a associação TAAN). Não achei o comunicado da TAAN.
- **EUA:** nível 2; "não viaje" a Rasuwagadhi, Timure e Syafrubesi e à fronteira. 4/9/2026, https://travel.state.gov/en/international-travel/travel-advisories/nepal.html (abri [24/12]).
- **Canadá:** retirou o alerta do rio Trishuli em 7/12/2026 e exige guia licenciado. https://travel.gc.ca/destinations/nepal (abri [25/12]).
- **Reino Unido:** guia **ou carregador** local para estrangeiro independente em parques. https://www.gov.uk/foreign-travel-advice/nepal/safety-and-security (abri [25/12]). A segunda leitura deve decidir se cita o carregador. No Everest a regra é disputada: ver `ferramentas/radar-2026-12-25/SEGUNDA-LEITURA.md`.
- Em francês, o texto mandava o leitor ao Itamaraty: corrigido na troca. "Betrabati" passou a "Betrawati", grafia usada pelo Kathmandu Post.
- Em inglês e espanhol, o corpo guardado não tem o selo com tendência e data, que existe em português e francês. Não mexi.
- **Depois de gravar:** `atu` em `v1/radar/radar-dados.json` (hoje 2026-12-05) só muda em versão nova. Os 15 mortos do Himlung Himal batem com a Reuters de 1/10. Não reconferi lagos glaciais, turistas nem glaciares.

### Hunza
- Neve de 24 a 27/12, com risco de deslizamento e avalanche; turistas devem evitar viagem desnecessária. Serviço de meteorologia, no Dawn, 23/12/2026, https://www.dawn.com/news/2053228/rain-snowfall-predicted-in-countrys-upper-parts-from-dec-25-to-27 (abri).
- Estrada fechada em Hassanabad, em Hunza: Dawn, dezembro de 2026, https://www.dawn.com/news/2050484/landslides-block-karakoram-highway-amid-rain-snow (busca). Alto Hunza e Gojal afetados: The Nation, 22/12/2026, https://www.nation.com.pk/22-Dec-2026/heavy-snowfall-disrupts-life-gb-severe-cold-grips-upper-parts (abri).
- O bloqueio de Kohistan de 20/12 foi limpo dias depois (Dawn, 22/12, abri). O guia diz só que fechou, e continua certo. Não achei notícia do dia 25.

### Japão
- O período de atenção especial acabou em 25/12 às 22h do Japão (10h de Brasília). Governo de Hokkaido, 25/12/2026, https://www.pref.hokkaido.lg.jp/sm/ktk/136101.html (abri). Um grande tremor continua possível, e o guia já diz isso.
- O Reino Unido ainda mostrava o aviso de 19/12, https://www.gov.uk/foreign-travel-advice/japan (abri [25/12]). Não desaconselha nenhuma área.

### El Salvador
- 58ª prorrogação: de 27/12/2026 a 25/1/2027. El Diario de Hoy, 23/12/2026, https://www.eldiariodehoy.com/noticias/nacionales/congreso-aprueba-prorroga-regimen-de-excepcion/104849/2026/ (abri; imprensa, não o Diário Oficial).

### Sequoia e Kings Canyon
- Estradas: página de 20/12, https://www.nps.gov/seki/planyourvisit/road-conditions.htm (abri [25/12]). Generals Highway aberta; pode fechar com neve.
- Aviso de neve para os dois parques emitido em 25/12 pelo serviço de meteorologia em Hanford (busca, em sites que o copiam). As cópias divergem no fim: noite de 25 ou de 26/12. O guia já manda ver a previsão e não dirigir na tempestade.

### Kilauea
- Pausa, nível amarelo; episódio 59 provável entre 26/12 e 2/1. USGS, 24/12/2026, https://www.usgs.gov/volcanoes/kilauea/volcano-updates (abri [25/12]). Se a lava voltar, trocar "em 23 de dezembro o vulcão estava em pausa".

### Saqqara
- Poço sem data de abertura: AP, 21 e 22/12/2026 (busca). Reino Unido, 4/12, em vigor em 25/12, https://www.gov.uk/foreign-travel-advice/egypt (abri): Gizé a nordeste de Bahariya fica fora do aviso. EUA, Canadá e França: não reabri.
- Em 1º/1 vence a frase do visto na chegada a 30 dólares. O guia já traz o preço novo.

### Semeru
- Nível III, 5 km, 13 km e 500 m da margem: Smithsonian, 17 a 23/12/2026, https://volcano.si.edu/reports_weekly.cfm (abri [25/12]). Nuvem quente de 21/12: defesa civil, no detik (busca).
- A trilha fecha em 31/12 "até novo anúncio", diz o chefe do parque: Beritasatu, 5/12/2026, https://www.beritasatu.com/jatim/3046209/pendakian-gunung-semeru-kembali-ditutup-mulai-31-desember-2026 (busca). O iNews de 23/12 fala em fechamento só de 31/12 a 1º/1, sem citar o parque (abri). Fica a versão do parque, que é a mais segura.

### Piton de la Fournaise
- Último aviso achado: 26/10/2026, https://fournaise.info/actus/ (abri; não oficial). O boletim de dezembro do observatório não abriu. O guia diz a data e manda conferir.

### K'gari
- Marés de 23 a 29/12, alerta renovado em 24/12; dingos até 31/1; Indian Head até 17/11/2027; Wanggoolba até 26/1; zona 9 até 29/1. Parques de Queensland, https://parks.qld.gov.au/park-alerts?listby=date (abri; li só parte da página). Tudo bate com o guia.
- Great Walk: trecho sul fechado, 18/12/2026, https://parks.qld.gov.au/park-alerts/27352 (abri). O relatório de condições recusou leitura automática; não contornei.

## Fora da tarefa, para não perder
- **Merapi (Borobudur):** 14 nuvens quentes de 19 a 21/12, até 2,5 km; segue no nível III, e o observatório pode rever o nível (busca e Smithsonian). Reler em 30/12.
- **Guia do Manaslu:** não conferi se fala das pontes provisórias depois da enchente de 11/10.

# Trocas

## himalaya-trekking-disasters-2026 (pt), já
- Antes: `ao menos 1.455, com mais de 5 mil desaparecidos (5/10)`
  - Depois: `mais de 5.300, contando os desaparecidos que o governo declarou mortos em dezembro`
- Antes: `Langtang, Kyanjin e Gosaikunda reabertos (TAAN, 21/10)`
  - Depois: `Langtang, Kyanjin e Gosaikunda reabertos, com início por Dhunche ou Thulo Syabru`
- Antes: `houve ao menos 1.455 mortos e 5.285 desaparecidos.`
  - Depois: `houve ao menos 1.455 mortos e 5.285 desaparecidos. No começo de dezembro, o governo declarou mortas as 3.915 pessoas que continuavam desaparecidas, 623 delas estrangeiras. O total passou de 5.300.`
- Antes: `O Reino Unido e os Estados Unidos publicaram alertas com áreas a evitar.`
  - Depois: `O Reino Unido e os Estados Unidos publicaram alertas com áreas a evitar. Em 24 de dezembro, os Estados Unidos ainda diziam para não viajar à área de Rasuwagadhi, Timure e Syabrubesi, no distrito de Rasuwa, nem à passagem de fronteira com o Tibete. O Canadá retirou o alerta para o corredor do rio Trishuli em 7 de dezembro.`
- Antes: `com acesso por uma ponte Bailey em Betrabati,`
  - Depois: `com acesso por uma ponte Bailey em Betrawati,`
- Antes: `Na época, o vale de Tsum continuava fechado pela queda de uma ponte.`
  - Depois: `O vale de Tsum reabriu em 25 de outubro, segundo agências locais, com quatro pontes provisórias de madeira. Para Langtang, o começo mudou: agora se sai de Dhunche ou de Thulo Syabru, e não de Syabrubesi, onde a ponte para carros ainda estava em obras em 24 de dezembro.`
- Antes: `Deixe dias livres no fim da viagem:`
  - Depois: `Contrate um guia local licenciado: o Canadá e o Reino Unido informam que o estrangeiro não pode caminhar sozinho nos parques nacionais, como o de Langtang.</li><li class="ds-li">Deixe dias livres no fim da viagem:`
- Antes: `Fatos conferidos em 5 de dezembro de 2026.`
  - Depois: `Fatos conferidos em 5 de dezembro de 2026; mortos, trilhas e avisos de viagem, em 25 de dezembro.`
- Antes: `Atualizado em 5 de dezembro de 2026`
  - Depois: `Atualizado em 25 de dezembro de 2026`
- Antes: `<p class="dw-small"><a href="https://english.onlinekhabar.com/langtang-and-manaslu-trekking-routes-reopen-taan-issues-safety-advisory.html"`
  - Depois: `<p class="dw-small"><a href="https://theannapurnaexpress.com/story/69266/" class="dw-link" target="_blank" rel="noopener">Annapurna Express, 2/12/2026: 3.915 desaparecidos declarados mortos</a></p><p class="dw-small"><a href="https://english.ratopati.com/story/92024/preparations-to-open-remaining-tracks-of-syafrubesi-rasuwagadhi-road-section-within-seven-days" class="dw-link" target="_blank" rel="noopener">Ratopati, 24/12/2026: a ponte de Syabrubesi em obras</a></p><p class="dw-small"><a href="https://travel.state.gov/en/international-travel/travel-advisories/nepal.html" class="dw-link" target="_blank" rel="noopener">Departamento de Estado dos EUA: aviso do Nepal (4/9/2026), consultado em 25/12/2026</a></p><p class="dw-small"><a href="https://travel.gc.ca/destinations/nepal" class="dw-link" target="_blank" rel="noopener">Governo do Canadá: avisos para o Nepal (7/12/2026), consultado em 25/12/2026</a></p><p class="dw-small"><a href="https://www.gov.uk/foreign-travel-advice/nepal/safety-and-security" class="dw-link" target="_blank" rel="noopener">Governo do Reino Unido: segurança no Nepal, consultado em 25/12/2026</a></p><p class="dw-small"><a href="https://accessnepaltour.com/langtang-trek-after-flood" class="dw-link" target="_blank" rel="noopener">Access Nepal Tour, 15/12/2026: o novo começo da trilha de Langtang</a></p><p class="dw-small"><a href="https://manaslucircuittreks.com/tsum-valley-trekking-route-reopens/" class="dw-link" target="_blank" rel="noopener">Manaslu Circuit Treks: a reabertura do vale de Tsum</a></p><p class="dw-small"><a href="https://english.onlinekhabar.com/langtang-and-manaslu-trekking-routes-reopen-taan-issues-safety-advisory.html"`

## himalaya-trekking-disasters-2026 (en), já
- Antes: `at least 1,455, with more than 5,000 missing (5 Oct)`
  - Depois: `more than 5,300, counting the missing people the government declared dead in December`
- Antes: `Langtang, Kyanjin and Gosaikunda reopened (TAAN, 21 Oct)`
  - Depois: `Langtang, Kyanjin and Gosaikunda reopened, starting from Dhunche or Thulo Syabru`
- Antes: `at least 1,455 people died and 5,285 were missing.`
  - Depois: `at least 1,455 people died and 5,285 were missing. In early December, the government declared dead the 3,915 people who were still missing, 623 of them foreigners. The total rose above 5,300.`
- Antes: `The UK and the US issued advisories with areas to avoid.`
  - Depois: `The UK and the US issued advisories with areas to avoid. On 24 December, the US still said not to travel to the Rasuwagadhi, Timure and Syabrubesi area of Rasuwa district, or to the border crossing with Tibet. Canada lifted its advisory for the Trishuli River corridor on 7 December.`
- Antes: `with access over a Bailey bridge at Betrabati,`
  - Depois: `with access over a Bailey bridge at Betrawati,`
- Antes: `At the time, the Tsum valley remained closed after a bridge collapsed.`
  - Depois: `The Tsum valley reopened on 25 October, according to local agencies, with four temporary wooden bridges. For Langtang, the starting point has changed: you now set out from Dhunche or Thulo Syabru, not from Syabrubesi, where the road bridge was still under construction on 24 December.`
- Antes: `Leave spare days at the end of the trip:`
  - Depois: `Hire a licensed local guide: Canada and the UK say foreigners may not trek alone in national parks such as Langtang.</li><li class="ds-li">Leave spare days at the end of the trip:`
- Antes: `Facts checked on 5 December 2026.`
  - Depois: `Facts checked on 5 December 2026; deaths, trails and travel advice checked on 25 December.`
- Antes: `<p class="dw-small"><a href="https://english.onlinekhabar.com/langtang-and-manaslu-trekking-routes-reopen-taan-issues-safety-advisory.html"`
  - Depois: `<p class="dw-small"><a href="https://theannapurnaexpress.com/story/69266/" class="dw-link" target="_blank" rel="noopener">The Annapurna Express, 2 Dec 2026: 3,915 missing people declared dead</a></p><p class="dw-small"><a href="https://english.ratopati.com/story/92024/preparations-to-open-remaining-tracks-of-syafrubesi-rasuwagadhi-road-section-within-seven-days" class="dw-link" target="_blank" rel="noopener">Ratopati, 24 Dec 2026: Syabrubesi bridge under construction</a></p><p class="dw-small"><a href="https://travel.state.gov/en/international-travel/travel-advisories/nepal.html" class="dw-link" target="_blank" rel="noopener">US Department of State: Nepal advisory (4 Sep 2026), checked on 25 Dec 2026</a></p><p class="dw-small"><a href="https://travel.gc.ca/destinations/nepal" class="dw-link" target="_blank" rel="noopener">Government of Canada: Nepal travel advice (7 Dec 2026), checked on 25 Dec 2026</a></p><p class="dw-small"><a href="https://www.gov.uk/foreign-travel-advice/nepal/safety-and-security" class="dw-link" target="_blank" rel="noopener">UK government: safety in Nepal, checked on 25 Dec 2026</a></p><p class="dw-small"><a href="https://accessnepaltour.com/langtang-trek-after-flood" class="dw-link" target="_blank" rel="noopener">Access Nepal Tour, 15 Dec 2026: the new start of the Langtang trail</a></p><p class="dw-small"><a href="https://manaslucircuittreks.com/tsum-valley-trekking-route-reopens/" class="dw-link" target="_blank" rel="noopener">Manaslu Circuit Treks: the Tsum valley reopens</a></p><p class="dw-small"><a href="https://english.onlinekhabar.com/langtang-and-manaslu-trekking-routes-reopen-taan-issues-safety-advisory.html"`

## himalaya-trekking-disasters-2026 (es), já
- Antes: `al menos 1.455, con más de 5.000 desaparecidos (5/10)`
  - Depois: `más de 5.300, contando a los desaparecidos que el gobierno declaró muertos en diciembre`
- Antes: `Langtang, Kyanjin y Gosaikunda reabiertos (TAAN, 21/10)`
  - Depois: `Langtang, Kyanjin y Gosaikunda reabiertos, con inicio en Dhunche o Thulo Syabru`
- Antes: `hubo al menos 1.455 muertos y 5.285 desaparecidos.`
  - Depois: `hubo al menos 1.455 muertos y 5.285 desaparecidos. A principios de diciembre, el gobierno declaró muertas a las 3.915 personas que seguían desaparecidas, 623 de ellas extranjeras. El total superó los 5.300.`
- Antes: `El Reino Unido y Estados Unidos emitieron alertas con zonas a evitar.`
  - Depois: `El Reino Unido y Estados Unidos emitieron alertas con zonas a evitar. El 24 de diciembre, Estados Unidos aún pedía no viajar a la zona de Rasuwagadhi, Timure y Syabrubesi, en el distrito de Rasuwa, ni al paso fronterizo con el Tíbet. Canadá retiró la alerta para el corredor del río Trishuli el 7 de diciembre.`
- Antes: `con acceso por un puente Bailey en Betrabati,`
  - Depois: `con acceso por un puente Bailey en Betrawati,`
- Antes: `En ese momento, el valle de Tsum seguía cerrado por la caída de un puente.`
  - Depois: `El valle de Tsum reabrió el 25 de octubre, según agencias locales, con cuatro puentes provisionales de madera. Para Langtang, el punto de partida cambió: ahora se sale de Dhunche o de Thulo Syabru, y no de Syabrubesi, donde el puente para vehículos seguía en obras el 24 de diciembre.`
- Antes: `Deja días libres al final del viaje:`
  - Depois: `Contrata un guía local con licencia: Canadá y el Reino Unido informan de que los extranjeros no pueden caminar solos en los parques nacionales, como el de Langtang.</li><li class="ds-li">Deja días libres al final del viaje:`
- Antes: `Datos revisados el 5 de diciembre de 2026.`
  - Depois: `Datos revisados el 5 de diciembre de 2026; muertos, senderos y avisos de viaje, el 25 de diciembre.`
- Antes: `<p class="dw-small"><a href="https://english.onlinekhabar.com/langtang-and-manaslu-trekking-routes-reopen-taan-issues-safety-advisory.html"`
  - Depois: `<p class="dw-small"><a href="https://theannapurnaexpress.com/story/69266/" class="dw-link" target="_blank" rel="noopener">The Annapurna Express, 2/12/2026: 3.915 desaparecidos declarados muertos</a></p><p class="dw-small"><a href="https://english.ratopati.com/story/92024/preparations-to-open-remaining-tracks-of-syafrubesi-rasuwagadhi-road-section-within-seven-days" class="dw-link" target="_blank" rel="noopener">Ratopati, 24/12/2026: el puente de Syabrubesi en obras</a></p><p class="dw-small"><a href="https://travel.state.gov/en/international-travel/travel-advisories/nepal.html" class="dw-link" target="_blank" rel="noopener">Departamento de Estado de EE. UU.: aviso de Nepal (4/9/2026), consultado el 25/12/2026</a></p><p class="dw-small"><a href="https://travel.gc.ca/destinations/nepal" class="dw-link" target="_blank" rel="noopener">Gobierno de Canadá: avisos para Nepal (7/12/2026), consultado el 25/12/2026</a></p><p class="dw-small"><a href="https://www.gov.uk/foreign-travel-advice/nepal/safety-and-security" class="dw-link" target="_blank" rel="noopener">Gobierno del Reino Unido: seguridad en Nepal, consultado el 25/12/2026</a></p><p class="dw-small"><a href="https://accessnepaltour.com/langtang-trek-after-flood" class="dw-link" target="_blank" rel="noopener">Access Nepal Tour, 15/12/2026: el nuevo inicio del sendero de Langtang</a></p><p class="dw-small"><a href="https://manaslucircuittreks.com/tsum-valley-trekking-route-reopens/" class="dw-link" target="_blank" rel="noopener">Manaslu Circuit Treks: la reapertura del valle de Tsum</a></p><p class="dw-small"><a href="https://english.onlinekhabar.com/langtang-and-manaslu-trekking-routes-reopen-taan-issues-safety-advisory.html"`

## himalaya-trekking-disasters-2026 (fr), já
- Antes: `au moins 1 455, et plus de 5 000 disparus (5/10)`
  - Depois: `plus de 5 300, en comptant les disparus que le gouvernement a déclarés morts en décembre`
- Antes: `Langtang, Kyanjin et Gosaikunda rouverts (TAAN, 21/10)`
  - Depois: `Langtang, Kyanjin et Gosaikunda rouverts, avec un départ de Dhunche ou de Thulo Syabru`
- Antes: `le bilan était d’au moins 1 455 morts et 5 285 disparus.`
  - Depois: `le bilan était d’au moins 1 455 morts et 5 285 disparus. Début décembre, le gouvernement a déclaré mortes les 3 915 personnes toujours disparues, dont 623 étrangers. Le total a dépassé 5 300.`
- Antes: `Le Royaume-Uni et les États-Unis ont publié des alertes listant les zones à éviter.`
  - Depois: `Le Royaume-Uni et les États-Unis ont publié des alertes listant les zones à éviter. Le 24 décembre, les États-Unis demandaient encore de ne pas se rendre dans la zone de Rasuwagadhi, Timure et Syabrubesi, dans le district de Rasuwa, ni au poste-frontière avec le Tibet. Le Canada a levé son alerte pour le corridor de la rivière Trishuli le 7 décembre.`
- Antes: `accessibles par un pont Bailey à Betrabati,`
  - Depois: `accessibles par un pont Bailey à Betrawati,`
- Antes: `À ce moment-là, la vallée de Tsum restait fermée après l’effondrement d’un pont.`
  - Depois: `La vallée de Tsum a rouvert le 25 octobre, selon des agences locales, avec quatre ponts provisoires en bois. Pour le Langtang, le point de départ a changé : on part désormais de Dhunche ou de Thulo Syabru, et non de Syabrubesi, où le pont routier était encore en travaux le 24 décembre.`
- Antes: `Consultez les alertes de l’Itamaraty et du gouvernement népalais`
  - Depois: `Consultez les conseils aux voyageurs de votre gouvernement et les annonces du gouvernement népalais`
- Antes: `Gardez des jours libres en fin de voyage`
  - Depois: `Engagez un guide local agréé : le Canada et le Royaume-Uni indiquent que les étrangers ne peuvent pas marcher seuls dans les parcs nationaux, comme celui du Langtang.</li><li class="ds-li">Gardez des jours libres en fin de voyage`
- Antes: `Faits vérifiés le 5 décembre 2026.`
  - Depois: `Faits vérifiés le 5 décembre 2026 ; bilan, sentiers et avis aux voyageurs, le 25 décembre.`
- Antes: `Mis à jour le 5 décembre 2026`
  - Depois: `Mis à jour le 25 décembre 2026`
- Antes: `<p class="dw-small"><a href="https://english.onlinekhabar.com/langtang-and-manaslu-trekking-routes-reopen-taan-issues-safety-advisory.html"`
  - Depois: `<p class="dw-small"><a href="https://theannapurnaexpress.com/story/69266/" class="dw-link" target="_blank" rel="noopener">The Annapurna Express, 2/12/2026 : 3 915 disparus déclarés morts</a></p><p class="dw-small"><a href="https://english.ratopati.com/story/92024/preparations-to-open-remaining-tracks-of-syafrubesi-rasuwagadhi-road-section-within-seven-days" class="dw-link" target="_blank" rel="noopener">Ratopati, 24/12/2026 : le pont de Syabrubesi en travaux</a></p><p class="dw-small"><a href="https://travel.state.gov/en/international-travel/travel-advisories/nepal.html" class="dw-link" target="_blank" rel="noopener">Département d’État des États-Unis : avis sur le Népal (4/9/2026), consulté le 25/12/2026</a></p><p class="dw-small"><a href="https://travel.gc.ca/destinations/nepal" class="dw-link" target="_blank" rel="noopener">Gouvernement du Canada : conseils pour le Népal (7/12/2026), consultés le 25/12/2026</a></p><p class="dw-small"><a href="https://www.gov.uk/foreign-travel-advice/nepal/safety-and-security" class="dw-link" target="_blank" rel="noopener">Gouvernement du Royaume-Uni : sécurité au Népal, consulté le 25/12/2026</a></p><p class="dw-small"><a href="https://accessnepaltour.com/langtang-trek-after-flood" class="dw-link" target="_blank" rel="noopener">Access Nepal Tour, 15/12/2026 : le nouveau départ du sentier du Langtang</a></p><p class="dw-small"><a href="https://manaslucircuittreks.com/tsum-valley-trekking-route-reopens/" class="dw-link" target="_blank" rel="noopener">Manaslu Circuit Treks : la réouverture de la vallée de Tsum</a></p><p class="dw-small"><a href="https://english.onlinekhabar.com/langtang-and-manaslu-trekking-routes-reopen-taan-issues-safety-advisory.html"`

## hunza-valley (pt), já
- Antes: `Muitas pousadas fecham de novembro a março.`
  - Depois: `A neve e os deslizamentos também fecham a estrada dentro de Hunza, como em dezembro de 2026, e há risco de avalanche. Veja a previsão do serviço de meteorologia do Paquistão (PMD) e não pegue a estrada com aviso de neve. Muitas pousadas fecham de novembro a março.`

## hunza-valley (en), já
- Antes: `Many guesthouses close from November to March.`
  - Depois: `Snow and landslides also close the road inside Hunza, as in December 2026, and there is a risk of avalanches. Check the forecast from Pakistan’s weather service (PMD) and stay off the road when there is a snow warning. Many guesthouses close from November to March.`

## hunza-valley (es), já
- Antes: `Muchas posadas cierran de noviembre a marzo.`
  - Depois: `La nieve y los desprendimientos también cierran la carretera dentro de Hunza, como en diciembre de 2026, y hay riesgo de aludes. Mira el pronóstico del servicio meteorológico de Pakistán (PMD) y no salgas a la carretera con aviso de nieve. Muchas posadas cierran de noviembre a marzo.`

## hunza-valley (fr), já
- Antes: `Beaucoup d’auberges ferment de novembre à mars.`
  - Depois: `La neige et les glissements coupent aussi la route à l’intérieur du Hunza, comme en décembre 2026, et il y a un risque d’avalanche. Consultez les prévisions du service météo du Pakistan (PMD) et ne prenez pas la route en cas d’alerte à la neige. Beaucoup d’auberges ferment de novembre à mars.`

## kgari (pt), em 30/12
- Antes: `O Natal traz lotação e, em 2026, marés muito altas entre 23 e 29 de dezembro.`
  - Depois: `O Natal traz lotação. Também pode haver marés muito altas, que tomam a praia: confira a tábua de marés e os alertas do parque antes de dirigir.`

## kgari (en), em 30/12
- Antes: `Christmas means crowds and, in 2026, very high tides from 23 to 29 December.`
  - Depois: `Christmas means crowds. Very high tides can also cover the beach: check the tide times and the park alerts before you drive.`

## kgari (es), em 30/12
- Antes: `La Navidad trae multitudes y, en 2026, mareas muy altas del 23 al 29 de diciembre.`
  - Depois: `La Navidad trae multitudes. También puede haber mareas muy altas que cubren la playa: consulta la tabla de mareas y las alertas del parque antes de conducir.`

## kgari (fr), em 30/12
- Antes: `Noël attire la foule et, en 2026, de très grandes marées du 23 au 29 décembre.`
  - Depois: `Noël attire la foule. De très grandes marées peuvent aussi recouvrir la plage : consultez les horaires des marées et les alertes du parc avant de rouler.`
