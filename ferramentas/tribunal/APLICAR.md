# O Tribunal da História: aplicar no site (preparado em 24/12/2026, chat 74)
Nada foi gravado no Webflow, publicado nem enviado ao GitHub. Site `5c8fb586e1e6032286bcf1ef`. `<...>` = id que nasce num passo e entra nos seguintes. "Conferir" = ler de volta pela API.
**Tudo sai pela API, sem o Designer.** O modelo e a entrada de Mistérios foram feitos assim. O que ninguém repetiu ainda está marcado (NÃO TESTADO).

## Como as duas séries foram ligadas (lido na API em 24/12)
| Parte | Sobreviventes e Mistérios | Tribunal |
|---|---|---|
| Coleção | `6b2c800d7b43ded2a36bdc8b` e `6b2c800ee0488ff0c5f956ec`, 13 campos (com `selo`, nos Mistérios) | os mesmos, com `balanca` no lugar de `selo` e mais `frase-do-card` |
| Endereço | na raiz: `/survivors`, `/unsolved-mysteries` | `/court-of-history` e `/court-of-history/<slug>`. **Não usar `/world/`**: coleção não entra em pasta |
| Modelo | 4 componentes de menu, H1 ligado ao Name, ícone `img`, bloco de estilo, corpo, rodapé | igual |
| Entrada | cópia de /mishaps, lista do CMS, script da série | cópia de /unsolved-mysteries (menos passos) |
| Ícone | `img` com a classe `ds-head-icon`, arquivo do Worker | igual, `v1/icones-cabecalho/tribunal-1.svg` |
| Menu / busca | `menu-3.53.js` / `wasbusca-1.1.3.js` | `menu-3.54.js` / `wasbusca-1.1.4.js` |
| Home | só o cartão no teaser (`teaser-3.1.5` em diante) | texto pronto no passo 9 |
| Mapa do site | automático; o robô da busca lê o sitemap de 3 em 3 horas | igual |
| Aviso "Antes de ir" | não aparece nas séries (lista fechada) | nada a fazer |
| Línguas | casos: 4 variantes no CMS; entrada: `update_static_content` | igual |

## Arquivos novos
- `v1/series/series-1.1.0.js` e `.css`: = 1.0.0 + a balança. As outras séries ficam no 1.0.0.
- `v1/icones-cabecalho/tribunal-1.svg` e `icones-cabecalho-1.1.0.css` (reserva: põe a balança pelo `<meta name="was-icone">` se o `img` faltar; opcional).
- `v1/menu/menu-3.54.js`, `v1/busca/wasbusca-1.1.4.js`, `v1/teaser/og/tribunal.jpg` (mapa de Cantino), `v1/leves-h/mallory-1924-grupo-800.webp`.
- `ferramentas/tribunal/`: `fila.py`, `fotos_casos.py` (foto, legenda e alt), `criar-itens.json`, `ids-vazio.json`, `modelo-fila.json` (marcadores `__ID_slug__`), `fotos/`, `entrada/gera.py` e `paginas.json`.

## 1. Fotos e arquivos
`roda.sh` e `sobe.sh` fazem `git add -A` e levam trabalho dos outros assistentes: olhar `git status` antes.
```
python3 -B ferramentas/tribunal/monta.py todos && python3 -B ferramentas/tribunal/fila.py preparar
grep -vxFf ferramentas/fotos-leves/commons-capas-2.txt ferramentas/tribunal/fotos/lista.txt >> ferramentas/fotos-leves/commons-capas-2.txt
cp ferramentas/tribunal/fotos/consultas.txt ferramentas/buscar-commons/consultas.txt
bash ferramentas/cms/roda.sh "Tribunal da História: arquivos e fotos" fotos-leves.yml
git pull --rebase
python3 -B ferramentas/tribunal/fila.py licencas
python3 -B ferramentas/tribunal/fila.py par
```
O grep dá erro 1 se não houver nada novo: tudo bem. Se `consultas.txt` estiver em uso por outro lote, esperar a vez.
Olhar cada foto ao lado da legenda e do alt em `fotos_casos.py`. Estando certo, trocar `'conferida':False` por `True`. Enquanto faltar uma, a fila não sai. Legendas e alt do Brasil, do Polo, de Marco Polo e do 14-bis foram escritos **sem ver a foto** (o Commons não abre daqui).
`par` junta Flyer e 14-bis em tamanhos iguais, um sobre o outro. Se um avião sair cortado, mudar `par_pos` e repetir. Subir o resultado.

