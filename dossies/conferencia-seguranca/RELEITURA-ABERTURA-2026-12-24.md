# Releitura dos avisos para a abertura de 31/12/2026

Feita em 24/12/2026. **Nada foi gravado no CMS, no mapa ou em `v1`, e não há fila pronta.**

## Como ler
- **MUDAR JÁ**: errado ou incompleto hoje. **MUDAR ATÉ 31/12**: certo hoje, errado no dia da abertura. **RELER**: pode mudar antes de abrir. **CERTO**: pode ficar.
- "Frase atual" vem da versão mais nova de cada guia em `ferramentas/cms/fila/`. Não abri o site nem o CMS: antes de gravar, comparar com o CMS.
- "abri" = li a página pela ferramenta de leitura, que muitas vezes entrega cópia guardada (data da cópia entre colchetes). "busca" = só vi o trecho do resultado.
- A lista saiu de uma busca por datas e prazos nos textos em português, mais os relatórios pedidos. Um aviso sem data no texto pode ter escapado.

## Resumo

| # | Página | Veredito | Prazo |
|---|---|---|---|
| 1 | Mapa, ficha do Bromo | **MUDAR JÁ**: manda subir a escada proibida | já |
| 2 | Mapa, ficha Acatenango e Fuego | **MUDAR JÁ**: vende o pernoite que o turismo oficial pede para não fazer | já |
| 3 | Mapa, fichas de Krakatoa, Eyjafjallajökull, Stromboli, Yasur e Paricutín | **MUDAR JÁ**: contradizem os guias | já |
| 4 | galapagos-national-park | **MUDAR JÁ**: falta o El Niño e o texto promete mar calmo | já |
| 5 | manu-national-park | **MUDAR JÁ**: a emergência foi renovada | já |
| 6 | mount-bromo (Semeru) | **MUDAR ATÉ 31/12**: a trilha fecha nesse dia | 30/12 |
| 7 | santa-ana-volcano | **MUDAR**: tirar a data de 26/12 | já |
| 8 | mount-fuji, kyoto-nara, kumano-kodo | **MUDAR** depois de reler em 26/12 | 26/12 |
| 9 | old-havana | **MUDAR**: tirar a data de 1º/1 | já |
| 10 | bwindi e rwenzori | **MUDAR**: dizer que a regra é renovada todo mês | já |
| 11 | sequoia-kings-canyon | **MUDAR** a frase da tempestade | 27/12 |
| 12 | piton-de-la-fournaise | **MUDAR**: "situação em novembro" envelheceu | 30/12 |
| 13 | marajo-island | certo até 1º/1; frase nova pronta | 2/1 |
| 14 | villarrica-volcano, antigua-guatemala | certo; frase que não vence, opcional | opcional |
| 15 | Os outros | CERTO ou RELER, na parte C | calendário |

---

# A. Mudar já: pode machucar alguém

## 1. Mapa da aventura, ficha do Bromo
Arquivo que o mapa v98 e o v99 carregam: `v1/mapa-aventura/mapa-vulcoes-v3.json`, campo `fazer`. O guia está certo ("não suba a escada"); a ficha do mapa ensina a subir. Pelo código do v98, quando a ficha antiga e o guia estão no mesmo lugar, o ponto mostrado é o da ficha.
- **Atual (pt):** "Saída de madrugada de Cemoro Lawang até o mirante de Penanjakan, para o nascer do sol. Depois, travessia do mar de areia e escada até a borda da cratera."
- **Fonte:** nível II, 1 km proibido em volta da cratera, sem mudança depois da erupção de 5/11. Posto de observação do vulcão no detik, 06/11/2026, https://www.detik.com/jatim/berita/d-8740993/kondisi-terkini-gunung-bromo-usai-erupsi (busca; aberto na conferência de vulcões de hoje). Não achei retirada do limite em dezembro. O MAGMA não aceita leitura automática.
- **Nova:**
  - pt: Saída de madrugada de Cemoro Lawang até o mirante de Penanjakan, para o nascer do sol. Não suba a escada da cratera: é proibido chegar a menos de 1 km dela enquanto o vulcão estiver no nível II de alerta.
  - en: Leave Cemoro Lawang before dawn for the Penanjakan viewpoint at sunrise. Do not climb the crater stairs: nobody may go within 1 km of the crater while the volcano is at alert level II.
  - es: Salida de madrugada de Cemoro Lawang al mirador de Penanjakan, para el amanecer. No subas la escalera del cráter: está prohibido acercarse a menos de 1 km mientras el volcán siga en el nivel II de alerta.
  - fr: Départ avant l’aube de Cemoro Lawang jusqu’au belvédère de Penanjakan, pour le lever du soleil. Ne montez pas l’escalier du cratère : il est interdit de s’en approcher à moins de 1 km tant que le volcan est au niveau II d’alerte.

**Para gravar as fichas dos itens 1 a 3:** não editar o v3 já publicado: criar versão nova. O texto em português é também a chave da tradução em `v1/i18n/dados-en.json`, `dados-es.json` e `dados-fr.json`: se mudar só o português, as outras línguas perdem a tradução.

