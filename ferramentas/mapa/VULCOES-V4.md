# Fichas de vulcões v4 e cumes v3 (24/12/2026): sem convite a lugar proibido

**Pronto, não ligado no mapa.** Gerado por `ferramentas/mapa/vulcoes_v4.py` (rodar na raiz do repositório). Os arquivos antigos não foram tocados.

## Arquivos novos
| Novo | No lugar de |
|---|---|
| `v1/mapa-aventura/mapa-vulcoes-v4.json` | `mapa-vulcoes-v3.json` |
| `v1/mapa-aventura/mapa-cumes-v3.json` | `mapa-cumes-v2.json` |
| `v1/i18n/dados-v2-en.json`, `dados-v2-es.json`, `dados-v2-fr.json` | `dados-en.json`, `dados-es.json`, `dados-fr.json` |

## Trocas exatas no JS do mapa
Cada texto antigo aparece uma única vez no v98 e no v99. As três trocas vão juntas: com a ficha nova e o dicionário antigo, en, es e fr mostram texto em português.
1. `mapa-aventura/mapa-vulcoes-v3.json` → `mapa-aventura/mapa-vulcoes-v4.json` (URLS.vu)
2. `mapa-aventura/mapa-cumes-v2.json` → `mapa-aventura/mapa-cumes-v3.json` (URLS.cum)
3. `v1/i18n/dados-'+LDAD+'.json'` → `v1/i18n/dados-v2-'+LDAD+'.json'` (DICD)

No gerador (`versao_99.py`, ou o da versão seguinte):
```python
t("mapa-aventura/mapa-vulcoes-v3.json","mapa-aventura/mapa-vulcoes-v4.json")
t("mapa-aventura/mapa-cumes-v2.json","mapa-aventura/mapa-cumes-v3.json")
t("v1/i18n/dados-'+LDAD+'.json'","v1/i18n/dados-v2-'+LDAD+'.json'")
```

**Mini-mapa também:** o `mini-mapa-v136.js` ainda carrega `mapa-vulcoes-v2.json` e `mapa-cumes-v1.json`, sem nenhum aviso, e mostra "Melhores meses" até de Erta Ale e Nyiragongo. Numa versão nova do mini, trocar:
- `vu:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-vulcoes-v2.json',WF+'6b086a1b4f50d24db57daff2_mapa-vulcoes-v2.json']` → `vu:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-vulcoes-v4.json']`
- `cum:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-cumes-v1.json',WF+'6b0741a9d44a3f2fe561ec97_mapa-cumes-v1.json']` → `cum:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-cumes-v3.json']`
- `pegaU([(L==='fr'?GHF:GHB)+'i18n/dados-'+L+'.json'])` → `pegaU(['https://was-mapa-dados.albertoandrich.workers.dev/v1/i18n/dados-v2-'+L+'.json'])`

O mini não mostra o campo `al`; com a v4 ele só deixa de mostrar os meses.

## Limite de arquivos
Contagem de arquivos publicáveis depois destes 5: **19.859 de 20.000** (medida em 24/12 com outros assistentes trabalhando). Sobram 141. Passou do limite, o build da Cloudflare falha.

## Como ler as fontes
"aberta" = li a página pela ferramenta de leitura, que muitas vezes entrega cópia guardada. "busca" = só vi o trecho do resultado. Onde não há fonte oficial, está dito.

## O que mudou, ficha por ficha
Textos em português; as 4 línguas estão no gerador.

### Etna
- **Como fazer, antes:** Teleférico e veículos 4x4 sobem pelo lado sul, a partir do Rifugio Sapienza. As crateras do topo só com guia vulcanológico credenciado, e o acesso muda conforme a atividade.
- **Como fazer, depois:** Teleférico e veículos 4x4 sobem pelo lado sul, a partir do Rifugio Sapienza, enquanto a fase de alerta permite. As crateras do topo fecham a todos, até com guia, na fase de pré-alerta; na fase de alarme, fecha tudo acima de 2.500 m. Só na fase de atenção se chega perto delas, com guia credenciado. Confira a fase do dia na Proteção Civil da Sicília.
- **Fonte:** Ordem 135 de Belpasso, 10/08/2026, sem prazo: pré-alerta fecha a zona das crateras a todos, alarme fecha acima de 2.500 m: https://organizzazione.cai.it/sez-catania/wp-content/uploads/sites/16/2026/08/Belpasso-ord_00135_10-08-2026.pdf (aberta). Fase atual pré-alerta, aviso regional nº 2, 12/10/2026 (busca).

