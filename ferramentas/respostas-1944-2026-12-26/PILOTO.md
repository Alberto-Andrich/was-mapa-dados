# Aconcágua: "segundo o piloto" (decisão do Alberto, 26/12/2026, 21h18)
**Nada foi gravado. Falta a segunda leitura (quem não escreveu).** Não há registro da altitude do voo de 2013: quem falou em 7.000 m foi o piloto, Horacio Freschi. O Alberto viu o cume (6.961 m) de cima. O "talvez o único" e o motivo ficam iguais.

## Como gravar
1. Só depois das 4 filas `respostas-1944-aconcagua-*` gravadas: as somas são do texto que elas deixam. Sem elas, a trava recusa (testado).
2. Filas em `ferramentas/cms/fila/`: `aconcagua-piloto-perfil`, `-galeria`, `-guia`, `-historia` (4 itens cada, uma por língua). Nenhuma depende da outra.
3. Cada uma: `gravar.py` em teste, `ferramentas/uma-foto/confere_trava.py`, gravar só com PODE GRAVAR.

## Mapas (`trocas-v1.json`)
- Mudou só o "depois" das 16 entradas do Aconcágua: 12 dos mini-mapas e 4 das fotos do guia no Mapa da aventura. As fichas dos mini-mapas ficam com até 279 letras (o limite é 280).
- **Não rodar `trocas_v1.py` de novo:** ele reescreve o arquivo com o texto antigo ("atingiu"). O mesmo vale para `monta.py` nas filas 1944.
- Mapa novo gerado antes de 26/12, 21h22, com o texto antigo: gerar outra vez.

## Testes (simulação, sem rede)
O `gravar.py` e a trava de verdade, contra um CMS de mentira com as filas 1944 já aplicadas: as 4 filas dão PODE GRAVAR, gravam "igual", não mudam etiquetas HTML nem outros itens, e são recusadas na segunda vez. Em toda página, "7.000" vem junto de "segundo o piloto", e o nome dele aparece uma vez por texto.

**Não conferido:** o CMS de hoje (a trava diz) e a tela, nos dois temas e no celular. No perfil, olhar o número em destaque.

## Perfil do Alberto (`al-andrich`)
Só os trechos trocados; o resto da frase não muda.

### Parágrafo
| | Antes (filas 1944) | Depois |
|---|---|---|
| pt | Durante o voo, o helicóptero atingiu 7.000 metros de altitude. O piloto, Horacio Freschi, contou que Alberto foi a única pessoa | Alberto viu também o cume de cima. Segundo o piloto, Horacio Freschi, o helicóptero chegou a 7.000 metros de altitude durante o voo, e Alberto foi a única pessoa |
| en | During the flight, the helicopter reached an altitude of 7,000 metres. The pilot, Horacio Freschi, said that Alberto was the only person | Alberto also saw the summit from above. According to the pilot, Horacio Freschi, the helicopter reached an altitude of 7,000 metres during the flight, and Alberto was the only person |
| es | Durante el vuelo, el helicóptero alcanzó los 7.000 metros de altitud. El piloto, Horacio Freschi, contó que Alberto fue la única persona | Alberto también vio la cumbre desde arriba. Según el piloto, Horacio Freschi, el helicóptero llegó a 7.000 metros de altitud durante el vuelo, y Alberto fue la única persona |
| fr | Pendant le vol, l’hélicoptère a atteint 7 000 mètres d’altitude. Le pilote, Horacio Freschi, a raconté qu’Alberto est la seule personne | Alberto a aussi vu le sommet d’en haut. Selon le pilote, Horacio Freschi, l’hélicoptère a atteint 7 000 mètres d’altitude pendant le vol, et Alberto est la seule personne |

### Número em destaque (7.000 m)
| | Antes (filas 1944) | Depois |
|---|---|---|
| pt | altitude do voo diante do Aconcágua, que tem 6.961 m | altitude do voo, segundo o piloto; o Aconcágua tem 6.961 m |
| en | altitude of the flight facing Aconcagua, which is 6,961 m high | flight altitude, according to the pilot; Aconcagua is 6,961 m high |
| es | altitud del vuelo frente al Aconcagua, que mide 6.961 m | altitud del vuelo, según el piloto; el Aconcagua mide 6.961 m |
| fr | altitude du vol face à l’Aconcagua, qui culmine à 6 961 m | altitude du vol, selon le pilote ; l’Aconcagua culmine à 6 961 m |

## Galeria (`monte-aconcagua-aereo`, os dois campos de descrição)
Só os trechos trocados; o resto da frase não muda.

