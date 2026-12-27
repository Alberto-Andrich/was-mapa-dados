# Como traduzir "Onde é o fim do mundo?"

Você escreve só dois arquivos: `TEXTO-<LÍNGUA>.md` e `info/textos-<língua>.json`. Não faça commit nem push. Não mexa em nenhum outro arquivo. Não precisa da internet.

1. **Texto.** Traduza `TEXTO-PT-v2.md` inteiro, da primeira à última linha: chapéu, linha fina, corpo, fichas, avisos, legendas, "Aventure-se", "Leia também" e "Fontes". A mesma ordem, os mesmos parágrafos.
2. **Fica igual:** os marcadores `<!-- corpo:início -->` e `<!-- corpo:fim -->`, as linhas entre colchetes ([INFOGRÁFICO 1: vizinho], [FICHA 1], [AVISO: russia], [AQUI NÃO VAMOS], [MAPA DA WAS]) e os títulos técnicos `### FICHA n`, `### AVISO russia`, `### AQUI NÃO VAMOS`. Os endereços dos links não mudam; o texto do link é traduzido. A frase em negrito "Aqui não vamos." é traduzida.
3. **Tom.** Frase curta, palavra simples, como quem conta. Tem que soar escrito por um nativo, não traduzido. Nada de travessão (— ou –). O sinal de menos dos graus (−) fica.
4. **Exatidão.** Nenhum número, data, nome ou "segundo tal fonte" some ou muda. Não acrescente nada.
   - Bruno Pereira e Dom Phillips: "acusado" nunca vira culpado.
   - Povos indígenas: nomes de povo na forma usada com respeito na sua língua. Nunca "tribo primitiva", "índios" ou parecido.
   - "Ilhéus" de Tristão, "criador", "caçador": sem apelido.
5. **Números.** Inglês: 2,435 e 5.5; quilômetros ficam (kilometres). Espanhol: 2.435 e 5,5. Francês: espaço fino entre milhares (2 435, com U+202F) e vírgula; espaço antes de : ; ? ! e dentro de « ». Inglês britânico: neighbour, metre, "29 August 1930".
6. **Nomes.** Use os de `info/mapa.json` (campo `nome`) para os lugares. St. Kilda, Rapa Nui, Yaripo, tapu, cleits ficam. O romance de Verne leva o título conhecido na sua língua (The Lighthouse at the End of the World; El faro del fin del mundo; Le Phare du bout du monde).
7. **"O fim do mundo".** O título é a expressão da sua língua para lugar remoto: "Where is the end of the world?", "¿Dónde está el fin del mundo?", "Où est le bout du monde ?". Use a mesma expressão no texto inteiro. No francês é "le bout du monde", nunca "la fin du monde".
8. **Infográficos.** `info/textos-<língua>.json` é só o objeto da chave `pt` de `info/textos.json`, traduzido: mesmas chaves, mesma ordem de listas, `fmt` com os separadores da sua língua. Texto vazio fica vazio. Rótulo curto: cabe no lugar do português. Confira com `python3 -m json.tool`.
9. **No fim**, confira por script: mesmo número de linhas com [..] e de links, mesmos endereços, mesmos títulos (#), nenhum travessão, e os números do corpo batem com os do português.
Relatório: até dez linhas, com as dúvidas de sentido que você achou no português.
