# Dados velhos: Monte Verde, gnus, baleia-cinzenta e Volunteer Point (24/12/2026)
**Nada foi gravado no Webflow nem publicado.** Vem dos achados de `dossies/ESTUDO-MIGRACOES-2026-12-24.md`, seção 6. Falta a segunda leitura por outra pessoa (REGRA-QUALIDADE, item 2).

## Filas prontas (`ferramentas/cms/fila/`), 4 línguas
| Fila | Guias | Trocas | Trava |
|---|---|---|---|
| `dados-2026-1-gnus.json` | serengeti-national-park, masai-mara-national-reserve, etosha-national-park, kruger-national-park | 36 | sim |
| `dados-2026-2-baleia-cinzenta.json` | laguna-san-ignacio (é acréscimo: o guia não tinha número) | 8 | sim |
| `dados-2026-3-volunteer-point.json` | volunteer-point | 16 | sim |
| `dados-2026-4-resumo-masai-mara-SEM-TRAVA.json` | masai-mara, só o campo `resumo` | 4 textos | **não**: a trava só olha o `corpo`. Comparar `resumo_antes` com o CMS antes |
| `dados-2026-5-monte-verde-SO-LER.json` | monte-verde-mastodon | 0 | **rodar só em `teste`**, para trazer o texto ao backup. O `dispara.sh` usa `gravar`: não usar com esta |

- Mudam só `corpo` e `atualizado-em` (na 4, só `resumo`). Classes e etiquetas são as que a página já usa; nenhuma cor nova. Não vi em tela, em nenhum tema.
- Conferido por programa: cada "antes" aparece uma vez na base, e as etiquetas p, div, a e section continuam em par.
- Bases: Masai Mara é leitura do CMS de hoje (`fotos-guias/teste-lote-01`). Serengeti, Etosha, Kruger e San Ignacio são a última fila. Volunteer Point é a cópia de 22/12, a mais antiga; se o texto mudou, a trava para sem gravar. Por isso está em fila própria.
- As três primeiras são da mesma coleção. Estão separadas para que uma parada não segure as outras.

## 1. Monte Verde
**Os dois lados**
- 14.500 anos: datação da equipe de Tom Dillehay, que escavou o lugar desde os anos 1970.
- Entre 8.200 e 4.200 anos: Surovell e outros, Science, 19/3/2026. Dizem que há cinza vulcânica de 11 mil anos embaixo da camada com sinais de gente, e que o riacho misturou madeira antiga a camadas novas.
- Resposta: Dillehay e outros, PaleoAmerica, 19/8/2026, mantêm 14.500. Dizem que não existe essa cinza embaixo do sítio e que o outro grupo não escavou ali. Davis e Holliday também criticaram, em carta de 5/5/2026.
- Réplica: em 18/6/2026 o grupo de Surovell manteve a idade nova. **A disputa está aberta.**

**Onde aparece**
| Lugar | Situação |
|---|---|
| `/accidental-discoveries/monte-verde-mastodon` (coleção `6b0aca1b35836e83e4c4dfc8`, item `6b1ee25d884bd409ec94eada`) | **O corpo não está no repositório.** O espelho recusa robôs e o endereço oficial mostra a página de lançamento; não contornei. A nota de 13/12 já citava o debate de 2026, então o corpo pode já tratar dele. A descrição da busca trata os 14.500 como certos |
| Linha do tempo, `v1/linha-do-tempo/linha-do-tempo-detalhes.json`, `det.r67.lx[0..3]` | Trata como certo: trocar (abaixo) |
| Globo do tempo, item `r67` | Não cita Monte Verde nem a idade. Fica |
| `v1/busca/indice.json` | Repete a descrição da página. Muda quando o índice for refeito |
| Rota Lund, Peruaçu, O povo de Luzia, caso Brasil do Tribunal, séries Mistérios e Sobreviventes | **Não citam Monte Verde** nas filas do repositório. Nada a trocar |
| Estreito de Bering | Diz "há mais de 15 mil anos", sem citar Monte Verde. Não mexi. Opcional: "a data ainda se discute" |
| `ferramentas/tribunal/LISTA.md`, caso 36 | Quando for escrito, usar os dois lados acima |

**Descrição da página (trocar o trecho; ver antes o nome do campo)**
| Língua | Antes | Depois |
|---|---|---|
| pt | um acampamento de 14.500 anos que mudou a história da chegada humana às Américas. | o acampamento que mudou a história da chegada humana às Américas e cuja idade voltou a ser discutida em 2026. |
| en | a 14,500-year-old camp that changed the story of how people reached the Americas. | the camp that changed the story of how people reached the Americas, and whose age has been in dispute again since 2026. |
| es | un campamento de 14.500 años que cambió la historia de la llegada humana a América. | el campamento que cambió la historia de la llegada humana a América y cuya edad se volvió a discutir en 2026. |
| fr | un campement de 14 500 ans qui a changé l’histoire du peuplement de l’Amérique. | le campement qui a changé l’histoire du peuplement de l’Amérique et dont l’âge est de nouveau discuté depuis 2026. |