## 2. Mapa, ficha "Acatenango e Fuego"
- **Atual:** fazer: "Subida de 5 a 6 horas a partir de La Soledad, com guia e pernoite em acampamento de altitude. Faz muito frio à noite." O que se vê: "De um acampamento no Acatenango, as explosões de lava do Fuego, a cerca de 2 km, a noite inteira." Meses bons: novembro a abril.
- **Fonte:** o instituto de turismo (INGUAT) pede que ninguém suba e que as agências suspendam os passeios. O parque não foi fechado oficialmente: agência oficial de notícias, 15/12/2026, https://agn.gt/inguat-insta-a-no-ascender-al-volcan-de-acatenango (abri [23/12]). A CONRED apoia restringir a subida: 11/12/2026, https://agn.gt/conred-llama-a-reforzar-la-prevencion-ante-riesgos-en-el-volcan-acatenango (abri [24/12]).
- **Nova, fazer:**
  - pt: Não suba por enquanto. Em dezembro de 2026, o turismo oficial da Guatemala pediu que ninguém suba o Acatenango e que as agências parem os passeios. O Fuego é proibido. Veja as explosões de longe e confira o aviso do INGUAT antes de pagar.
  - en: Do not climb for now. In December 2026, Guatemala’s tourism institute asked everyone to stay off Acatenango and agencies to stop their tours. Fuego is off limits. Watch the explosions from a distance and check the INGUAT notice before you pay.
  - es: No subas por ahora. En diciembre de 2026, el instituto de turismo de Guatemala pidió que nadie suba al Acatenango y que las agencias paren las excursiones. El Fuego está prohibido. Mira las explosiones de lejos y consulta el aviso del INGUAT antes de pagar.
  - fr: Ne montez pas pour l’instant. En décembre 2026, l’institut du tourisme du Guatemala a demandé que personne ne monte à l’Acatenango et que les agences arrêtent les excursions. Le Fuego est interdit. Regardez les explosions de loin et consultez l’avis de l’INGUAT avant de payer.
- **Nova, o que se vê:**
  - pt: As explosões do Fuego, vistas de longe, de Antigua.
  - en: Fuego’s explosions, seen from a distance, from Antigua.
  - es: Las explosiones del Fuego, vistas de lejos, desde Antigua.
  - fr: Les explosions du Fuego, vues de loin, depuis Antigua.
- Tirar também os "meses bons" da ficha. O guia de Antigua já está certo.

## 3. Mapa, outras fichas de vulcão que contradizem os guias

### Krakatoa
- **Atual:** "Barco a partir de Carita ou Anyer, em Java, quando as autoridades permitem. Desembarque e caminhada curta só nos períodos de calma."
- **Fonte:** nível II desde 26/11/2026; proibido a 2 km do centro e a 1 km das ilhas novas. RCTI+/iNews com o serviço geológico, 28/11/2026, https://www.rctiplus.com/news/detail/inews/5527045/gunung-anak-krakatau-tak-lagi-status-siaga--turun-ke-level-ii-waspada (busca; aberto na conferência de vulcões).
- pt: Barco a partir de Carita ou Anyer, em Java, quando as autoridades permitem. Não se desembarca no Anak Krakatau: o barco tem de ficar fora da zona proibida, que muda com o nível de alerta.
- en: Boat from Carita or Anyer, on Java, when the authorities allow it. There is no landing on Anak Krakatau: the boat must stay outside the exclusion zone, which changes with the alert level.
- es: Barco desde Carita o Anyer, en Java, cuando las autoridades lo permiten. No se desembarca en el Anak Krakatau: el barco debe quedarse fuera de la zona prohibida, que cambia con el nivel de alerta.
- fr: Bateau depuis Carita ou Anyer, à Java, quand les autorités le permettent. On ne débarque pas sur l’Anak Krakatau : le bateau doit rester hors de la zone interdite, qui change avec le niveau d’alerte.

### Eyjafjallajökull e Fimmvörðuháls
- **Atual:** "Travessia de 25 km entre Skógar e Þórsmörk, em um dia longo ou dois com pernoite em cabana. Só com tempo bom: neblina e vento mudam tudo em minutos."
- **Fonte:** clubes de montanha e equipe de resgate desaconselham com força a travessia; trechos intransitáveis entre as cabanas. Órgão oficial de turismo da Islândia, 25/08/2026, https://www.ferdamalastofa.is/en/news/category/1/warning-dangerous-conditions-on-the-fimmvorduhals-hiking-trail (abri). A página não diz se o alerta acabou, e não achei anúncio de fim. O guia já avisa.
- pt: Não cruze sem confirmar. Em agosto de 2026, clubes de montanha e resgate desaconselharam a travessia de 25 km entre Skógar e Þórsmörk: a geleira recuou e abriu fendas no caminho. De meados de setembro a junho, a trilha está fora da temporada. Veja safetravel.is.
- en: Do not cross without checking. In August 2026, hiking clubs and rescuers advised against the 25 km trek between Skógar and Þórsmörk: the glacier has retreated and opened crevasses on the route. From mid-September to June the trail is out of season. See safetravel.is.
- es: No cruces sin confirmar. En agosto de 2026, los clubes de montaña y el equipo de rescate desaconsejaron la travesía de 25 km entre Skógar y Þórsmörk: el glaciar retrocedió y abrió grietas en el camino. De mediados de septiembre a junio, el sendero está fuera de temporada. Consulta safetravel.is.
- fr: Ne traversez pas sans vérifier. En août 2026, les clubs de montagne et les secours ont déconseillé la traversée de 25 km entre Skógar et Þórsmörk : le glacier a reculé et ouvert des crevasses sur le chemin. De mi-septembre à juin, le sentier est hors saison. Consultez safetravel.is.

