# Segunda leitura (26/12/2026, 23h)
Feita por quem não escreveu o trabalho. **Nada foi publicado, gravado no CMS nem copiado para `v1/` ou `i18n/`.**
**Veredito: pode aplicar**, com os arquivos de agora: a waslegendas e a fila do Puncak Jaya mudaram nesta leitura.

## Por parte
| Parte | Veredito | O que achei |
|---|---|---|
| 1. `waslegendas-1.0.28` | **Tinha erro, corrigido** | Ver abaixo. |
| 2. Cadeia e somas | Certa | home, `livros-home-1.0.5`, `wasmosaicolivros-1.2.6`, `wasmos6-3`; `waslegendas-1.0.28`, `wascredcards-15` e `world_polar-route-3`; `mapa-aventura-v110`, as duas camadas v6. Todo endereço existe. As 11 somas foram recalculadas. A base é a que está no ar na home (1.0.4 e 1.2.5). |
| 3. Puncak Jaya | **Certa, 2 ajustes** | A matéria (Angela Benavides, 13/03/2025) diz que a rocha é cortante e que a queda de pedras é "somewhat common". A frase só diz isso, com data, link e a nota de que não há aviso oficial. Troquei "site de montanhismo" por "site de notícias de expedições" (4 línguas) e, em francês, "assez" por "relativement". |
| 4. Sơn Đoòng | Certa | Nenhuma coordenada da entrada, das duas camadas ou do guia, nos arquivos novos e na fila. |
| 5. `so-ano-exploradores` | Certa | Filas iguais às que recebi. Ninguém saiu da lista. |
| 6. `entrada-1.1.7` | Certa | Só muda a frase de abertura, nas 4 línguas. |

## 1. O que estava errado no crédito
Dos meus 10 casos difíceis, 7 falhavam na primeira versão:
- **WAS duas vezes** quando ela vinha logo depois num link ou em negrito ("Rota Polar / WAS / WAS").
- **Regra larga demais:** "/ WAS / qualquer nome" também virava. Apagava a WAS do primeiro de dois fotógrafos, passava "Domínio público" e "Unsplash" para antes da WAS e mexia em texto corrido.
- **Dois projetos seguidos** deixavam a WAS no meio.

Agora a troca só vale para Rota Polar, Mundo por Terra e Green Pixel (lista `N` do `ordem.js`; projeto novo entra ali), e o programa olha o que vem depois do pedaço de texto. Nos 1.144 textos com crédito que achei nas cópias do repositório, o resultado é igual ao da primeira versão: a mudança só tira risco. Repetir não muda nada, não há laço, e 2 mil elementos novos custam menos de 10 ms. As traduções continuam: 268 textos nas 4 línguas.

## 4. Detalhes do mapa
- O ponto novo é a **vila** de Phong Nha, na posição da Wikipédia. O parque diz que a sede do centro de turismo fica em Phong Nha, mas não dá a coordenada do prédio. O texto diz "a vila, onde fica o centro", e isso está certo.
- `mapa-aventura-v110` abriu inteiro, nas 4 línguas, claro e escuro, 390 e 1.440 px, sem erro. Em relação à v109 só mudam os dois endereços de camada e o aviso. Nas 12 camadas, só os valores de Sơn Đoòng.
- Na tela a caverna aparece uma vez, na camada Cavernas: o mapa já tira as cavernas da camada Atividades. O arquivo de Atividades foi limpo porque é público.
- O guia, com o mini-mapa que está no ar (destinos-v88), hoje mostra a entrada. Com a fila, não mostra mais, nem com a `mini-mapa-destinos-v89`, que apareceu em `v1/` durante esta leitura: não precisa esperar a v90.

## 5. Detalhes das filas de exploradores
- Refiz os 92 itens-língua: a soma do texto mascarado bate e nenhum dia ou mês de nascimento sobra. O teste com o `gravar.py` verdadeiro passa.
- Li as frases que ficam nos 23 perfis, 10 deles por inteiro, nas 4 línguas. Estão bem escritas, e os anos estão certos. Em Sydney Possuelo a linha do tempo fica só "Nasce.", porque o texto nunca disse o lugar.
- **Vivos:** procurei os 23 e não achei morte de nenhum. As fontes vão de fevereiro a dezembro de 2026, então uma morte muito recente pode escapar. No dia de gravar, olhar de novo os mais velhos.
- Nenhuma outra fila pendente mexe nesses 23 perfis, no Puncak Jaya ou em Sơn Đoòng.

