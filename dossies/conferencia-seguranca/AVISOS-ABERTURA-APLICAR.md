# Avisos da abertura: fila pronta (24/12/2026)

**Nada foi gravado no Webflow nem publicado.** Vem de `RELEITURA-ABERTURA-2026-12-24.md`, com segunda leitura das fontes e das 4 línguas.

| Fila (`ferramentas/cms/fila/`) | Quando | Itens | Guias |
|---|---|---|---|
| `avisos-abertura-1.json` | já | 36 (9 guias, 52 trocas) | galapagos-national-park, manu-national-park, santa-ana-volcano, mount-bromo, old-havana, bwindi-mountain-gorillas, rwenzori-mountains, sequoia-kings-canyon, marajo-island |
| `avisos-abertura-2-dia26.json` | a partir de 26/12, depois de reler | 12 (3 guias, 12 trocas) | mount-fuji, kyoto-nara, kumano-kodo |

Mudam só `corpo` e `atualizado-em`. As etiquetas HTML ficam iguais.

## LEIA ANTES DE GRAVAR: hoje a gravação não tem trava
- O workflow "CMS gravar" **não faz troca "antes → depois"**. O `gravar.py` troca o corpo inteiro e não compara com o texto atual. Se alguém mudou um destes guias depois da base, a mudança se perde sem aviso.
- `backup-webflow/creditos-was-2026-12-24-2239` **não traz o CMS inteiro**: só os campos que iam ganhar crédito. Nenhum destes guias está nele.
- Por isso a base de cada guia é a **última fila** que o tocou no repositório, coluna "Base". É um texto reconstruído, não lido do CMS hoje. Não achei registro de que `havana-lei-eua.json` foi mesmo gravada: há só o backup das 20h02 (UTC), que o modo teste também cria.
- Cada item das filas novas leva, além do corpo inteiro, `trocas` (antes e depois exatos) e `antes_sha256`. O `gravar.py` atual ignora os dois.

### Trava proposta (não aplicada: `gravar.py` não era arquivo desta tarefa)
Colar em `ferramentas/cms/gravar.py`, logo antes da linha `if modo == 'gravar':`. Com ela, a troca é feita sobre o texto **atual** do CMS, e basta um "antes" não aparecer exatamente uma vez para nada ser gravado. Filas antigas, sem `trocas`, seguem iguais. Testei numa cópia com API falsa: com mudança alheia em outro trecho, grava e preserva a mudança; com texto diferente, para sem gravar.

```python
ruins = []  # trava: item com "trocas" (antes/depois) so grava se cada "antes" existir uma vez no corpo atual do CMS
for it, bk in zip(itens, antes):
    if not it.get('trocas') or bk.get('novo'): continue
    c = (bk.get('fieldData') or {}).get('corpo') or ''
    for t in it['trocas']:
        if c.count(t['antes']) != 1: ruins.append((it.get('slug'), it.get('lingua'), c.count(t['antes']), t['antes'][:70])); continue
        c = c.replace(t['antes'], t['depois'])
    it['fieldData']['corpo'] = c
if ruins: raise SystemExit('NADA FOI GRAVADO, o texto atual nao bate: ' + repr(ruins))
```

**Ordem:** 1. colar a trava; 2. rodar em `teste` (com a trava, já acusa diferença); 3. rodar em `gravar`; 4. publicar só o espelho; 5. ver por amostra, no tema claro e no escuro. Sem a trava, rodar `teste` e comparar o corpo do backup com `antes_sha256` antes de gravar.

## O que mudei em relação à releitura
- **Sequoia: o aviso "de 24 a 26 de dezembro de 2026" está errado.** A página da Visit Sequoia diz "Wednesday, December 24". Em 2026, 24/12 é quinta; quarta foi em 2025, ano em que o serviço de meteorologia tinha alerta para esses dias. É aviso do ano passado que ficou no ar. A troca vai já, não em 27/12, e o nome da fonte no fim da página perde a data. Não achei previsão oficial para estes dias.
- **Galápagos:** o guia já fala do El Niño forte em "quando ir", então não repeti. Tirei "mar calmo" do parágrafo e da legenda dos meses e pus a emergência na segurança.
- **Manu:** acrescentei o decreto com data. Tirei "a polícia pode limitar": o decreto cita também as Forças Armadas.
- **Bwindi e Rwenzori:** "vem sendo renovada por períodos de 30 dias", em vez de "a cada 30 dias", porque as datas das renovações variam.
- **Marajó:** uma frase só, que serve agora e depois de 1º/1. Dispensa a troca de 2/1.
- **Japão:** a data de 19/12 fica junto do aviso britânico, que ficaria sem data. A frase nova não cita magnitude: o Reino Unido diz 7,2 e o serviço japonês corrigiu para 7,4.
- **Piton de la Fournaise: fora da fila.** O guia já foi reescrito em `seg-leitura2c-6.json` e diz "Situação conferida em 24 de dezembro de 2026". A frase da releitura já não existe. Não achei boletim de dezembro; reler em 30/12.

