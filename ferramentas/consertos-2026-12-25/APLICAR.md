# Consertos de 25/12/2026: passo a passo para a conversa principal
Nada foi gravado no Webflow, publicado nem enviado ao git. Site `5c8fb586e1e6032286bcf1ef`. Base dos arquivos: `https://was-mapa-dados.albertoandrich.workers.dev/v1/`.
Teste local: `python3 -B ferramentas/consertos-2026-12-25/teste.py galeria|busca|buro` (telas em /home/claude/w76/consertos/).

## 0. Antes
1. Enviar ao git: `v1/busca/wasbusca-1.1.5.js`, `v1/site/emb-galeria-1.0.2.js`, `v1/alerta/alerta-was-1.1.9.js`, `v1/burocracia/burocracia-1.0.25.js`, `ferramentas/revisao-pagina/`, `ferramentas/consertos-2026-12-25/`.
2. `bash ferramentas/cms/espera-worker.sh` tem de dizer PRONTO.
3. Em cada passo: ler o valor de hoje, guardar o antes em `backup-webflow/`, trocar só o que está escrito. No fim, publicar só o espelho, uma vez.

## 1. Busca
A busca só é carregada na página `/search` (não no menu). Página `64deae254b5dc28b318042c8`, elemento `e0630471-5205-9c99-efa6-aa0dc807de28`, `set_attributes`:
- `src`: `https://was-mapa-dados.albertoandrich.workers.dev/v1/busca/wasbusca-1.1.4.js` vira `https://was-mapa-dados.albertoandrich.workers.dev/v1/busca/wasbusca-1.1.5.js`.
- Manter `data-idx` e os outros atributos. O bloco do tema claro no head da página fica (é ele que escurece o texto digitado).

O que muda: `/news-features` aparece como "Destaques do Plantão". Também saíam em "A WAS" e agora estão em Serviços: `/when-to-go`, `/adventure-calendar`, `/adventure-calculators`, `/trip-plan`, `/packing-lists`. `/court-of-history`, `/survivors`, `/unsolved-mysteries`, `/travel-requirements` e as 10 fichas já estavam certos.
Falta reler o índice: ele ainda traz "Burocracia de viagem" no título de `/travel-requirements`. Rodar "Índice da busca" com `forcar` = `/travel-requirements`, depois de o nome novo estar no ar.
Desfazer: 1.1.4.

## 2. Página de revisão
Arquivo final: `ferramentas/revisao-pagina/paginas.json` (1.985 páginas, índice de 25/12 02h16 UTC). Republicar no artifact https://claude.ai/artifact/HfAYc7rrzh57Un3CkCJW97 em modo patch, só `paginas.json`. O `index.html` não mudou, e as marcações do Alberto ficam no banco do artifact.
Mudou: 11 páginas saem de "Burocracia de viagem" e vão para "Antes de embarcar"; o título de `/travel-requirements` usa o nome novo; o Destaque de Saqqara saiu de "Páginas de serviço" e foi para Histórias, "Destaques do Plantão". Total e endereços iguais.

## 3. Galeria dos destinos: usar a 1.0.2, não a 1.0.1
A 1.0.1 não quebra nada, mas não mexe na grade: com 1, 2, 4, 5, 7, 8, 10, 11 ou 13 fotos sobra vazio.
Modelo Destinos, página `6b0837c91c01a8c7356ac753`, no Code Embed que contém `emb-galeria-1.0.0.js`. O id do elemento não está no repo: achar com `get_all_elements` (tipo HtmlEmbed). Trocar a **linha inteira**, porque o `integrity` muda junto (só o número faria o navegador recusar o arquivo):

Antes:
```
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/site/emb-galeria-1.0.0.js" integrity="sha384-i4nfQbgX3Ivr4q2mE99IIRZiwfqpurqBzE6nEJg6+IoTBrHI/RYnm66rGBya+F59" crossorigin="anonymous"></script>
```
Depois:
```
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/site/emb-galeria-1.0.2.js" integrity="sha384-NbIR8bvk2KOpTttv0MJnirz7aDAOScvgUxFbjS3AgPU9Wzj8douaR27XUpGRK+0X" crossorigin="anonymous"></script>
```
Se a API recusar, passos para o Alberto:
1. Abrir o site no Designer. Na barra da esquerda, clicar em Pages (ícone de folha).
2. Descer até "CMS Collection pages" e clicar em "Destinos Template".
3. Abrir o Navigator (ícone de camadas) e clicar duas vezes nos itens "HTML Embed" até achar o que tem `emb-galeria-1.0.0.js`.
4. Apagar a linha, colar a linha nova inteira e clicar em "Save & Close".
5. Não publicar. Avisar no chat.

