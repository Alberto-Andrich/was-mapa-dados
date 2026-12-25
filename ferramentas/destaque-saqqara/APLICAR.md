# Destaque do Plantão (Saqqara), guia de Saqqara e Gizé: montagem (24/12/2026, chat 75)
Nada foi gravado nem publicado. Site `5c8fb586e1e6032286bcf1ef`. `<...>` = id que nasce num passo e entra nos seguintes.

## O que é
Nome e desenho aprovados pelo Alberto às 20h40 e 20h53: **Destaque do Plantão** (en Newswire Feature, es Destacado del Plantão, fr À la une du Fil WAS). Fica DENTRO do Plantão: o bloco grande no alto de `/news-now`, com as notas embaixo, e uma página própria com endereço que fica, `/news-features/<slug>`. Sem obrigação semanal. A mudança da AP sobre o sarcófago foi aprovada às 20h38 e já está no texto. Não há página de lista em `/news-features`: ninguém deve ligar para lá; os antigos aparecem no quadro "Destaques anteriores" do Plantão.
- `v1/plantao/plantao-1.0.24.js`: o Plantão com o bloco. `v1/plantao/destaques-1.json`: a lista, **arquivo vivo como o notas.json** (é lido a cada hora; pode ser atualizado no lugar).
- `v1/destaque` é o "Destaque do dia" dos exploradores: outra coisa, não mexer.

## 1. Fotos e ícone
As 4 fotos já estão em v1/leves-h e foram olhadas uma a uma em 24/12: alt, legenda e corte certos. Ícone: `v1/icones-cabecalho/piramide-1.svg` (aprovado).
**Falta a licença da capa do guia** ("62 Meter hoch...05.jpg", Holger Uwe Schmitt, CC BY-SA 4.0): o Commons não abriu daqui; só o arquivo e o tamanho (5.596 × 3.390) foram vistos na busca. Conferir antes de publicar o guia (o mesmo arquivo serve ao perfil de Goneim), quando `consultas.txt` não estiver em uso:
```
cp ferramentas/destaque-saqqara/consultas-fotos.txt ferramentas/buscar-commons/consultas.txt
```
Rodar o workflow de busca no Commons e ler `lic` e `autor` em `resultados.json`. Esperado: CC BY-SA 4.0, Holger Uwe Schmitt.

## 2. Gizé (independe do resto)
`bash ferramentas/cms/dispara.sh e214-gize-reino-unido-1.json fim`. Mesmo nome, conteúdo refeito: a versão antiga não tinha sido rodada. São 4 trocas por língua: aviso do Reino Unido, visto com febre amarela, 4 fontes e dateModified. A base é `e214-pyramids-of-giza.json`, o último texto gravado; se o que está no ar for outro, a trava para sem gravar.

## 3. Coleção e modelo: só pela API, igual ao Tribunal (que já saiu assim: `backup-webflow/tribunal-2026-12-24/LEIA.md`)
3a. `data_cms_tool` > `create_collection`: `{"siteId":"5c8fb586e1e6032286bcf1ef","request":{"displayName":"Destaques do Plantão","singularName":"Destaque do Plantão","slug":"news-features"}}`. Anotar `<COL_D>`. Se o plano recusar, parar e avisar o Alberto.
3b. `create_collection_static_field`, uma vez por linha, `"isRequired":false`:
| type | displayName | slug que tem de sair |
|---|---|---|
| PlainText | Chapéu | chapeu |
| PlainText | Resumo | resumo |
| PlainText | Título SEO | titulo-seo |
| PlainText | Descrição SEO | descricao-seo |
| RichText | Corpo | corpo |
| PlainText | Revisado por | revisado-por |
| PlainText | Ícone do Worker | icone-do-worker |
| Link | Foto do Worker | foto-do-worker |
| PlainText | Foto de compartilhamento Worker | foto-de-compartilhamento-worker |
| DateTime | Publicado em | publicado-em |
| DateTime | Atualizado em | atualizado-em |

3c. `get_collection_details`: conferir os 11 slugs e anotar `<F_NAME>`, `<F_CORPO>`, `<F_ICONE>`.
3d. `list_pages`: slug `detail_news-features` = `<MOD_D>`. Nela, os passos 3a a 3g de `ferramentas/tribunal/APLICAR.md` (4 componentes de menu; cabeçalho com H1 e ícone, etiqueta `header`; HtmlEmbed de estilo; RichText; WAS-FOOTER; H1 ligado a `<F_NAME>`, RichText a `<F_CORPO>`; SEO ligado a `titulo-seo` e `descricao-seo`, openGraph copiado). Muda só:
- `src` do `img.ds-head-icon`: criar com `https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/piramide-1.svg` e depois tentar ligar ao campo com `set_settings`, chave `attributes`: `[{"name_static":"src","value_binding":{"source_type":"cms","collection_id":"<COL_D>","field_id":"<F_ICONE>"}},{"name_static":"alt","value_static":""}]` (NÃO TESTADO; o nome da chave estática pode ser outro). Se recusar, fica o endereço fixo até existir um segundo destaque.
3e. `data_scripts_tool` > `set_page_freeform_code` em `<MOD_D>`.
`head`:
```
<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/series/series-1.1.0.css">
<meta property="og:type" content="article">
<meta property="og:image" content="{{wf {&quot;path&quot;:&quot;foto-de-compartilhamento-worker&quot;,&quot;type&quot;:&quot;PlainText&quot;\} }}">
```
`footer`:
```
<!-- 24/12/2026 Destaque do Plantão (chat 75). Guia: ferramentas/destaque-saqqara/APLICAR.md. -->
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/site/sem-ampliar-1.0.0.js" integrity="sha384-LjY6K0SC9GBgvUAVOAuIBBqHdsKGiCUeIK9POjFy4uBlCvOzWMrTYIFwPF752HNP" crossorigin="anonymous"></script>
```
Não pôr a linha `was-icone`, nem was-datas, nem wasassinatura: o corpo já traz trilha, volta ao Plantão, data, crédito de revisão e dados estruturados.
Se o og:type sair em dobro no código-fonte, tirar a nossa linha.