### Stromboli
- **Como fazer, antes:** Barco a partir da Sicília ou de Nápoles. A subida ao topo só com guia autorizado e pode ser fechada pela Defesa Civil. Há também passeios de barco à noite até a Sciara del Fuoco.
- **Como fazer, depois:** Barco a partir da Sicília ou de Nápoles. Ninguém sobe ao topo: o limite é 400 metros, só com guia autorizado, e a Defesa Civil pode baixar esse limite. Sem guia, vai-se até 290 metros, ou 130 do lado de Ginostra. Há também passeios de barco à noite para ver a Sciara del Fuoco de longe. Confira a regra do dia com os guias e o município de Lipari.
- **Fonte:** Ordem nº 16 do prefeito de Lipari, 05/05/2025, sem prazo: https://cme.ingv.it/statodi-attivita-dei-vulcani-eoliani/archivio-documenti-protezione-civile/ordinanze-sindacali-comune-di-lipari/stromboli/2648-2025-05-05-ordinanza-sindaco-lipari-n-16/file (aberta). Não achei ordem mais nova.

### Teide
- **Como fazer, antes:** Teleférico até 3.555 m. O último trecho até o cume exige licença gratuita do parque, reservada com antecedência. Quem sobe a pé pode dormir no refúgio de Altavista.
- **Como fazer, depois:** Teleférico até 3.555 m. O último trecho até o cume exige licença do parque, com dia e hora, e quem vem de fora da ilha pode pagar taxa. As vagas abrem semanas antes em tenerifeon.es. Com neve ou gelo, as trilhas altas fecham ou só recebem quem tem experiência e equipamento. Quem sobe a pé pode dormir no refúgio de Altavista, com reserva.
- **Fonte:** Governo das Canárias, reservas: https://www.gobiernodecanarias.org/parquesnacionales/teide/tramites/reservas/index.html (aberta, sem data). Taxa desde 19/01/2026: https://rtvc.es/el-cabildo-de-tenerife-activa-la-ecotasa-para-los-senderos-del-teide-18-enero-2026/ (busca). Refúgio reaberto em 20/07/2026: RTVC (busca). A ficha dizia "licença gratuita".

### Hekla
- **Como fazer, antes:** Trilha de cerca de 4 horas a partir do lado norte, alcançado só por estrada de terra para 4x4 no verão. Acompanhe os alertas do instituto meteorológico islandês.
- **Como fazer, depois:** A polícia da região pediu em 2021 que ninguém suba, e não achamos o fim desse aviso: o Hekla pode entrar em erupção com pouco ou nenhum aviso, e a descida leva horas. Há uma trilha de cerca de 4 horas pelo lado norte, no verão, e quem sobe assume esse risco. O mais seguro é ver a montanha de longe. Confira os alertas em vedur.is e safetravel.is.
- **Fonte:** Defesa Civil da Islândia, 27/12/2021: a polícia do sul "warns people not to go hiking on Hekla": https://almannavarnir.is/frettir/tilkynning-um-virkjun-sms-skilaboda-a-reykjanesi-og-umhverfis-heklu (aberta). Antiga; não achei revogação.

### Eyjafjallajökull e Fimmvörðuháls
- **O que se vê, antes:** Na trilha de Fimmvörðuháls, entre duas geleiras, ficam as crateras Magni e Móði, nascidas na erupção de 2010.
- **O que se vê, depois:** As crateras Magni e Móði, nascidas na erupção de 2010, ficam no alto da trilha de Fimmvörðuháls, entre duas geleiras. De Skógar, embaixo, veem-se a cachoeira Skógafoss e o começo do cânion.
- **Como fazer, antes:** Travessia de 25 km entre Skógar e Þórsmörk, em um dia longo ou dois com pernoite em cabana. Só com tempo bom: neblina e vento mudam tudo em minutos.
- **Como fazer, depois:** Não cruze sem confirmar. Em agosto de 2026, clubes de montanha e resgate desaconselharam a travessia de 25 km entre Skógar e Þórsmörk: a geleira recuou e abriu fendas no caminho. De meados de setembro a junho, a trilha está fora da temporada. Confira em safetravel.is se o aviso acabou.
- **Meses bons:** retirados
- **Fonte:** Ferðamálastofa, 25/08/2026: https://www.ferdamalastofa.is/en/news/category/1/warning-dangerous-conditions-on-the-fimmvorduhals-hiking-trail (aberta). Sem data de fim.