## Fontes
"Abri" = li pela ferramenta, que muitas vezes entrega cópia guardada (data entre colchetes). "Busca" = só o trecho do resultado.

| Guia | Fonte e data | O que confirma |
|---|---|---|
| Galápagos | https://www.gov.uk/foreign-travel-advice/ecuador, 16/12/2026, em vigor em 24/12 (abri [24/12]); página de segurança (abri [22/12]) | Emergência de 90 dias desde 13/12; enchente, estradas e voos, sobretudo na costa e em Galápagos |
| Galápagos | https://www.elcomercio.com/actualidad/ecuador/el-coe-nacional-declara-emergencia-nacional-por-90-dias-por-el-nino/ (busca) | Vale até 13/3/2027 |
| Manu | https://busquedas.elperuano.pe/dispositivo/NL/2585817-1, Decreto 162-2026-PCM, 22/12/2026 (abri) | 60 dias desde 27/12; seis distritos; limita a circulação |
| El Salvador | https://travel.gc.ca/destinations/el-salvador, 17/12/2026 (abri [24/12]) | Medida em vigor, sem data de fim |
| El Salvador | https://diario.elmundo.sv/politica/asamblea-prorroga-por-57-vez-el-regimen-de-excepcion-que-suma-93694-capturados (busca) | 57ª prorrogação, até 26/12. **Não achei a 58ª** |
| Semeru | https://www.antaranews.com/berita/5875035/tnbts-akan-buka-jalur-pendakian-gunung-semeru-sampai-ranu-kumbolo, 24/11/2026 (abri [14/12]) | Aberta até 30/12; fecha em 31/12, até novo anúncio |
| Semeru | https://volcano.si.edu/reports_weekly.cfm, 17 a 23/12/2026 (abri [24/12]) | Nível 3; 5 km, 13 km e 500 m |
| Japão | https://www.bousai.go.jp/pdf/261219.pdf, governo do Japão, 19/12/2026 (abri) | **O cuidado especial acaba em 25/12 às 22h do Japão, 10h de Brasília**; magnitude 7,4 |
| Japão | https://www.gov.uk/foreign-travel-advice/japan, 19/12/2026, em vigor em 24/12 (abri [24/12]) | Aviso de Hokkaido a Chiba |
| Japão | https://www.jma.go.jp/jma/kishou/books/eqtsunami_guidance/eqtsunami_guidance_en.pdf (busca) | Depois do tremor, sair da costa e ir para lugar alto |
| Havana | https://www.gov.uk/foreign-travel-advice/cuba, 25/09/2026, em vigor em 22/12 (abri [22/12]) | Aeroportos sem combustível; só o Terminal 3 |
| Havana | https://www.directoriocubano.info/cuba/vuelos-cuba-diciembre-2026-avisos-combustible-enero-2027/, 01/12/2026 (abri [24/12]); https://rpp.pe/mundo/actualidad/aviones-se-quedan-sin-combustible-en-cuba-regimen-notifico-a-aerolineas-que-restriccion-inicia-el-10-de-febrero-noticia-1675040 (busca). Imprensa | Avisos desde 10/2/2026; os atuais vencem em 1º/1, 4h UTC |
| Bwindi, Rwenzori | https://public-inspection.federalregister.gov/2026-25288.pdf, 10/12/2026 (abri [22/12]) | Ordens de maio a dezembro; a atual vale 30 dias. O PDF traz "2026" no fim do prazo, erro de digitação |
| Bwindi, Rwenzori | https://www.cdc.gov/ebola/situation-summary/returning-travelers.html (abri [23/12]) | Regra em vigor, inclusive para quem tem green card |
| Sequoia | https://www.visitsequoia.com/alert/ (abri, cópia sem data) | O aviso é de "Wednesday, December 24" |
| Sequoia | https://www.nps.gov/seki/planyourvisit/road-conditions.htm, 20/12/2026 (abri [24/12]) | Generals Highway aberta, pode fechar com neve; nenhum aviso de tempestade |
| Marajó | https://www.oliberal.com/para/empresas-de-navegacao-suspendem-viagens-para-o-marajo-no-natal-e-ano-novo-1.1206325, 21/12/2026 (abri [24/12]) | As três empresas e as datas; a agência diz que outras fazem os mesmos trajetos |

