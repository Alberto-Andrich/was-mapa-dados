# A rota da descoberta no mapa do guia "Terra de Francisco José" (27/12/2026)
Nada foi publicado. O Webflow não foi mexido.

| Arquivo | O que é |
|---|---|
| `v1/mini/mini-mapa-destinos-v91.js` | v90 + 1 mapa, `franz-josef-land`. `sha384-LWYmqeS9Xnadwc4CTQAlGmG6SZ/qlf+ni49Y4GaV3uEiQMmSf2Vv3jbQhFEVNSUW` |
| `ferramentas/cms/fila/destinos-russia-norte-5.json` | troca a frase do mapa e o `data-mapa-alt`, 4 línguas |
| `gerar_guia.py` | faz os dois; não escreve por cima de arquivo que existe |
| `teste_guia.py` | página local, 4 línguas, 1440 e 390, claro e escuro |

## O que aparece
- **4 trechos com nome na legenda:** navio de Tromsø ao gelo; à deriva até as ilhas; Payer de trenó; a volta, a pé e de barco, e Vardø. A geometria é a de `v1/mapa-rotas-v3.json`, igual à do Mapa da aventura e do globo, sem mudar nenhum ponto. Não há buraco entre "Preso no gelo" e a deriva.
- **Pontos novos:** Tromsø, Preso no gelo, Onde o navio parou, Resgate em Nova Zembla, Vardø. Os 4 cabos ficam nas mesmas posições, agora com "Cabo" no nome.
- **Tegetthoff, o cabo e o navio:** o lugar do navio se chama "Onde o navio parou". A ficha dele e a do cabo explicam a diferença.
- **Abre com a rota inteira.** A lupa da ficha aproxima das ilhas. Os botões "Rota inteira" e "Arquipélago" trocam a vista.
- **A ficha abre na Terra de Francisco José** e as setas seguem a rota. Para isso há um ponto no lugar da página, que não é desenhado porque o alfinete já está ali.
- "Traçado aproximado" está na ficha de cada trecho e na legenda da figura.

## Como convive com o data-mm
O mapa leva `px:1`: a tabela do script vence o `data-mm` do CMS. O `data-mm` não precisa mudar. Com a v90 no rodapé, volta o mapa de antes.
`g:['-']` deixa de fora os outros destaques da WAS, que apareceriam com a vista larga. `pol:1` mantém o globo, sem o esticado do plano perto do polo.

## Aplicar, nesta ordem
1. Enviar `mini-mapa-destinos-v91.js` e esperar 200 no endereço do Worker.
2. Guardar cópia do rodapé do modelo Destinos. Trocar só o número: `mini-mapa-destinos-v90` por `v91`. Se a linha tiver `integrity`, usar o sha384 acima.
3. Aplicar a fila 5. O `antes_sha256` conta com as filas 1, 3 e 4 já aplicadas. Se não bater, o corpo mudou: não forçar.
4. Publicar no espelho e olhar o guia nas 4 línguas antes do oficial.

**Desfazer:** voltar o rodapé para v90 **e** trocar cada `depois` por `antes` na fila 5. Só um dos dois deixa a frase prometendo a rota sem o mapa.

## Fontes
Lidas pelos trechos da busca, não por inteiro.

| Fato | As fontes dizem | No mapa |
|---|---|---|
| Partida de Tromsø | 13/7 (Wikipédia em inglês); 14/7 (polarresearch.at) | julho de 1872 |
| Preso no gelo | 20/8 (prefácio do livro de Payer); 21 ou 22/8 (relatório de Weyprecht; diário de Haller); fim de agosto (Wikipédia) | agosto de 1872 |
| Terra avistada | 30/8/1873 | 30 de agosto de 1873 |
| O navio para | fim de outubro (Wikipédia); começo de novembro (notícia de 1874) | fim de 1873 |
| Cabo Fligely | 12/4/1874 | abril de 1874 |
| Abandono | 20/5/1874 (Barr, Polar Record) | 20 de maio de 1874 |
| Mar aberto | 13, 14 ou 15/8 | meados de agosto |
| Resgate | 24/8/1874 (Barr; Polarforschung 1974; Arctic 44); uma notícia de 1874 diz 29/8 | 24 de agosto de 1874 |
| Vardø | 3/9 (Barr); 2/9 (a mesma notícia de 1874) | setembro de 1874 |
| Otto Krisch | morto em 16/3/1874, enterrado na ilha Wilczek; 23 voltaram (Polarforschung 1974) | março de 1874 |

Endereços: en.wikipedia.org/wiki/Austro-Hungarian_North_Pole_expedition · doi.org/10.1017/S0032247409990568 · epic2-clone.awi.de/28042/1/Polarforsch1974_2_9.pdf · pubs.aina.ucalgary.ca/arctic/Arctic44-2-165.pdf · gutenberg.org/ebooks/60258 · opac.geologie.ac.at (Weyprecht e Payer, 1874) · polarresearch.at · derstandard.at/story/3000000184753 · search.library.wisc.edu (notícia de 1874).

## Posições que podem melhorar, nos três mapas juntos
- **Resgate:** a linha põe o ponto a 73,3° N. As fontes dizem cabo Britvin, ao sul do estreito de Matochkin; pelo contorno da costa, perto de 72,75° N, uns 60 km mais ao sul. A latitude exata do cabo não foi confirmada. A ficha diz "posição aproximada".
- **Preso no gelo:** Weyprecht deu 76°22′ N, 62°3′ E. A linha usa 62,5° E, uns 12 km a leste.
- Ficou igual ao Mapa da aventura de propósito. Mudar só aqui faria os mapas discordarem.

## Conferido
- Sem o cabeçalho e sem a entrada nova, a v91 é a v90 byte por byte (`cmp`). As 308 páginas da tabela são iguais. `node --check` passou.
- `teste_guia.py`: 16 aberturas, rota inteira dentro do quadro em todas, sem erro de script, contraste de texto de 5,2 para cima.
- Teste: `python3 -B teste_guia.py <pasta das telas> <repo>/v1/mini <fila 5>` (pede MapLibre 5.24.0 em `/tmp/ml`). Capturas em `/home/claude/w80/tegetthoff-guia/`, fora do repo.

## Não conferido e limites
- O satélite e a imagem do polo não abrem no teste (vai uma cor lisa; o disco cinza no alto das capturas é isso). Olhar no espelho.
- No botão "Plano", a rota fica no alto do quadro, com nomes amontoados e parte sob os botões. É limite do motor perto do polo; o mapa abre em "Globo".
- No celular, "Ler na página" pode não rolar em algumas fichas abertas logo depois da ficha de um trecho: o motor acha o nome na própria ficha. Visto no código, vale para os outros mapas com rotas. Não foi mexido.
- Na ficha de Vardø, "Ler na página" leva ao parágrafo de Nansen, o único do guia que cita Vardø.
