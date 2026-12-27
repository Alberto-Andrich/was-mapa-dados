# "Onde é o fim do mundo?": como publicar (27/12/2026)
Pronta e testada numa página simulada. Nada foi publicado, gravado no Webflow nem enviado ao GitHub.

**Não há fila do CMS.** As grandes reportagens são páginas fixas em `/world/`; não existe coleção delas, e coleção não entra nessa pasta. O caminho aqui é o de "O que fazemos" e `/lives`, de hoje: o texto mora no Worker, e o Webflow fica com o título, o SEO e poucas linhas. O "JSON de criação" é o da página.
Endereço proposto: `/world/where-is-the-end-of-the-world`, igual nas 4 línguas.

## Versão 1.0.2 (27/12, 17h)
1. Subir `v1/reportagens/fim-do-mundo/*1.0.2*` e esperar o Worker.
2. Trocar o head e o footer da página `6b315ecd7763a844f1d0e099` pelos de `montagem/criar-pagina.json`.
3. Em `worker/corpos.js`, trocar `1.0.1` por `1.0.2` (2 lugares), ou copiar `montagem/porteiro/corpos.js`.

Mudou: seis pontos no mapa (polos da África, da América do Norte e da Austrália; o ponto mais isolado do Atlântico Norte, do Atlântico Sul e do Índico) e a vista "Índico"; "O tamanho do vazio" em dois grupos, terra e mar; um parágrafo no capítulo 1; aviso sobre a República Centro-Africana na ficha 5; no quadro do Mike, a data (29/3/2017) e Skellig Michael; legendas sempre à esquerda; crédito "Cookson69" numa linha.
Conta dos oceanos: `montagem/oceanos.py` (base, limites e provas no cabeçalho). Só o número do Atlântico Sul é da WAS; os do Atlântico Norte e do Índico são de Barnes (2019), refeitos.
**Desfazer:** head, footer e `corpos.js` de volta para 1.0.1.

## Versão 1.0.1 (27/12, 16h30)
A página já existe: `6b315ecd7763a844f1d0e099`, no espelho com a 1.0.0. Para passar à 1.0.1:
1. Subir `v1/reportagens/fim-do-mundo/*1.0.1*` e `v1/leves-h/fim-do-mundo-chris-brown-mato-grosso-{1600,800}.webp` e esperar o Worker.
2. Trocar o head e o footer da página pelos de `montagem/criar-pagina.json` (só muda o número).
3. Se `corpos.js` já estiver em `worker/`, copiar de novo (aponta para 1.0.1).

Mudou: cinco fotos novas (Bouvet em par, busto de Lenin, Chris Brown, praia da Trindade); o busto abre o capítulo 5 e a do Polo Norte desceu para o trecho do Ártico; Trindade abre o capítulo 9. No celular, as fotos baixam em 800 px.
A de Chris Brown é recorte da vertical; o arquivo "-1600" tem 960 px de largura.
**Desfazer:** head e footer de volta para 1.0.0; os arquivos continuam lá.

## Arquivos
| Arquivo | O que é |
|---|---|
| `v1/reportagens/fim-do-mundo/corpo-1.0.2-{pt,en,es,fr}.html` | o corpo de cada língua, com JSON-LD |
| `.../fim-do-mundo-1.0.2.js` e `.css`, `.../og-1.0.2.jpg` | carrega o corpo e o mapa; estilo; foto de compartilhamento |
| `montagem/montar.py` | gera tudo. `rotulos.py`: SEO, quadro do Mike, legendas novas, cartões, data. `base.css` e `entra.js`: moldes |
| `montagem/criar-pagina.json` | criação da página, head, footer e línguas |
| `montagem/teste/{pt,en,es,fr}.html` | páginas de teste, com o lugar das fotos que faltam |
| `montagem/olha.py` | abre numa página simulada com o tema de verdade e mede ou fotografa |
| `montagem/porteiro/` | proposta: o corpo no código da página (busca) |
| `montagem/fotos/` | fotos leves e consultas a enviar |
| Página no Webflow | `6b315ecd7763a844f1d0e099`, cópia de Mistérios sem as 3 seções (27/12). O rascunho `6b315e5aa29d2fe0c3ebbe1d` está vazio e pode ser apagado |
| `montagem/A-CONFIRMAR.md` | perguntas ao Alberto |
| `montagem/info/` | cópia de trabalho do assistente anterior; não é usada |

O mapa é a `mini-mapa-reportagens-v8` como está: os 33 pontos vão na própria figura (`data-mm`). Não precisa de v9.

