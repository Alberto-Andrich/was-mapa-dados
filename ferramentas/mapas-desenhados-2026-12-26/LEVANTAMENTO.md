# Mapas desenhados pela WAS: levantamento (26/12/2026, noite)

Só levantamento. Nada foi mudado, publicado nem aberto no site. Regra: decisão de 26/12, 19h06.
Lista página por página: `lista.csv`. Refazer: `python3 junta.py` e depois `python3 levanta.py`. Mapas que ficam: `ficam.tsv`, escolhidos à mão.

## Resumo
- **436 páginas** têm mapa desenhado no código (462 desenhos em português; as outras línguas repetem).
- **412 já têm também o mapa da WAS.** O desenho não fica ao lado dele: aparece antes de o mapa abrir, some quando ele abre e volta se ele falhar.
- **24 só têm o desenho**: 23 Grandes exploradores e o Léo Papini. São o erro que o leitor vê o tempo todo.
- Dá para resolver sem gravar nada no CMS: versões novas dos mini-mapas e troca de linhas no Webflow.

## Por tipo
| Tipo | Páginas no índice | Com desenho | Desenho e mapa da WAS | Só desenho | Só mapa da WAS |
|---|---|---|---|---|---|
| Grandes exploradores | 303 | 258 | 235 | **23** | 1 |
| Destinos | 503 | 123 | 123 | 0 | 378 |
| Expedições históricas | 40 | 30 | 30 | 0 | 10 |
| Reportagens `/world/` | 48 | 16 | 16 | 0 | não contado |
| Aventureiros | 32 e o Léo | 9 | 8 | **1** | 24 |
| Sobreviventes, tribunal, mistérios, radar, filmes | 56 | 0 | | | |
| Perrengues, descobertas, biblioteca, galerias | 636 | nenhum achado | | | |

- Os 16 das reportagens: Aéropostale, navegadores portugueses, Brejões, incêndios do Pantanal, Inuit, Mundo por Terra, Nordeste da Groenlândia, Passagem Noroeste, O Salto, Pantanal, Rota Polar, Socotra, Yellowstone, Antártica, Cambridge Bay e Costa Rica. Quando há 2 ou 3 desenhos, o script já esconde os outros.
- Asmara e Elbrus não têm mapa de propósito (decisão de segurança de 24/12).
- 44 Grandes exploradores não têm mapa nenhum. Não é desenho, então não entrou na conta.
- Richard Burton tem **dois** mapas da WAS na página (o geral e o do Brasil em 1867). A regra pede um só.
- Rotas: a página Rotas e caminhos já usa o mapa da WAS. Plantão: nenhum mapa desenhado no script.

## O mapa da WAS tem tudo o que o desenho mostra?
Vale para as 412 páginas com os dois.

| | Páginas |
|---|---|
| Nada importante faltando no que foi conferido (as 16 reportagens entram aqui, mas não foram comparadas) | 377 |
| Faltam rotas de caminhada ou acesso | 18 destinos |
| Faltam lugares, rios ou estradas | 15 destinos e 2 exploradores |

Como foi conferido:
- **98 exploradores: desenho aberto** e comparado nome por nome. Só Sally Ride difere: Santa Monica no desenho, Los Angeles no mapa da WAS.
- **As outras:** os desenhos estão no Webflow e não foram abertos. Comparei a descrição (alt) com os pontos e rotas. Nome que só exista dentro do desenho pode ter escapado. Nome de país, mar ou região não contei como falta.
- **As 16 reportagens:** não comparadas uma a uma, porque o texto delas não está no repositório.

**Rotas que faltam (18):** Everest, Annapurna, Broad Peak, Cho Oyu, Dhaulagiri, Gasherbrum I, K2, Kangchenjunga, Lhotse, Makalu, Manaslu, Nanga Parbat, Kosciuszko, Vinson, Ojos del Salado, Hang Son Doong, Iguaçu e Carstensz (voo). Em quase todos esses cumes o mapa da WAS traz as expedições históricas, mas não o trekking que o leitor faria. **Essa falta já existe hoje** para quem abre o mapa.

**Lugares que faltam (17):** Drach, Gruta Azul, Frasassi, Eisriesenwelt, Škocjan, Waitomo, Mammoth, Carlsbad, Banff, Manu, Aleutas, Valdés, Thistlegorm, Santorini, Cabo Horn, Dumont d’Urville e John Rae. O que falta em cada um está na coluna `falta_no_interativo`.

## O que fica
**47 mapas históricos ou de referência** (`ficam.tsv`):
- **Mapas de época:** Cantino 1502, Juan de la Cosa 1500, Waldseemüller 1507, Mercator 1569, Champlain 1612, Rondon-Roosevelt 1914 e outros. São documentos.
- **Mapa de caverna:** Mammoth, de Stephen Bishop, 1842.
- **Esquemas:** modelos de continentes, mapa do Kp das auroras e temperatura do mar da NOAA. Explicam uma ideia, não o roteiro de ninguém.
- **Foto de satélite** do Xingu, da NASA.