### Puy de Dôme
- **Como fazer, antes:** Trem de cremalheira ou trilha de 1 hora pelo antigo caminho romano. Em volta, há dezenas de trilhas de um dia pelos outros puys.
- **Como fazer, depois:** Trem de cremalheira ou trilha a pé. O caminho dos Muletiers, a antiga via romana, às vezes fecha por queda de pedras: confira antes e, se estiver fechado, use o caminho das Chèvres. Em volta, há dezenas de trilhas de um dia pelos outros puys.
- **Fonte:** FFRandonnée, 20/03/2026: https://www.ffrandonnee.fr/s-informer/actualites/dans-le-puy-de-dome-fermeture-pour-travaux-du-chemin-des-muletiers (aberta; federação, não é governo). Situação de dezembro não achada.

### Ol Doinyo Lengai
- **Como fazer, antes:** Subida noturna de 5 a 6 horas, com guia maasai, para chegar ao topo ao amanhecer e evitar o calor. A descida é dura para os joelhos.
- **Como fazer, depois:** O vulcão está em erupção, com lava dentro da cratera do topo. A subida é noturna, de 5 a 6 horas, só com guia maasai, e a descida é dura para os joelhos. É proibido descer à cratera: fique longe da beirada. A WAS não achou nível de alerta oficial: pergunte ao guia como o vulcão está no dia e desista se houver explosão, tremor ou cinza.
- **Fonte:** Guia da WAS e conferência de hoje (VolcanoDiscovery, 20/12/2026, busca). Nível oficial: não achado.

### Piton de la Fournaise
- **Como fazer, antes:** Estrada até o Pas de Bellecombe e trilha de 5 horas, ida e volta, até a cratera. A trilha fecha nas erupções.
- **Como fazer, depois:** Estrada até o Pas de Bellecombe e, quando o acesso está aberto, trilha marcada de 5 horas, ida e volta, até o mirante da cratera. Em crise sísmica ou erupção, a caldeira fecha toda, às vezes em minutos. Fora disso, só valem as trilhas que a prefeitura libera. Confira a fase do vulcão em reunion.gouv.fr no dia.
- **Fonte:** Comunicado da prefeitura de 26/10/2026, copiado em https://fournaise.info/actus/ (aberta; não é site oficial). Página da prefeitura não aberta.

### Bromo
- **Como fazer, antes:** Saída de madrugada de Cemoro Lawang até o mirante de Penanjakan, para o nascer do sol. Depois, travessia do mar de areia e escada até a borda da cratera.
- **Como fazer, depois:** Saída de madrugada de Cemoro Lawang até o mirante de Penanjakan, para o nascer do sol. Não suba a escada da cratera: é proibido chegar a menos de 1 km dela enquanto o vulcão estiver no nível II de alerta. Confira o nível em magma.esdm.go.id e as regras com o parque antes de ir.
- **Fonte:** Posto de observação do vulcão no detik, 06/11/2026: nível II, 1 km: https://www.detik.com/jatim/berita/d-8740993/kondisi-terkini-gunung-bromo-usai-erupsi (aberta). MAGMA não abre por leitura automática.

### Ijen
- **Como fazer, antes:** Subida noturna de cerca de 2 horas a partir de Paltuding. Máscara de gás é obrigatória perto da cratera.
- **Como fazer, depois:** Subida noturna de cerca de 2 horas a partir de Paltuding, até a borda. O parque exige máscara e atestado de saúde feito até 3 dias antes; para o gás de enxofre, use máscara com filtro. A descida ao fundo da cratera pode estar proibida: só vá se os guardas liberarem. O parque fecha um dia por mês e quando o vulcão muda. Confira em ayoketamannasional.kehutanan.go.id.
- **Fonte:** Portal oficial dos parques: máscara, atestado de até 3 dias, fechamento mensal em 2026: https://ayoketamannasional.kehutanan.go.id/en/taman-wisata-alam/kawah-ijen (aberta, sem data). "Máscara com filtro" é conselho nosso. A descida: guia da WAS. Nível de alerta: não confirmado.