### Stromboli
- **Atual:** "A subida ao topo só com guia autorizado e pode ser fechada pela Defesa Civil."
- **Fonte:** ordem da prefeitura de Lipari, 05/05/2025: sem guia até 290 m, com guia até 400 m, https://cme.ingv.it/statodi-attivita-dei-vulcani-eoliani/archivio-documenti-protezione-civile/ordinanze-sindacali-comune-di-lipari/stromboli/2648-2025-05-05-ordinanza-sindaco-lipari-n-16/file (busca). Não achei ordem mais nova. O guia já diz que ninguém passa dos 400 m.
- pt: Barco a partir da Sicília ou de Nápoles. Ninguém sobe ao topo: o limite é 400 metros, só com guia autorizado, e a Defesa Civil pode baixar esse limite. Há também passeios de barco à noite até a Sciara del Fuoco.
- en: Boat from Sicily or Naples. Nobody climbs to the summit: the limit is 400 meters, only with an authorized guide, and Civil Protection can lower it. There are also night boat trips to the Sciara del Fuoco.
- es: Barco desde Sicilia o Nápoles. Nadie sube a la cima: el límite es de 400 metros, solo con guía autorizado, y Protección Civil puede bajarlo. También hay paseos nocturnos en barco hasta la Sciara del Fuoco.
- fr: Bateau depuis la Sicile ou Naples. Personne ne monte au sommet : la limite est de 400 mètres, seulement avec un guide agréé, et la Protection civile peut l’abaisser. Il existe aussi des sorties en bateau de nuit jusqu’à la Sciara del Fuoco.

### Yasur
- **Atual:** "Voo de Port Vila até Tanna e 4x4 até a base; depois, caminhada curta até a borda. O nível de alerta define até onde se pode ir."
- **Fonte:** nível 2: serviço oficial VMGD, https://www.vmgd.gov.vu/geohazards/volcanoes/yasur (abri, sem data de boletim [24/12]). Área proibida de 600 m em volta da zona de exclusão: Smithsonian, semana de 26/11 a 02/12/2026, https://volcano.si.edu/volcano.cfm?vn=257100 (abri [18/12]).
- pt: Voo de Port Vila até Tanna e 4x4 até a base. O serviço oficial pede para não entrar na área de 600 m em volta da zona de exclusão, e a borda fica dentro dela. Confira o nível em vmgd.gov.vu no dia.
- en: Flight from Port Vila to Tanna and 4x4 to the base. The official service says to stay out of the 600 m area around the exclusion zone, and the rim is inside it. Check the level at vmgd.gov.vu on the day.
- es: Vuelo de Port Vila a Tanna y 4x4 hasta la base. El servicio oficial pide no entrar en el área de 600 m alrededor de la zona de exclusión, y el borde está dentro. Consulta el nivel en vmgd.gov.vu ese día.
- fr: Vol de Port-Vila à Tanna et 4x4 jusqu’à la base. Le service officiel demande de ne pas entrer dans la zone de 600 m autour de la zone d’exclusion, et le bord s’y trouve. Vérifiez le niveau sur vmgd.gov.vu le jour même.

### Paricutín (Michoacán)
- **Atual:** "A cavalo ou a pé a partir de Angahuan, com guias purépechas. A subida ao cone e a visita à igreja levam um dia." Sem alerta.
- **Fonte:** o Reino Unido só aceita viagem essencial a Michoacán, com exceção de Morelia, Pátzcuaro e a rodovia 15D: 24/11/2026, em vigor em 24/12, https://www.gov.uk/foreign-travel-advice/mexico (abri). Estados Unidos, nível 4, 29/05/2026: já conferido hoje em `DECISOES-1-APLICAR-2026-12-24.md`; não reabri.
- Pela regra da casa, a ficha deve ganhar o campo `al` (alerta) e perder o "o que fazer".
- pt: Não vá agora. Os Estados Unidos dizem para não viajar a Michoacán, e o Reino Unido só aceita viagem essencial. Angahuan e o Paricutín não estão entre as exceções britânicas.
- en: Do not go now. The United States says not to travel to Michoacán, and the United Kingdom accepts only essential travel. Angahuan and Paricutín are not among the British exceptions.
- es: No vayas ahora. Estados Unidos pide no viajar a Michoacán, y el Reino Unido solo acepta viajes esenciales. Angahuan y el Paricutín no están entre las excepciones británicas.
- fr: N’y allez pas maintenant. Les États-Unis demandent de ne pas se rendre au Michoacán, et le Royaume-Uni n’admet que les voyages essentiels. Angahuan et le Paricutín ne font pas partie des exceptions britanniques.

**Sinal de problema maior:** só 4 das 51 fichas de vulcão têm alerta. Nos cumes, as fichas de Cho Oyu e Pico da Neblina também não têm, embora os guias avisem. Só li as fichas dos vulcões; as outras camadas precisam da mesma comparação com os guias.

