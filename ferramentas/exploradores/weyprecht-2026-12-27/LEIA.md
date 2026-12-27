# Karl Weyprecht: perfil novo de Grandes exploradores (27/12/2026)

`/explorers/karl-weyprecht`, 4 línguas. Nada foi enviado, gravado no Webflow nem publicado. Texto para leitura: `texto.md`. Fontes: `FONTES.md`.

**Fotos, id do CMS, passos 1 a 5 e scripts do passo 7: feitos em 27/12/2026.** Falta enviar, gravar e trocar os scripts no Webflow. Não rodar mais `montar.py` sem `ids`. A segunda leitura está em `SEGUNDA-LEITURA.md`.

| Arquivo | O que é |
|---|---|
| `weyprecht.py`, `comum.py`, `lote.json` | o perfil, as fotos e a configuração |
| `montar.py` | gera fila, mapas SVG, categorias e guia (cópia do lote W78) |
| `saida/exploradores-weyprecht-1.json` | fila do CMS, 4 itens, com o marcador `ID:karl-weyprecht`. Não disparar assim |
| `criar-weyprecht.json` | nome e slug do item a criar |
| `gerar_v147.py` | faz e confere `v1/mini/mini-mapa-v147.js` |
| `eventos.py`, `eventos.json`, `aplicar-eventos.py` | 2 fatos novos e 2 links no fato de 30/8/1873 |
| `variantes.py` | outros nomes, para o ligador |
| `mapa-exploradores-entrada.json` | linha e ficha para o Mapa da aventura |
| `consultas-weyprecht.txt` | pedido de busca no Commons |
| `teste.py`, `texto.py` | teste em tela e o `texto.md` |

## Escolhas
- **Categorias:** Polos (principal) e Ciência. Payer está em Polos e Montanhas.
- **Ícone:** `perereca-polo`, o padrão da categoria Polos neste gerador. Já está no CMS e na fila.
- **Países:** `at de`, principal `at`. Conferir o que o perfil de Payer usa em "Explore por país".

## Fotos
| Uso | Arquivo no Commons | O que se sabe pela busca |
|---|---|---|
| Principal | `Karl Weyprecht.jpg` | 1.216 x 1.800, domínio público (vida do autor + 70 anos), sem autor nem data |
| Segunda | `Franz Chalaupka Das Verlassen der Tegethoff am 20 Mai 1874.jpg` | 5.000 x 3.284, Franz Chalaupka, domínio público; assinada em 1899 |
| Reserva | `Weyprecht Karácsony 1874-52.JPG` | 2.538 x 1.653, domínio público. Natal de 1873 a bordo, desenho do próprio Weyprecht, publicado no Vasárnapi Ujság em 1874. O gerador só aceita 2 fotos |
| Trocada | `Julius Payer Nie zurück.jpg` | Já está no perfil de Payer |
| Reserva | `Julius von Payer und Karl Weyprecht, Hazánk s a Külföld, 1872.jpg` | 1.360 x 1.079; autor e licença por ler |
| Reserva | `WEYPRECHT Metarmorphosen des Polareises.jpg` | 1.696 x 2.562, folha do livro de 1879; licença por ler. O erro de grafia é do nome do arquivo |
| Reserva | `Burger, Wilhelm - Gruppenbild von der österreichischen Nordpolarexpedition am Melvill Bay. 75 Grad, nördlicher Breite, Melville Bay (Zeno Fotografie).jpg` | 1.576 x 1.114, Wilhelm Burger; licença por ler; pode não mostrar Weyprecht |
| Reserva | `Bad König Carl Weyprecht.jpg` | 1.920 x 2.560, foto atual; autor e licença por ler |

As duas fotos foram vistas e têm alt e legenda finais. A principal é vertical: na página sai inteira; no cartão quadrado o rosto cabe com a posição de 15% ou 20%. Quadro 3 por 2 ou centrado corta: somar `"h29208eae":[68,24,12,77,62]` à lista de rostos (`v1/cards/rostos-*.json`).

**Pedido de busca:** copiar `consultas-weyprecht.txt` por cima de `ferramentas/buscar-commons/consultas.txt` e enviar. O workflow **Buscar Commons** roda com o envio. Não troquei o arquivo porque outra busca o usou hoje às 11h31. O resultado apaga o `resultados.json` anterior.