### Rinjani
- **Como fazer, antes:** Trekking de 2 a 4 dias com guia e carregadores, saindo de Senaru ou Sembalun. O parque fecha na estação das chuvas.
- **Como fazer, depois:** Trekking de 2 a 4 dias por operadora registrada no parque, com guia e carregadores, saindo de Senaru ou Sembalun. As trilhas fecham na estação das chuvas, em geral de janeiro a março, e também por incêndio. É proibido chegar a menos de 1,5 km da cratera do Barujari. Confira com o parque se a rota está aberta antes de pagar.
- **Fonte:** Chefe do parque na Antara, 24/12/2026: fechado de 1/1 a 31/3/2027: https://www.antaranews.com/berita/5936279/pendakian-gunung-rinjani-di-awal-2027-ditutup (aberta). 1,5 km do Barujari: Antara, 21/09/2026 (aberta na conferência de hoje, não reaberta).

### Agung
- **Como fazer, antes:** Subida noturna de 6 a 8 horas, com guia local, saindo do templo de Besakih ou de Pura Pasar Agung. Respeite os dias de cerimônia, quando a montanha fecha.
- **Como fazer, depois:** Subida noturna de 6 a 8 horas, só com guia local, saindo do templo de Besakih ou de Pura Pasar Agung. A montanha é sagrada e fecha em cerimônias, às vezes por semanas; com chuva forte, não suba. Antes de combinar, pergunte aos guias se está aberta e confira o nível de alerta em magma.esdm.go.id.
- **Fonte:** Governo de Bali, circular de 10/01/2025: guia local obrigatório e nada de subir com mau tempo: https://bali.antaranews.com/berita/367010/pemprov-bali-larang-mendaki-gunung-agung-selama-cuaca-ekstrem (busca). Fechamento de dois meses por cerimônia em 2024: Antara (busca). Situação de dezembro de 2026 e nível de alerta: não confirmados.

### Krakatoa
- **Como fazer, antes:** Barco a partir de Carita ou Anyer, em Java, quando as autoridades permitem. Desembarque e caminhada curta só nos períodos de calma.
- **Como fazer, depois:** Barco a partir de Carita ou Anyer, em Java, quando as autoridades permitem. Não se desembarca no Anak Krakatau: o barco tem de ficar fora da zona proibida, que muda com o nível de alerta. Confira o nível em magma.esdm.go.id no dia e não peça ao barqueiro para chegar mais perto.
- **Fonte:** Badan Geologi no iNews/RCTI+, 28/11/2026: nível II, 2 km e 1 km: https://www.rctiplus.com/news/detail/inews/5527045/gunung-anak-krakatau-tak-lagi-status-siaga--turun-ke-level-ii-waspada (aberta).

### Pinatubo
- **Como fazer, antes:** Jipe 4x4 pelo leito de cinzas a partir de Capas, em Tarlac, e caminhada de cerca de 2 horas até o lago.
- **Como fazer, depois:** Jipe 4x4 pelo leito de cinzas a partir de Capas, em Tarlac, e caminhada de cerca de 2 horas até o lago, só com passeio registrado. O acesso já foi suspenso várias vezes, por atividade do vulcão, obras e protesto do povo aeta, dono da terra. Na cratera há queda de pedras e gás: não vá com chuva. Confira com a prefeitura de Capas e o PHIVOLCS antes de pagar.
- **Fonte:** Nível 0: https://hazardhunter.georisk.gov.ph/monitoring/volcano (aberta, sem data). PHIVOLCS avisa de queda de pedra e gás CO2 na cratera (Manila Bulletin, 12/08/2021, busca). Suspensões: Inquirer 03/12/2021 e Philstar 04/05/2025 (busca). Não achei fonte oficial de que esteja aberto em 2026.

### Aso
- **O que se vê, antes:** Uma das maiores caldeiras do mundo, com cidades e campos de cultivo dentro dela, e a cratera de água verde-leitosa.
- **O que se vê, depois:** Uma das maiores caldeiras do mundo, com cidades e campos de cultivo dentro dela, e a coluna de fumaça branca da cratera Nakadake, vista de longe.
- **Como fazer, antes:** Estrada até o mirante da cratera Nakadake, que fecha quando os gases sobem. Trilhas pelas pradarias de Kusasenri.
- **Como fazer, depois:** A borda da cratera Nakadake só abre no nível 1 de alerta. A partir do nível 2, é proibido chegar a menos de 1 km dela; no nível 3, a área fechada chega a 2 km. Nesses dias, veja a fumaça de longe, das pradarias de Kusasenri, se estiverem liberadas. Confira o nível na agência japonesa JMA e o acesso com a cidade de Aso no dia.
- **Fonte:** Agência Meteorológica do Japão (JMA), 18/12/2026: nível 2, perigo a cerca de 1 km da cratera: https://www.data.jma.go.jp/vois/data/report/volinfo/VK20261218160000_503.html (aberta). 2 km no nível 3: JMA, 14/08/2026 (busca). Página de acesso da cidade: não aberta.

