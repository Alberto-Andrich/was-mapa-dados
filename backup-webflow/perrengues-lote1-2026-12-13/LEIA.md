# Perrengues novos, lote 1 (itens 1 a 10), 13/12/2026

Coleção Perrengues (6b0a4414927d38441aee179b). Os 10 itens foram criados como **rascunho**, em `isDraft: true`. Nada foi publicado.

## Estado de cada língua
- **PT, EN e ES:** feitos.
  - PT e EN: os 10 itens.
  - ES: só os itens 1 a 5. Os itens 6 a 10 em ES estão prontos em `var_es1.json`, nesta pasta.
- **FR:** nada criado ainda. Os 10 itens estão prontos em `var_fr0.json` e `var_fr1.json`, nesta pasta.

## IDs
Os IDs estão em `ferramentas/perrengues/lote1/ids.json`:
- xuanzang-gobi-water
- selkirk-asked-to-stay
- isabel-godin-amazon
- bligh-open-boat-timor
- mungo-park-hat
- humboldt-eels-horses
- hester-stanhope-shipwreck
- burckhardt-petra-goat
- manjiro-castaway
- livingstone-lion

## Para terminar
1. Criar as variantes que faltam: ES 6 a 10 e FR 1 a 10. Cada arquivo JSON já tem `id`, `cmsLocaleIds` e `fieldData`. Use `create_collection_items` com `items` igual ao conteúdo do arquivo.
2. Conferir se as 20 capas existem no Worker: `v1/leves-h/<chave>-1600.webp`. As chaves estão em `ferramentas/perrengues/lote1/chaves.txt`, e a fila de fotos está em `commons-capas.txt` (commit f4620e9).
   - O corpo já aponta para essas URLs do Worker.
3. Depois que as capas existirem, preencher em cada item, nas 4 línguas:
   - `foto-principal`, com `{url: <URL do Worker da 1ª imagem>}`;
   - `imagens-do-corpo`, com as 2 imagens.
4. Ligar os exploradores em `exploradores-ligados`, relendo antes e só acrescentando:
   - Humboldt: 6b0855f60fa0cfdec16a84a3
   - Livingstone, Bligh e Bonpland, se os perfis existirem
5. Marcar `isDraft: false` e publicar só o espelho. Depois acrescentar uma linha por item em `ENTRADAS-NO-SITE.md`.

## Como desfazer
Os itens são rascunhos novos. Para tirá-los do site, deixe-os como rascunho ou arquive (`isArchived: true`). Não apague.

## Fonte das fotos (aviso do coordenador)
Se o Worker ainda der 404 por atraso no deploy, use como URL de origem da imagem no Webflow:
`https://raw.githubusercontent.com/Alberto-Andrich/was-mapa-dados/main/v1/leves-h/<arquivo>`
- 13/12 15:43: FR 6–10 criados (rascunho), ids iguais aos de PT.
- 13/12 15:49: finalizado. Fotos (foto-principal + imagens-do-corpo, fileIds do upload em PT reaproveitados) e exploradores-ligados (Bligh, Humboldt+Bonpland, Livingstone) nas 4 línguas; isDraft false; publicado só no espelho (publicação de outro fork logo depois das gravações levou tudo); conferido PT (3) e FR (1). Como desfazer: isDraft true nas 4 línguas e publicar o espelho.
- 13/12 15:51: ligações extras pedidas pelo coordenador: xuanzang-gobi-water → Xuanzang (6b1ee7a655d7b8ad2314f253), mungo-park-hat → Mungo Park (6b1ee760a6d6b6275ee91743), nas 4 línguas; espelho publicado (tarefa 8cd96e5a).
