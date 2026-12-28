# Conferência de 28/12/2026: saúde, resgate e lei

Cada link foi pedido hoje com o WebFetch. A ferramenta lê a página e devolve um resumo, muitas vezes de uma cópia guardada: a coluna "Cópia" mostra a data dela. Falta uma pessoa abrir no navegador as frases de saúde.

CERTO: a frase bate. MUDAR: a frase não batia ou dizia mais do que a página; já troquei nas 4 línguas (`correcoes.py`). Os originais continuam em `../links.json`.

## Saúde

| Link | O que diz | Cópia | Resultado |
|---|---|---|---|
| [Certificado Internacional de Vacinação e Profilaxia (CIVP)](<https://www.gov.br/pt-br/servicos/obter-o-certificado-internacional-de-vacinacao-e-profilaxia>) | Gratuito, prova a vacina de febre amarela, prestado pela Anvisa; não lista os países. Modificada em 24/04/2026. | 28/12/2026 | CERTO |
| [Saúde do Viajante](<https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/s/saude-do-viajante>) | Vacinas e cuidados no Brasil e fora; consulta médica de 4 a 8 semanas antes. Sem data própria. | 05/12/2026 | MUDAR |
| [Travelers’ Health](<https://wwwnc.cdc.gov/travel>) | Tem alertas de saúde e lista de destinos. A cópia lida mostrava avisos de 2024 e nada sobre calendário de vacinas. | sem data, conteúdo de 2024 | MUDAR |
| [TravelHealthPro: Country Information](<https://travelhealthpro.org.uk/countries>) | Vacinas e surtos; a ficha do Brasil, aberta à parte, traz malária e mal de altitude. | ao vivo | CERTO |
| [Travel advice](<https://www.who.int/travel-advice>) | Riscos de doenças e exigências de vacina por país (lista de 2022). Línguas: en, ar, zh, es. | 26/12/2026 | CERTO |
| [Animais Peçonhentos](<https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/a/animais-peconhentos>) | Diz o que fazer e o que evitar; mandar para CIATox ou pronto-socorro; Samu 192 e Bombeiros 193. | 27/12/2026 | CERTO |
| [Hospitais de referência: Pontos Estratégicos de Soro Antiveneno](<https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/a/animais-peconhentos/hospitais-de-referencia>) | Lista por estado, um arquivo cada. Atualizada em 24/07/2026. "Ligue para confirmar" é conselho nosso, a página não diz. | 27/11/2026 | CERTO |
| [Disque-Intoxicação](<https://www.gov.br/anvisa/pt-br/assuntos/agrotoxicos/disque-intoxicacao>) | 0800 722 6001, gratuito, 24 horas, qualquer tipo de intoxicação. Modificada em 11/01/2023. Não fala em centro de toxicologia. | 27/12/2026 | MUDAR |
| [Snakebite envenoming](<https://www.who.int/health-topics/snakebite>) | Sinais e primeiros socorros; não diz onde há soro. | ao vivo | MUDAR |
| [Rabies](<https://www.who.int/news-room/fact-sheets/detail/rabies>) | Lavar com água e sabão por pelo menos 15 minutos e procurar atendimento na hora. Ficha de 17/09/2026. | 28/12/2026 | MUDAR |
| [DAN World: Contact](<https://world.dan.org/about-dan/contact/>) | Linhas 24 horas, com número em português para o Brasil. "Ligue primeiro para o socorro local" é conselho nosso, a página não diz. | 28/12/2026 | CERTO |
| [Guidelines for flying after diving](<https://dan.org/health-medicine/health-resource/health-safety-guidelines/guidelines-for-flying-after-diving/>) | Mínimo de 12 h depois de um mergulho simples e 18 h depois de vários; o risco não some. | 28/12/2026 | CERTO |
| [Decompression illness](<https://dan.org/health-medicine/health-resources/diseases-conditions/decompression-illness/>) | Sinais e primeiros socorros; procurar ajuda mesmo que os sintomas pareçam resolvidos. | ao vivo | MUDAR |
| [Mountain Medical Papers](<https://www.theuiaa.org/mountain-medicine/medical-advice/>) | Altitude, água, remédios, expedições; 15 línguas. Só a lista de línguas mudou. | ao vivo | MUDAR |
| [High-altitude travel and altitude illness (Yellow Book)](<https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html>) | Descer se piorar, mas prevê tratar com oxigênio no lugar em alguns casos. "Nenhum remédio substitui descer" era forte demais. Página de 23/04/2025. | 28/12/2026 | MUDAR |
| [Water disinfection for travelers (Yellow Book)](<https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/water-disinfection-for-travelers.html>) | Compara os cinco métodos; carvão ativado retém químicos e a maioria dos metais pesados. Página de 23/04/2025. | 28/12/2026 | CERTO |
| [Hypothermia](<https://www.nhs.uk/conditions/hypothermia/>) | Sinais e como aquecer; telefone 999. A revisão da página venceu em 09/06/2026. | 28/12/2026 | CERTO |
| [Frostbite](<https://www.nhs.uk/conditions/frostbite/>) | Dedos das mãos e dos pés, nariz e orelhas; não esfregar nem aquecer no fogo. Revista em 09/06/2025. | 27/12/2026 | CERTO |
| [Heat exhaustion and heatstroke](<https://www.nhs.uk/conditions/heat-exhaustion-and-heatstroke/>) | Separa exaustão de insolação; insolação é emergência. Revista em 28/05/2026. | ao vivo | CERTO |
| [Cold water shock](<https://rnli.org/safety/know-the-risks/cold-water-shock>) | Relaxar, flutuar, depois pedir ajuda ou nadar; atinge jovens saudáveis. Não fala de quem nada bem. | ao vivo | MUDAR |
| [First aid](<https://www.ifrc.org/our-work/health-and-care/first-aid>) | Cursos gratuitos em en, fr, es e guias em PDF. Só a lista de línguas mudou. | 28/12/2026 | MUDAR |
| [European Air Quality Index](<https://airindex.eea.europa.eu/>) | Índice por hora e previsão de 48 horas. O conselho de seguir o médico é nosso. | 08/11/2026 | CERTO |
| [The ultraviolet (UV) index](<https://www.who.int/news-room/questions-and-answers/item/radiation-the-ultraviolet-(uv)-index>) | Proteção por faixa. Altitude, neve, água e nuvem vêm de outra página da OMS: https://www.who.int/news-room/fact-sheets/detail/ultraviolet-radiation | 27/12/2026 | CERTO |
| [Lightning Safety Tips](<https://www.weather.gov/safety/lightning-tips>) | A página inicial não trazia a conduta. A de dicas traz: https://www.weather.gov/safety/lightning-tips . Troquei o endereço. | 26/12/2026 | MUDAR |
| [Rip Current Safety](<https://www.weather.gov/safety/ripcurrent>) | Avisos e vídeos; o texto da página não ensina a sair da corrente. | 24/12/2026 | MUDAR |
| [U.S. Tsunami Warning System](<https://www.tsunami.gov/>) | Boletins e avisos. A conduta foi conferida em https://www.weather.gov/safety/tsunami-during : não esperar o aviso oficial. | 28/12/2026 | CERTO |
| [NASA Eclipse Web Site](<https://eclipse.gsfc.nasa.gov/>) | Mapas e datas. O filtro foi conferido em https://science.nasa.gov/eclipses/safety/ : óculos escuros comuns não servem. | 22/12/2026 | CERTO |

## Resgate e avalanche

| Link | O que diz | Cópia | Resultado |
|---|---|---|---|
| [Salvamar Brasil: contatos](<https://www.marinha.mil.br/salvamarbrasil/node/74>) | 185 para emergências marítimas e fluviais; contatos por região e Salvaero. Atualizada em 13/03/2025. | 28/12/2026 | CERTO |
| [Emergency 406 MHz beacons](<https://www.sarsat.noaa.gov/emergency-406-beacons/>) | Três tipos de baliza e por que registrar; só cita o registro dos Estados Unidos. | ao vivo | MUDAR |
| [Beacons](<https://beacons.org.nz/>) | Compra, aluguel e registro gratuito; não diz quando acionar. | ao vivo | MUDAR |
| [Life Saving Signals](<https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/1035412/Life_Saving_Signals.pdf>) | Sinais internacionais entre quem pede socorro, navios, aeronaves e equipes. Sem data. | 27/12/2026 | CERTO |
| [What’s 112 all about?](<https://eena.org/about-112/whats-112-all-about/>) | Onde vale o 112 e o que dizer. | 28/12/2026 | CERTO |
| [International Commission for Alpine Rescue (ICAR)](<https://www.alpine-rescue.org/>) | Recomendações e avisos de equipamento; é uma rede de equipes. | 28/12/2026 | CERTO |
| [SafeTravel Iceland](<https://safetravel.is/>) | Alertas, condições e envio do plano de viagem; ICE-SAR. | 28/12/2026 | CERTO |
| [European Avalanche Warning Services (EAWS)](<https://www.avalanches.org/>) | Serviços da Europa, mapa dos boletins e página da escala; não explica os graus ali. | 27/12/2026 | MUDAR |
| [Avalanche bulletin and snow situation](<https://www.slf.ch/en/avalanche-bulletin-and-snow-situation/>) | Boletim, mapas de neve e medições; en, de, fr, it. | ao vivo | CERTO |
| [Avalanche.org](<https://avalanche.org/>) | Junta a informação dos centros de previsão. | 28/12/2026 | MUDAR |
| [New Zealand Avalanche Advisory](<https://www.avalanche.net.nz/>) | Previsão e nível de perigo; a página lida não fala em região. | 28/12/2026 | MUDAR |

## Lei, licença e conduta

| Link | O que diz | Cópia | Resultado |
|---|---|---|---|
| [Visitar unidades de conservação federais](<https://www.gov.br/pt-br/servicos/visitar-unidades-de-conservacao-federais>) | Oito unidades com agendamento. Modificada em 25/08/2026. | 15/11/2026 | MUDAR |
| [Travel in Svalbard](<https://www.sysselmesteren.no/en/travel-in-svalbard/>) | O que pede aviso ou licença; meio de afugentar ursos é obrigatório fora dos povoados. | 28/12/2026 | MUDAR |
| [CITES](<https://cites.org/eng>) | Não explica as licenças na página inicial; "What is CITES?" diz que a proteção vale para vivos e produtos. | sem data | MUDAR |
| [Orientações sobre interações com mamíferos aquáticos](<https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/mamiferos-aquaticos/orientacoes-sobre-interacoes-com-pessoas/orientacoes-sobre-interacoes-com-mamiferos-aquaticos>) | Conduta sem distâncias e sem portaria. Atualizada em 16/04/2025. | 15/10/2026 | MUDAR |
| [Guia Vem Passarinhar](<https://www.gov.br/icmbio/pt-br/assuntos/observacao-de-aves/Guia_Vem_Passarinhar_20251.pdf>) | Canto gravado permitido, menos perto de ninho ativo; unidades federais. Maio de 2025. | sem data | CERTO |
| [Marine life viewing guidelines](<https://www.fisheries.noaa.gov/topic/marine-life-viewing-guidelines>) | Só algumas distâncias são lei; as outras são recomendação. | 19/12/2026 | MUDAR |
| [7 ways to safely watch wildlife](<https://www.nps.gov/subjects/watchingwildlife/7ways.htm>) | Sete dicas; a distância muda com o parque. | 26/12/2026 | CERTO |
| [Visitor site guidelines](<https://www.ats.aq/devAS/Ats/VisitorSiteGuidelines?lang=e>) | Instruções práticas para os sítios mais visitados; não fala de autorização. | ao vivo | MUDAR |
| [Code of Ethics](<http://uis-speleo.org/wp-content/uploads/2020/03/Code-of-Ethics-of-the-UIS-English-Language.pdf>) | Autorização antes de sair de casa, lei local, cavernas sagradas. | ao vivo | MUDAR |
| [Sociedade Brasileira de Espeleologia](<https://www.cavernas.org.br/>) | Formação, cadastro e espeleorresgate; não fala de autorização. | ao vivo | MUDAR |
| [Solicitar autorização para ingresso em Terra Indígena](<https://www.gov.br/pt-br/servicos/solicitar-autorizacao-para-ingresso-em-terra-indigena>) | Só estudo e pesquisa, com aceite da comunidade e da Funai; turismo tem serviço próprio. Modificada em 15/12/2025. | 17/12/2026 | MUDAR |
| [Declaration on the Rights of Indigenous Peoples](<https://www.ohchr.org/en/indigenous-peoples/un-declaration-rights-indigenous-peoples>) | Adotada em 13/09/2007; padrões mínimos. A página não fala de terra nem de imagem. | 27/12/2026 | MUDAR |
| [Underwater Cultural Heritage](<https://www.unesco.org/en/underwater-heritage>) | Pelo menos cem anos debaixo d’água. "Não retire nada" é conselho nosso. | 21/12/2026 | MUDAR |
| [Leave No Trace: 7 Principles](<https://lnt.org/pt/why/7-principles/>) | Sete princípios, em português. | ao vivo | CERTO |

## Tentados de novo e não abertos

| Link | O que diz | Cópia | Resultado |
|---|---|---|---|
| [Portal Consular: alertas](<https://www.gov.br/mre/pt-br/assuntos/portal-consular/alertas-e-noticias/alertas>) | Mostrou teste de "não sou robô". Não contornei. | 28/12/2026 | NÃO CONSEGUI ABRIR |
| [Drones](<https://www.gov.br/anac/pt-br/assuntos/drones>) | Mostrou teste de "não sou robô". Não contornei. | 27/10/2026 | NÃO CONSEGUI ABRIR |
| [Avalanche Canada](<https://avalanche.ca/>) | Página vazia sem JavaScript. | 28/12/2026 | NÃO CONSEGUI ABRIR |
| [Meteoalarm](<https://www.meteoalarm.org/>) | Veio ilegível. | 28/12/2026 | NÃO CONSEGUI ABRIR |
| [Servicio Meteorológico Nacional](<https://www.smn.gob.ar/>) | O site recusou. | sem cópia | NÃO CONSEGUI ABRIR |
| [Senamhi Perú](<https://www.gob.pe/senamhi>) | O site recusou. | sem cópia | NÃO CONSEGUI ABRIR |

## Segunda leitura (28/12/2026, noite)

Textos relidos nas 4 línguas (`segunda_leitura.py`). Reabertos nesta leitura: Animais Peçonhentos, Snakebite envenoming, Rip Current Safety, Severe Weather Information Centre, Travel in Svalbard, Heat exhaustion and heatstroke, Cold water shock e Leave No Trace (en, pt já conferido, es e fr). O que mudou por causa da fonte: Animais Peçonhentos agora manda ao pronto-socorro e dá os telefones 192 e 193, como a página; Snakebite envenoming diz para levar a pessoa logo a um serviço de saúde; os vulcões do Chile não citam mais a Conaf; a frase das baleias só fala da mudança de agosto de 2026.

A página de parques da Conaf (Chile) saiu até alguém confirmar: abriu com a lista vazia e as áreas protegidas estão mudando de órgão.

## Baleias

O texto da Portaria Conjunta Ibama/ICMBio 4, de 7 de agosto de 2026, não foi lido: o Diário Oficial não permite leitura automática e a página de legislação do ICMBio (cópia de 01/12/2026) ainda mostra a regra de 1996. A lista de leis de fauna da Secretaria de Meio Ambiente de Mato Grosso, aberta hoje, confirma que a portaria existe e diz que foi alterada pela Portaria Conjunta 6, de 17 de setembro de 2026: <https://www.sema.mt.gov.br/site/phocadownload/Fauna_RecursosPesqueiros/FAUNA%20e%20PESCA%20-%20Legislacao%20Federal.pdf>. Uma segunda fonte, o Atlas Público, também noticia a portaria de agosto e a troca da regra de 1996: <https://atlaspublico.com.br/noticias/ibama-e-icmbio-editam-nova-regra-para-observacao-de-78988>. Por isso a página não dá distância nenhuma.

## Aurora

O endereço antigo, <https://www.swpc.noaa.gov/products/aurora-30-minute-forecast>, leva ao novo, <https://www.spaceweather.gov/products/aurora-30-minute-forecast>, que abriu (cópia de 27/12/2026): previsão de 30 a 90 minutos, nos dois polos. CERTO.

## O que não foi reaberto hoje por mim

Os outros links da página (tempo, parques, mapas, céu, plantas) ficaram com a leitura da rodada anterior, do mesmo dia. São 65 dos 118.