O que a 1.0.2 faz, somado à 1.0.1:
- Do tablet para cima, linhas de 3. Sobrando 2, a última linha tem 2. Sobrando 1, as duas últimas têm 2 cada. Foto única ocupa a largura toda. Celular: 1 por linha. É o desenho de `ferramentas/fotos-guias/galeria.py`, e os dois convivem.
- As fotos passam a 3:2 em todas as galerias (as últimas linhas de 2, a 9:4). O ponto de foco de cada foto continua valendo.
- Legenda sempre à esquerda. A causa era o `waslegendas`, que alinha cada legenda pela posição da foto na tela.
- O crédito na foto ampliada fica legível no tema claro.

Conferir no espelho: `/destinations/saqqara` (2 fotos), Peruaçu (2) e um guia com 7 ou 8, claro e escuro. Com isto não é preciso regravar o Peruaçu no CMS.
Desfazer: a linha "Antes".

## 4. Mini-mapa das reportagens: wasminimapa 201.0.0 vira 202.0.0
Onde está registrado: `backup-webflow/mini-mapas-2026-12-24/LEIA.md` e `ferramentas/mapa/VULCOES-V4-SEGUNDA-LEITURA.md`. A 202.0.0 é `mini/mini-mapa-reportagens-v2.js`, hash `sha384-NcG7IEs4+OBOwM3Q2zroAn+WrvriOgosgKy/OYXp7dRnYMWSAHqFLzoWkl4OiIWb` (confere com o arquivo do repo). Confirmar com `get_registered_scripts` que ela existe.

| # | Reportagem | Endereço | Id da página |
|---|---|---|---|
| 1 | O correio tem de passar: a Aéropostale | /world/aeropostale | `6b07081c173f1c06bda13113` |
| 2 | Além do Bojador: os portugueses que abriram os oceanos | /world/portuguese-navigators | `6b071199dd974e98018d8876` |
| 3 | Socotra: a ilha do sangue de dragão | /world/socotra | `6b0758ef3ca17c7561d8f6c0` |
| 4 | Yellowstone: a vida sobre o supervulcão | /world/yellowstone | `6b078f9b95e59b5213c0a4ba` |
| 5 | Inuit: viver onde o mar congela | /world/inuit | `6b0795e60a3b807f6c93d7e3` |
| 6 | Mundo por Terra: duas voltas ao mundo num Land Rover | /world/world-by-land | `6b079f60d5a645e8c1acc3ea` |
| 7 | Rota Polar: a Passagem Noroeste num catamarã sem motor | /world/polar-route | `6b08111f9e65b4d1cf73b288` |
| 8 | Brejões: a conexão debaixo da caverna | /world/brejoes-connection | `6b08132c5ea55ff62a54c589` |
| 9 | Nordeste da Groenlândia: o parque no fim da terra | /world/northeast-greenland | `6b0862d842ce9c09a6cfad5a` |
| 10 | O Salto: um caiaque, uma geleira e o paralelo 80 | /world/the-leap | `6b0867dafb450f25f6af3d67` |
| 11 | Pantanal: o pulso das águas | /world/pantanal | `6b089005180e2184ebe837db` |
| 12 | Passagem Noroeste: o atalho de gelo entre dois oceanos | /world/northwest-passage | `6b08a0f2946755de047e2197` |
| 13 | O ano em que o Pantanal queimou | /world/pantanal-fires-2020 | `6b08a285c44d213f8736d02b` |

Em cada uma, a mesma troca: `get_page_scripts`, mudar só a versão na lista e devolver a lista inteira, na mesma ordem, com `set_page_scripts` (`add_page_script` joga o script para o fim):
- Antes: `"id":"wasminimapa","version":"201.0.0"`
- Depois: `"id":"wasminimapa","version":"202.0.0"`

A lista vem do gerador (14 reportagens com mapa menos a Antártica) cruzado com os ids do repo; nenhum backup mostra a 201.0.0 página a página. Se alguma não tiver a 201.0.0, parar e olhar.
Não mexer: Antártica `6b08b0ee1969eb7b674378a0`, que usa a linha no rodapé e já está na v2.
Olhar à parte: Territórios de Aventura `6b0791630a3b807f6c9261bc` recebeu `wasminimapa` 68.0.0 em 13/12 e não está no gerador da v2. Não trocar; só ver se ainda tem o script.
Por que importa: a v1 mostra lugares perigosos sem o aviso (Virunga, por exemplo). Conferir no espelho `/world/pantanal`.