# Fila 1: gravar já

### galapagos-national-park
Base: `seg-ajustes-3.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | …: mar calmo, água mais quente, sol forte e pancadas de chuva curtas. | …: água mais quente, sol forte e, em anos sem El Niño, pancadas de chuva curtas. |
| pt | estação quente: mar calmo e água morna | estação quente: água morna e mais chuva |
| pt | sem toque de recolher. Emergência: 911. | sem toque de recolher. O Equador também declarou emergência nacional de 90 dias pelo El Niño em 13 de dezembro de 2026. A chuva forte pode causar enchente, fechar estradas e atrasar ou cancelar voos, sobretudo na costa e em Galápagos. Na véspera, confira os avisos do parque e da companhia aérea. Emergência: 911. |
| en | …: calm seas, warmer water, strong sun and short showers. | …: warmer water, strong sun and, in years without El Niño, short showers. |
| en | warm season: calm seas and warm water | warm season: warm water and more rain |
| en | without a curfew. Emergency: 911. | without a curfew. Ecuador also declared a 90-day national emergency over El Niño on December 13, 2026. Heavy rain can cause floods, close roads and delay or cancel flights, above all on the coast and in Galápagos. The day before, check the notices from the park and the airline. Emergency: 911. |
| es | …: mar tranquilo, agua más cálida, sol fuerte y chubascos cortos. | …: agua más cálida, sol fuerte y, en años sin El Niño, chubascos cortos. |
| es | estación cálida: mar tranquilo y agua templada | estación cálida: agua templada y más lluvia |
| es | sin toque de queda. Emergencias: 911. | sin toque de queda. Ecuador también declaró una emergencia nacional de 90 días por El Niño el 13 de diciembre de 2026. La lluvia fuerte puede causar inundaciones, cerrar carreteras y retrasar o cancelar vuelos, sobre todo en la costa y en Galápagos. La víspera, consulta los avisos del parque y de la aerolínea. Emergencias: 911. |
| fr | … : mer calme, eau plus chaude, soleil intense et averses brèves. | … : eau plus chaude, soleil intense et, les années sans El Niño, averses brèves. |
| fr | saison chaude : mer calme et eau tiède | saison chaude : eau tiède et plus de pluie |
| fr | sans couvre-feu. Urgences : 911. | sans couvre-feu. L’Équateur a aussi déclaré une urgence nationale de 90 jours à cause d’El Niño le 13 décembre 2026. Les fortes pluies peuvent provoquer des inondations, fermer des routes et retarder ou annuler des vols, surtout sur la côte et aux Galápagos. La veille, consultez les avis du parc et de la compagnie aérienne. Urgences : 911. |

### manu-national-park
Base: `seg-leitura2b-1.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | Em junho de 2026 o governo prorrogou por 60 dias o estado de emergência em seis distritos de Madre de Dios, entre eles Tambopata, por garimpo ilegal, tráfico e crime. Não achamos se ainda vale: pergunte ao operador antes de escolher este roteiro. | Seis distritos de Madre de Dios, entre eles Tambopata, estão em estado de emergência por garimpo ilegal, tráfico e crime. O governo vem prorrogando a medida: o decreto de 22 de dezembro de 2026 soma mais 60 dias a partir de 27 de dezembro. A circulação pode ser limitada. Leve o passaporte e pergunte ao operador antes de escolher este roteiro. |
| pt | Em junho de 2026 o distrito estava em estado de emergência: veja | O distrito está em estado de emergência, que vem sendo prorrogado: veja |
| en | In June 2026 the government extended for 60 days the state of emergency in six districts of Madre de Dios, including Tambopata, because of illegal mining, trafficking and crime. We could not find whether it still applies: ask your operator before you choose this route. | Six districts of Madre de Dios, including Tambopata, are under a state of emergency because of illegal mining, trafficking and crime. The government keeps extending it: the decree of 22 December 2026 adds 60 more days from 27 December. Movement may be restricted. Carry your passport and ask your operator before you choose this route. |
| en | In June 2026 the district was under a state of emergency: see | The district is under a state of emergency that keeps being extended: see |
| es | En junio de 2026 el gobierno prorrogó por 60 días el estado de emergencia en seis distritos de Madre de Dios, entre ellos Tambopata, por minería ilegal, narcotráfico y delincuencia. No encontramos si sigue vigente: pregunta a tu operador antes de elegir esta ruta. | Seis distritos de Madre de Dios, entre ellos Tambopata, están en estado de emergencia por minería ilegal, narcotráfico y delincuencia. El gobierno viene prorrogando la medida: el decreto del 22 de diciembre de 2026 suma 60 días más desde el 27 de diciembre. La circulación puede limitarse. Lleva el pasaporte y pregunta a tu operador antes de elegir esta ruta. |
| es | En junio de 2026 el distrito estaba en estado de emergencia: mira | El distrito está en estado de emergencia, que se viene prorrogando: mira |
| fr | En juin 2026, le gouvernement a prolongé de 60 jours l’état d’urgence dans six districts de Madre de Dios, dont Tambopata, à cause de l’orpaillage illégal, du trafic de drogue et de la criminalité. Nous n’avons pas trouvé s’il est toujours en vigueur : demandez à votre opérateur avant de choisir cet itinéraire. | Six districts de Madre de Dios, dont Tambopata, sont en état d’urgence à cause de l’orpaillage illégal, du trafic de drogue et de la criminalité. Le gouvernement prolonge régulièrement la mesure : le décret du 22 décembre 2026 ajoute 60 jours à partir du 27 décembre. Les déplacements peuvent être limités. Gardez votre passeport sur vous et demandez conseil à votre opérateur avant de choisir cet itinéraire. |
| fr | En juin 2026, le district était en état d’urgence : voyez | Le district est en état d’urgence, une mesure régulièrement prolongée : voyez |

