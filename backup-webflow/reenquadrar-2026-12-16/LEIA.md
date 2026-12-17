# Página escondida "Reenquadrar fotos" (16–17/12/2026)

Pedido do Alberto (16/12, 23h17): uma página escondida onde ele reenquadra qualquer foto do site (zoom e posição dentro do quadro real), e o Claude lê os valores e aplica. Como a ferramenta funciona: `v1/reenquadrar/LEIA.md`.

## O que foi feito

- 16/12 23h56: página criada pela API como cópia de "Reportar um erro" (que é cópia de "Fale com a WAS" e traz o formulário "Contato do Site"). Página `6b234f508fadc3c8b11db4d3`, título "Reenquadrar fotos", endereço `/reenquadrar`, na raiz, fora do menu. SEO: "Ferramenta interna | WAS". A cópia veio sem código próprio (head e rodapé vazios).
- 16/12 23h57: head com `noindex, nofollow` e um estilo que esconde o conteúdo da página (fica só a ferramenta); rodapé carregando `reenquadrar-1.0.0.js`. Página tirada do sitemap (`includeInSitemap: false`), o que também a deixa fora do índice da busca do site (o gerador lê o sitemap e pula `noindex`). Espelho publicado (publishTaskId dbd7391d-8e01-4b91-846e-5ceda35b8bd1).
- 17/12 02h06: rodapé trocado para `reenquadrar-1.0.1.js` (a 1.0.0 tinha botões e painel repintados pelo script do tema no tema claro). Espelho publicado (publishTaskId afce8af9-c3c3-4ba0-bba6-20889c197dd2).
- Formulário da página no Webflow: "Contato do Site", id `6b234f7f3e9fef888c324d7f` (página "Reenquadrar fotos"). Os pedidos chegam aí, com o nome "Reenquadrar /caminho" e a mensagem começando por `[REENQUADRAR v1]`. Leitura: `list_form_submissions` com esse form_id.

## Conferência (navegador da nuvem, modo teste, nada enviado)

- 17/12 01h10–01h38, com a 1.0.0: na reportagem das Auroras, a abertura (imagem de fundo) foi escolhida, ampliada a 133% e arrastada; a página mostrou o resultado na hora e o pedido montado bateu com a conta (posição 81% 42,4%, recorte [0,2014, 0,1397, 0,9527, 0,8102] num quadro de 585 × 340 px). Defeito achado: no tema claro o script do tema repintava os botões e o painel.
- 17/12 02h06–02h08, com a 1.0.1: na home, a foto do Thistlegorm (`img`) foi escolhida (posição de partida 50% 55%, igual à do site), ampliada a 121%; a foto ficou recortada dentro do próprio quadro e a parte de fora apareceu esmaecida. Botões e painel escuros, como devem ser.
- O envio de verdade pelo formulário não foi testado por mim: o primeiro pedido real fica para o Alberto, e então leio pela API para conferir o caminho inteiro.

## Arquivos

- `head-depois.html`: head da página.
- `rodape-1.0.0.html` (= `rodape-depois.html`) e `rodape-depois-1.0.1.html`: rodapés.
- Antes: head e rodapé vazios (página nova).

## Desfazer

- Tirar a ferramenta: `draft: true` na página `6b234f508fadc3c8b11db4d3` e publicar o espelho (a página some do espelho). Nada mais no site depende dela.
- Voltar só a versão: rodapé para `rodape-1.0.0.html`.