**Para o Alberto decidir (4):**
1. Flávio Leão: infográfico das 29 etapas, com o traçado desenhado, ao lado do mapa da WAS. Sugiro pôr as etapas no mapa e tirar esse infográfico.
2. Mundo por Terra: foto do mapa impresso no livro. Sugiro manter, como documento.
3. Alerta WAS: 238 minimapas de país, pedidos por ele em 17 e 18/12. Sugiro manter, como ícone de localização.
4. Arthur Simões: imagem antiga "Mapa e números Pedal na Estrada". Está num campo antigo; falta ver se a página ainda a mostra.

## O que o leitor perde se o desenho sair
| Uso | Se esconder por script (proposta) | Se apagar do CMS |
|---|---|---|
| Compartilhar no WhatsApp e redes | Nada. Nenhum mapa desenhado pela WAS é imagem de compartilhamento no índice da busca nem nos dados para o Google | Nada |
| Sem JavaScript | Nada: o desenho continua no código e aparece | Fica sem mapa |
| Aparelho que não abre o mapa | Vê aviso e botão para o Mapa da aventura, como já ocorre em guias | Igual |
| Google Imagens | O arquivo e a descrição continuam no código; pode perder posição por estar escondido | Sai aos poucos |
| Leitor de tela | Nada, se a descrição for mantida | Perde a descrição |
| Impressão | Não testado. O mapa interativo pode sair em branco no papel; hoje, com ele aberto, o desenho também já não aparece | Igual |

## Proposta, em lotes
| Lote | O que fazer | Páginas | Itens do CMS |
|---|---|---|---|
| **1. As 24 só com desenho** | Exploradores: `mini-mapa-v145` com os 23 mapas. Léo: `mini-mapa-aventureiros-v5`, que já está em `v1/mini/` | 24 | 0 para os 23 |
| **2. Desenho nunca mais aparece** | Levar para todos os mini-mapas o "quadro liso" que os destinos já usam (v83 e v87): esconde o desenho desde o começo e, se o mapa falhar, mostra aviso e botão | 412 | 0 |
| **3. Completar o mapa da WAS** | 17 páginas com lugares; depois as 18 rotas, com traçado de fonte aberta e segunda leitura, porque caminhada em altitude é informação que pode machucar | 35 | 0 onde o mapa vem do script |
| **4. Acertos** | Juntar os dois mapas do Burton e aplicar as 4 respostas do Alberto | até 5 | poucos |

Lotes 1 e 2 podem sair juntos, na mesma troca de linhas. O lote 2 não precisa esperar o 3: quem abre o mapa hoje já não vê o desenho.

**Lote 1, já ensaiado:** rodei o gerador que existe (`ferramentas/mini/gerar_perfis.py`) numa cópia fora do repositório. Os 23 mapas saíram, todos os nomes e rotas dos desenhos estão neles, e o arquivo cresce cerca de 21 KB. Não foi visto na tela.

**Trocas no Webflow para os lotes 1 e 2: cerca de 20 linhas, uma publicação.**
- 4 modelos: Exploradores, Destinos, Aventureiros e Expedições históricas (esta usava a v68 na cópia de 21/12).
- 13 reportagens com script registrado, e 3 com linha no rodapé: Antártica, Cambridge Bay e Costa Rica.

**Tráfego:** 298 das 436 páginas buscam o desenho no Webflow, com média de 58 a 93 KB nos destinos, exploradores e expedições, e perto de 480 KB nos aventureiros. Todos têm carregamento adiado; escondidos desde o começo, a tendência é o navegador nem baixar. Falta medir.

**Por que não reescrever a página no Worker:** ele só age no domínio oficial, não no espelho, e tiraria o desenho também de quem está sem JavaScript.
**Por que não só uma regra de estilo no tema:** seria uma linha, mas deixaria um buraco vazio quando o mapa falhasse.

## Não conferido
- O site no ar e o rodapé atual de cada modelo. Confirmar antes da troca.
- Os desenhos guardados no Webflow e o texto das reportagens. Os nomes dos desenhos delas vêm da lista de arquivos; Cambridge Bay e Costa Rica, da varredura de 15/12.
- Lincoln Ellsworth e Jacques Piccard: situação deduzida pela tabela do mini-mapa.
- Perrengues (25 de 60), descobertas (20 de 40), galerias e quase toda a biblioteca não têm o texto completo nas cópias. Uma busca em todo o repositório não achou figura de mapa nelas.
- Mapas históricos: escolhidos pela legenda, sem abrir as imagens.
