# Lote 15: segunda leitura (26/12/2026, noite)
Quem leu não escreveu o lote. Nada foi gravado no site. Comparação feita com as cópias do teste das 17h (`lote-15-2026-12-26-2000` e `lote-15-livros-2026-12-26-2001`), que são iguais à cópia usada na montagem, fora os contatos escondidos.

## Resultado
| Fila | Itens | Campos | `confere_trava.py` | Resposta |
|---|---|---|---|---|
| `lote-15-2026-12-26.json` (O Salto 1 e 2) | 8 | 16 | PODE GRAVAR 8 itens conferidos | **PODE GRAVAR** |
| `lote-15-livros-2026-12-26.json` (dois livros) | 8 | 33 | PODE GRAVAR 8 itens conferidos | **PODE GRAVAR** |
| `/tmp/lote15-descricoes-com-email.json` (fora do repositório) | 4 línguas | 8 | não passa pela trava comum: a cópia esconde o e-mail | **texto aprovado**; gravar por outro caminho |

142 trocas no total, contando as descrições fora da fila. Nenhuma foi descartada.

**A fila das expedições mudou depois do teste das 17h.** É preciso enviar a versão nova ao GitHub antes de gravar. O texto anterior e as somas são os mesmos, então a cópia do teste continua valendo. A fila dos livros não mudou.

## O que eu mudei (em `trocas.py`; as filas e o MUDANCAS.md foram refeitos por `monta.py`)
1. **Aviso de risco, nas duas partes e nas 4 línguas.** "Barcos de passageiros menores" podia ser lido como passageiros menores de idade, e não dizia o limite. Agora: "barcos com até 12 passageiros", como na regra da Autoridade Marítima da Noruega.
2. **O Salto 1, inglês.** Com a troca 2, a frase seguinte ("It is bordered by the Arctic Ocean") parecia falar de Longyearbyen. Agora: "The archipelago is bordered by the Arctic Ocean". Nas outras línguas o sentido está claro.