### santa-ana-volcano
Base: `seg-leitura2c-5.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | vale desde março de 2022 e é renovado todo mês; a última prorrogação achada vai até 26 de dezembro de 2026. | vale desde março de 2022 e vem sendo renovado a cada 30 dias: confira se continua antes de ir. |
| en | has been in force since March 2022 and is renewed every month; the latest extension found runs to 26 December 2026. | has been in force since March 2022 and keeps being renewed every 30 days: check whether it still applies before you go. |
| es | rige desde marzo de 2022 y se renueva cada mes; la última prórroga encontrada llega al 26 de diciembre de 2026. | rige desde marzo de 2022 y se viene renovando cada 30 días: comprueba si sigue vigente antes de ir. |
| fr | est en vigueur depuis mars 2022 et renouvelé chaque mois ; la dernière prolongation trouvée court jusqu’au 26 décembre 2026. | est en vigueur depuis mars 2022 et il est prolongé tous les 30 jours : vérifiez s’il s’applique encore avant de partir. |

### mount-bromo
Base: `seg-ajustes-3.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | O parque só deixa caminhar até o lago Ranu Kumbolo, e a trilha fecha em 31 de dezembro de 2026. | A trilha até o lago Ranu Kumbolo, o único trecho que o parque liberou, fecha a partir de 31 de dezembro de 2026, até novo anúncio. |
| en | The park only allows walking as far as Ranu Kumbolo lake, and the trail closes on December 31, 2026. | The trail to Ranu Kumbolo lake, the only stretch the park has allowed, is closed from December 31, 2026 until further notice. |
| es | El parque solo deja caminar hasta el lago Ranu Kumbolo, y el sendero cierra el 31 de diciembre de 2026. | El sendero al lago Ranu Kumbolo, el único tramo que el parque ha permitido, cierra desde el 31 de diciembre de 2026 y hasta nuevo aviso. |
| fr | Le parc n’autorise la marche que jusqu’au lac Ranu Kumbolo, et le sentier ferme le 31 décembre 2026. | Le sentier du lac Ranu Kumbolo, seul tronçon que le parc a autorisé, est fermé à partir du 31 décembre 2026 et jusqu’à nouvel ordre. |

