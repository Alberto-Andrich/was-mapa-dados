# Respostas do Alberto das 21h59 e das 22h21 (26/12/2026)
**Nada foi publicado, gravado no CMS nem copiado para `v1/` ou `i18n/`. Segunda leitura feita: ver `SEGUNDA-LEITURA.md` (vale a tabela e a ordem de lá).** Tudo sai dos programas desta pasta.

## Arquivos novos
| Novo | Sai | Onde | O que muda | sha384 |
|---|---|---|---|---|
| `v1/livros/wasmos6-3.json` | wasmos6-2.json | wasmosaicolivros-1.2.6.js | 5 créditos do Socci | `sha384-+26t3D67czZgJxVtTXiOZVYb5z179WckpYe6njwtbFbSlMzwuh85DkreKzylbGoo` |
| `v1/legendas/wascredcards-15.json` | wascredcards-14.json | waslegendas-1.0.28.js | 1 crédito do Socci (Green Pixel) | `sha384-WNLPy4L2ixj957etSFYsrsfTNWNceyil4B/HGiGZoSMTe/4GDjjAww9yVqnML2Zp` |
| `i18n/legendas/world_polar-route-3.json` | world_polar-route-2.json | waslegendas-1.0.28.js | 12 créditos do Socci (en e es) | `sha384-v0LBGtHjvZOk/ddFSuDFhaDtp46prgP86VnIpiWkQyOiopY8bVPuEMXdVxUEeKAv` |
| `v1/livros/wasmosaicolivros-1.2.6.js` | wasmosaicolivros-1.2.5.js | livros-home-1.0.5.js | dados novos | `sha384-I/i006/FbWrlPm2k+OX+6qxucYhBDB6Y7Y0qsYFP7xi1lr2ME7ENttDWiviuHfKf` |
| `v1/home/livros-home-1.0.5.js` | livros-home-1.0.4.js | home, rodapé, &lt;script id="was-livros-home-js"> | chama o mosaico novo | `sha384-4EYtsYlVreb/mILsE6KDi9kUAW2BK1szP1fG7t+5X3LF6vDs7uZSvBQW9ybYdKVF` |
| `v1/legendas/waslegendas-1.0.28.js` | waslegendas-1.0.27.js | script registrado waslegendas (site) | ordem do crédito na tela, dados novos, tradução com o texto antigo e o novo | `sha384-RO1E2kcLGGWDXPZRiWyzi+C6ajCp6un0dRQAoLw9F7+uTlIWGfqky0SdeHtIUOn+` |
| `v1/mapa-aventura/mapa-cavernas-v6.json` | mapa-cavernas-v5.json | mapa-aventura-v110.js (e os mini-mapas, na próxima versão deles) | Sơn Đoòng na vila de Phong Nha, com aviso, 4 línguas | `sha384-88zEFf908wYzzF/f5O2MG6AAjoqPc1SeKb7v8EyM2s77F2n7g1CIzYFFgtR3/zXm` |
| `v1/mapa-aventura/mapa-fauna-ativ-v6.json` | mapa-fauna-ativ-v5.json | mapa-aventura-v110.js (e os mini-mapas, na próxima versão deles) | o mesmo ponto na camada Atividades | `sha384-Rt3JkIptuwvgUwrIf3jWrJ474OyNKZcMZ2yhhCuUN0+i5OHTiya0FtWPdZCWsWDq` |
| `v1/mapa-aventura/mapa-aventura-v110.js` | mapa-aventura-v109.js | página Mapa da aventura (onde hoje está a v109) | camadas novas e aviso na ficha, 4 línguas | `sha384-hXNQdn/512RgcgRLtoBIGWX2PrmF077Jgu7aWu3VFgwUs48huzc/RsccRdNsGf07` |
| `v1/mini/parados/hang-son-doong-mapa-1.svg` | lugar-mapa-son-doong.svg (Webflow) | CMS, guia hang-son-doong (fila respostas-2159-son-doong) | desenho sem a entrada | `sha384-frvmjTM/7RaqbiBzawfri3UH3BqgC0a5fypV76ecgrMq0aCefgSehlZm6IVDsUw6` |
| `v1/uma-foto/entrada-1.1.7.js` | entrada-1.1.6.js | página Uma foto, uma história, rodapé (página 64deae254b5dc28b31804315) | frase de abertura, 4 línguas | `sha384-8DMryPT2jy6vgVeommNjP/vzlRxe0+TBo1hGKohaMtPHUi216RPO84bjcItKR/Qk` |

`v1-novos/` vai para `v1/`; `i18n-novos/legendas/` vai para `i18n/legendas/`.

## A. Alexandre Socci com "/ WAS" no fim
5 créditos nos livros da home, 12 legendas da Rota Polar (en e es) e o cartão Green Pixel.

## A2. Ordem do crédito na tela (`ordem.js`, dentro da waslegendas 1.0.28)
Em legendas e créditos, em qualquer página e língua: "/ WAS / Projeto" vira "/ Projeto / WAS" (Rota Polar, Mundo por Terra e Green Pixel; projeto novo entra na lista `N` do `ordem.js`); Michelle Weiss, Igor Bely e Alexandre Socci com projeto e sem WAS ganham "/ WAS". Link, título, botão e texto corrido não mudam; licença depois da WAS ("/ WAS / CC BY 4.0") também não. A tradução pela frase em português funciona com o texto sem WAS, com WAS no meio e com WAS no fim.
**Com isso, as 49 legendas de World by Land e as 17 da Rota Polar não precisam ser regravadas no Webflow.**