## 4. galapagos-national-park
- **Atual (quando ir):** "De dezembro a maio é a estação quente: mar calmo, água mais quente, sol forte e pancadas de chuva curtas."
- **Atual (segurança):** "Desde 15 de dezembro de 2026, sete províncias da costa estão em estado de exceção por 60 dias, sem toque de recolher." Não achei nada sobre o El Niño no guia.
- **Fontes:** emergência nacional de 90 dias desde 13/12, com chuva forte, enchente, estradas fechadas e voos afetados, sobretudo na costa **e em Galápagos**. Reino Unido, 16/12/2026, em vigor em 24/12, https://www.gov.uk/foreign-travel-advice/ecuador (abri) e https://www.gov.uk/foreign-travel-advice/ecuador/safety-and-security (abri [22/12]). O parque fechou Tortuga Bay e outro lugar em 21/11, por chuva: https://www.primicias.ec/sociedad/galapagos-cierre-playa-tortuga-retraso-vuelos-lluvias-fenomeno-elnino-137656/ (busca). O estado de exceção segue nas mesmas sete províncias.
- **Nova, no fim do parágrafo de quando ir:**
  - pt: Em anos de El Niño forte, como 2026 e 2027, essa estação muda: chove muito mais, pode haver enchente e o parque fecha praias e trilhas de um dia para o outro.
  - en: In strong El Niño years, such as 2026 and 2027, this season changes: it rains far more, there may be floods, and the park closes beaches and trails from one day to the next.
  - es: En años de El Niño fuerte, como 2026 y 2027, esta estación cambia: llueve mucho más, puede haber inundaciones y el parque cierra playas y senderos de un día para otro.
  - fr: Les années de fort El Niño, comme 2026 et 2027, cette saison change : il pleut beaucoup plus, des inondations sont possibles et le parc ferme plages et sentiers du jour au lendemain.
- **Nova, na segurança, antes de "Emergência: 911":**
  - pt: O Equador declarou emergência nacional pelo El Niño em 13 de dezembro de 2026. Galápagos está entre as áreas com mais risco de chuva forte, enchente e voo cancelado. Confira os avisos do parque e da companhia aérea na véspera.
  - en: Ecuador declared a national emergency over El Niño on December 13, 2026. Galápagos is among the areas most at risk of heavy rain, floods and canceled flights. Check the park’s and the airline’s notices the day before.
  - es: Ecuador declaró emergencia nacional por El Niño el 13 de diciembre de 2026. Galápagos está entre las zonas con más riesgo de lluvia fuerte, inundaciones y vuelos cancelados. Consulta los avisos del parque y de la aerolínea la víspera.
  - fr: L’Équateur a déclaré l’urgence nationale à cause d’El Niño le 13 décembre 2026. Les Galápagos font partie des zones les plus exposées aux fortes pluies, aux inondations et aux vols annulés. Consultez les avis du parc et de la compagnie aérienne la veille.
- O filtro "quando ir" (`v1/quando/meses-3-pt.json` e as outras línguas) também diz "estação quente: mar calmo e água morna". Trocar em versão nova.
- **Cotopaxi: CERTO** (já traz a exceção de 60 dias e a emergência de 90 dias).

## 5. manu-national-park (Tambopata e Puerto Maldonado)
- **Atual:** "Em junho de 2026 o governo prorrogou por 60 dias o estado de emergência em seis distritos de Madre de Dios, entre eles Tambopata, por garimpo ilegal, tráfico e crime. Não achamos se ainda vale: pergunte ao operador antes de escolher este roteiro."
- **Fonte:** ainda vale. Decreto Supremo 162-2026-PCM, publicado em 22/12/2026: mais 60 dias a partir de 27/12, nos distritos de Tambopata, Inambari, Las Piedras, Laberinto, Madre de Dios e Huepetuhe. Suspende a inviolabilidade da casa e a liberdade de circular e de se reunir. Diário oficial El Peruano, https://busquedas.elperuano.pe/dispositivo/NL/2585817-1 (abri).
- **Nova:**
  - pt: Seis distritos de Madre de Dios, entre eles Tambopata, estão em estado de emergência por garimpo ilegal, tráfico e crime. O governo vem renovando a medida a cada 60 dias, e a polícia pode limitar a circulação. Leve o passaporte e pergunte ao operador antes de escolher este roteiro.
  - en: Six districts of Madre de Dios, including Tambopata, are under a state of emergency because of illegal mining, trafficking and crime. The government has been renewing it every 60 days, and the police may restrict movement. Carry your passport and ask your operator before you choose this route.
  - es: Seis distritos de Madre de Dios, entre ellos Tambopata, están en estado de emergencia por minería ilegal, narcotráfico y delincuencia. El gobierno renueva la medida cada 60 días, y la policía puede limitar la circulación. Lleva el pasaporte y pregunta a tu operador antes de elegir esta ruta.
  - fr: Six districts de Madre de Dios, dont Tambopata, sont en état d’urgence à cause de l’orpaillage illégal, du trafic de drogue et de la criminalité. Le gouvernement prolonge la mesure tous les 60 jours, et la police peut limiter les déplacements. Gardez votre passeport sur vous et demandez à votre opérateur avant de choisir cet itinéraire.
- No card da outra reserva, trocar "Em junho de 2026 o distrito estava em estado de emergência" por:
  - pt: O distrito está em estado de emergência, renovado a cada 60 dias
  - en: The district is under a state of emergency, renewed every 60 days
  - es: El distrito está en estado de emergencia, renovado cada 60 días
  - fr: Le district est en état d’urgence, prolongé tous les 60 jours

---

# B. Mudar até a abertura: a data vence