## 4. Itens e filas
4a. `create_collection_items` duas vezes, com `criar-itens.json` (`destaque`, trocando `<COL_D>`, e `guia`). Rascunho, 4 línguas.
4b. Copiar `ids-vazio.json` para `ids.json`, preencher `colecao`, `destaque` e `saqqara`, e rodar:
```
python3 -B ferramentas/destaque-saqqara/monta.py ids ferramentas/destaque-saqqara/ids.json
python3 -B ferramentas/destaque-saqqara/monta.py registros ferramentas/destaque-saqqara/ids.json
```
O primeiro para se faltar foto ou id. O segundo faz alerta, atlas e gerador, como no lote 11: ele acrescenta em `v1/alerta/destinos-paises.json`, já publicado. A versão nova do atlas vai para o rodapé da Home.
4c. Subir e gravar NESTA ORDEM, cada uma com `dispara.sh <arquivo> fim`:
1. `guia-saqqara-1.json`
2. `destaque-saqqara-1.json`. Já liga para o guia: não publicar o Destaque sem o guia.
3. `saqqara-liga-guias-2.json`: guia para o Destaque, Gizé para o guia. Exige o passo 2 (Gizé) gravado. Para o guia sair antes do Destaque, NÃO rodar.
4. `guia-saqqara-2-categoria.json` (Patrimônio Mundial). Modo teste primeiro: a base é a lista de 208 de destinos-peruacu-lund. Se a lista atual tiver outros guias, somar antes, porque esta fila substitui a lista inteira.
5. **Mariette, só com /explorers/auguste-mariette criado nas 4 línguas:** `saqqara-liga-mariette-destaque-3.json` e `saqqara-liga-mariette-guia-3.json` (esta depois da 3).

## 5. Bloco no alto do Plantão (só com o Destaque gravado e fora do rascunho)
Página `/news-now` `6b2863c78efc6ecc106fde90`, `set_page_freeform_code`, bloco inteiro lido na hora:
- `footer`: trocar SÓ `plantao-1.0.23.js` por `plantao-1.0.24.js` (o outros-servicos fica como estiver) e anotar no comentário.
- `head`: manter o og:image e somar, para nada pular enquanto as notas carregam: `<style>[data-alerta="pagina"],[data-plantao="pagina"]{min-height:100vh}section:has(>.dw-wrap>.dw-lead){display:none}</style>`
O bloco e a página têm de sair na MESMA publicação: o bloco liga para `/news-features/saqqara-khaemwaset`.
Busca: na próxima versão do wasbusca, depois da linha `'court-of-history'`: `'news-features': [['Destaques do Plantão', 'Newswire features', 'Destacados del Plantão', 'À la une du Fil WAS'], 'rep', 1.0],` (sem ela, a página cai em "A WAS").

## Próximos destaques
Item novo na coleção; depois, item novo EM PRIMEIRO em `destaques-1.json`, só quando a página estiver no ar. O anterior desce sozinho para "Destaques anteriores". `"topo":false` tira do alto e deixa na lista; `"noAr":false` esconde. `cats`: filtros do Plantão em que o bloco continua à vista; o primeiro dá a cor.

## 6. Conferir no espelho
Plantão pt no celular e fr no computador: bloco, botão, notas embaixo, filtro Espaço (o bloco some, volta em Tudo). Destaque pt e fr, guia pt, Gizé es; claro e escuro; ícone, um só og:image, links. Mapa (nomes de Saqqara, Mênfis, Dahshur). Depois ENTRADAS-NO-SITE.md.

## No dia de publicar
- Mudou o dia? Trocar `DATA_PUB` em `monta.py` e rodar `gerar` ANTES do passo 4b (gerar traz os marcadores de volta e atualiza a data em `destaques-1.json`). O programa só sabe escrever dezembro.
- 28 e 30/12: reler o poço (abertura dos sarcófagos), os avisos dos governos e o preço do visto.
- `reviewedBy` está só nos dados do português, a língua da prévia que o Alberto viu. Se ele ler as outras, pôr a língua em `REVISOR_LD`. O crédito visível sai nas 4, como ele pediu.
- Nota curta no Plantão: não precisa, o bloco já cumpre esse papel. Se um dia quiser, o texto está em `nota`, no arquivo da Conta 2, e a nota com `"int":"dp"` e `link` interno ganha "Ler o destaque".

## Desfazer
Plantão: voltar o rodapé para `plantao-1.0.23.js` (ou `"noAr":false` no JSON, sem publicar). Gizé: gravar de volta o backup de `backup-webflow/cms-gravar/`. Destaque e guia: `unpublish_collection_items`, sempre depois de tirar o bloco. Não apagar a coleção.