### old-havana
Base: `havana-lei-eua.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | O aviso aos pilotos vai até 1º de janeiro de 2027 e já foi renovado várias vezes. | O aviso aos pilotos existe desde fevereiro de 2026 e vem sendo renovado: confira se continua antes de comprar. |
| en | The notice to pilots runs until 1 January 2027 and has already been renewed several times. | The notice to pilots has been in place since February 2026 and keeps being renewed: check whether it still applies before you buy. |
| es | El aviso a los pilotos llega hasta el 1 de enero de 2027 y ya se renovó varias veces. | El aviso a los pilotos existe desde febrero de 2026 y se viene renovando: comprueba si sigue vigente antes de comprar. |
| fr | L’avis aux pilotes court jusqu’au 1er janvier 2027 et a déjà été renouvelé plusieurs fois. | L’avis aux pilotes existe depuis février 2026 et il est régulièrement renouvelé : vérifiez s’il est toujours en vigueur avant d’acheter. |

### bwindi-mountain-gorillas
Base: `avisos-lancamento-1.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | não entra nos Estados Unidos, por uma regra válida até 9 de janeiro de 2027, que pode ser renovada. | não entra nos Estados Unidos. A regra vem sendo renovada por períodos de 30 dias desde maio de 2026: confira em cdc.gov antes de comprar a passagem. |
| en | cannot enter the United States, under a rule in force until 9 January 2027 that may be renewed. | cannot enter the United States. The rule has been renewed for 30 days at a time since May 2026: check cdc.gov before you buy your ticket. |
| es | no entra en Estados Unidos, por una regla válida hasta el 9 de enero de 2027, que puede renovarse. | no entra en Estados Unidos. La regla se viene renovando por períodos de 30 días desde mayo de 2026: consulta cdc.gov antes de comprar el pasaje. |
| fr | ne peut pas entrer aux États-Unis, selon une règle valable jusqu’au 9 janvier 2027 et renouvelable. | ne peut pas entrer aux États-Unis. La règle est renouvelée par périodes de 30 jours depuis mai 2026 : consultez cdc.gov avant d’acheter votre billet. |

### rwenzori-mountains
Base: `lote8-2.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | A regra foi renovada em 10 de dezembro, por 30 dias. | A regra vem sendo renovada por períodos de 30 dias desde maio de 2026: confira em cdc.gov antes de comprar a passagem. |
| en | The rule was renewed on 10 December, for 30 days. | The rule has been renewed for 30 days at a time since May 2026: check cdc.gov before you buy your ticket. |
| es | La regla se renovó el 10 de diciembre, por 30 días. | La regla se viene renovando por períodos de 30 días desde mayo de 2026: consulta cdc.gov antes de comprar el pasaje. |
| fr | La règle a été renouvelée le 10 décembre, pour 30 jours. | La règle est renouvelée par périodes de 30 jours depuis mai 2026 : consultez cdc.gov avant d’acheter votre billet. |

### sequoia-kings-canyon
Base: `lote11-1.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | Havia aviso de tempestade de 24 a 26 de dezembro de 2026. Não dirija durante a tempestade. | Tempestades de neve podem fechar estradas em poucas horas: veja a previsão e não dirija durante uma. |
| pt | Visit Sequoia: alerta de tempestade e correntes (24 a 26/12/2026) | Visit Sequoia: alertas do parque e correntes para neve |
| en | There was a storm advisory for 24 to 26 December 2026. Do not drive during a storm. | Snowstorms can close roads within hours: check the forecast and do not drive during one. |
| en | Visit Sequoia: storm and tyre chain alert (24 to 26/12/2026) | Visit Sequoia: park alerts and tyre chains |
| es | Había aviso de tormenta del 24 al 26 de diciembre de 2026. No conduzcas durante la tormenta. | Las tormentas de nieve pueden cerrar carreteras en pocas horas: mira el pronóstico y no conduzcas durante una. |
| es | Visit Sequoia: alerta de tormenta y cadenas (24 a 26/12/2026) | Visit Sequoia: alertas del parque y cadenas para la nieve |
| fr | Une alerte tempête courait du 24 au 26 décembre 2026. Ne conduisez pas pendant la tempête. | Les tempêtes de neige peuvent fermer des routes en quelques heures : consultez la météo et ne conduisez pas pendant une tempête. |
| fr | Visit Sequoia : alerte tempête et chaînes (24 au 26/12/2026) | Visit Sequoia : alertes du parc et chaînes à neige |