## 2. Coleção: `data_cms_tool`
2a. `create_collection`: `{"siteId":"5c8fb586e1e6032286bcf1ef","request":{"displayName":"O Tribunal da História","singularName":"Caso","slug":"court-of-history"}}`. Anotar `<COL_T>`. Hoje há 35 coleções; se o plano recusar mais uma, parar e avisar o Alberto.
2b. `create_collection_static_field`, uma vez por linha, com `"isRequired":false`:

| type | displayName | slug que tem de sair |
|---|---|---|
| PlainText | Chapéu | chapeu |
| PlainText | Resumo | resumo |
| PlainText | Título SEO | titulo-seo |
| PlainText | Descrição SEO | descricao-seo |
| RichText | Corpo | corpo |
| PlainText | Quando | quando |
| PlainText | Onde | onde |
| PlainText | Balança | balanca |
| PlainText | Frase do card | frase-do-card |
| Link | Foto do Worker | foto-do-worker |
| PlainText | Foto de compartilhamento Worker | foto-de-compartilhamento-worker |
| DateTime | Atualizado em | atualizado-em |

2c. `get_collection_details`: conferir os 12 slugs e anotar os ids `<F_NAME> <F_SLUG> <F_CORPO> <F_QUANDO> <F_BALANCA> <F_FRASE> <F_RESUMO> <F_FOTO>` (`F_FOTO` = o de compartilhamento, texto; o tipo Link não liga em atributo).

## 3. Página modelo
Nasce com a coleção. `data_pages_read_tool` > `list_pages`: slug `detail_court-of-history` = `<MOD_T>`. `get_all_elements` dá o id do Body. Se ela já vier com algum elemento, olhar antes de mexer.
3a. `data_component_builder`, 4 vezes, `insert_in_element`, `append` no Body, nesta ordem: `WAS-MENU-TrigGER`, `WAS-MENU-HomeLink`, `WAS-MENU-TopBAR`, `WAS-MENU-MasterDIV`.
3b. `data_element_builder`, `append` no Body, com `return_element_info:true`, SEM ligação (ligar ao criar dá "not inside a CMS context"):
`{"type":"DivBlock","set_style":{"style_names":["PG-AVEX-Section"]},"children":[{"type":"DivBlock","set_style":{"style_names":["PG-AVEX-Container-A"]},"children":[{"type":"DivBlock","set_style":{"style_names":["PG-AVEX-Head-Div"]},"children":[{"type":"Heading","set_heading_level":{"heading_level":1},"set_style":{"style_names":["PG-AVEX-Head-Title"]},"set_text":{"text":"nome"}},{"type":"DOM","set_dom_config":{"dom_tag":"img"},"set_style":{"style_names":["ds-head-icon"]},"set_attributes":{"attributes":[{"name":"src","value":"https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/tribunal-1.svg"},{"name":"alt","value":""}]}}]}]}]}`
Depois, no bloco de fora, `data_element_settings_tool` > `set_tag`, `static_value` = `header`.
3c. `{"type":"HtmlEmbed"}`; em seguida `set_settings`, chave `code`, `static_text.value` = o `embed` de `backup-webflow/series-2026-12-24/modelos-ajustes.json` > `unsolved-mysteries` (igual ao que está no ar).
3d. `{"type":"RichText"}`. 3e. Componente `WAS-FOOTER` no fim.
3f. Ligar com `set_settings`, `binding` = `{"source_type":"cms","collection_id":"<COL_T>","field_id":"..."}`: Heading, chave `text`, `<F_NAME>`; RichText, chave `richText`, `<F_CORPO>`.
3g. `update_page_settings` em `<MOD_T>`:
`{"seo":{"title":"{{wf {\"path\":\"titulo-seo\",\"type\":\"PlainText\"\\} }}","description":"{{wf {\"path\":\"descricao-seo\",\"type\":\"PlainText\"\\} }}"},"openGraph":{"titleCopied":true,"descriptionCopied":true,"imageUrl":null}}`
3h. `data_scripts_tool` > `set_page_freeform_code` em `<MOD_T>`.
`head`:
```
<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/series/series-1.1.0.css">
<meta name="was-icone" content="tribunal">
<meta property="og:image" content="{{wf {&quot;path&quot;:&quot;foto-de-compartilhamento-worker&quot;,&quot;type&quot;:&quot;PlainText&quot;\} }}">
```
`footer`:
```
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/site/sem-ampliar-1.0.0.js" integrity="sha384-LjY6K0SC9GBgvUAVOAuIBBqHdsKGiCUeIK9POjFy4uBlCvOzWMrTYIFwPF752HNP" crossorigin="anonymous"></script>
```
Conferir: a árvore igual à de `6b2c800ee0488ff0c5f956f2`. Não pôr was-datas nem wasassinatura: o corpo já traz assinatura, data e dados estruturados.