## 5. Frase dos 4 idiomas e H1 em francês
| Língua | Id da língua (páginas) | Frase |
|---|---|---|
| pt | (principal) | Conteúdo próprio em 4 idiomas: português, inglês, espanhol e francês. |
| en | `6b084c5316d65d07bf2c66d0` | Original content in 4 languages: Portuguese, English, Spanish and French. |
| es | `6b084c5316d65d07bf2c66d1` | Contenido propio en 4 idiomas: portugués, inglés, español y francés. |
| fr | `6b0db0cbbd280a2da6c9d11a` | Contenu original en 4 langues : portugais, anglais, espagnol et français. |

O corpo destas páginas não está em nenhum backup, então o lugar é proposta e depende de ler a página:
- **O que fazemos**, `64deae254b5dc28b318042a2` (/about/what-we-do): parágrafo novo no fim do texto do programa de conteúdo. Se ele for um dos 13 com "Descrição em breve.", pôr no fim do texto de abertura, logo depois do H1.
- **Conhecendo a WAS**, `64deae254b5dc28b318041ec` (/about/meet-the-was): parágrafo novo no fim do primeiro bloco de texto.

Passos, em cada página: (1) `get_page_content` nas 4 línguas e guardar; (2) `data_element_builder`, `after` no último parágrafo do bloco, com a mesma classe dele e a frase em pt; (3) `data_localization_tool` > `update_static_content` em en, es e fr, com o id do parágrafo novo; (4) reler as 4.
Ressalva para o Alberto: 42 textos antigos (29 em /conteudo-geral e 13 em /historias) não têm as 4 línguas no índice. A frase vale para o portal, não para cada artigo.

**H1 em francês de /fr/about/what-we-do:** o índice de 25/12 ainda lê "O que fazemos" (título em francês certo; en e es certos). Na mesma leitura, achar o H1 e gravar em `fr`: `Ce que nous faisons`. Depois, reler a busca com `forcar` = `/about/what-we-do`.

## 6. Dois acertos pedidos no meio do trabalho
**a) Passaporte.** `/travel-requirements`, `6b2740e198044dd0f43c036a`, rodapé: `burocracia-1.0.24.js` vira `burocracia-1.0.25.js` (se ainda for 1.0.23, também pode). O quadro ao lado do mapa passa a "Passaporte: Brasil", "Passport: Brazil", "Pasaporte: Brasil", "Passeport : Brésil". Também estavam errados "Com passaporte de Estados Unidos" (pt) e "from United States" (en). As fichas não mostram essa frase; a troca nelas é opcional. Desfazer: 1.0.24.

**b) Caixa "Alerta WAS" nos guias.** `alerta-was-1.1.9.js` põe a caixa na coluna de leitura (820 px).
1. `register_hosted_script`: displayName `AlertaWAS119`, version `1.1.9`, hostedLocation `https://was-mapa-dados.albertoandrich.workers.dev/v1/alerta/alerta-was-1.1.9.js`, integrityHash `sha384-UVVFA2URXDTreGjJo6++QGVH0YnEHGpSIrd4SjL8nuQARjU4KQveuBAByGgo+nVA`.
2. Só no modelo Destinos `6b0837c91c01a8c7356ac753`: `get_page_scripts`, trocar `alertawas117` 1.1.7 por `alertawas119` 1.1.9 no mesmo lugar da lista e devolver com `set_page_scripts`. Lista em 23/12: wasmapatelacheiaw 1.1.0 (header), wasmapatoquew 1.0.12, wasaudiosnaspaginasw 1.0.0, alertawas117 1.1.7, wasmosaicolivros 1.2.48, wasdestav 1.0.2.
3. As outras páginas com `alertawas117` e o rodapé de `/alerts` não mostram essa caixa: não mexer.
Desfazer: `alertawas117` 1.1.7.

## 7. O que não foi conferido
- Nada foi visto no site: as classes do Designer foram imitadas no teste. O espelho confirma.
- Na legenda da 2ª foto do Peruaçu, tudo sai no tamanho do crédito, porque o `waslegendas` toma "Pinturas rupestres..." por crédito. Começar a frase por "Figuras rupestres" resolve; é troca de texto no CMS, não fiz.
- `ferramentas/fotos-guias/APLICAR.md` (item 4) manda trocar só o número da galeria e ir para a 1.0.1. Vale o item 3 daqui.
