# O Tribunal da História, lote 1: segunda leitura (27/12/2026)
Feita por outra pessoa, não pelo autor. Correções direto em `casos/*.py` e `saida/*.json`. Nada foi publicado.
**Como li:** só por busca na web, que devolve trechos. **Nenhuma página foi aberta inteira.** Não olhei fotos nem as páginas no claro e no escuro.

## Veredito
| Caso | Texto | Balança |
|---|---|---|
| Vinland | PODE | Quase todos de um lado (mantida) |
| Cabral | PODE | **Empate** (era “Pende para um lado”) |
| Antártica, 1820 | PODE, junto com o acerto de dois perfis (abaixo) | Depende do critério (mantida) |
| Bonatti e o K2 | PODE | Pende para um lado (mantida) |

“PODE” vale para o texto. Para ir ao ar ainda faltam fotos conferidas e os ids dos itens.

## Por que Cabral é empate
Goes Filho diz que a maioria dos historiadores modernos do tema pensa em desvio de propósito. É opinião de maioria, não prova. A Biblioteca Nacional de Portugal diz que as duas hipóteses têm defensores porque nenhum documento esclareceu a questão. André Figueiredo Rodrigues (Unesp) diz o mesmo. O caso do Brasil já afirma que “nenhum papel decide”. O texto continua dizendo com clareza o que a maioria pensa.

## O que mudou (nas 4 línguas, salvo indicação)
| Caso | Antes | Agora | Fonte |
|---|---|---|---|
| Vinland | Os povos dali “não usavam” metal para cortar | “Não fabricavam” ferramentas de metal | Kuitems 2021; Universidade de Groningen |
| Vinland | Dorset e Thule já fiavam antes dos nórdicos | Só os Dorset: é deles a prova antiga | Hayeur Smith 2018 |
| Vinland | Adão de Bremen “enfraquece” Ingstad | Também: especialistas na língua nunca aceitaram a leitura dele | Wallace 2003 |
| Vinland | Link da Fordham como Saga dos Groenlandeses (a página se apresenta como Saga de Érico) | Canadian Mysteries | a própria página |
| Vinland | Point Rosee por revista de alunos | Cape Breton Post, 01/06/2018 | idem |
| Cabral | Balança “pende” | “Empate”, com o quadro e o fim refeitos | acima |
| Cabral | Monte Pascoal só até abril de 2026 | Em novembro a portaria ainda não tinha sido assinada | Cimi, nov. 2026; MPF, 06/04/2026 |
| Cabral | Aves em 22/08/1497, sem ressalva | Ravenstein achou a data errada: seria outubro, rumo a Tristão da Cunha | Gutenberg 46440 |
| Cabral | Thomaz só com a manobra da corte | Também o motivo simples: a falta de parada para água | Thomaz 2009 |
| Cabral | Frei Vicente por link da Uniesp | O próprio livro, no Domínio Público | bn000138.pdf |
| Antártica | Dia 28 explicado só pelo diário de bordo | 16 de janeiro no calendário russo = 28; de meio-dia a meio-dia = 27 | Armstrong 1971 |
| Antártica | “A Nature respondeu” | Quem respondeu a Hobbs foi Arthur Hinks; a Nature contou | Nature 1939 |
| Antártica | Carta de Lazarev de 1821 | “Mais de um ano depois” | Tammiksaar 2016 |
| Antártica (pt) | Smith “comerciante” | “Capitão mercante”, como nas outras línguas | coerência |
| Bonatti | Posição de 2004 “confirmada em abril de 2023” | Também a decisão de março de 2023, que deixou dúvida | Lo Scarpone, 27/04/2023 |
| Bonatti | BBC por cópia no reference.org | Endereço original: bbc.com/news/magazine-28696985 | citado por duas páginas |
| Bonatti | K2 “no Paquistão, perto da China” | “Entre o Paquistão e a China”, como no guia do K2 | índice do site |
| Bonatti (pt) | “a companhia dele” (ambíguo) | “a companhia de Bonatti” | clareza |
| Bonatti | Vale de Hunza em “Para ir mais longe” | Saiu dali (título com travessão); segue ligado no texto | padrão da casa |

`monta.py`: os 4 entraram em `CASOS`; cada caso pode ter `'consulta':'dd/mm/aaaa'` (sem o campo, vale 24/12/2026). As saídas dos 6 casos antigos ficaram idênticas, byte a byte.

## Conferido e certo
1021 e o anel de 993; três nozes; 9 de março, 13 navios, 21 e 22 de abril; carta de D. Manuel; ausência de temporal em Caminha; Joaquim Norberto apoiado no mapa de Bisagudo (Capistrano confirma: a dúvida 2 do lote 1a caiu); Bransfield em 30/01/1820; diário de Poynter comprado em 1995; Bulkeley e a vista em meados de fevereiro; os três estudiosos do clube e o “até o cume”; a frase de Montani; os dedos dos pés de Mahdi e os oito meses de hospital.

## Ficou sem confirmar
1. **Nowell (1936):** confirmei o artigo, não a conclusão. Que ele rejeita o acaso vem só da pesquisa do autor.
2. **Palmer:** 16, 17 ou 18 de novembro, conforme a fonte. O texto diz só “novembro”, e está certo assim.
3. **BBC:** o endereço original vem de outras páginas que o citam. Não o abri: clicar uma vez antes de publicar.
4. **Conefrey:** li sobre o artigo e a tese dele, não o artigo inteiro.
5. **Terra do Monte Pascoal:** a última notícia que achei é de novembro. Olhar de novo no dia de publicar.
6. **Páll Bergþórsson e Nova York:** confirmei o livro e só um indício da localização.

## Falta em outros arquivos (não mexi)
- **Perfis no ar:** o de Bellingshausen tem no título “o primeiro a ver a Antártica”, sem ressalva. O de Bransfield, segundo o autor, diz 28/01 e “2 dias depois”; o caso diz 27/01 e três dias. Acertar no mesmo dia.
- **`fila.py` para se rodar agora:** ele exige foto de todos os casos de `CASOS`. Faltam os 4 em `fotos_casos.py` e em `ids.json`. Ele também usa uma data de publicação só: conferir antes de gerar a fila.