## 6. mount-bromo, trecho do Semeru
- **Atual:** "O parque só deixa caminhar até o lago Ranu Kumbolo, e a trilha fecha em 31 de dezembro de 2026."
- **Fonte:** o último dia aberto é **30/12**. A trilha fecha a partir de 31/12, até novo anúncio do parque. Antara, com o chefe do parque, 24/11/2026, https://www.antaranews.com/berita/5875035/tnbts-akan-buka-jalur-pendakian-gunung-semeru-sampai-ranu-kumbolo (abri [14/12]). Nível III, 5 km, 13 km e 500 m da margem: Smithsonian, semana de 17 a 23/12/2026, https://volcano.si.edu/reports_weekly.cfm (abri [24/12]). O resto do parágrafo está certo.
- **Nova (só essa frase):**
  - pt: A trilha até o lago Ranu Kumbolo, o único trecho que o parque liberava, fecha de 31 de dezembro de 2026 até novo anúncio.
  - en: The trail to Ranu Kumbolo lake, the only stretch the park had opened, is closed from December 31, 2026 until further notice.
  - es: El sendero al lago Ranu Kumbolo, el único tramo que el parque tenía abierto, cierra desde el 31 de diciembre de 2026 hasta nuevo aviso.
  - fr: Le sentier du lac Ranu Kumbolo, seul tronçon que le parc avait ouvert, est fermé à partir du 31 décembre 2026 et jusqu’à nouvel ordre.
- Fechamento da caldeira do Bromo em 6 e 7/1: **CERTO** (CNA Indonésia, busca: 6 e 7/01/2027). Tirar a frase depois de 7/1.

## 7. santa-ana-volcano (El Salvador)
- **Atual:** "O estado de exceção vale desde março de 2022 e é renovado todo mês; a última prorrogação achada vai até 26 de dezembro de 2026."
- **Fontes:** Canadá, 17/12/2026: a medida segue em vigor, sem data de fim, https://travel.gc.ca/destinations/el-salvador (abri [24/12]). A 57ª prorrogação vai de 27/11 a 26/12/2026: https://www.eldiariodehoy.com/noticias/nacionales/asamblea-legislativa-aprueba-nueva-prorroga-del-regimen-de-excepcion-2/101628/2026/ (busca). **Não achei a 58ª.** O Reino Unido (05/11/2026, em vigor em 15/12) não fala do assunto na página principal.
- **Nova (sem data):**
  - pt: O estado de exceção vale desde março de 2022 e vem sendo renovado a cada 30 dias: confira se continua antes de ir.
  - en: A state of exception has been in force since March 2022 and keeps being renewed every 30 days: check whether it still applies before you go.
  - es: El régimen de excepción rige desde marzo de 2022 y se viene renovando cada 30 días: comprueba si sigue vigente antes de ir.
  - fr: L’état d’exception est en vigueur depuis mars 2022 et il est prolongé tous les 30 jours : vérifiez s’il s’applique encore avant de partir.
- Reler em 27/12: se não houver renovação, a frase da polícia também muda.

## 8. Japão: mount-fuji, kyoto-nara, kumano-kodo
- **Atual (Fuji):** "A página foi atualizada em 19 de dezembro de 2026, depois de um terremoto de magnitude 7,2 em Hokkaido. O alerta de novo tremor forte vai de Hokkaido a Chiba e não cita as províncias do Fuji."
- **Fontes:** o alerta dura uma semana e termina em **25/12, às 22h do Japão**. O serviço japonês corrigiu a magnitude para 7,4. The Nation, 19/12/2026, https://www.nationthailand.com/news/world/40074815 (abri; não é fonte oficial). O Reino Unido (19/12, em vigor em 24/12) não dá a data de fim: https://www.gov.uk/foreign-travel-advice/japan (abri).
- **Nova (trocar as duas frases, em 26/12, se o alerta tiver acabado):**
  - pt: Terremotos fortes podem acontecer em qualquer parte do Japão, como o de 18 de dezembro de 2026, perto de Hokkaido. Ligue os alertas do celular e, se sentir um tremor forte perto do mar, vá para um lugar alto na hora.
  - en: Strong earthquakes can happen anywhere in Japan, like the one near Hokkaido on 18 December 2026. Turn on the alerts on your phone and, if you feel strong shaking near the sea, go to high ground at once.
  - es: Puede haber terremotos fuertes en cualquier parte de Japón, como el del 18 de diciembre de 2026 cerca de Hokkaido. Activa las alertas del móvil y, si sientes un temblor fuerte cerca del mar, ve enseguida a un lugar alto.
  - fr: De forts séismes peuvent se produire partout au Japon, comme celui du 18 décembre 2026 près de Hokkaido. Activez les alertes de votre téléphone et, si vous ressentez une forte secousse près de la mer, gagnez aussitôt un point élevé.