## 4. Itens e fila
4a. `create_collection_items` com o conteúdo de `criar-itens.json` (trocar `<COL_T>`): 6 itens, `allCmsLocales:true`, `isDraft:true`, só nome e slug. Uma chamada só; não repetir slug que já exista.
4b. Copiar `ids-vazio.json` para `ids.json` e preencher `colecao` e o id de cada slug.
```
python3 -B ferramentas/tribunal/fila.py ids ferramentas/tribunal/ids.json
bash ferramentas/cms/sobe.sh "Tribunal da História: fila" && git push -q origin HEAD:main
bash ferramentas/cms/dispara.sh tribunal-1.json fim
```
O programa para se faltar id, foto ou conferência, ou se `saida/` estiver velha. Esperado: 24 vezes "conferido igual". A gravação tira os itens do rascunho.

## 5. Página de entrada
Textos prontos em `entrada/paginas.json` > `court-of-history`. Se `abertura.json` mudar, rodar `entrada/gera.py`.
5a. `data_pages_write_tool` > `create_page` com `criar` (cópia de `6b2ce9ed36a23c8c19255c08`, em rascunho). Anotar `<PAG_T>`. Conferir com `get_all_elements` que os ids da cópia são os mesmos (foi assim com /mishaps; desta página, NÃO TESTADO).
5b. `update_page_settings`: `"openGraph":{"titleCopied":true,"descriptionCopied":true,"imageUrl":null}`.
5c. `set_page_freeform_code`: `head` e `footer` do arquivo.
5d. `data_element_tool` > `set_text` para cada item de `set_text_pt`.
5e. Ícone: `set_attributes` em `016438a0-a98f-994e-921a-f6ba1d5a5beb`, `src` = `.../v1/icones-cabecalho/tribunal-1.svg`.
5f. Subtítulo: `data_element_builder`, `creation_position:"before"`, no parágrafo `f69bc8ee-e7c3-6134-c730-db563fa65c7b`: `{"type":"Paragraph","set_style":{"style_names":["dw-p"]},"set_attributes":{"attributes":[{"name":"data-sub","value":"1"}]},"set_text":{"text":"Quem tem razão?"}}`. Anotar `<SUB>`. (Tem de ser `dw-p`: com `dw-lead`, o botão Compartilhar entra no meio.)
5g. Botão: criar `before` do `f8da04f2-72f8-3c61-89d4-40495bc10641`: `{"type":"TextLink","set_style":{"style_names":["dw-btn"]},"set_text":{"text":"Mistérios sem Resposta"},"set_link":{"link_type":"page","link":"6b2ce9ed36a23c8c19255c08"}}`. Anotar `<B1>` e apagar o `f8da04f2...`. Não basta trocar o link: nas línguas o endereço antigo ficaria. O botão Sobreviventes (`00d5ac89-429e-99fa-805d-bd696a16b132`) fica.
5h. Lista nova, ANTES da que veio na cópia:
 1. `{"type":"CMSCollection"}`, `before`, em `bb2008e6-8476-b153-293b-5abedb01f8fa`, `return_element_info:true`.
 2. `set_settings` no DynamoWrapper novo: `source` = static_json `{"collectionId":"<COL_T>"}`; `sort` = static_json `[{"fieldSlug":"atualizado-em","direction":"descending"},{"fieldSlug":"name","direction":"ascending"}]`; `limit` = static_number 100.
 3. `set_style` `["dw-cards"]` no DynamoList novo.
 4. Dentro do DynamoItem novo, sem ligação:
 `{"type":"LinkBlock","set_style":{"style_names":["ds-card"]},"set_link":{"link_type":"page","link":"<MOD_T>"},"children":[{"type":"DivBlock","set_style":{"style_names":["ds-card-body"]},"children":[{"type":"TextBlock","set_style":{"style_names":["ds-meta"]},"set_text":{"text":"quando"}},{"type":"TextBlock","set_style":{"style_names":["ds-meta"]},"set_attributes":{"attributes":[{"name":"data-selo","value":"1"}]},"set_text":{"text":"balança"}},{"type":"Heading","set_heading_level":{"heading_level":3},"set_style":{"style_names":["dw-card-h"]},"set_text":{"text":"nome"}},{"type":"Paragraph","set_style":{"style_names":["dw-card-p"]},"set_attributes":{"attributes":[{"name":"data-frase","value":"1"}]},"set_text":{"text":"frase"}},{"type":"Paragraph","set_style":{"style_names":["dw-card-p"]},"set_text":{"text":"resumo"}}]}]}`
 5. Ligar a chave `text` de cada um, na ordem: `<F_QUANDO>`, `<F_BALANCA>`, `<F_NAME>`, `<F_FRASE>`, `<F_RESUMO>`. No LinkBlock, chave `attributes`, as duas juntas: `[{"name_static":"data-slug","value_binding":{"source_type":"cms","collection_id":"<COL_T>","field_id":"<F_SLUG>"}},{"name_static":"data-foto","value_binding":{"source_type":"cms","collection_id":"<COL_T>","field_id":"<F_FOTO>"}}]`
 6. Só então `remove_element` na lista antiga `bb2008e6-8476-b153-293b-5abedb01f8fa`.
