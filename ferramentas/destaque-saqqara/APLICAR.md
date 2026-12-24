# Destaque de Saqqara, guia de Saqqara e Gizé: montagem (24/12/2026, chat 75)
Nada foi gravado nem publicado. Site `5c8fb586e1e6032286bcf1ef`. Publicar só com o sim do Alberto.

## Onde fica o Destaque
As reportagens (`/world/...`) são páginas estáticas, uma a uma, e a tradução vai nó por nó. `v1/destaque` é o "Destaque do dia" (temas de exploradores), outra coisa. Como o Destaque é semanal, a proposta é uma coleção igual à do Tribunal, que já foi feita pela API e aceita a fila do gravar.py:
`/story-of-the-week/saqqara-khaemwaset`. Coleção não entra em `/world/`. Conferir antes se o plano aceita mais uma coleção.
Não há página de lista: até existir uma, a trilha aponta para o Plantão (`/news-now`) e ninguém deve ligar para `/story-of-the-week`.

## 1. Fotos e ícone
```
grep -vxFf ferramentas/fotos-leves/commons-capas-2.txt ferramentas/destaque-saqqara/fotos.txt >> ferramentas/fotos-leves/commons-capas-2.txt
cp ferramentas/destaque-saqqara/consultas-fotos.txt ferramentas/buscar-commons/consultas.txt
bash ferramentas/cms/roda.sh "Saqqara: arquivos e fotos" fotos-leves.yml
```
São 4; nenhuma existe em v1/leves-h. A capa do guia ("62 Meter hoch...", Holger Uwe Schmitt, CC BY-SA 4.0) ainda precisa de conferência de licença, tamanho e legenda. As outras 3 já foram conferidas. O guia fica com 3: a capa, Unas e Serapeum. O ícone `v1/icones-cabecalho/piramide-1.svg` sobe junto.

## 2. Gizé (independe do resto)
`bash ferramentas/cms/dispara.sh e214-gize-reino-unido-1.json fim`. Mesmo nome, conteúdo refeito: a versão antiga não tinha sido rodada. São 4 trocas por língua: aviso do Reino Unido, visto com febre amarela, 4 fontes e dateModified. A base é `e214-pyramids-of-giza.json`, o último texto gravado; se o que está no ar for outro, a trava para sem gravar.

## 3. Coleção
3a. `create_collection`: displayName "Destaque da Semana", singularName "Destaque", slug `story-of-the-week`. Anotar `<COL_D>`.
3b. `create_collection_static_field`, todos com isRequired false:
| tipo | nome | slug que tem de sair |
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

3c. Modelo: seguir os passos 3a a 3h de `ferramentas/tribunal/APLICAR.md` com `<COL_D>`, mudando só:
- ícone: ligar o `src` do `img.ds-head-icon` ao campo `icone-do-worker` (NÃO TESTADO). Se a API recusar, deixar fixo `.../v1/icones-cabecalho/piramide-1.svg`;
- no head, tirar a linha `was-icone`; ficam `series-1.1.0.css` e o `og:image` ligado a `foto-de-compartilhamento-worker`. Acrescentar `<meta property="og:type" content="article">`;
- SEO e openGraph iguais aos do Tribunal. Não pôr was-datas nem wasassinatura: o corpo já traz data, crédito e dados estruturados.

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

## 5. Conferir no espelho
Destaque pt e fr, guia pt, Gizé es; claro e escuro; ícone, um só og:image, links. Mapa (nomes de Saqqara, Mênfis, Dahshur). Depois ENTRADAS-NO-SITE.md.

## No dia de publicar
- Mudou o dia? Trocar `DATA_PUB` em `monta.py` e rodar `gerar` ANTES do passo 4b (gerar traz os marcadores de volta). O programa só sabe escrever dezembro.
- 28 e 30/12: reler o poço (abertura dos sarcófagos), os avisos dos governos e o preço do visto.
- `reviewedBy` está só nos dados do português, a língua da prévia que o Alberto viu. Se ele ler as outras, pôr a língua em `REVISOR_LD`. O crédito visível sai nas 4, como ele pediu.
- Nota curta do Plantão: o texto está em `nota`, no arquivo da Conta 2. O script do Plantão só rotula link interno como "Neste dia" ou "Linha do tempo"; pede versão nova. Não é necessária para o Destaque.

## Desfazer
Gizé: gravar de volta o backup de `backup-webflow/cms-gravar/`. Destaque e guia: `unpublish_collection_items`. Não apagar a coleção.