### Yasur
- **O que se vê, antes:** Explosões de lava a poucos metros da borda da cratera, que dá para ver de perto ao anoitecer.
- **O que se vê, depois:** Explosões de lava a cada poucos minutos, com brilho vermelho ao anoitecer. A borda da cratera fica dentro da área de perigo, onde podem cair pedras em brasa.
- **Como fazer, antes:** Voo de Port Vila até Tanna e 4x4 até a base; depois, caminhada curta até a borda. O nível de alerta define até onde se pode ir.
- **Como fazer, depois:** Voo de Port Vila até Tanna e 4x4 até a base. O serviço oficial pede para não entrar na área de 600 m em volta da zona de exclusão, e a borda fica dentro dela, mesmo que alguém ofereça o passeio. Confira o nível em vmgd.gov.vu no dia.
- **Meses bons:** retirados
- **Fonte:** VMGD, nível 2: https://www.vmgd.gov.vu/geohazards/volcanoes/yasur (aberta, sem data). 600 m: Smithsonian, semana de 26/11 a 02/12/2026: https://volcano.si.edu/volcano.cfm?vn=257100 (aberta).

### Mount St. Helens
- **Como fazer, antes:** Subida pelo lado sul, de 7 a 12 horas ida e volta, com licença de escalada comprada on-line. No verão, também há trilhas e um centro de visitantes no lado norte.
- **Como fazer, depois:** Subida pelo lado sul, de 7 a 12 horas ida e volta, com licença obrigatória o ano todo acima de cerca de 1.460 m. É proibido entrar na cratera: fique a pelo menos 9 metros da beirada, onde a neve pode ceder. No lado norte, um deslizamento cortou em 2023 a estrada do observatório Johnston Ridge: confira em fs.usda.gov se já reabriu.
- **Fonte:** Serviço Florestal: https://fs.usda.gov/r06/giffordpinchot/recreation/mount-st-helens-summit (aberta, sem data) e https://www.fs.usda.gov/r06/giffordpinchot/recreation/johnston-ridge-observatory (aberta, 28/01/2026).

### Crater Lake
- **Como fazer, antes:** Estrada em volta da borda, trilhas como a do Mount Scott e a de Cleetwood Cove, a única que desce até a água. A neve fecha boa parte das estradas por meses.
- **Como fazer, depois:** Estrada e mirantes pela borda e trilhas como a do Mount Scott. Não se chega à água por enquanto: a trilha de Cleetwood Cove, a única permitida, está fechada para obras nas temporadas de 2026, 2027 e 2028, e não há barcos. A neve fecha boa parte das estradas por meses. Confira em nps.gov/crla.
- **Fonte:** Serviço de Parques: https://www.nps.gov/crla/planyourvisit/cleetwood-cove.htm (aberta, sem data). A ficha indicava a trilha fechada.

### Paricutín
- **Como fazer, antes:** A cavalo ou a pé a partir de Angahuan, com guias purépechas. A subida ao cone e a visita à igreja levam um dia.
- **Vira aviso (campo `al`), sem "como fazer":** Não vá agora. Os Estados Unidos dizem para não viajar a Michoacán, por crime e terrorismo, e o Reino Unido só aceita viagem essencial. Angahuan e o Paricutín não estão entre as exceções britânicas. Confira o aviso do seu governo antes de pensar em ir.
- **Meses bons:** retirados
- **Fonte:** Estados Unidos, Michoacán nível 4, 29/05/2026: https://travel.state.gov/en/international-travel/travel-advisories/mexico.html (aberta). Reino Unido, 24/11/2026, válido em 24/12: https://www.gov.uk/foreign-travel-advice/mexico (aberta).