## 9. old-havana
- **Atual:** "O aviso aos pilotos vai até 1º de janeiro de 2027 e já foi renovado várias vezes."
- **Fontes:** dez aeroportos sem combustível até 1º/01/2027, às 4h UTC, isto é, **1h da manhã de 1º/1 em Brasília**, poucas horas depois da abertura: https://www.directoriocubano.info/cuba/vuelos-cuba-diciembre-2026-avisos-combustible-enero-2027/ (abri; imprensa que cita os avisos). Reino Unido: só viagem essencial, todos os aeroportos sem combustível, só o Terminal 3, 25/09/2026, em vigor em 22/12, https://www.gov.uk/foreign-travel-advice/cuba (abri). O resto do parágrafo está certo.
- **Nova:**
  - pt: O aviso aos pilotos existe desde fevereiro de 2026 e vem sendo renovado: confira se continua antes de comprar.
  - en: The notice to pilots has been in place since February 2026 and keeps being renewed: check whether it still applies before you buy.
  - es: El aviso a los pilotos existe desde febrero de 2026 y se viene renovando: comprueba si sigue vigente antes de comprar.
  - fr: L’avis aux pilotes existe depuis février 2026 et il est régulièrement renouvelé : vérifiez s’il est toujours en vigueur avant d’acheter.

## 10. bwindi-mountain-gorillas e rwenzori-mountains
- **Atual (Bwindi):** "...não entra nos Estados Unidos, por uma regra válida até 9 de janeiro de 2027, que pode ser renovada." **Atual (Rwenzori):** "A regra foi renovada em 10 de dezembro, por 30 dias."
- **Fontes:** ordem de 10/12/2026, por 30 dias, para quem não é cidadão americano, inclusive residente permanente, e esteve no Congo, em Uganda ou no Sudão do Sul: https://public-inspection.federalregister.gov/2026-25288.pdf (abri). O PDF traz "January 9, 2026", erro de digitação; a associação de advogados AILA dá 9/1/27 (busca). EUA nível 4, 04/06/2026, https://travel.state.gov/en/international-travel/travel-advisories/uganda.html (abri [24/12]). O Reino Unido não mudou desde 06/11 (abri [21/12]). A quarentena do Canadá continua: https://www.canada.ca/en/public-health/services/diseases/ebola/border-measures.html (busca). Não reconferi a data de 25/2.
- **Nova (as duas páginas, no lugar do trecho da validade):**
  - pt: A regra é renovada a cada 30 dias desde maio de 2026: confira em cdc.gov antes de comprar.
  - en: The rule has been renewed every 30 days since May 2026: check cdc.gov before you buy.
  - es: La regla se renueva cada 30 días desde mayo de 2026: consulta cdc.gov antes de comprar.
  - fr: La règle est renouvelée tous les 30 jours depuis mai 2026 : consultez cdc.gov avant d’acheter.
- Em Bwindi, terminar a frase anterior em "não entra nos Estados Unidos".

## 11. Sequoia e Kings Canyon
- **Atual:** "Havia aviso de tempestade de 24 a 26 de dezembro de 2026. Não dirija durante a tempestade."
- **Fonte:** a página de estradas do parque, de 20/12/2026, mostra a Generals Highway aberta e nenhum aviso de tempestade: https://www.nps.gov/seki/planyourvisit/road-conditions.htm (abri [24/12]). Não reconfirmei o aviso de 24 a 26/12.
- **Nova (as duas frases):**
  - pt: Tempestades de neve fecham estradas de uma hora para outra: não dirija durante uma.
  - en: Snowstorms can close roads within hours: do not drive during one.
  - es: Las tormentas de nieve cierran carreteras en pocas horas: no conduzcas durante una.
  - fr: Les tempêtes de neige ferment des routes en quelques heures : ne conduisez pas pendant une tempête.

## 12. piton-de-la-fournaise
- **Atual:** "Situação em novembro de 2026: depois de uma crise sísmica em 24 de outubro, o Enclos Fouqué foi fechado e reaberto em parte em 26 de outubro, em fase de vigilância."
- **Fonte:** o último comunicado da prefeitura que achei é o de 26/10, copiado em https://fournaise.info/actus/ (abri; não é site oficial). Bate com o texto. Não abri a página da prefeitura nem achei boletim de dezembro. O vulcão pode mudar de fase em horas.
- **Nova (só a primeira frase):**
  - pt: Última mudança que a WAS achou, conferida em 24 de dezembro de 2026: depois de uma crise sísmica em 24 de outubro, o Enclos Fouqué foi fechado e reaberto em parte no dia 26, em fase de vigilância. Se a fase subir para alerta, tudo fecha.
  - en: Latest change WAS found, checked on December 24, 2026: after a seismic crisis on October 24, the Enclos Fouqué was closed and partly reopened on the 26th, in the vigilance phase. If the phase rises to alert, everything closes.
  - es: Último cambio que encontró la WAS, comprobado el 24 de diciembre de 2026: tras una crisis sísmica el 24 de octubre, el Enclos Fouqué se cerró y reabrió en parte el día 26, en fase de vigilancia. Si la fase sube a alerta, todo se cierra.
  - fr: Dernier changement trouvé par la WAS, vérifié le 24 décembre 2026 : après une crise sismique le 24 octobre, l’enclos Fouqué a été fermé, puis rouvert en partie le 26, en phase de vigilance. Si la phase passe en alerte, tout ferme.