### 1º parágrafo
| | Antes (filas 1944) | Depois |
|---|---|---|
| pt | de um helicóptero de resgate, que atingiu 7.000 metros de altitude durante o voo. O cume do Aconcágua tem 6.961 metros, e a visão que tive dele foi única. | de um helicóptero de resgate. Segundo o piloto, Horacio Freschi, o helicóptero chegou a 7.000 metros de altitude durante o voo. O cume do Aconcágua tem 6.961 metros, e a visão que tive dele, de cima, foi única. |
| en | from a rescue helicopter that reached an altitude of 7,000 meters during the flight. The summit of Aconcagua is 6,961 meters high, and I had a unique view of it. | from a rescue helicopter. According to the pilot, Horacio Freschi, the helicopter reached an altitude of 7,000 meters during the flight. The summit of Aconcagua is 6,961 meters high, and I had a unique view of it from above. |
| es | desde un helicóptero de rescate que alcanzó los 7.000 metros de altitud durante el vuelo. La cumbre del Aconcagua está a 6.961 metros, y la vista que tuve de ella fue única. | desde un helicóptero de rescate. Según el piloto, Horacio Freschi, el helicóptero llegó a 7.000 metros de altitud durante el vuelo. La cumbre del Aconcagua está a 6.961 metros, y la vista que tuve de ella, desde arriba, fue única. |
| fr | depuis un hélicoptère de secours qui a atteint 7 000 mètres d’altitude pendant le vol. Le sommet de l’Aconcagua culmine à 6 961 mètres, et la vue que j’en ai eue était unique. | depuis un hélicoptère de secours. Selon le pilote, Horacio Freschi, l’hélicoptère a atteint 7 000 mètres d’altitude pendant le vol. Le sommet de l’Aconcagua culmine à 6 961 mètres, et la vue que j’en ai eue, d’en haut, était unique. |

### 2º parágrafo
| | Antes (filas 1944) | Depois |
|---|---|---|
| pt | Segundo o piloto, Horacio Freschi, fui a única | Segundo o piloto, fui a única |
| en | According to the pilot, Horacio Freschi, I was | According to the pilot, I was |
| es | Según el piloto, Horacio Freschi, fui la única | Según el piloto, fui la única |
| fr | Selon le pilote, Horacio Freschi, je suis | Selon le pilote, je suis |

## Guia (`aconcagua`)
Só os trechos trocados; o resto da frase não muda.

### Legenda da abertura
| | Antes (filas 1944) | Depois |
|---|---|---|
| pt | de um helicóptero de resgate que atingiu 7.000 metros de altitude durante o voo. | de um helicóptero de resgate que, segundo o piloto, Horacio Freschi, chegou a 7.000 metros de altitude durante o voo. |
| en | from a rescue helicopter that reached an altitude of 7,000 metres during the flight. | from a rescue helicopter that, according to the pilot, Horacio Freschi, reached an altitude of 7,000 metres during the flight. |
| es | desde un helicóptero de rescate que alcanzó los 7.000 metros de altitud durante el vuelo. | desde un helicóptero de rescate que, según el piloto, Horacio Freschi, llegó a 7.000 metros de altitud durante el vuelo. |
| fr | d’un hélicoptère de secours qui a atteint 7 000 mètres d’altitude pendant le vol. | d’un hélicoptère de secours qui, selon le pilote, Horacio Freschi, a atteint 7 000 mètres d’altitude pendant le vol. |

### Cartão da galeria
| | Antes (filas 1944) | Depois |
|---|---|---|
| pt | de um helicóptero de resgate que atingiu 7.000 metros durante o voo, de frente para o cume, que tem 6.961 metros. | de um helicóptero de resgate, de frente para o cume, que tem 6.961 metros. Segundo o piloto, o helicóptero chegou a 7.000 metros durante o voo. |
| en | of a rescue helicopter that reached 7,000 metres during the flight, facing the summit, which is 6,961 metres high. | of a rescue helicopter, facing the summit, which is 6,961 metres high. According to the pilot, the helicopter reached 7,000 metres during the flight. |
| es | de un helicóptero de rescate que alcanzó los 7.000 metros durante el vuelo, frente a la cumbre, que está a 6.961 metros. | de un helicóptero de rescate, frente a la cumbre, que está a 6.961 metros. Según el piloto, el helicóptero llegó a 7.000 metros durante el vuelo. |
| fr | d’un hélicoptère de secours qui a atteint 7 000 mètres pendant le vol, face au sommet, qui culmine à 6 961 mètres. | d’un hélicoptère de secours, face au sommet, qui culmine à 6 961 mètres. Selon le pilote, l’hélicoptère a atteint 7 000 mètres pendant le vol. |

## História (`porta-aberta-nas-alturas`)
Só os trechos trocados; o resto da frase não muda.

