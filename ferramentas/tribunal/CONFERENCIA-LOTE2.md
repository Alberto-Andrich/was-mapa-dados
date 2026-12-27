# Tribunal da História, lote 2: conferência da Conta 1 (27/12/2026)
Os 8 textos em português foram lidos inteiros. Nas outras línguas: Scott e Cerro Torre inteiros; nos outros seis, abertura, versões, balança e fim. Os números de todos os blocos foram comparados por programa nas 4 línguas e batem. A pesquisa não foi refeita e nenhuma fonte foi aberta.
Os originais de `ferramentas/conta2-c/` não foram tocados: as mudanças abaixo só existem nas cópias daqui.

| Caso | Mudança | Por quê |
|---|---|---|
| Scott | Frase do cartão, pt e fr: "De quem foi a culpa?" virou "O que os matou?"; "À qui la faute ?" virou "Pourquoi ?" | A WAS não julga; en e es já perguntavam a causa |
| Scott, Piri Reis | Em português, "Antártida" virou "Antártica" | É a forma do caso de 1820 e da maioria do site |
| Machu Picchu | Título de busca, 4 línguas: "descobriu" entre aspas | Havia gente morando lá |
| Darwin ou Wallace | Título de busca: pt "quem criou a seleção natural?" virou "quem achou"; fr "qui a trouvé la sélection ?" virou "à qui la sélection naturelle ?" | Ninguém criou a seleção natural; o francês estava cortado |
| Elcano ou Enrique | es "una esclava" e fr "une esclave" viraram "una mujer esclavizada" e "une femme… réduite en esclavage" | Igual ao português e ao inglês |
| Piri Reis | Resumo: "é um tesouro" virou o motivo (guarda parte de um mapa perdido de Colombo) | Era elogio; agora é fato, e está no corpo |
| Piri Reis | fr "copiée sur un peuple" virou "reprise d’un peuple" | Francês errado |
| Gusmão | Quadro da balança reescrito nas 4 línguas | Lido por alto, dizia "O padre voou" |
| Cerro Torre | "nos dias sem explicação" virou "em parte daqueles dias de 1959" | Soava como suspeita |
| Todos | `consulta` 27/12/2026 e `titulo_curto` | Data das fontes; tira o que vem depois do travessão nos títulos de "Para ir mais longe" |
| Todos | `NOMES` saiu dos casos e foi para `nomes_fontes.py` | Uma lista só |

`monta.py`: 8 casos no fim de `CASOS` e o campo opcional `titulo_curto`. As 10 saídas antigas ficaram idênticas, byte a byte. O limite é de 60 casos (o minuto de `atualizado-em`); são 18.

## Só apontado
1. **Cerro Torre:** Garibotti, Cordes, Messner e Gianluigi Maestri estão citados pelo nome. Tudo que é acusação tem dono, e Maestri responde a cada ponto. Fica de fora, como está, a tese de que a família de Egger recebeu informação errada: decisão do Alberto.
2. **Scott:** a tese contra Teddy Evans e Meares aparece com autor e com resposta.
3. **Nilo:** a crítica à nascente de 2006 vem de uma reportagem só. O texto diz isso.
4. **Elcano ou Enrique:** as longitudes de Ternate e Sumatra têm a Wikipedia como fonte. Vale trocar por GeoNames, como Malaca.
5. **Tamanho:** 1.010 a 1.180 palavras em português na página montada, contando fontes e ligações. Os 10 anteriores vão de 750 a 1.350.
6. **`fila.py ids`** só volta a rodar com os 8 ids em `ids.json` e as 8 fotos com `conferida` em `True`. `fila.py preparar` reescreve `fotos/lista.txt`, `criar-itens.json` e outros: para este lote, usar os arquivos `-lote2`.

## Fotos
Uma por caso, em `fotos/lista-lote2.txt`. Três são verticais, porque a opção horizontal é pequena, fraca ou não existe: caderno de Darwin, Piri Reis e Cerro Torre. O `pos` delas é palpite: olhar o corte. No Gusmão, a gravura da BnF não tem no Commons a etiqueta de domínio público dos EUA; a reserva `The flying ship LCCN2004665410.jpg` tem.
