# Segunda leitura, parte 1: grupos A1, A2, A3 e B1 (28/12/2026)
Vinte e um duelos lidos inteiros nas 4 línguas por quem não os escreveu. Cerca de 70 consultas à web. As páginas foram lidas por uma ferramenta que devolve resumo e trechos curtos, não o texto inteiro.
**Conferi de novo:** o que os FONTES marcam como fraco e as citações de mais peso. **Não reabri** as fontes já marcadas como abertas quando não havia dúvida: valem pelo trabalho de quem escreveu. Nenhum falante nativo leu en, es e fr. Não vi nenhuma imagem.
**Situação:** 18 prontos, 3 prontos com ressalva, nenhum a segurar.

## Em todos
- Títulos iguais no padrão dos outros: "vs." em inglês e "contra" em espanhol (havia "v", "vs" e "x"). Dos seis já no ar, três ainda usam "v" e "x": não mexi.
- "Isso tem nome: racismo" se repetia em quatro duelos. Ficou só no de Ihering; nos outros o racismo continua dito, com outras palavras.
- Campo `estado` atualizado.

## Grupo A1
| Duelo | Situação | O que mudou |
|---|---|---|
| MacLeay x Merian | pronto | **Gosse diz que o próprio MacLeay feriu o beija-flor.** O FONTES-A1 dizia o contrário; o cartão curto estava certo e ficou. Corrigi texto e mapa. A frase da "falsidade" confere na carta |
| Hall x Caton-Thompson | pronto | Citações de Hall e de 1931 conferidas (NOVA, Ndoro), e também Chirikure e os três clãs. Só a frase do racismo mudou |
| Sharp x Finney e Piailug | pronto | Saiu "mais da metade da ilha": duas fontes dizem isso, mas o Taiti tinha uns 95 mil habitantes em 1977. Simulação: publicada em 1973. Origem no oeste confirmada na PBS, fonte nova |
| Peixoto x Chagas | pronto | Nada. Conferi datas de Peixoto, cadeira de higiene, discurso, comissão e desafio |
| Heezen e Cousteau x Tharp | pronto | Nada no texto. Heezen nasceu em 1924 mesmo; falas, oito meses e terremotos conferem. Cartão: dezenas de milhares de terremotos |

## Grupo A2
| Duelo | Situação | O que mudou |
|---|---|---|
| Ihering x Horta Barbosa | **com ressalva** | Rondon: primeiro diretor do serviço, com fonte (uma nota diz que só nos 7 primeiros meses). A ida para Vanuíre não tem data segura: o texto diz que os sobreviventes "acabaram" nas duas áreas. Frases de 1907 e 1908 conferidas. **Ressalva:** a crítica a Horta Barbosa vem de uma só historiadora, citada pelo nome; e a foto do grupo kaingang tem de ser vista antes |
| Sepúlveda x Las Casas | pronto | Confirmado: nunca foi à América e a junta nunca deu parecer final. O texto agora afirma isso, com fonte. Saiu a ideia de que os povos escreviam "para cobrar a resposta". Las Casas: 1484 confere. A carta nahua confere |
| Gobineau x Firmin | pronto | "Revolução de pessoas escravizadas" no lugar de "revolta". "Um intruso" confere no original. O censo confere no trecho do IBGE (a página não abriu) e em outros veículos. Cartão: sem as 451 páginas; "ao menos duas vezes por semana" |
| Margaria x Messner e Habeler | pronto | Nada. Dos dois alpinistas, vivos, só há fatos públicos da subida |
| Cuvier x Lamarck | pronto | Saiu "mais de vinte anos"; entrou "até a morte de Lamarck, em 1829". A idade das múmias aparece como conta de Cuvier, confirmada por carbono |

## Grupo A3
| Duelo | Situação | O que mudou |
|---|---|---|
| Meggers x Roosevelt | pronto | Nada no texto. Anos de Meggers e a frase de Woods conferem. Cartão: saiu "poder central apoiado na agricultura" |
| Petermann x Osborn | **com ressalva** | Nada. Anos de vida dos dois e o texto de janeiro de 1865 conferem. **Ressalva:** Alexey vem só do nosso perfil de De Long; não reabri fonte de fora |
| Dalrymple x Cook | pronto | Dois "mas" seguidos. O dia 30/1/1774 confere no diário |
| Buffon x Jefferson | pronto | Buffon morreu em 1788, confirmado. Espanhol: "astas" no lugar de "cuernos". Cartão: 1780 a 1788, como a página |
| Alden x Bretz | **com ressalva** | **Saiu a carta de leitor.** Entraram o livro de lendas feito pelas próprias Tribos Colville (Clara Moore, Sanpoil) e o relato Nez Perce filmado com licença (ICT News, imprensa indígena). Bretz: 1928 e 1956, juntando Baker e o Serviço de Parques. Medalha: a mais alta da Sociedade Geológica da América. **Ressalva:** as histórias são das tribos; bom não usar em propaganda nem com imagem |

## Grupo B1
| Duelo | Situação | O que mudou |
|---|---|---|
| Kehl x Roquette-Pinto | pronto | Nada. O placar de 25 a 17 está certo: o "69" é o número da nota |
| Sternberg x Finlay | pronto | **Erro corrigido:** só Moran adoeceu no barracão. A PBS diz "mais cinco"; o artigo de Reed, de 1902, diz que os outros foram picados em tendas, e que dez de 12 pegaram a febre. Fonte nova. Cartão: foi Sternberg quem mandou a comissão |
| Uhle x Tello | pronto | Duas frases mais claras. Cartão: as cabeças de pedra estavam numa ponte, não nas paredes |
| Forbes x Sars | pronto | Nada. Datas dos dois, Kinn, Manger e 1º de abril de 1841 conferem |
| Ptolomeu x Copérnico e Galileu | pronto | O livro de Copérnico foi suspenso até ser corrigido, com fonte nova. Carta de 1610 confere |
| Lowell x Wallace | pronto | Wikipédia trocada por Sky & Telescope. Cartão: saiu a entrevista a um jornal |

## Mapas
Coordenadas de memória: Valladolid e Qaqortoq conferidas em fonte aberta. Paramaribo, Belém, Londres, Paris, Washington e o meio de Vermont: li e fazem sentido, mas não achei página para cada uma.
Só um texto de ponto mudou, o de Havana, em `mapas-A1.json`. O `estrutura/mapas.json`, já reunido, ainda tem a versão antiga.

## Conferência por programa
`montar.py` sem `--gera`, com `--so` e `--mapas`: OK nos quatro grupos. Restam só os avisos de foto que falta em `imagens.json`.