### Descrição de busca
| | Antes (filas 1944) | Depois |
|---|---|---|
| pt | que atingiu 7.000 metros no voo. | que chegou a 7.000 metros, segundo o piloto. |
| en | that reached 7,000 meters in flight. | that reached 7,000 meters, according to the pilot. |
| es | que alcanzó los 7.000 metros en vuelo. | que llegó a 7.000 m, según el piloto. |
| fr | qui a atteint 7 000 m en vol. | qui a atteint 7 000 m, selon le pilote. |

### Texto, 1º parágrafo
| | Antes (filas 1944) | Depois |
|---|---|---|
| pt | do helicóptero de resgate que atingiu 7.000 metros de altitude durante o voo, de onde vimos o cume do Aconcágua, de 6.961 metros (por cima!). | do helicóptero de resgate de onde vimos o cume do Aconcágua, de 6.961 metros (por cima!). Segundo o piloto, Horacio Freschi, o helicóptero chegou a 7.000 metros de altitude durante o voo. |
| en | from the rescue helicopter that reached an altitude of 7,000 meters during the flight, from where we saw the summit of Aconcagua, at 6,961 meters (from above!). | from the rescue helicopter from which we saw the summit of Aconcagua, at 6,961 meters (from above!). According to the pilot, Horacio Freschi, the helicopter reached an altitude of 7,000 meters during the flight. |
| es | desde el helicóptero de rescate que alcanzó los 7.000 metros de altitud durante el vuelo, desde donde vimos la cumbre del Aconcagua, a 6.961 metros (¡desde arriba!). | desde el helicóptero de rescate desde el que vimos la cumbre del Aconcagua, a 6.961 metros (¡desde arriba!). Según el piloto, Horacio Freschi, el helicóptero llegó a 7.000 metros de altitud durante el vuelo. |
| fr | depuis l’hélicoptère de secours qui a atteint 7 000 mètres d’altitude pendant le vol, d’où nous avons vu le sommet de l’Aconcagua, à 6 961 mètres (d’en haut !). | depuis l’hélicoptère de secours d’où nous avons vu le sommet de l’Aconcagua, à 6 961 mètres (d’en haut !). Selon le pilote, Horacio Freschi, l’hélicoptère a atteint 7 000 mètres d’altitude pendant le vol. |

### Texto, 2º parágrafo
| | Antes (filas 1944) | Depois |
|---|---|---|
| pt | Segundo o piloto, Horacio Freschi, fui a única | Segundo o piloto, fui a única |
| en | According to the pilot, Horacio Freschi, I was | According to the pilot, I was |
| es | Según el piloto, Horacio Freschi, fui la única | Según el piloto, fui la única |
| fr | Selon le pilote, Horacio Freschi, je suis | Selon le pilote, je suis |

## Mini-mapas
| | Antes | Depois |
|---|---|---|
| pt | da porta aberta de um helicóptero de resgate que atingiu 7.000 metros no voo, com uns 20 graus negativos. O cume tem 6.961 metros. | da porta aberta de um helicóptero de resgate, com uns 20 graus negativos. Segundo o piloto, o voo chegou a 7.000 m; o cume tem 6.961 m. |
| en | from the open door of a rescue helicopter that reached 7,000 metres in flight, at around minus 20 degrees. The summit is at 6,961 metres. | from the open door of a rescue helicopter, at around minus 20 degrees. According to the pilot, the flight reached 7,000 m; the summit is at 6,961 m. |
| es | desde la puerta abierta de un helicóptero de rescate que alcanzó 7.000 metros en vuelo, a unos -20 °C. La cumbre está a 6.961 metros. | desde la puerta abierta de un helicóptero de rescate, a unos -20 °C. Según el piloto, el vuelo llegó a 7.000 m; la cumbre está a 6.961 m. |
| fr | depuis la porte ouverte d’un hélicoptère de secours qui a atteint 7 000 mètres en vol, par environ -20 °C. Le sommet est à 6 961 mètres. | depuis la porte ouverte d’un hélicoptère de secours, par environ -20 °C. Selon le pilote, le vol a atteint 7 000 m ; le sommet est à 6 961 m. |

## Mapa da aventura, foto do guia
Igual à legenda da abertura do guia.
| | Depois |
|---|---|
| pt | O cume do Aconcágua, a 6.961 metros, visto de um helicóptero de resgate que, segundo o piloto, Horacio Freschi, chegou a 7.000 metros de altitude durante o voo. |
| en | The summit of Aconcagua, at 6,961 metres, seen from a rescue helicopter that, according to the pilot, Horacio Freschi, reached an altitude of 7,000 metres during the flight. |
| es | La cumbre del Aconcagua, a 6.961 metros, vista desde un helicóptero de rescate que, según el piloto, Horacio Freschi, llegó a 7.000 metros de altitud durante el vuelo. |
| fr | Le sommet de l’Aconcagua, à 6 961 mètres, vu d’un hélicoptère de secours qui, selon le pilote, Horacio Freschi, a atteint 7 000 mètres d’altitude pendant le vol. |
