# Backup antes de mudar a abertura dos perfis (30/12/2026, lido do Webflow entre 21h21 e 21h26, Brasília)
Só leitura. Site 5c8fb586e1e6032286bcf1ef.

## O que cobre
- `explorers-head.html`, `explorers-footer.html`: código da página-modelo Grandes exploradores (6b0837c0a87db1ef502abea0).
- `aventureiros-head.html`, `aventureiros-footer.html`: código da página-modelo Aventureiros e Exploradores (64deae254b5dc28b31804208).
- `*-scripts.json`: scripts aplicados em cada modelo, com versão e lugar. `site-*`: código e scripts do site. `registrados.json`: lista dos registrados.
- `*-arvore-de-elementos.json`: elementos, classes e atributos dos dois modelos.
- `*-itens-4-linguas.json.gz`: TODOS os itens das duas coleções, todos os campos (corpo incluído), 4 línguas: 383 exploradores (7 em rascunho) e 41 aventureiros (16 em rascunho). É a cópia mais recente dos corpos.
- Línguas (cmsLocaleId): pt 64deae2f4b5dc28b318084c2, en 6b084c5316d65d07bf2c66dc, es 6b084c5316d65d07bf2c66dd, fr 6b0db0cbbd280a2da6c9d11f.
- `leitura-bruta-codigo-e-scripts.json`: a resposta original do Webflow.

## O que não cobre
- O texto de dentro dos blocos HtmlEmbed dos modelos, os valores CSS das classes do Designer, os componentes de menu e rodapé e os arquivos das imagens: a leitura usada não os traz. A mudança de 30/12 não toca em nenhum deles.
- O código head/rodapé de página existe numa língua só no Webflow (vale para as 4).

## Restaurar
- Código: gravar o arquivo inteiro de volta com set_page_freeform_code (page_id acima, location head ou footer) e publicar.
- Um item: abrir o .gz, achar por slug + cmsLocaleId e regravar o campo com update_collection_items. Conferir antes se o item mudou depois desta hora.

30/12, 21h40: os itens das coleções (4 línguas, com rascunhos) têm e-mails de pessoas e NÃO entram no repositório público: ficaram em arquivo particular, entregue ao Alberto.