### Iztaccíhuatl
- **Como fazer, antes:** Subida de 2 dias a partir de La Joya, com pernoite em refúgio ou acampamento, crampons e boa aclimatação.
- **Como fazer, depois:** Subida de 2 dias, só para quem tem experiência de alta montanha ou vai com guia, com crampons e boa aclimatação. O ponto de partida é La Joya, mas o parque limita até onde o carro chega, exige reserva e fecha por neve ou pelo vulcão ao lado. O Popocatépetl é proibido: as autoridades pedem 12 km de distância da cratera, e o Paso de Cortés fica dentro desse raio. Confira com a CONANP e o CENAPRED.
- **Fonte:** CONANP em e-consulta, 12/12/2026: carro só até La Joyita, com reserva: https://www.e-consulta.com/sociedad/reabren-acceso-vehicular-al-izta-popo-pero-solo-con-reservacion (aberta). 12 km do Popocatépetl: conferência de hoje (busca). CENAPRED não aberto.

### Acatenango e Fuego
- **O que se vê, antes:** De um acampamento no Acatenango, as explosões de lava do Fuego, a cerca de 2 km, a noite inteira.
- **O que se vê, depois:** As explosões do Fuego, vistas de longe, de Antigua.
- **Como fazer, antes:** Subida de 5 a 6 horas a partir de La Soledad, com guia e pernoite em acampamento de altitude. Faz muito frio à noite.
- **Como fazer, depois:** Não suba por enquanto. Em dezembro de 2026, o turismo oficial da Guatemala pediu que ninguém suba o Acatenango e que as agências parem os passeios. O Fuego é proibido. Veja as explosões de longe e confira os avisos do INGUAT e da CONRED antes de pagar.
- **Meses bons:** retirados
- **Fonte:** AGN (agência oficial), 15/12/2026: https://agn.gt/inguat-insta-a-no-ascender-al-volcan-de-acatenango (aberta); CONRED, 11/12/2026: https://agn.gt/conred-llama-a-reforzar-la-prevencion-ante-riesgos-en-el-volcan-acatenango (aberta). É pedido, não fechamento oficial. Fuego proibido: boletim 407 da CONRED, 01/12/2026, citado no guia (não reaberto).

### Masaya
- **Situação, antes:** Ativo, com lago de lava visível em várias fases. Altitude: 635 m.
- **Situação, depois:** Ativo. Em 2024, desabamentos cobriram o lago de lava, e o vulcão ainda solta gás e, às vezes, cinza. Altitude: 635 m.
- **O que se vê, antes:** De carro até a borda da cratera Santiago, de onde se vê o brilho da lava à noite, quando o lago está ativo.
- **O que se vê, depois:** De carro até o mirante da cratera Santiago, de onde se vê a coluna de gás e, em algumas noites, um brilho avermelhado. Não conte com ver o lago de lava.
- **Como fazer, antes:** Visita noturna com horário marcado e poucos minutos na borda, por causa dos gases. Fica a meia hora de Manágua.
- **Como fazer, depois:** Fica a meia hora de Manágua. Por causa dos gases, só se fica cerca de 5 minutos no mirante, e quem tem asma ou problema de coração deve evitar. O parque já fechou por meses quando a cratera ficou instável. Confira com o parque e o INETER se está aberto e em que horário.
- **Fonte:** La Prensa, 04/08/2025: 5 minutos no mirante, lago de lava soterrado: https://www.laprensani.com/2025/08/04/nacionales/3511318-mirador-del-crater-santiago-abierto-con-nuevas-restricciones (aberta). Cinza até 30/10/2026: https://volcano.si.edu/volcano.cfm?vn=344100 (aberta). Regra oficial de 2026: não achada.

### Cerro Negro
- **Como fazer, antes:** Subida de cerca de 1 hora a partir de León e descida deslizando em prancha pela encosta, o "volcano boarding".
- **Como fazer, depois:** Subida de cerca de 1 hora a partir de León, com guia experiente, e descida deslizando em prancha pela encosta, o "volcano boarding". O vulcão é ativo: confira com o INETER antes de ir e não suba se houver tremores.
- **Fonte:** Reino Unido: não caminhar em vulcão sem guia experiente: https://www.gov.uk/foreign-travel-advice/nicaragua/safety-and-security (aberta, 05/11/2026). INETER: não achado.