## 13. marajo-island
- **Atual:** "No Natal e no Ano-Novo, atenção: Banav, Master Motors e Navegação Ferreira avisaram que não navegam em 25 de dezembro de 2026 nem em 1º de janeiro de 2027; a agência estadual diz que outras empresas mantêm a rota."
- **Veredito:** útil até 1º/1; trocar em 2/1. Não reabri a fonte (O Liberal, 21/12/2026, já conferida na segunda leitura).
- **Nova, para 2/1:**
  - pt: No Natal e no Ano-Novo, várias empresas não navegam: confirme o barco com antecedência.
  - en: At Christmas and New Year several companies do not sail: confirm your boat well ahead.
  - es: En Navidad y Año Nuevo varias empresas no navegan: confirma el barco con antelación.
  - fr: À Noël et au Nouvel An, plusieurs compagnies ne naviguent pas : confirmez votre bateau à l’avance.

## 14. Opcionais: certos, com frase que não vence
**villarrica-volcano (Pucón).** Certo: o Chile prorrogou por mais 30 dias o estado de emergência na Araucanía. Diário Oficial, 21/12/2026, decreto 187, https://www.diariooficial.interior.gob.cl/publicaciones/2026/12/21/44629-B/01/2923324.pdf (abri). A imprensa diz que o novo prazo começou em 22/12 (busca); acaba por volta de 20/1. Trocar "que está em estado de emergência" por:
- pt: que está em estado de emergência, renovado a cada 30 dias,
- en: which is under a state of emergency, renewed every 30 days,
- es: en estado de emergencia, renovado cada 30 días,
- fr: placée en état d’urgence, prolongé tous les 30 jours,

**antigua-guatemala-and-lake-atitlan.** Certo: prorrogação de 30 dias em 17/12, em Zacapa, Izabal, Escuintla e dois municípios de San Marcos. Reino Unido, 18/12/2026, em vigor em 24/12, https://www.gov.uk/foreign-travel-advice/guatemala (abri). Acaba por volta de 16/1. Trocar "renovado em 17 de dezembro por 30 dias" por:
- pt: renovado em dezembro de 2026; confira se continua
- en: renewed in December 2026; check whether it still applies
- es: renovado en diciembre de 2026; comprueba si sigue vigente
- fr: prolongé en décembre 2026 ; vérifiez s’il est toujours en vigueur

---

# C. Certo hoje, com dia de releitura

| Página | O que o site diz | Fonte hoje | Veredito |
|---|---|---|---|
| mount-rinjani | Trilhas fechadas de 1º/1 a 31/3/2027; última entrada 31/12 | Antara, 24/12/2026, com o chefe do parque: entrada até 31/12, saída até 3/1, https://www.antaranews.com/berita/5936279/pendakian-gunung-rinjani-di-awal-2027-ditutup (abri). Não fala das cachoeiras | CERTO; cachoeiras não reconfirmadas |
| lake-titicaca, tiwanaku, potosi-cerro-rico, salar-de-uyuni | Estado de exceção acabou em 17/12; governo decide em janeiro | Correo del Sur, 17/12/2026, https://correodelsur.com/seguridad/20261217/las-5-claves-sobre-el-fin-del-estado-de-excepcion-en-bolivia-y-lo-que-viene-para-2027.html (busca). EUA nível 2, 18/08/2026 (abri [24/12]). Reino Unido, 02/12, em vigor em 24/12, **ainda fala em emergência e greve** (abri) | CERTO; reler 30/12 |
| Os mesmos quatro | Chapare desaconselhado pelo Reino Unido | Os EUA também dizem "não viaje" ao Chapare, https://travel.state.gov/en/international-travel/travel-advisories/bolivia.html (abri) | CERTO; pode citar os dois |
| Ayutthaya e Sukhothai, khao-sok | Nível 1 dos EUA; fronteira do Camboja e extremo sul | EUA, 07/07/2026, https://travel.state.gov/en/international-travel/travel-advisories/thailand.html (abri [24/12]). Reino Unido, 22/12/2026, em vigor em 24/12, https://www.gov.uk/foreign-travel-advice/thailand (abri): mudou só a regra do cigarro eletrônico | CERTO; reler 30/12 |
| Rota 66 | Trechos e pontes fechados, sem prazo em janeiro | Lista de 22/12/2026 já citada no guia; **não reabri** | RELER 30/12 |
| sakurajima | Nível 3; 2 km das crateras | JMA, 21/12/2026, https://www.data.jma.go.jp/vois/data/report/volinfo/VK20261221160000_506.html (abri). Próximo boletim: 25/12 | CERTO; reler 30/12 |
| kilauea | Pausa, nível amarelo | USGS, 23/12/2026: próximo episódio previsto entre **26/12 e 2/1**, https://www.usgs.gov/volcanoes/kilauea/volcano-updates (abri) | RELER 31/12: pode estar em erupção |
| Borobudur e Merapi | Nível III; 3 a 7 km | Smithsonian, 17 a 23/12 (abri) | CERTO; reler 30/12 |
| Cânion do Colca | Sabancaya laranja; 12 km | Smithsonian, 17 a 23/12 (abri) | CERTO; reler 30/12 |
| mount-etna | Última fase achada, pré-alerta de 12/10 | Não achei fase mais nova. O guia manda conferir | RELER 30/12 |
| stromboli, krakatoa, iztaccihuatl-popocatepetl | Amarelo; nível II; Amarelo Fase 2 | Conferidos em 24/12 por outros relatórios; não reabri | RELER 30/12 |
| sri-lanka | Trem normal previsto até 15/1/2027; risco de deslizamento | Newswire, 04/12/2026, https://www.newswire.lk/hl1m (busca). Reino Unido, 23/12, avisa de enchente e deslizamento, https://www.gov.uk/foreign-travel-advice/sri-lanka (abri) | CERTO; reler 31/12 e 15/1 |
| boiling-lake | Reabertura não confirmada | Não achei anúncio de reabertura (busca) | CERTO; reler 30/12 |
| el-yunque | Torre Britton fechada até 8/1/2027 | Serviço Florestal, https://www.fs.usda.gov/r08/elyunque/alerts/mt-britton-tower-closure (busca) | CERTO; tirar em 9/1 |
| Cabo Norte | Só em comboio de 1º/1 a 15/4/2027, com horários | Administração de estradas, https://www.vegvesen.no/trafikkinformasjon/reiseinformasjon/kolonnetider/faste-kolonnetider-finnmark/ (abri): todos os horários batem | CERTO |
| petra | EUA nível 3; 3 km da Síria | Reino Unido, 18/11/2026, em vigor em 24/12, https://www.gov.uk/foreign-travel-advice/jordan (abri) | CERTO; reler 31/12, a região muda depressa |
| jebel-jais | Reino Unido não desaconselha; avisa de voos | 18/11/2026, em vigor em 24/12, https://www.gov.uk/foreign-travel-advice/united-arab-emirates (abri) | CERTO; reler 31/12 |
| bazaruto-archipelago | Ciclones, sem o alerta de Natal | O alerta de 23 e 24/12 acaba hoje. Reino Unido sem mudança (abri [18/12]) | CERTO; reler 31/12 |
| Great Smoky Mountains | Cades Cove fecha de 4 a 8 e 11 a 15/1; pote rígido contra ursos na Geórgia desde 1º/1 | Não reabri | RELER 30/12; tirar Cades Cove em 16/1 |
| Olympic, kakadu, Hunza, vatnajokull | Fechamentos de 16 a 24/12 | Não reabri. Hunza tinha previsão de neve e avalanche de 24 a 27/12 | RELER 30/12 |
| Alter do Chão, salvador | Fumaça até 18/12; boletim semanal das praias | Não reabri | RELER 30/12 |
| amboseli-national-park e masai-mara-national-reserve | Quênia no nível 3 por causa do ebola | Não reabri; pode baixar, porque o surto acabou | RELER 30/12 |
| Rússia (elbrus, altai, kamchatka e outros) | Nível 4, aviso de 29/12/2025 | Conferido hoje em outro relatório. O aviso faz um ano em 29/12 e pode ser reeditado | RELER 30/12 |

