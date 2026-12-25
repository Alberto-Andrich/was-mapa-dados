# "Antes de embarcar": passar de 213 para 222 (bloco 3)

Preparado em 25/12/2026. Nada foi publicado, gravado no Webflow nem enviado ao GitHub. **Segunda leitura feita em 25/12/2026: os 9 aprovados, 8 com correção (ver `SEGUNDA-LEITURA-BLOCO3.md`, que vale onde diferir deste texto).**

**Entram 9:** Santa Helena (com Ascensão e Tristão da Cunha), Geórgia do Sul e Sandwich do Sul, Svalbard e Jan Mayen, Pitcairn, Montserrat, Åland, Jersey, Guernsey, Ilha de Man.
**Fica de fora: Anguila.** O site do governo não deixa robô ler o PDF com a lista de vistos (e uma decisão de 2024 mandou mudar essa lista). Sem ela, quase todo passaporte, o brasileiro também, ficaria "não confirmado". Para incluir: alguém abre a lista em gov.ai no navegador e manda o arquivo.

O teaser NÃO muda ("200+" continua certo).

## 1. O que subir (todos novos; nenhum nome existia)
Primeiro envio:
- `v1/burocracia/territorios-3.json` (23 fichas: as 14 de antes, iguais, e 9 novas)
- `v1/burocracia/territorios-3.geojson`
- `v1/burocracia/minimapas-territorios-3.json`
- `v1/burocracia/burocracia-1.0.27.js`

Segundo envio: `ferramentas/burocracia/bloco3.py`, a segunda leitura e este arquivo. Mexer nessa pasta dispara a rotina `burocracia.yml`, que só reescreve `dados.json` e `paises.geojson`.

## 2. Ordem
1. Segunda leitura: feita. Correção antes de publicar: ver item 6.
2. Primeiro envio; abrir os 4 endereços no Worker.
3. Reler o rodapé de cada página e trocar só o número da versão para `burocracia-1.0.27.js`: `/travel-requirements` (6b2740e198044dd0f43c036a) e as 8 fichas (Nepal, Tanzânia, Argentina, Islândia, Quênia, Austrália, Indonésia, Canadá). Peru e Chile: não mexer. A página principal já basta para os territórios (`?pais=sh`, gs, sj, pn, ms, ax, je, gg, im). Guardar antes e depois em `backup-webflow/`.
4. Publicar só o espelho e conferir: "222 países e territórios"; `?pais=gs` (munição), `?pais=sj` (mapa abre no Ártico), `?pais=sh` ("Permissão na chegada"); claro e escuro.
5. Com o sim do Alberto, publicar no domínio.

## 3. Desfazer
Rodapés de volta para a versão que cada página tinha (1.0.26 nas 8 fichas; na principal pode ser 1.0.25: reler antes de gravar). Os arquivos novos podem ficar no Worker sem uso.

## 4. O que mudou no js (1.0.26 para 1.0.27)
Lê os três arquivos `-3`; rótulo novo "Permissão na chegada"; território que não está em `paises-geo.json` usa o ponto da própria ficha (sem isso, o mapa de Svalbard abria na África).

## 5. Erros do rascunho corrigidos
- **Geórgia do Sul:** usava um tipo de regra que a página não conhece (apareceria "Não confirmado"); faltavam o aviso de munição não detonada, os 14 dias e a distância das estações baleeiras.
- **Montserrat:** quase tudo era "não confirmado"; a lista está na lei. Brasileiro entra sem visto. Chega-se também por Sint Maarten, não só por Antígua.
- **Jersey, Guernsey, Man:** copiavam da ficha do Reino Unido multa, seguro (serviço de saúde britânico), volta e dinheiro. Não há prova de que valham lá: agora "confirme no consulado". O selo de britânicos e irlandeses dizia "UE e EEE".
- **Svalbard:** faltavam ursos-polares e a exigência de passaporte biométrico na passagem pela Noruega.
- **Santa Helena:** a lista de 2017 foi trocada pela página atual do e-visa (111 passaportes, os mesmos); entrou a dúvida da febre amarela.
- **Pitcairn:** entraram validade do passaporte, saída no mesmo navio e declaração na chegada.

## 6. Refazer os dados
`python3 ferramentas/burocracia/territorios.py 3 <pasta Natural Earth>` (precisa de shapely; `50m_admin_0_countries.geojson` e `10m_admin_0_map_units.geojson`, sem o prefixo `ne_`, do GitHub nvkelso/natural-earth-vector). Depois, copiar a entrada `gl` de `minimapas-territorios-2.json` para o `-3`: ao refazer, o desenho de Svalbard no canto do mini mapa da Groenlândia muda em alguns traços. Publicado o 3, nunca regravar: usar o 4.