**Parágrafo para "O que é fato, o que é dúvida", se o corpo não tiver**
- pt: Quantos anos tem Monte Verde? A equipe de Tom Dillehay, que escavou o lugar, diz 14.500. Em março de 2026, um estudo na revista Science propôs de 4.200 a 8.200 anos: para os autores, há cinza vulcânica de 11 mil anos embaixo da camada com sinais de gente, e o riacho misturou madeira antiga a camadas novas. Em agosto, Dillehay e colegas responderam na PaleoAmerica que essa cinza não está embaixo do sítio e que o outro grupo não escavou ali. A disputa segue aberta.
- en: How old is Monte Verde? Tom Dillehay’s team, which excavated the site, says 14,500 years. In March 2026 a study in the journal Science proposed 4,200 to 8,200: its authors say volcanic ash 11,000 years old lies beneath the layer with signs of people, and that the creek mixed old wood into younger layers. In August, Dillehay and colleagues replied in PaleoAmerica that this ash is not beneath the site and that the other group did not excavate there. The dispute is still open.
- es: ¿Cuántos años tiene Monte Verde? El equipo de Tom Dillehay, que excavó el lugar, dice 14.500. En marzo de 2026, un estudio en la revista Science propuso entre 4.200 y 8.200 años: según sus autores, hay ceniza volcánica de 11.000 años debajo de la capa con señales de gente, y el arroyo mezcló madera antigua con capas nuevas. En agosto, Dillehay y sus colegas respondieron en PaleoAmerica que esa ceniza no está debajo del sitio y que el otro grupo no excavó allí. La disputa sigue abierta.
- fr: Quel âge a Monte Verde ? L’équipe de Tom Dillehay, qui a fouillé le site, dit 14 500 ans. En mars 2026, une étude de la revue Science a proposé de 4 200 à 8 200 ans : selon ses auteurs, une cendre volcanique de 11 000 ans se trouve sous la couche portant des traces humaines, et le ruisseau a mêlé du bois ancien à des couches plus récentes. En août, Dillehay et ses collègues ont répondu dans PaleoAmerica que cette cendre n’est pas sous le site et que l’autre groupe n’y a pas fouillé. Le débat reste ouvert.

**Linha do tempo (JSON do Worker: arquivo novo, nunca editar o publicado; não fiz)** No francês, o "14 500" tem espaço especial: copiar do arquivo.
| Língua | Antes | Depois |
|---|---|---|
| pt | O sítio de Monte Verde, no sul do Chile, tem cerca de 14.500 anos, o que mostra que os primeiros americanos chegaram ao extremo sul do continente muito depressa. | O sítio de Monte Verde, no sul do Chile, foi datado em cerca de 14.500 anos e virou a prova mais citada de uma chegada rápida ao sul. Em março de 2026, um estudo na revista Science propôs que ele tem no máximo 8.200 anos. A equipe original contesta, e a disputa segue aberta. |
| en | The Monte Verde site, in southern Chile, is about 14,500 years old, showing that the first Americans reached the far south of the continent very quickly. | The Monte Verde site, in southern Chile, was dated to about 14,500 years ago and became the most cited evidence of a quick arrival in the south. In March 2026 a study in the journal Science proposed that it is 8,200 years old at most. The original team disagrees, and the dispute is still open. |
| es | El sitio de Monte Verde, en el sur de Chile, tiene unos 14.500 años, lo que muestra que los primeros americanos llegaron al extremo sur del continente muy deprisa. | El sitio de Monte Verde, en el sur de Chile, fue datado en unos 14.500 años y se volvió la prueba más citada de una llegada rápida al sur. En marzo de 2026, un estudio en la revista Science propuso que tiene como máximo 8.200 años. El equipo original no está de acuerdo, y la disputa sigue abierta. |
| fr | Le site de Monte Verde, dans le sud du Chili, a environ 14 500 ans, ce qui montre que les premiers Américains atteignirent très vite l’extrême sud du continent. | Le site de Monte Verde, dans le sud du Chili, a été daté d’environ 14 500 ans et est devenu la preuve la plus citée d’une arrivée rapide au sud. En mars 2026, une étude de la revue Science a proposé qu’il ait au plus 8 200 ans. L’équipe d’origine conteste, et le débat reste ouvert. |

## 2. Gnus
- **De avião:** cerca de 1,3 milhão, o número mais citado; o artigo cita como mais recente a contagem da Tanzânia em 2023.
- **Por satélite:** 324 a 338 mil em agosto de 2022 e 503 a 533 mil em agosto de 2023, em pouco mais de 4 mil km².
- **Os autores não afirmam queda.** Animais sob as árvores escapam, zebras podem entrar na conta, e falta medir pelos dois métodos ao mesmo tempo. O resumo de uma notícia da Science diz que há biólogos céticos (só li o resumo).
- O "1,5 milhão" do site era maior que as duas contas. Nos guias entrou 1,3 milhão com a ressalva, e as frases de abertura passam a "centenas de milhares", certo nas duas contas. "Meio milhão de filhotes" também virou "centenas de milhares": era alto demais perto de 600 mil adultos.
- Etosha e Kruger diziam "milhões de gnus e zebras", errado em qualquer conta.