## Fontes das trocas mais graves
| Assunto | Resultado | Fonte e como li |
|---|---|---|
| Paralelo 80 a cerca de 1.100 km do polo | certo: 10 graus de 111 km | conta; combina com Longyearbyen, a 78° N e 1.316 km do polo ([Visit Svalbard](https://www.visitsvalbard.com/en/about-svalbard/destinations/longyearbyen), aberta) |
| Longyearbyen, a mais ao norte com mais de mil moradores | certo | [Visit Svalbard](https://en.visitsvalbard.com/visitor-information/destinations/longyearbyen), resumo da busca; a página nova não repete a frase |
| Comunidades civis mais próximas do polo | certo; ao norte há só bases, como Alert | [lista das povoações](https://en.wikipedia.org/wiki/List_of_northernmost_settlements) e [Biblioteca do Congresso dos EUA](https://blogs.loc.gov/maps/2018/08/extremities-of-the-earth-the-northernmost-inhabited-point-part-2/), resumo da busca |
| População de 2012 | 2.504 em 1/1 e 2.642 em 1/7; "2,7 mil, sendo 1,8 mil noruegueses" fica próximo (2.195 nas povoações norueguesas, 1.788 com registro na Noruega continental); a queda para 200 no inverno não tem apoio | [Statistics Norway](https://ssb.no/en/befolkning/statistikker/befsvalbard/arkiv/2012-09-20), resumo da busca |
| Mínima de −46,3 °C, março de 1986 | certo | [Instituto Polar Norueguês](https://nettarkiv.npolar.no/www.arcticsystem.no/en/outsideworld/climate), resumo da busca |
| 1194, Barentsz em 1596, mineração com 26% do trabalho | certo | [Statistics Norway, 2012](https://www.ssb.no/a/histstat/svalbard/this-is-svalbard2012.pdf), aberta |
| Sem prova de povos antigos | certo: a tese da Idade da Pedra foi rejeitada em 1997; a dos pomores é discutida | [World History Encyclopedia](https://www.worldhistory.org/article/1922/a-history-of-svalbard) e [UNIS](https://www.unis.no/wp-content/uploads/2022/01/Summary02.pdf), resumo da busca |
| Setembro de 1943: Barentsburg, Grumant e Longyearbyen | certo | [Museu de Svalbard](https://svalbardmuseum.no/en/world-war-ii), aberta |
| Universidade: biologia, geologia, geofísica, tecnologia, desde 1993 | certo | [UNIS](https://www.unis.no/about/), resumo da busca |
| National Geographic, 2016 | é uma seleção do editor, não um prêmio; a edição polonesa credita **uma** foto ao Socci (a 2 de 14) | [em inglês, 6/12/2016](https://www.nationalgeographic.com/photography/article/best-adventure-photos-of-2016) e [polonesa](https://www.national-geographic.pl/nauka/najlepsze-zdjecia-2016-przygoda/), abertas |
| Primeira volta: 160.733 km, 60 países, 1.033 dias | certo | [Apple Books](https://books.apple.com/us/book/world-by-land/id1397565703), texto da editora, resumo da busca; o site do casal só dá a soma das duas viagens |
| World by Land em inglês, digital | certo (1/6/2015) | [Apple Books](https://books.apple.com/us/book/world-by-land/id1397420085), resumo da busca |
| Livraria Cultura fechada e site fora do ar | certo | [Jurinews, 27/2/2026](https://jurinews.com.br/index.php/brasil/tj-sp-confirma-falencia-e-livraria-cultura-encerra-atividades-divida-soma-r-285-milhoes) e [GiroNews](https://gironews.com/redes-shopping/livraria-cultura-tem-falencia-decretada-e-encerra-definitivamente-operacoes/), resumo da busca |

## Aviso de risco: fonte oficial e data
| Frase | Fonte oficial | Data |
|---|---|---|
| Erro com consequências muito graves; resgate pode ser impossível | [Serviço de Parques Nacionais dos EUA](https://www.nps.gov/cany/planyourvisit/riverscale.htm), classe VI, aberta (cópia guardada) | página de 18/4/2025 |
| Cinco vezes a altura do gelo, nunca menos de 200 m, barcos com até 12 passageiros | [Autoridade Marítima da Noruega](https://sdir.no/en/shipping/vessels/vessel-types/passenger-vessels/rules-for-passenger-ships-on-svalbard), aberta (cópia guardada, sem data); a [página nova](https://www.sdir.no/en/vessels/vessel-types/passenger-vessels/operasjon-pa-svalbard/) diz o mesmo | regra em vigor desde 1/2/2020 |
| Ursos: 300 m; 500 m de 1/3 a 30/6 | [Governo da Noruega](https://www.regjeringen.no/en/whats-new/amendments-to-the-svalbard-environmental-protection-act-provides-better-protection-for-polar-bears-and-seabirds/id3040472/), aberta | notícia de 30/5/2024; vale desde 1/1/2025; o [Governador de Svalbard repete em 2026](https://en.visitsvalbard.com/dbimgs/GovernorofSvalbard2026.pdf) (resumo da busca) |

O aviso está nas duas partes, nas 4 línguas, com o mesmo conteúdo.

## Descrições de O Mundo ao Lado (fora da fila)
- As 8 somas batem com a cópia inteira de fora do repositório. Escondendo o e-mail, o texto anterior é igual ao da cópia do teste.
- O e-mail do texto novo é o mesmo do anterior, no texto e no link.
- Português refeito e francês traduzido: fiéis, sem perda. "Três anos e dois meses" combina com a análise do livro.

## Para depois da gravação
- O `gravar.py` não confere campos que não são texto. Olhar se o botão da Livraria Cultura sumiu (`onde-comprar-link-1` vazio) e se os textos das fotos entraram.
- Ver nos temas claro e escuro o aviso de risco e o link "Continua na parte 2". Não vi as páginas no ar.
- O Salto 2 está com `publicar` desligado, mas não é rascunho. A parte 1 agora leva a ela: conferir se a página abre nas 4 línguas.

## Dúvidas para o dono
As do `PERGUNTAS.md` continuam. **Quem desceu a geleira** segue aberta; não mudei nada. A edição polonesa, reaberta, diz Ben Stookesberry e 18 metros. O que há de novo:
1. **Temporada:** o [TheTVDB](https://www.thetvdb.com/series/kaiak/seasons/official/3), feito por usuários, põe Svalbard na **terceira** temporada de Kaiak (março de 2013) e o Havaí na quarta. O texto diz quarta. Não mudei.
2. **Frio de 25 graus negativos:** o resumo do [episódio 8](https://www.thetvdb.com/series/kaiak/episodes/8014711) fala em 0 °C em pleno verão. Reforça a pergunta ao Socci.
3. **National Geographic:** a edição polonesa mostra uma foto dele. Se foi só uma, dá para dizer "uma de nossas fotos". O texto atual serve nos dois casos.

## Contatos
O `antes.json.gz` de hoje já está sem telefone e sem e-mail (o `PERGUNTAS.md` dizia que ainda tinha). A versão antiga, no histórico do git (commit 68358b02), é assunto da limpeza do histórico.