## B. Puncak Jaya (`ferramentas/cms/fila/respostas-2159-puncak-jaya.json`)
O guia do ExplorersWeb (Angela Benavides, 13/03/2025) diz que ali a queda de pedras é "somewhat common". Entram a frase em Segurança, com fonte e data, e o link nas Fontes, nas 4 línguas. Continua dito que não achamos aviso oficial. Só depois da `conteudo-solto-5-puncak-jaya` (já gravada).

## C. Galerias (`consultas-extra.txt`)
Os 10 guias e a caverna `sotano-de-las-golondrinas`. Para disparar a busca, copiar para `ferramentas/fotos-guias/consultas/lote-06.txt`.

## D1. Caverna Sơn Đoòng sem a entrada exata
O ponto passa para a vila de Phong Nha, onde fica o centro de turismo do parque, com uma frase que explica isso na ficha.
| Lugar | O que resolve |
|---|---|
| Mapa da aventura, camada Cavernas, e o arquivo de Atividades (também tinha o ponto; na tela, o mapa tira as cavernas dessa camada) | `mapa-aventura-v110`, `mapa-cavernas-v6`, `mapa-fauna-ativ-v6` |
| Página do guia: `data-mm`, `geo` do JSON-LD, legenda, texto alternativo e as 2 frases que prometiam o caminho até a caverna | fila `respostas-2159-son-doong.json` (4 línguas, modo reservado) |
| Desenho parado que fica por baixo do mini-mapa (o do Webflow leva a linha até a entrada) | a mesma fila troca por `hang-son-doong-mapa-1.svg` |
| Mapa da aventura, camada Guias de destino (`guias-1-*.json`) | sozinha: a rotina "Mapa: guias" (5h50, ou à mão) lê o `geo` do CMS |
| Mini-mapas | não mexi. A v90 do lote 3 já troca o mapa do guia. **Na próxima versão de todos eles, trocar também `mapa-cavernas-v4` e `mapa-fauna-ativ-v5` por `v6`** |

**Continua público até alguém apagar:** as versões antigas em `v1/` (camadas v1 a v5, mini-mapas), as cópias de `backup-webflow/`, os textos do lote 3 e os arquivos do Webflow `mapa-cavernas-v3.json` e `lugar-mapa-son-doong.svg`. Apagar é decisão do Alberto.

## D2. Pessoas vivas de fora da WAS, só com o ano
23 perfis de Grandes exploradores (os 18 da lista e os 5 que não tinham sido conferidos: Alan Eustace, Bertrand Piccard, Brian Jones, Buzz Aldrin, Kristin Harila), nas 4 línguas: `ferramentas/cms/fila/so-ano-exploradores-01` a `05.json`, modo reservado, 92 itens-língua, 288 trechos. Caixa, texto, linha do tempo do perfil e dados estruturados. Em Aleixo Belov saíram também as frases que contavam o aniversário.
As cópias do CMS desses perfis são de 20 a 22/12; refiz as trocas de tráfego com os mesmos programas, e o resultado bate em 52 de 52 perfis-língua que têm cópia posterior. O teste real diz a última palavra. "Neste dia" e "Linha do tempo" do site ficam. Não dá para desfazer pela cópia. Os programas ficam fora do repositório.

## D3. "Uma foto, uma história"
A `entrada-1.1.7` abre com "Fotografias de exploradores e aventureiros, com a história por trás de cada uma." (4 línguas; vale também para os dados do Google). Falta a **descrição da página no Webflow** (SEO e compartilhar), que é texto fixo:
- pt: Fotografias de exploradores e aventureiros e as histórias por trás de cada imagem: lugares remotos, encontros com a natureza e momentos de expedição.
- en: Photographs by explorers and adventurers and the stories behind them, told by those who were there: remote places, encounters with nature and moments on expedition.
- es: Fotografías de exploradores y aventureros y las historias que hay detrás, contadas por quienes estuvieron allí: lugares remotos, naturaleza y expediciones.
- fr: Des photographies d’explorateurs et d’aventuriers et leur histoire, racontée par ceux qui y étaient : lieux reculés, rencontres avec la nature et expéditions.

## Ordem
1. Copiar os arquivos novos, subir e esperar 200 em todos, também no `.svg`.
2. Trocar os scripts: `waslegendas`, `livros-home`, `mapa-aventura`, `entrada`. Antes, conferir se a versão no ar é a da coluna "Sai".
3. Filas, uma por vez: `gravar.py` em teste; `ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>`; gravar só com PODE GRAVAR.
4. Rodar "Mapa: guias". Publicar o espelho, olhar em claro, escuro e celular; depois o oficial.

## Testes
`testes_v1.py` (268 textos do Webflow, 4 línguas, navegador local), `teste-mapa.js`, `testes_fila.py`, `testes_doong.py`, `testes_consultas.py`, `testes_segunda.py` (10 casos difíceis do crédito, custo e somas) e `teste-mapa-tela.py` (mapa v110 inteiro): tudo certo. O guia da caverna também abriu com o mini-mapa que está no ar (destinos-v88), nas 4 línguas, em 390 e 1.400 px, claro e escuro.

## Não conferido
O site e o CMS de hoje, e o satélite.