### Pichincha
- **Como fazer, antes:** Teleférico TelefériQo até 3.945 m e trilha de 3 a 4 horas até o cume do Rucu. Ótimo para aclimatar antes dos vulcões maiores.
- **Como fazer, depois:** Teleférico TelefériQo até 3.945 m e trilha de 3 a 4 horas até o cume do Rucu. Há registro de assaltos nessa trilha: vá cedo, em grupo e com guia, sem objetos de valor. O trecho final é de rocha, e a chuva e a neblina já deixaram muita gente presa lá em cima. Pergunte no teleférico como está o caminho e volte se o tempo fechar.
- **Fonte:** Governo da Austrália cita ladrões na trilha do teleférico ao Rucu: https://www.smartraveller.gov.au/destinations/ecuador (aberta, sem data). Resgates em 2026: Expreso e Primicias (busca).

### Licancabur
- **Como fazer, antes:** Subida de 2 dias pelo lado boliviano, com guia, saindo de San Pedro de Atacama. Exige boa aclimatação.
- **Como fazer, depois:** Subida de 2 dias pelo lado boliviano, com guia, saindo de San Pedro de Atacama. Exige boa aclimatação. Não tente pelo lado chileno por conta própria: há campos minados perto da fronteira, alguns com placas e cercas velhas. Fique nos caminhos marcados e confira o acesso com o guia e as autoridades locais.
- **Fonte:** Reino Unido, campos minados na fronteira do Chile com a Bolívia: https://www.gov.uk/foreign-travel-advice/chile/safety-and-security (aberta, 03/12/2026). A página não cita o Licancabur.

### Villarrica
- **O que se vê, antes:** Da borda, a lava borbulhando dentro da cratera e a vista do lago Villarrica e de outros vulcões.
- **O que se vê, depois:** O cone de neve com fumaça no topo, acima do lago Villarrica, e o brilho da lava em algumas noites. Quando o cume está liberado, vê-se a cratera da borda.
- **Como fazer, antes:** Subida de um dia com guia credenciado, crampons e piolet, a partir de Pucón. Descida deslizando na neve. A subida fecha quando o alerta sobe.
- **Como fazer, depois:** Subida de um dia com guia credenciado, crampons e piolet, a partir de Pucón. Nem sempre se pode chegar ao cume: com alerta ou zona de segurança montada, a cratera fecha, e uma explosão pode vir sem aviso. Não pague pelo cume antes de confirmar com a CONAF até onde se pode subir. Veja o nível no SERNAGEOMIN.
- **Fonte:** CONAF, página do parque, 10/12/2026: https://www.conaf.cl/parques/parque-nacional-villarrica/ (aberta; não diz se o cume abriu). https://volcano-guide.com/en/villarrica-volcano/ (aberta; não oficial): sem confirmação de cratera aberta até 21/12/2026.

### Osorno
- **Como fazer, antes:** Subida técnica de um dia em gelo, com guia, crampons e corda. Quem não sobe pode ir de teleférico até a estação de esqui.
- **Como fazer, depois:** Subida técnica de um dia em gelo, com guia, crampons e corda, e registro obrigatório na CONAF. É perigosa: em 2026 houve mortes por queda. A CONAF fecha o cume quando o gelo ou as pedras ficam instáveis: confirme na véspera. Quem não sobe pode ir de teleférico até a estação de esqui.
- **Fonte:** Mortes em 21/05 e 21/08/2026 e registro no controle da CONAF: BioBioChile e 24horas (busca). Regra da CONAF: página não aberta.

### Sierra Negra
- **Como fazer, antes:** Trilha de um dia com guia do parque, saindo de Puerto Villamil.
- **Como fazer, depois:** Trilha de um dia com guia do parque, saindo de Puerto Villamil. O vulcão é ativo, e o parque fecha trilhas por erupção ou chuva forte. Confira com o Parque Nacional Galápagos na véspera.
- **Fonte:** Parque fechou lugares por chuva em 12/11/2026 (El Comercio, busca); visitas suspensas na erupção de 2018 (El Universo, busca). Situação da trilha hoje: não achada.

## Cumes