## 7. Fontes
Abertas em 25/12/2026 por WebFetch, que resume a página e às vezes entrega cópia guardada: a data abaixo é a da cópia, quando apareceu, e é a que a ficha mostra.

| Território | Fonte | Data | O que sustenta |
|---|---|---|---|
| Santa Helena | [E-visa, perguntas](https://evisa.sainthelena.gov.sh/faq) | 25/12 | lista de 111, antecedentes, prazo de até 6 semanas |
| | [Reino Unido, entrada](https://www.gov.uk/foreign-travel-advice/st-helena-ascension-and-tristan-da-cunha/entry-requirements) | 19/12 | permissão, 183 dias, 20 libras, seguro, passaporte |
| | [Reino Unido, segurança](https://www.gov.uk/foreign-travel-advice/st-helena-ascension-and-tristan-da-cunha/safety-and-security) | 25/12 | Tristão: guia, acampar, Gough |
| | [Governo de Ascensão](https://www.ascension.gov.ac/travel-and-shipping/immigration) | 24/12 | e-visa, 14 dias |
| Geórgia do Sul | [Permissão](https://gov.gs/entry-control-order-permit-application/), [documentos](https://gov.gs/documents_visitors/), [como visitar](https://gov.gs/how-to-visit/) | 25/12 | 250 libras, 40 dias, prazos, seguro, noites em terra |
| | [Reino Unido, segurança](https://www.gov.uk/foreign-travel-advice/south-georgia-and-south-sandwich-islands/safety-and-security) | 18/10 | munição, estações baleeiras |
| Svalbard | Governador: [entrada](https://www.sysselmesteren.no/en/entry-and-residence/), [vistos](https://www.sysselmesteren.no/en/visas-and-immigration/) | 24/12 | sem visto, duas entradas, meios de vida |
| | Governador: [pedidos](https://www.sysselmesteren.no/en/travel-in-svalbard/application-and-registration-requirement-for-trips-to-svalbard/), [viagem](https://www.sysselmesteren.no/en/travel-in-svalbard/) | 25/12 | 4 semanas, seguro por zona, ursos |
| Jan Mayen | [Guia do comandante, 2024](https://old.aeco.no/wp-content/uploads/2024/06/guidelines-for-ship-calls-and-visitors-to-jan-mayen-2024.pdf) | 25/12 | autorização, desembarque, resgate |
| Pitcairn | [Governo](https://www.government.pn/immigration) | 25/12 | 14 dias, mesmo navio, longa duração |
| | [Reino Unido](https://www.gov.uk/foreign-travel-advice/pitcairn-island/entry-requirements) | 11/12 | passaporte, seguro, febre amarela |
| | [Lei, edição de 2014](https://pacliirms.paclii.org/pn/legis/consol_act/ico281.pdf) | 25/12 | navios, taxa de desembarque |
| Montserrat | [Lei, edição de 01/01/2025](https://parliament.ms/wp-content/uploads/2026/05/13.01-Immigration-Act.pdf) | 25/12 | lista de dispensados |
| | [E-visa](https://www.immigration.ms/) (24/12), [formulário](https://www.travelmontserrat.gov.ms/en) (25/12) | | 50 dólares; 72 horas |
| | [Reino Unido](https://www.gov.uk/foreign-travel-advice/montserrat/entry-requirements) (22/12), [segurança](https://www.gov.uk/foreign-travel-advice/montserrat/safety-and-security) (11/11), [Canadá](https://travel.gc.ca/destinations/montserrat) (25/12), [saúde](https://travelhealthpro.org.uk/countries/montserrat) (25/12) | | rotas, vulcão, volta, febre amarela |
| Åland | [Info Norden, passaporte](https://www.norden.org/en/info-norden/passport-requirements-travel-aland) (20/12), [alfândega](https://www.norden.org/en/info-norden/customs-regulations-aland), [governo da Finlândia](https://um.fi/the-special-status-of-the-aland-islands) (25/12) | | regra da Finlândia, imposto |
| Jersey | [ETA](https://www.gov.je/Travel/InformationAdvice/Visitors/Pages/GetETA.aspx), [documentos](https://www.gov.je/travel/informationadvice/visitors/pages/visapassportrequirements.aspx) | 25/12 | ETA, visto, franceses |
| Guernsey | [Imigração](https://www.gov.gg/immigration), [turismo](https://trade.visitguernsey.com/news/2026/introduction-of-eta-for-non-visa-nationals-travelling-to-the-bailiwick-of-guernsey/) | 25/12 | idem |
| Ilha de Man | [Turismo oficial](https://www.visitisleofman.com/traveltrade/news/read/2026/04/isle-of-man-electronic-travel-authorisation-eta-scheme-b470), [documentos, governo, 2023](https://www.gov.im/media/1381631/2023-10-24-intra-cta-travel-documents.pdf) | 25/12 | ETA, documentos |
| As três ilhas | [ETA](https://www.gov.uk/eta) (25/12), [lista de vistos do Reino Unido](https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-visitor-visa-national-list) (24/12) | | 20 libras; 115 nomes, iguais à nossa ficha (Taiwan tem exceção) |
| Carnê ATA | [Reino Unido](https://www.gov.uk/guidance/countries-that-accept-ata-carnets) | 24/12 | nenhum dos 9 aparece com nome próprio |

## 8. Dúvidas de antes da segunda leitura (as que sobraram estão em `SEGUNDA-LEITURA-BLOCO3.md`)
1. **Santa Helena, febre amarela.** O governo britânico tirou a exigência em 30/01/2026 (visto só no histórico da busca) e o TravelHealthPro não pede certificado; a Noruega ainda pede, em página de 30/01/2024. O campo ficou "confirme" e a abertura manda levar na dúvida.
2. **Geórgia do Sul.** O Reino Unido ainda diz 30 dias; o governo das ilhas diz 40: usei este. O preço deve subir em 01/07/2027 (275 libras, segundo a MercoPress): reler antes.
3. **Montserrat.** A lista é a da lei em 01/01/2025; não achei mudança depois, mas não abri todos os decretos, e a página de países do site do e-visa não abriu. Prazo de estadia: só o britânico (180 dias) tem fonte. Croácia fica fora da lista de dispensados.
4. **Santa Helena, Eslovênia e Croácia:** "não confirmado" (a lista fala em "antiga Iugoslávia").
5. **Ilha de Man.** As páginas de visto de gov.im não abriram. Que o visto britânico vale lá vem do texto de gov.im mostrado pela busca e do PDF de 2023.
6. **Jan Mayen.** Guia de 2024; a imprensa fala em regra nova para navios estrangeiros em 2025. A ficha manda confirmar.
7. **Pitcairn.** O guia oficial para embarcações não abriu; a regra de navios vem da lei de 2014.
8. **Åland e Svalbard** usam as listas das nossas fichas da Finlândia e da Noruega (Regulamento da União Europeia, lido em outubro). Não reabri o regulamento. Em Åland, seguro, volta, dinheiro e multa são os da Finlândia, com o texto da fonte em inglês, como nas fichas de países.
9. As fontes de apoio de alguns avisos (ursos em Svalbard, vulcão em Montserrat, febre amarela em Santa Helena) não aparecem logo abaixo do parágrafo, que só mostra uma fonte. As duas primeiras estão em "Fontes oficiais principais", no fim da ficha; a da febre amarela em Santa Helena só está aqui.

## 9. Campos "confirme no consulado"
| Território | Campos |
|---|---|
| Santa Helena | vacina, formulários, multa |
| Geórgia do Sul | vacina, volta, dinheiro, formulários, multa |
| Svalbard | vacina, volta, formulários, multa |
| Pitcairn | multa |
| Montserrat | seguro, multa |
| Åland | nenhum |
| Guernsey | vacina, seguro, volta, dinheiro, formulários, multa |
| Jersey | os mesmos, menos dinheiro |
| Ilha de Man | os mesmos, menos dinheiro e volta |

## 10. Testes
Playwright local: 9 fichas, 4 línguas, 390 e 1440, claro e escuro (144 aberturas), mais listas e passaportes de amostra (França, Croácia, Sérvia, Taiwan, Índia). Contraste mínimo 4,5 e nenhuma rolagem para o lado em todas. 222 cards e 222 mini mapas; mini mapas novos olhados nos dois temas. Svalbard foi refeito depois das correções (16 aberturas). Sem o arquivo de territórios, a página abre com 199. As 14 fichas de antes são idênticas às de `territorios-2.json`.
Não testado: fotos de satélite (sem rede), o site real e o Webflow. As telas foram olhadas por amostra, não uma a uma.