## 1. Fotos (antes de publicar)
```
tail -n +2 ferramentas/reportagens/fim-do-mundo-2026-12-27/montagem/fotos/lista-leves-2.txt >> ferramentas/fotos-leves/commons-capas-2.txt
cp ferramentas/reportagens/fim-do-mundo-2026-12-27/montagem/fotos/consultas-a.txt ferramentas/buscar-commons/consultas.txt
```
Subir (dispara "Fotos leves" e "Buscar Commons"). Levas b e c depois, uma por vez: cada rodada apaga o `resultados.json` anterior.
Foto de Dingle: gravar como `v1/leves-h/fim-do-mundo-dingle-explorers-world-1600.webp` e `-800.webp`, só com o sim dos três.

## 2. Montar de novo
```
git pull --rebase
python3 -B ferramentas/reportagens/fim-do-mundo-2026-12-27/montagem/montar.py
```
Tem de dizer OK nas 4 línguas. Foto sem versão leve fica fora do corpo e aparece em "faltam fotos"; quando existir, entra sozinha.
Se o dia da publicação não for 27/12, mudar antes `DATA` e `DIA` em `rotulos.py`.
Ver: `python3 -m http.server` na raiz e abrir `/ferramentas/reportagens/fim-do-mundo-2026-12-27/montagem/teste/pt.html` (botão claro/escuro).
**Depois de subir, não reescrever:** mudar `VER` em `montar.py` e `olha.py`, o número em `porteiro/corpos.js` e o head e footer da página.

## 3. Página no Webflow (`montagem/criar-pagina.json`)
1. Subir `v1/reportagens/` e esperar o Worker (`bash ferramentas/cms/espera-worker.sh`).
2. `create_page` com `criar`: pôr o id da página `/lives` em `duplicateOf`. NÃO TESTADO; reserva: `6b2650aa507dee01bda269d8` (Navios da ciência), apagando as 14 seções SÓ da cópia.
3. Na cópia ficam o menu, o cabeçalho (`header.pg-avex-section`, com o H1) e o rodapé. Conferir os ids com `get_all_elements`.
4. `set_text_pt`; `set_page_freeform_code` com `head` e `footer`; línguas por `update_page_settings` e `update_static_content`.
5. Não registrar `wasassinatura`, `wasminimapa` nem outro mini-mapa: a assinatura e o mapa já vêm no corpo.
6. Publicar só o espelho e olhar: 4 línguas, claro e escuro, 390 e 1200; mapa abrindo em Tristão, "1 de 33"; um H1.

## 4. Corpo no código da página (recomendado para a busca)
```
MF=/tmp/mf node ferramentas/reportagens/fim-do-mundo-2026-12-27/montagem/porteiro/teste.mjs
cp ferramentas/reportagens/fim-do-mundo-2026-12-27/montagem/porteiro/corpos.js worker/corpos.js
```
Em `worker/index.js`: `import { comCorpo } from './corpos.js';` e trocar `const r = await porteiro(req, url, Date.now(), ctx, rss);` por `const r = await comCorpo(await porteiro(req, url, Date.now(), ctx, rss), url, env);`. Só vale no domínio oficial. Sem isto a página funciona, mas o texto depende de JavaScript.

## 5. Depois do ar
- Menu, "Histórias": versão nova com a reportagem e "novo". Lista em `/world/adventure-territories`, se o Alberto quiser.
- "Índice da busca" com `forcar` = `/world/where-is-the-end-of-the-world`; data em `ferramentas/rss/datas.json`; linha em `ENTRADAS-NO-SITE.md`.

## Desfazer
Página em rascunho; tirar a linha de `CORPOS`; menu anterior. Os arquivos de `v1/reportagens/` podem ficar.

## Conferido
- 4 línguas, 390 e 1200 px, claro e escuro, com o `tema-1.1.44.js`: sem rolagem lateral, sem rótulo sobre rótulo, contraste do texto 4,5 ou mais, nenhuma foto quebrada. Os números brancos dentro das barras de "A régua do frio" foram vistos a olho.
- `gera.py`: "to", "à" e "a" entre dois números. As 36 peças saem; vistas em imagem por amostra em cada língua, e medidas todas nos dois temas.
- Dois consertos: os pontos do Havaí sumiam na montagem, e o tema claro pintava de bege uma seção sim, outra não.
- Mapa: 33 pontos, 6 vistas. Os povos isolados não estão nele; o capítulo 6 não tem foto nem figura (o `montar.py` confere).
- O parágrafo que saiu do capítulo 6 não aparece em nenhuma língua (o `montar.py` confere os nomes).

**Não conferido:** a página real no Webflow; o relevo de satélite do mapa (sem rede aqui); leitor de tela; leitura do quadro do Mike por falante nativo.

**1.0.3 (27/12, 17h):** igual à 1.0.2, com a legenda dentro de um span, para ficar à esquerda (o waslegendas alinhava pelo figcaption).