## Tabela final
| Arquivo novo | Sai | Onde entra | sha384 |
|---|---|---|---|
| `v1/livros/wasmos6-3.json` | wasmos6-2.json | wasmosaicolivros-1.2.6.js | `sha384-+26t3D67czZgJxVtTXiOZVYb5z179WckpYe6njwtbFbSlMzwuh85DkreKzylbGoo` |
| `v1/legendas/wascredcards-15.json` | wascredcards-14.json | waslegendas-1.0.28.js | `sha384-WNLPy4L2ixj957etSFYsrsfTNWNceyil4B/HGiGZoSMTe/4GDjjAww9yVqnML2Zp` |
| `i18n/legendas/world_polar-route-3.json` | world_polar-route-2.json | waslegendas-1.0.28.js | `sha384-v0LBGtHjvZOk/ddFSuDFhaDtp46prgP86VnIpiWkQyOiopY8bVPuEMXdVxUEeKAv` |
| `v1/livros/wasmosaicolivros-1.2.6.js` | wasmosaicolivros-1.2.5.js | livros-home-1.0.5.js | `sha384-I/i006/FbWrlPm2k+OX+6qxucYhBDB6Y7Y0qsYFP7xi1lr2ME7ENttDWiviuHfKf` |
| `v1/home/livros-home-1.0.5.js` | livros-home-1.0.4.js | home, rodapé, &lt;script id="was-livros-home-js"> | `sha384-4EYtsYlVreb/mILsE6KDi9kUAW2BK1szP1fG7t+5X3LF6vDs7uZSvBQW9ybYdKVF` |
| `v1/legendas/waslegendas-1.0.28.js` | waslegendas-1.0.27.js | script registrado waslegendas (site) | `sha384-RO1E2kcLGGWDXPZRiWyzi+C6ajCp6un0dRQAoLw9F7+uTlIWGfqky0SdeHtIUOn+` |
| `v1/mapa-aventura/mapa-cavernas-v6.json` | mapa-cavernas-v5.json | mapa-aventura-v110.js (e os mini-mapas, na próxima versão deles) | `sha384-88zEFf908wYzzF/f5O2MG6AAjoqPc1SeKb7v8EyM2s77F2n7g1CIzYFFgtR3/zXm` |
| `v1/mapa-aventura/mapa-fauna-ativ-v6.json` | mapa-fauna-ativ-v5.json | mapa-aventura-v110.js (e os mini-mapas, na próxima versão deles) | `sha384-Rt3JkIptuwvgUwrIf3jWrJ474OyNKZcMZ2yhhCuUN0+i5OHTiya0FtWPdZCWsWDq` |
| `v1/mapa-aventura/mapa-aventura-v110.js` | mapa-aventura-v109.js | página Mapa da aventura (onde hoje está a v109) | `sha384-hXNQdn/512RgcgRLtoBIGWX2PrmF077Jgu7aWu3VFgwUs48huzc/RsccRdNsGf07` |
| `v1/mini/parados/hang-son-doong-mapa-1.svg` | lugar-mapa-son-doong.svg (Webflow) | CMS, guia hang-son-doong (fila respostas-2159-son-doong) | `sha384-frvmjTM/7RaqbiBzawfri3UH3BqgC0a5fypV76ecgrMq0aCefgSehlZm6IVDsUw6` |
| `v1/uma-foto/entrada-1.1.7.js` | entrada-1.1.6.js | página Uma foto, uma história, rodapé (página 64deae254b5dc28b31804315) | `sha384-8DMryPT2jy6vgVeommNjP/vzlRxe0+TBo1hGKohaMtPHUi216RPO84bjcItKR/Qk` |

## Ordem exata
1. Copiar `v1-novos/` para `v1/` e `i18n-novos/legendas/` para `i18n/legendas/`. Subir. Esperar 200 nos 11, também no `.svg`.
2. Conferir que no ar estão as versões da coluna "Sai". Guardar a cópia dos rodapés.
3. Trocar: `waslegendas` (script registrado), `livros-home` (home), `mapa-aventura` (página do mapa), `entrada` (Uma foto, uma história).
4. Descrição da página Uma foto, uma história no Webflow (textos no `LEIA.md`, D3).
5. Filas, uma por vez: `respostas-2159-son-doong`, `respostas-2159-puncak-jaya`, `so-ano-exploradores-01` a `05`. Para cada uma: `gravar.py` em teste, `ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>`, gravar só com PODE GRAVAR. Sơn Đoòng e os exploradores não se desfazem pela cópia.
6. Rodar "Mapa: guias", para o ponto do guia sair de `guias-1-*.json`.
7. Publicar o espelho e olhar em claro, escuro e celular: World by Land, Rota Polar, home, mapa, guia da caverna, Puncak Jaya, 2 exploradores. Depois o oficial.
8. Galerias: copiar `consultas-extra.txt` para `ferramentas/fotos-guias/consultas/lote-06.txt`.

Desfazer os scripts: voltar o número da coluna "Sai".

## Fica aberto
- A entrada exata continua pública em versões antigas de `v1/`, em cópias de `backup-webflow/`, no lote 3 dos mapas (`JUNTAR.md` a escreve por extenso, e `dados-lote-3.json`), no histórico do git e em dois arquivos do Webflow. Apagar é decisão do Alberto.
- Os mini-mapas ainda leem `mapa-cavernas-v4` e `mapa-fauna-ativ-v5`. Na próxima versão deles, trocar pelas v6: outras páginas que mostram a camada Cavernas ainda põem o pino na entrada.

## Não conferido
O site e o CMS de hoje (a rede daqui não abre os dois) e o satélite.

## Testes novos
`testes_segunda.py` (10 casos, custo, somas) e `teste-mapa-tela.py` (o mapa inteiro na tela; pede a pasta do MapLibre 5.24.0).