**JSON do Worker (só descrito; versão nova de cada um)**
| Arquivo | Antes | Depois |
|---|---|---|
| `mapa-aventura/mapa-destaques-v2.json`, Serengeti, `fauna` | A grande migração de mais de 1,5 milhão de gnus e zebras | A grande migração de centenas de milhares de gnus e zebras |
| `mapa-aventura/mapa-fauna-ativ-v2.json`, `hist` | Cerca de 1,3 milhão de gnus fazem todo ano | Centenas de milhares de gnus fazem todo ano |
| `i18n/dados-v2-en.json`, `-es`, `-fr` | a frase em português é a chave: trocar **chave e valor** junto com os dois de cima | en "hundreds of thousands of wildebeest"; es "cientos de miles de ñus"; fr "des centaines de milliers de gnous" |
| `mapa-aventura/guias/guias-1-{pt,en,es,fr}.json`, Masai Mara | mais de um milhão de gnus e zebras | gerar de novo depois da fila 4 (`ferramentas/mapa/gerar_guias.py`) |

## 3. Baleia-cinzenta
- NOAA, 15/7/2026 (atualizada em 20/7): cerca de **17.750** (15.930 a 20.530). Em 2025, 12.890. Pico de cerca de 27 mil em 2015 e 2016.
- **A dúvida:** a NOAA diz que a alta passa do que os nascimentos explicam e que a causa está em aberto; pode ser o modo de contar ou mudança na viagem das baleias.
- **San Ignacio** não dava número de população: nada estava velho. A fila 2 acrescenta um parágrafo e a fonte. Sem ela, o guia continua certo.
- Estreito de Bering e Ilha Wrangel citam a baleia sem número. **Não achei guia de Magdalena nem outro da Baixa Califórnia** no índice da busca.

## 4. Volunteer Point
- O 1.200 vem de empresa de cruzeiro. A Falklands Conservation conta filhotes: **782** em 15/10/2025, contra 882 na temporada anterior.
- Casais nas ilhas: 1.000 a 1.500 (relatório da temporada de 2020) ou cerca de 1.500 (relatório de 2026, que cita estudo de 2012). Um diz "cerca de 95%" neste lugar, o outro "mais de 95%". Usei "cerca de 95%", no lugar do "mais de 95%" da proposta anterior.
- O relatório de 2026 chama o lugar de "Volunteer Green". É a mesma colônia.

## Fontes (lidas em 24/12/2026 pela ferramenta, que às vezes entrega cópia guardada)
| Fonte | O que li |
|---|---|
| https://www.usgs.gov/publications/a-mid-holocene-age-monte-verde-challenges-timeline-human-colonization-south-america | Resumo do artigo da Science. **O artigo em si recusou a leitura** |
| https://bpb-us-w2.wpmucdn.com/people.smu.edu/dist/f/584/files/2026/09/Archaeological-and-Geological-Evidence-at-Monte-Verde-II-Chile-Supports-a-Human-Occupation-at-14-500-Years-Ago-1.pdf | PaleoAmerica, DOI 10.1080/20555563.2026.2699017 |
| https://zenodo.org/records/20014451 | Página da primeira resposta |
| https://www.uwyo.edu/news/2026/06/uws-surovell-colleagues-defend-findings-at-famous-south-american-archaeological-site.html | Réplica, 18/6/2026 |
| https://liberalarts.tamu.edu/csfa/wp-content/uploads/sites/14/2026/05/Three-Critiques.pdf | Só o trecho da busca |
| https://academic.oup.com/pnasnexus/article/4/9/pgaf264/8249339 | Artigo dos gnus |
| https://www.ox.ac.uk/news/2025-09-10-ai-satellite-survey-challenges-long-standing-estimates-serengeti-wildebeest-numbers | Nota de Oxford |
| https://www.fisheries.noaa.gov/feature-story/west-coast-gray-whale-estimate-shows-increase-new-count-determines | NOAA |
| https://falklandsconservation.com/wp-content/uploads/2026/07/Kuepfer-Stanworth-2026-FISMP-2025_26_FINAL-1.pdf | Relatório de 2025/2026 (li 100 mil de 116 mil caracteres) |
| https://rsis.ramsar.org/RISapp/files/49144338/documents/GB1104_lit230120.pdf | Temporada de 2020 |

## Não conferi
- O CMS de hoje, as páginas em tela e os temas claro e escuro.
- Inglês, espanhol e francês com falante nativo.
- Achado extra: o Serengeti diz ser "a maior migração de grandes mamíferos da Terra". A African Parks fala em cerca de 6 milhões de antílopes no Sudão do Sul (o estudo de migrações só leu o resumo). Conferir e, se for o caso, pôr "uma das maiores". Não mexi.

Para refazer as filas: `/home/claude/w75/dados-velhos/monta.py` (fora do repositório).
