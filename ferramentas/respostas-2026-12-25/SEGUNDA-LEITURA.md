# Segunda leitura de `respostas-2026-12-25/` (26/12/2026)
Feita por quem não escreveu as peças. Nada foi publicado nem gravado no Webflow. `v1/` e `worker/` não foram tocados. Pasta `mensagens/` não lida.

| Item | Veredito |
|---|---|
| 11. O Arco de Pedras Secas | **PODE APLICAR**, sem mudança |
| 9. Fotos Huni Kuin no livro | **PODE APLICAR**, sem mudança |
| 6. Mapa v104 | **PODE APLICAR** a versão corrigida aqui (10 guias mudaram, e a ficha do Kilimanjaro), **só depois** das filas do Nepal e do guia obrigatório |
| Guia obrigatório (novo) | **PODE APLICAR**: fila `ferramentas/cms/fila/guia-obrigatorio-2026-12-26.json`, 3 guias, 4 línguas |

## Pedras Secas
- en, es e fr dizem o mesmo que o português e soam naturais.
- As 8 travas batem com a fila `uma-foto-7.json`, gravada em 25/12; a frase é a única diferença nos dois campos; a fila de desfazer devolve o texto exato.
- **Limite:** não há cópia do site depois daquela gravação. Se o Webflow tiver mudado algum sinal, a trava diz NÃO GRAVE. Nesse caso, refazer a fila sobre o texto do backup, sem forçar.

## Una Isi Kayawa
- As 12 travas batem com o backup de 25/12. A fila só esvazia `foto-1` e `foto-2` e corta o crédito delas. Nenhum outro campo do livro usa essas fotos. O desfazer devolve os 3 campos nas 4 línguas.
- **Tela (Chrome local, 390 e 1280, cópia do modelo guardada no repositório):** na página, o quadro das fotos some e a capa ocupa o lugar; sem espaço vazio nem foto quebrada. No card, a capa ocupa o quadro inteiro e o card vizinho não muda.
- Não visto: a página real no Webflow.

## Mapa v104
Lidas as 33 caixas nas 4 línguas, contra o parágrafo inteiro do guia em português. Diferença para a v103: só as 4 trocas previstas. O que mudei em `regras_dos_guias.py` (sempre com frases do próprio guia):

| Guia | Problema | Agora |
|---|---|---|
| Fuji | "Entre 14h e 3h só passa quem tem cabana" é regra da temporada de 2026 e aparecia junto de "não suba" | saiu; volta quando saírem as regras de 2027 |
| Fuji | "Datas ainda não saíram" ficava até 30/6/2027 | some depois de 31/3/2027 |
| Tubbataha | começava em "O aviso não é claro sobre essa área", sem dizer qual aviso | começa pelo aviso dos EUA (níveis 2 e 4) |
| Grand Canyon | "as pontes sobre o rio" sem lugar | rótulo South Kaibab Trail |
| Moremi | frase sobre hospedagem em Khwai, que dizia onde se pode andar a pé | regra de segurança do guia: não sair do carro nem dormir fora da barraca |
| Cliffs of Moher | faltava o limite do lado de Doolin | incluído |
| Bromo | "Suspensa", sem dizer o quê (em es e fr nem combinava com o título) | "manda ficar a pelo menos 1 km... não suba a escada" |
| Krakatoa | só falava da cratera | também: o barco fica fora das zonas proibidas |
| Everest, Annapurna, Sagarmatha | sem a regra do guia, ou com ela incompleta | regra com as versões |
| Kilimanjaro (ficha) | não dizia que o guia é obrigatório | diz, nas 4 línguas |

**Testes, 26/12:** `--conferir` e `--testar` certos. No navegador local, com os guias que mudaram: pt e fr 58 de 58, en e es 74 de 74, contraste mínimo 10,8. Fuji nas 4 línguas: 62 de 62. A ficha do Kilimanjaro foi aberta nas 4 línguas.

**Para acertar nos guias (não mexi):**
- Annapurna: "mais de 43 mortos" em 2014; não reabri a fonte.
- Vatnajökull em espanhol: "Entre", num guia que trata por "tú".
- As fontes dos outros guias não foram reabertas: a leitura comparou a caixa com o guia.

## Guia licenciado obrigatório: o que dizem as fontes
| Fonte | O que diz | Data |
|---|---|---|
| [Nepal Tourism Board](https://ntb.gov.np/plan-your-trip/before-you-come/tims-card) (oficial) | guia licenciado e cartão TIMS por agência, em rotas listadas: inclui campo-base do Everest, Gokyo, Três Passos, Circuito do Annapurna e campo-base do Annapurna | regra de 31/3/2023; cópia da página de 25/12/2026 |
| [Estados Unidos](https://travel.state.gov/content/travel/en/international-travel/International-Travel-Country-Information-Pages/Nepal.html) | quem vai sem grupo tem de contratar guia local licenciado em parques e áreas protegidas | página de 9/4/2026 |
| [Canadá](https://travel.gc.ca/destinations/nepal) | guia local licenciado para quem vai por conta própria | 7/12/2026 |
| [Reino Unido](https://www.gov.uk/foreign-travel-advice/nepal/safety-and-security) | guia **ou carregador**; não fala em licença | cópia de 25/12/2026 |
| [Município do Khumbu, no Kathmandu Post](https://kathmandupost.com/money/2023/04/03/everest-region-nepal-tourism-board-dispute-over-solo-trek-ban-heats-up) | na região do Everest o guia **não é obrigatório** | 3/4/2023 |
| [Área de conservação do Annapurna, no OnlineKhabar](https://english.onlinekhabar.com/acap-trek-hire-guide.html) | pediu guia licenciado nas trilhas; não obrigatório para Jomsom, Muktinath e Ghandruk | 27/9/2026 |
| [TANAPA](https://www.tanzaniaparks.go.tz/plan-a-trip) (oficial) | subir o Kilimanjaro exige guia | cópia de 26/12/2026 |
| [Regulamento dos parques de montanha, 2003, no UNEP](https://leap.unep.org/en/countries/tz/national-legislation/mountain-national-parks-regulations-gn-no-191-2003) | entrada só por operadora registrada e licenciada; não revogado | 25/7/2003 |

**Khumbu, a divergência:** a regra nacional inclui o Everest, e o município disse em 2023 que não a segue. Agências de 2026 se contradizem: umas dizem que ninguém cobra, outras que se é barrado em Monjo. Não achei aviso oficial de 2024 a 2026. O texto mostra as versões e manda não contar com a exceção.

**Erro corrigido:** o guia do Sagarmatha dizia que o Reino Unido exige guia licenciado. Ele aceita guia ou carregador.

**Não consegui abrir:** o site do município do Khumbu (não achado), um aviso da TAAN sobre a regra, o PDF do regulamento da TANAPA (sem texto legível) e a página da TANAPA sobre o Kilimanjaro. O ano de 1991, no guia do Kilimanjaro, só aparece em sites de agências.

**Fica de fora:** os mini-mapas ainda mostram a ficha antiga do Kilimanjaro, sem a regra.

Refazer a fila: `python3 -B ferramentas/respostas-2026-12-25/guia-obrigatorio/monta.py`. Ele confere cada "antes" uma única vez no corpo mais novo, com e sem as filas `nepal-guias` e `langtang-alt`.