5i. Línguas: em `linguas`, trocar os nodeId `SUB` e `B1` pelos ids novos. Para en, es e fr: `update_page_settings` (`localeId`, `title`, `seo`) e `data_localization_tool` > `update_static_content`. Conferir com `get_page_content`: 13 textos, nenhum dos Mistérios.

## 6. Espelho
`draft:false` na entrada; `bash ferramentas/cms/espera-worker.sh` = PRONTO; publicar SÓ o espelho. Abrir a entrada (pt) e um caso (fr), claro e escuro:
- 6 cartões, Brasil primeiro, todos com foto e etiqueta; `href` com `/court-of-history/<slug>` no código-fonte;
- um `og:image` só; ícone no quadrado; links internos do corpo abrindo.

## 7. Menu (só com a entrada no ar)
Rodapé do site, `set_site_freeform_code`, `footer`, bloco inteiro lido na hora: trocar `menu-3.53.js` por `menu-3.54.js`. Se o menu no ar já for outro, repetir a mudança de 2 linhas em cima dele. Entra em Histórias > Séries, com "novo".

## 8. Busca e ícone de reserva
- Página `/search` `64deae254b5dc28b318042c8`, elemento `e0630471-5205-9c99-efa6-aa0dc807de28`: `src` = `.../v1/busca/wasbusca-1.1.4.js`. Para não esperar 3 horas, rodar "Índice da busca" com `forcar` = `/court-of-history`.
- Opcional: no head do site, `icones-cabecalho-1.0.0.css` por `icones-cabecalho-1.1.0.css`.

## 9. Teaser, ligações e registro
- Teaser: na próxima versão, depois de `"lupa"`, uma linha em `M` e um desenho em `IC` (não criei versão: há outra em andamento):
```
["balanca", ["O Tribunal da História", "The Court of History", "El Tribunal de la Historia", "Le Tribunal de l’Histoire"], ["Quem tem razão? As grandes brigas da exploração, com cada versão, as provas e para onde a balança pende hoje.", "Who’s right? The great quarrels of exploration, with each version, the evidence and which way the scales tip today.", "¿Quién tiene razón? Las grandes disputas de la exploración, con cada versión, las pruebas y hacia dónde se inclina hoy la balanza.", "Qui a raison ? Les grandes querelles de l’exploration, avec chaque version, les preuves et où penche la balance."]],
balanca:G+'<path d="M20 7v27M12 34h16M8 12h24"/><path d="M8 12 3 24h10zM32 12l-5 12h10z" stroke="#b90000"/></g>',
```
- Mistério do Everest: pôr ligação para `/court-of-history/everest-first-summit-1924-or-1953`, só depois de no ar.
- Publicar com os domínios de sempre; ENTRADAS-NO-SITE.md; ids novos aqui embaixo.

## Desfazer
Menu e busca: voltar aos números antigos. Entrada: `draft:true`. Casos: `unpublish_collection_items`. Não apagar a coleção.

## Só se a API falhar: passos do Alberto no Designer
**A. Coleção recusada pelo limite do plano.** Webflow > o site > Site settings > Plans: ver quantas coleções o plano aceita e mandar a tela. Não comprar nada antes de conversarmos.
**B. Ligação de um texto recusada (passos 3f ou 5h).**
1. Abrir o site no Designer. Na barra da esquerda, clicar em Pages (ícone de folha).
2. No cartão da entrada: clicar em "O Tribunal da História". No modelo: descer até "CMS Collection pages" e clicar em "O Tribunal da História Template".
3. Clicar uma vez no texto provisório ("nome", "balança", "frase"...).
4. Na barra da direita, abrir a aba Settings (engrenagem).
5. Marcar "Get text from O Tribunal da História" e escolher o campo: nome = Name, balança = Balança, frase = Frase do card, resumo = Resumo, quando = Quando.
6. Não publicar. Avisar no chat, que eu confiro e publico.
Os nomes dos botões podem mudar um pouco de lugar conforme a versão do Webflow.