Vencem no período, mas não são segurança: passe de parques dos EUA e taxa mexicana (1º/1), cadastro de Aruba (1º/1), preços de Uyuni, Abu Simbel, Pompeia e guias e291, e301 e e305.

---

# O que não deu para conferir
- **Itamaraty:** a página de alertas respondeu com verificação contra robôs. Não contornei. Nenhum aviso brasileiro foi conferido.
- **MAGMA (Indonésia):** não aceita leitura automática. Usei o Smithsonian, o posto de observação e o parque pela imprensa. Falta uma pessoa abrir magma.esdm.go.id.
- **El Salvador:** a 58ª prorrogação não apareceu na busca.
- **Cuba:** os avisos aos pilotos vêm da imprensa que os cita, não da fonte direta.
- **Etna, Piton de la Fournaise e Boiling Lake:** nenhum boletim oficial de dezembro aberto.
- **Japão:** o fim do alerta vem da imprensa; não abri a página japonesa.
- Não olhei páginas em tela nem conferi as filas contra o CMS. As traduções são minhas e pedem segunda leitura.

# Calendário de releitura

| Dia | O que fazer |
|---|---|
| **25/12** | Aplicar os itens 1 a 5 (mapa, Galápagos, Manu) e os que já não dependem de data: 7, 9, 10 |
| **26/12** | Japão: o alerta acabou às 10h de Brasília do dia 25? Se sim, gravar o item 8. Kilauea: começa a janela do próximo episódio |
| **27/12** | El Salvador: saiu a 58ª prorrogação? Sequoia: gravar o item 11. Hunza: neve e avalanche |
| **28/12** | Comparar as outras camadas do mapa (cumes, trilhas, mergulho, cavernas, fauna) com os alertas dos guias |
| **29/12** | Rússia: aviso americano reeditado? Prazo da equipe para fechar os avisos de viagem |
| **30/12** | Semeru: gravar o item 6. Vulcões: Merapi, Semeru, Bromo, Krakatau, Sakurajima, Etna, Stromboli, Popocatépetl, Sabancaya, Fuego e Acatenango, Piton de la Fournaise. Avisos: Bolívia, Tailândia, Quênia, Uganda, Guatemala, Equador. Rota 66, Boiling Lake, Smoky, Olympic, Kakadu, Islândia, Alter do Chão, Salvador |
| **31/12, de manhã** | Últimos: Jordânia, Emirados, Cuba, Kilauea, Galápagos, Moçambique, Sri Lanka, Rinjani. Uma pessoa abre o MAGMA. Só depois, a última publicação |
| **Depois** | 1º/1: Cuba renovou? · 2/1: Marajó (item 13) · 8/1: tirar o fechamento do Bromo · 9/1: regra americana do ebola e Torre Britton · 15/1: trem no Sri Lanka · 16/1: Guatemala e Cades Cove · 20/1: Araucanía · meados de fevereiro: Equador · 25/2: Madre de Dios e Canadá |