### marajo-island
Base: `refeitos-1.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | No Natal e no Ano-Novo, atenção: Banav, Master Motors e Navegação Ferreira avisaram que não navegam em 25 de dezembro de 2026 nem em 1º de janeiro de 2027; a agência estadual diz que outras empresas mantêm a rota. | No Natal e no Ano-Novo, confirme o barco com antecedência: Banav, Master Motors e Navegação Ferreira avisaram que não navegam em 25 de dezembro de 2026 nem em 1º de janeiro de 2027. A agência estadual diz que outras empresas mantêm a rota. |
| en | Take care at Christmas and New Year: Banav, Master Motors and Navegação Ferreira have said they will not sail on 25 December 2026 or 1 January 2027; the state agency says other companies keep the route. | At Christmas and New Year, confirm your boat well ahead: Banav, Master Motors and Navegação Ferreira announced no sailings on 25 December 2026 or 1 January 2027. The state agency says other companies keep the route. |
| es | En Navidad y Año Nuevo, atención: Banav, Master Motors y Navegação Ferreira avisaron de que no navegan el 25 de diciembre de 2026 ni el 1 de enero de 2027; la agencia del estado dice que otras empresas mantienen la ruta. | En Navidad y Año Nuevo, confirma el barco con antelación: Banav, Master Motors y Navegação Ferreira avisaron de que no navegan el 25 de diciembre de 2026 ni el 1 de enero de 2027. La agencia del estado dice que otras empresas mantienen la ruta. |
| fr | Attention à Noël et au Nouvel An : Banav, Master Motors et Navegação Ferreira ont annoncé qu’elles ne navigueraient ni le 25 décembre 2026 ni le 1er janvier 2027 ; l’agence de l’État dit que d’autres compagnies maintiennent la ligne. | À Noël et au Nouvel An, confirmez votre bateau à l’avance : Banav, Master Motors et Navegação Ferreira ont annoncé qu’elles ne navigueraient ni le 25 décembre 2026 ni le 1er janvier 2027. L’agence de l’État dit que d’autres compagnies maintiennent la ligne. |

# Fila 2: a partir de 26/12
**Só gravar se** o cuidado especial acabou em 25/12 às 10h de Brasília e não houve aviso novo. Conferir em https://www.data.jma.go.jp/eew/data/nceq/index.html e na página britânica do Japão. Se a data da página britânica mudou, corrigir "19 de dezembro de 2026".

### mount-fuji
Base: `e161-fuji.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | O Reino Unido não desaconselha nenhuma área. A página foi atualizada em 19 de dezembro de 2026, depois de um terremoto de magnitude 7,2 em Hokkaido. O alerta de novo tremor forte vai de Hokkaido a Chiba e não cita as províncias do Fuji. | O Reino Unido não desaconselha nenhuma área (19 de dezembro de 2026). Terremotos fortes podem acontecer em qualquer parte do Japão, como o de 18 de dezembro de 2026, perto de Hokkaido. Ligue os alertas do celular e, se sentir um tremor forte perto do mar, vá para um lugar alto na hora. |
| en | The United Kingdom does not advise against any area. Its page was updated on 19 December 2026, after a magnitude 7.2 earthquake in Hokkaido. The warning of another strong quake runs from Hokkaido to Chiba and does not name the prefectures around Fuji. | The United Kingdom does not advise against any area (19 December 2026). Strong earthquakes can happen anywhere in Japan, like the one near Hokkaido on 18 December 2026. Turn on the alerts on your phone and, if you feel strong shaking near the sea, go to high ground at once. |
| es | El Reino Unido no desaconseja ninguna zona. Su página se actualizó el 19 de diciembre de 2026, tras un terremoto de magnitud 7,2 en Hokkaido. La alerta de otro temblor fuerte va de Hokkaido a Chiba y no cita las prefecturas del Fuji. | El Reino Unido no desaconseja ninguna zona (19 de diciembre de 2026). Puede haber terremotos fuertes en cualquier parte de Japón, como el del 18 de diciembre de 2026 cerca de Hokkaido. Activa las alertas del móvil y, si sientes un temblor fuerte cerca del mar, ve enseguida a un lugar alto. |
| fr | Le Royaume-Uni ne déconseille aucune zone. Sa page a été mise à jour le 19 décembre 2026, après un séisme de magnitude 7,2 à Hokkaido. L’alerte d’une nouvelle forte secousse va de Hokkaido à Chiba et ne cite pas les préfectures du Fuji. | Le Royaume-Uni ne déconseille aucune zone (19 décembre 2026). De forts séismes peuvent se produire partout au Japon, comme celui du 18 décembre 2026 près de Hokkaido. Activez les alertes de votre téléphone et, si vous ressentez une forte secousse près de la mer, gagnez aussitôt un point élevé. |