## Aplicar
Na raiz, com `P=ferramentas/exploradores/weyprecht-2026-12-27`.
1. **Fotos.** Somar os nomes de `fotos-falta-baixar.txt` a `ferramentas/fotos-leves/commons-capas-2.txt` (ver antes se termina em quebra de linha) e rodar o workflow **Fotos leves** (`fotos-leves.yml`). Têm de aparecer em `v1/leves-h`, 1600 e 800: `Karl_Weyprecht-29208eae` e `Franz_Chalaupka_Das_Verlassen_der_Tegethoff_am_20_Mai_1874-ffadc23`. Olhar, corrigir alt e licença em `comum.py`.
2. **Segunda leitura.** Feita: ver `SEGUNDA-LEITURA.md`. Se a data de publicação mudar: `publicado_em` em `weyprecht.py` e `data` em `lote.json`.
3. `python3 -B $P/montar.py` grava os 4 mapas em `v1/exploradores/mapas` e a fila em `ferramentas/cms/fila/`.
4. **Criar o item** em rascunho, 4 línguas, coleção `6b0837c0a87db1ef502abe95`, só com o que está em `criar-weyprecht.json`. Pôr o id em `$P/ids.json`: `{"karl-weyprecht":{"id":"ID_DE_24_LETRAS"}}`.
5. `python3 -B $P/montar.py ids $P/ids.json` põe o id na fila e cria a leitura do guia, a base nova (309 registros) e `v1/exploradores/cat-6` (Polos 57, Ciência 60, as outras com o mesmo número). Não rodar mais sem `ids` depois disto.
   - Feito: a base de partida é `ferramentas/perfis-anos-2026-12-26/saida/base-2026-12-26-anos.json` (a do W78 com o ano de Beto Pandiani).
6. Enviar tudo, esperar o Worker e gravar: `bash ferramentas/cms/dispara.sh exploradores-weyprecht-1.json fim`. A gravação tira do rascunho.
7. **Scripts de categoria.** Feitos: `categorias-exploradores-1.0.4.js` e `catgaleria-1.0.4.js`, cópias da 1.0.3 com `cat-5` trocado por `cat-6`. Páginas e ids: passo 9 do `lote-w78/APLICAR-PASSO-A-PASSO.md`.
8. **Mini mapa.** No rodapé do modelo Grandes exploradores (`6b0837c0a87db1ef502abea0`), guardar cópia e trocar só `mini-mapa-v146.js` por `mini-mapa-v147.js`. O registro de 26/12, 23h41, diz que a v146 está no ar. Se houver outra lá, parar: a v147 nasce da v146. Se a linha tiver `integrity`: `sha384-LVrzDvoPoNJRSIMid99cT4pd8gQ9EiU+01WoBimqsPUiAj9EyA7bgxeLzsXfkURd`.
9. Publicar no espelho, olhar nas 4 línguas, claro e escuro, e só então no oficial.

## Onde ele entra depois
| Lugar | O que fazer |
|---|---|
| Guia Terra de Francisco José (`6b30b6bdf320c61ed94d0a9d`) | Exploradores que passaram por aqui: "teste" da fila `-lugares-ler`, `montar.py lugares`, gravar `-lugares.json`. Link em "Karl Weyprecht", na História |
| Perfil de Julius Payer (`6b088926c8710e18902fcdba`) | Link na 1ª menção ("Carl Weyprecht", seção da Groenlândia) e botão "Conheça também Karl Weyprecht". O perfil escreve Carl; este escreve Karl |
| Mapa da aventura | Somar `mapa-exploradores-entrada.json` a `nascimentos.json` e `fichas/fichas.json`; rodar o workflow "Mapa: exploradores" |
| Rota `payer-tegetthoff` | O botão só leva a Payer. Pôr Weyprecht pede versão nova de `mapa-rotas`, globo e linha do tempo |
| Linha do tempo e Neste dia | Com o perfil no ar: `python3 -B $P/aplicar-eventos.py mostrar`, depois `aplicar`. As datas 8/9/1838 e 29/3/1881 estavam livres |
| Ligador | `python3 -B $P/variantes.py aplicar` |
| Livros | "Die Metamorphosen des Polareises": ligar os dois lados pela API e somar `"karl-weyprecht":["die-metamorphosen-des-polareises"]` numa versão nova de `perfil-livros-explorador`. "The Terrors of Ice and Darkness" e "New Lands Within the Arctic Circle": Para ler |
| `ENTRADAS-NO-SITE.md` | Uma linha com a data do dia |

## Conferido
- `montar.py --rascunho` sem erro: links existentes e iguais nas 4 línguas, tamanhos de título e descrição, sem travessão.
- Ensaio dos passos 3 e 5, dos eventos e das variantes numa cópia, com id e fotos falsos: passou.
- `gerar_v147.py conferir`: sem o cabeçalho e a entrada nova, a v147 é a v146 byte por byte. 421 mapas iguais, 1 novo. `node --check` passou.
- `teste.py`: 16 aberturas (4 línguas, 1440 e 390, claro e escuro), sem erro de script, contraste de 5,2 para cima.

**Não conferido:** o satélite (no teste vai um ladrilho liso), a página de verdade no Webflow e o que está hoje no rodapé.

## Limites do mapa
- A linha é a de `v1/mapa-rotas-v3.json`, sem mudar ponto. O resgate está a 73,3° N; as fontes apontam uns 60 km mais ao sul (ver `mapa-tegetthoff-2026-12-27/guia/LEIA.md`).
- Darmstadt e Michelstadt ficam quase juntas: na vista larga só um nome aparece. O botão "Na Europa" aproxima.

## Desfazer
Item de volta a rascunho; rodapé na v146; scripts de categoria na 1.0.3; `aplicar-eventos.py desfazer`; tirar a entrada de `v1/links/grupos.json`.