### Cho Oyu
- **Como fazer, antes:** Considerado o oito mil mais acessível, pela face noroeste. É muito usado como preparação para o Everest.
- **Vira aviso (campo `al`), sem "como fazer":** Não pague por uma expedição sem ver a licença confirmada. A China manteve o lado tibetano, o da rota normal, fechado a estrangeiros em 2026, e não achamos data para reabrir. Para ver a montanha, há a trilha de Gokyo, no Nepal: os Estados Unidos e o Reino Unido avisam que é preciso ir com guia licenciado. Confira com uma agência registrada.
- **Meses bons:** retirados
- **Fonte:** ExplorersWeb, 24/08/2026: https://explorersweb.com/cho-oyu-and-shisha-pangma-closed-again/ (aberta; imprensa, não há página oficial). Guia no Nepal: conferência de hoje, EUA 04/09/2026.

### Pico da Neblina
- **Como fazer, antes:** Expedição de cerca de dez dias pelo projeto Yaripo, de ecoturismo yanomami, a partir de São Gabriel da Cachoeira. Barco, trilha na floresta úmida e muita lama.
- **Vira aviso (campo `al`), sem "como fazer":** Os Estados Unidos dizem para não viajar a menos de 160 km das fronteiras do Brasil com a Venezuela e a Colômbia, por crime e sequestro, e o pico fica nessa faixa. O Reino Unido só aceita viagem essencial no rio Negro e nos afluentes acima de Barcelos. A subida só existe com os guias yanomami do projeto Yaripo. Leia os avisos e confira com o ICMBio e a operadora antes de pagar.
- **Meses bons:** retirados
- **Fonte:** Estados Unidos, 31/08/2026: https://travel.state.gov/en/international-travel/travel-advisories/brazil.html (aberta). Reino Unido, 17/11/2026, válido em 24/12: https://www.gov.uk/foreign-travel-advice/brazil (aberta).

## Fichas de vulcão que ficaram como estavam (23)
| Ficha | Por quê |
|---|---|
| Nyiragongo, Erta Ale, Monte Camarões, Avachinsky | já têm aviso e não têm "como fazer" |
| Vesúvio, Santorini, Timanfaya, Montanha do Pico, Sakurajima, Halla-san, Kīlauea, Tongariro, Arenal | comparadas com o guia da WAS: não convidam a nada proibido. GeoNet (aberta 24/12): Tongariro e Ngauruhoe no nível 0 |
| Haleakalā | Serviço de Parques (aberta, 11/02/2026): aberto, reserva para o nascer do sol, como diz a ficha |
| Taranaki | DOC (aberta, 24/12): mesma época e mesmo ponto de partida; nível 0 no GeoNet |
| Misti | IGP, alerta verde, boletim de 02/11/2026 (aberto) |
| Lanín | parque exige registro e reserva (aberta, 11/12/2026), como diz a ficha |
| Arthur's Seat, Rangitoto | só busca: a Radical Road, que a ficha não cita, está fechada em parte; a trilha de Rangitoto não mostra fechamento |
| Quilotoa | só busca: deslizamento de terra na cratera em 12/03/2026, sem fechamento achado |
| Pico do Cabugi, Poços de Caldas, Erebus | não achei proibição; a regra atual do parque do Cabugi e do teleférico de Poços não foi confirmada em fonte oficial |

## Conferido
JSON válido; 51 e 50 fichas; nomes, coordenadas, fotos e história iguais aos da versão anterior; só as 28 fichas de vulcão e as 2 de cume da lista mudaram; toda chave antiga dos dicionários continua, com o mesmo valor; cada texto novo tem en, es e fr. "Situação", "O que se vê" e "Antártida" não estão no `dados-*`: são traduzidos pelo dicionário do próprio JS.
**Não conferido:** a tela. Ninguém abriu a ficha nova no mapa, nem no claro nem no escuro.

## Fica para depois
- **Shishapangma:** a mesma fonte do Cho Oyu diz que também esteve fechada a estrangeiros em 2026. A ficha não avisa. Fora desta tarefa.
- **Outros cumes** com aviso no guia e sem aviso na ficha: K2, Nanga Parbat, Broad Peak, Gasherbrum I e II (estrada do Karakoram) e Pico de Orizaba (acesso por Nuevo Jacal fechado). As outras camadas também não foram comparadas.
- **Nicarágua** (Masaya, Cerro Negro): os Estados Unidos estão no nível 3, 14/05/2026, entre outros motivos por detenção arbitrária. As fichas não dizem.
- **Olhada humana** no MAGMA (Bromo, Ijen, Rinjani, Agung, Krakatoa) e no CENAPRED: não abrem por leitura automática.
- Rever quando mudar: Acatenango, Fimmvörðuháls, Etna, Villarrica e Cho Oyu.