### kyoto-nara
Base: `correcoes-lote10-3.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | O Reino Unido não desaconselha nenhuma área. A página foi atualizada em 19 de dezembro de 2026, depois de um terremoto de magnitude 7,2 em Hokkaido, no norte. O alerta de novo tremor vai de Hokkaido a Chiba e não inclui Kyoto nem Nara. | O Reino Unido não desaconselha nenhuma área (19 de dezembro de 2026). Terremotos fortes podem acontecer em qualquer parte do Japão, como o de 18 de dezembro de 2026, perto de Hokkaido. Ligue os alertas do celular e, se sentir um tremor forte perto do mar, vá para um lugar alto na hora. |
| en | The United Kingdom does not advise against any area. Its page was updated on 19 December 2026, after a magnitude 7.2 earthquake in Hokkaido, in the north. The warning of another quake runs from Hokkaido to Chiba and does not include Kyoto or Nara. | The United Kingdom does not advise against any area (19 December 2026). Strong earthquakes can happen anywhere in Japan, like the one near Hokkaido on 18 December 2026. Turn on the alerts on your phone and, if you feel strong shaking near the sea, go to high ground at once. |
| es | El Reino Unido no desaconseja ninguna zona. Su página se actualizó el 19 de diciembre de 2026, tras un terremoto de magnitud 7,2 en Hokkaido, en el norte. La alerta de otro temblor va de Hokkaido a Chiba y no incluye Kioto ni Nara. | El Reino Unido no desaconseja ninguna zona (19 de diciembre de 2026). Puede haber terremotos fuertes en cualquier parte de Japón, como el del 18 de diciembre de 2026 cerca de Hokkaido. Activa las alertas del móvil y, si sientes un temblor fuerte cerca del mar, ve enseguida a un lugar alto. |
| fr | Le Royaume-Uni ne déconseille aucune zone. Sa page a été mise à jour le 19 décembre 2026, après un séisme de magnitude 7,2 à Hokkaido, dans le nord. L’alerte d’une nouvelle secousse va de Hokkaido à Chiba et n’inclut ni Kyoto ni Nara. | Le Royaume-Uni ne déconseille aucune zone (19 décembre 2026). De forts séismes peuvent se produire partout au Japon, comme celui du 18 décembre 2026 près de Hokkaido. Activez les alertes de votre téléphone et, si vous ressentez une forte secousse près de la mer, gagnez aussitôt un point élevé. |

### kumano-kodo
Base: `lote8-1.json`

| Língua | Antes | Depois |
|---|---|---|
| pt | O Reino Unido não desaconselha nenhuma área. A página foi atualizada em 19 de dezembro de 2026, depois de um terremoto de magnitude 7,2 em Hokkaido, no norte. O alerta de novo tremor vai de Hokkaido a Chiba e não inclui Wakayama. | O Reino Unido não desaconselha nenhuma área (19 de dezembro de 2026). Terremotos fortes podem acontecer em qualquer parte do Japão, como o de 18 de dezembro de 2026, perto de Hokkaido. Ligue os alertas do celular e, se sentir um tremor forte perto do mar, vá para um lugar alto na hora. |
| en | The United Kingdom does not advise against any area. Its page was updated on 19 December 2026, after a magnitude 7.2 earthquake in Hokkaido, in the north. The warning of another quake runs from Hokkaido to Chiba and does not include Wakayama. | The United Kingdom does not advise against any area (19 December 2026). Strong earthquakes can happen anywhere in Japan, like the one near Hokkaido on 18 December 2026. Turn on the alerts on your phone and, if you feel strong shaking near the sea, go to high ground at once. |
| es | El Reino Unido no desaconseja ninguna zona. Su página se actualizó el 19 de diciembre de 2026, tras un terremoto de magnitud 7,2 en Hokkaido, en el norte. La alerta de otro temblor va de Hokkaido a Chiba y no incluye Wakayama. | El Reino Unido no desaconseja ninguna zona (19 de diciembre de 2026). Puede haber terremotos fuertes en cualquier parte de Japón, como el del 18 de diciembre de 2026 cerca de Hokkaido. Activa las alertas del móvil y, si sientes un temblor fuerte cerca del mar, ve enseguida a un lugar alto. |
| fr | Le Royaume-Uni ne déconseille aucune zone. Sa page a été mise à jour le 19 décembre 2026, après un séisme de magnitude 7,2 à Hokkaido, dans le nord. L’alerte d’une nouvelle secousse va de Hokkaido à Chiba et ne comprend pas Wakayama. | Le Royaume-Uni ne déconseille aucune zone (19 décembre 2026). De forts séismes peuvent se produire partout au Japon, comme celui du 18 décembre 2026 près de Hokkaido. Activez les alertes de votre téléphone et, si vous ressentez une forte secousse près de la mer, gagnez aussitôt un point élevé. |

# Filtro "quando ir" (não apliquei)
- **Onde:** `v1/quando/meses-3-pt.json`, `-en`, `-es` e `-fr`, item `galapagos-national-park`, campo `k`. Quem lê é `v1/quando/quando-1.0.1.js`.
- **De onde vem:** o texto é copiado da **legenda dos meses do guia publicado**, todo dia às 5h20 de Brasília (`.github/workflows/quando.yml`). A fila 1 já troca essa legenda. Depois de publicar o guia, o filtro se corrige sozinho; para não esperar, rodar "Quando ir" à mão. Corrigir só o JSON não adianta: a rodada seguinte devolve o erro.

| Língua | Atual | Correção |
|---|---|---|
| pt | estação quente: mar calmo e água morna | estação quente: água morna e mais chuva |
| en | warm season: calm seas and warm water | warm season: warm water and more rain |
| es | estación cálida: mar tranquilo y agua templada | estación cálida: agua templada y más lluvia |
| fr | saison chaude : mer calme et eau tiède | saison chaude : eau tiède et plus de pluie |

- O filtro ainda marca dezembro a maio como melhores meses de Galápagos. Com o El Niño forte, isso pede decisão: não mexi.

# Volunteer Point: proposta, fora da fila
"Cerca de 1.200 adultos" vem de empresas de cruzeiro (Holland America, busca), não de contagem. A Falklands Conservation conta filhotes e estima casais:
- Relatório 2025/2026: **782 filhotes** em 15/10/2025, contra 882 na temporada anterior; cerca de 1.500 casais nas ilhas, mais de 95% neste lugar, estimativa de estudo de 2012. https://falklandsconservation.com/wp-content/uploads/2026/07/Kuepfer-Stanworth-2026-FISMP-2025_26_FINAL-1.pdf (abri [23/12])
- Relatório da temporada de 2020: 1.000 a 1.500 casais nas ilhas. https://rsis.ramsar.org/RISapp/files/49144338/documents/GB1104_lit230120.pdf (abri)

| Língua | No lugar de "são cerca de 1.200 adultos, além de centenas de filhotes" |
|---|---|
| pt | A colônia de pinguins-rei é a maior das ilhas. As estimativas falam em 1.000 a 1.500 casais no arquipélago, mais de 95% deles aqui. Em outubro de 2025, a Falklands Conservation contou 782 filhotes. |
| en | The king penguin colony is the largest in the islands. Estimates put the archipelago at 1,000 to 1,500 pairs, more than 95% of them here. In October 2025, Falklands Conservation counted 782 chicks. |
| es | La colonia de pingüinos rey es la mayor de las islas. Las estimaciones hablan de 1.000 a 1.500 parejas en el archipiélago, más del 95% de ellas aquí. En octubre de 2025, Falklands Conservation contó 782 pichones. |
| fr | La colonie de manchots royaux est la plus grande des îles. Les estimations parlent de 1 000 à 1 500 couples dans l’archipel, dont plus de 95 % ici. En octobre 2025, Falklands Conservation a compté 782 poussins. |

Trocar também o número grande "~1.200, pinguins-rei adultos, além dos filhotes" por **782**: pt "filhotes de pinguim-rei contados em outubro de 2025"; en "king penguin chicks counted in October 2025"; es "pichones de pingüino rey contados en octubre de 2025"; fr "poussins de manchot royal comptés en octobre 2025". E o nome da fonte da Holland America, que repete o 1.200. Ficou fora da fila porque a cópia mais nova do guia no repositório é de 22/12, anterior a uma gravação que mexeu nos corpos: falta ler o texto atual.

# Teotihuacan: o guia está certo, nada a trocar
- O guia não manda subir. Diz, nas 4 línguas, que não se sobe nas pirâmides, que a do Sol é proibida e que a da Lua fechou de novo em abril de 2026.
- INAH, boletim 166, 21/04/2026: a Pirâmide da Lua fica fechada até novo aviso. https://www.inah.gob.mx/images/boletines/2026/166/Boletin_166.pdf (abri [24/12])
- INAH, boletim 106, 13/03/2026, regras do equinócio de 2026: proibido subir a do Sol e fazer atividades sobre as bases. https://www.inah.gob.mx/images/boletines/2026/106/Boletin_106.pdf (abri [23/12])
- Não achei boletim de reabertura até 24/12 (busca). Uma notícia com data de 5/12/2026 no alto fala da reabertura da pandemia: a data é a do dia da leitura.

# O que não conferi
- O CMS de hoje e as páginas em tela. O teste foi só no repositório: cada "antes" aparece exatamente uma vez na base, nas 48 combinações de guia e língua.
- A 58ª prorrogação de El Salvador, os avisos aos pilotos de Cuba na fonte direta, o estado de exceção no Equador e a data de 25/2 do Canadá, que ficou como estava em Rwenzori.
- Inglês, espanhol e francês foram relidos por mim, não por falante nativo.
