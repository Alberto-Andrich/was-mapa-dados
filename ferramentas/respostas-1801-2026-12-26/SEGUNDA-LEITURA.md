# Segunda leitura das 8 filas (26/12/2026)
Quem leu não escreveu nada desta pasta. Nada foi gravado no Webflow. Depois das correções rodei `monta.py` e `testes.py`: as 8 passam na trava, na ordem abaixo.

| Fila | Veredito | O que mudei |
|---|---|---|
| `exploradores-rotulo` | PODE | Nada. O "Aventureiros WAS" que sobra no Coronel Leite é o cartão da Karina, que o Alberto ainda não decidiu |
| `exploradores-cartoes` | PODE (opcional) | Nada. Só mexe em cartões de Alberto, Socci e Kodja, já certos |
| `galerias-aviso` | PODE, conferindo as datas no dia | Nada |
| `galerias-textos` | PODE | Aconcágua e livro do Ártico, ver abaixo |
| `livros-trilhos` | PODE | Nada. Conferir no espelho qual é a foto |
| `beto-pandiani-seo` | PODE | Nada. Diz "navegou pela Passagem Noroeste até Arctic Bay", certo para a Rota Polar |
| `historico-filmes` | PODE | Luzes do Norte e jubartes, ver abaixo |
| `brejoes-direcao` | PODE | Nada |

## Ordem
1. `nomes-de-filhos`, `respostas-1754-reservada`, `respostas-1754-aventureiros`.
2. `exploradores-rotulo`, `exploradores-cartoes`, `brejoes-direcao`.
3. `galerias-aviso`, `galerias-textos`, `livros-trilhos`, `beto-pandiani-seo`, `historico-filmes`: não dependem de ninguém e podem ir já.

Se o grupo 2 for antes do 1, a trava responde NÃO GRAVE (testado).

## O que mudei
- **Aconcágua, altura (4 línguas):** saiu "7 mil metros"; ficou "nos levou a uma grande altitude, proporcionando uma visão única do cume". O cume tem 6.961 m e não há prova da altura do voo. Não usei "perto do cume": o original fala da vista do cume, não da distância. O resto do parágrafo é o mesmo.
- **Aconcágua, piloto:** en e fr diziam "up there" e "là-haut"; agora "there" e "jusque-là", como o "até lá" do português.
- **Livro do Ártico (pt):** repetia "planeja" e "Além das fotografias".
- **Luzes do Norte (4 línguas):** o texto novo punha o documentário de 2017 e o filme de 2025 lado a lado e parecia que eram o mesmo. Agora diz que o de 2017 não foi lançado (resposta dele, 18h04) e que no IMDb ele "também aparece" no filme de 2025. O crédito aparece na ficha do IMDb, vista no resultado da busca.
- **Jubartes (pt):** tirei o "ainda" repetido.

## Fontes reabertas
| Fonte | O que diz | Data |
|---|---|---|
| gov.uk, Afeganistão | Contra qualquer viagem; estrada muito perigosa; risco alto de prisão, sequestro e atentado; país todo, sem citar o Wakhan | Atualizada em 30/7/2026. Cópias de 2/12 (página) e 12/12 (dados), com a mesma data. **Não recebi cópia de hoje: abrir no dia de publicar** |
| gov.uk, Rússia | Contra qualquer viagem | 1/12/2026, válida em 25/12 |
| gov.uk, Iêmen | Contra qualquer viagem | 10/12/2026, válida em 26/12 |
| gov.uk, Irã | Contra qualquer viagem | 18/11/2026, válida em 25/12 |
| gov.uk, Paquistão | Todo o Baluchistão e 10 milhas da fronteira afegã | 23/12/2026, válida em 25/12 |
| Governo do Canadá, frio | -55 ou menos: pele congela em menos de 2 minutos | 16/12/2025 |
| Abismo Anhumas | 72 m; 8 m sem certificado; 18 m com; equipamento só o deles | sem data |
| Airbus | "He had never been up there", sobre o piloto Freschi, em 2019 | 1/2020 |

## Falta
1. **O mesmo "7 mil metros" está em outros lugares:**
   - Perfil do Alberto (`al-andrich`), 2 vezes por língua: "a cerca de 7 mil metros de altitude" e o número em destaque "7 mil m de altitude no voo diante do Aconcágua". Não mexi: é a página dele e o destaque precisa de outro número.
   - `v1/mapa-aventura/guias/fotos/{pt,en,es}-2.json` e a linha do tempo dentro de `v1/mini/mini-mapa-*.js`. Precisam de versão nova.
2. **Pergunta ao Alberto:** até que altura o helicóptero foi em 2013? A Airbus conta que, em 2019, Freschi nunca tinha estado no alto da montanha. A frase "fui a única pessoa que ele levou até lá" fica, porque é dita como relato do piloto.
3. **Foto nos trilhos:** não vi a imagem. A página diz "numa das fotos"; olhar no espelho antes de publicar.
4. Descrição de busca do perfil do Alberto: 161 a 164 letras em pt, en e es. O Google pode cortar o fim; não impede.
5. Tema claro e escuro: não abri navegador. As filas só trocam texto e acrescentam parágrafos comuns.
