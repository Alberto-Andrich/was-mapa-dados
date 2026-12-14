# Home: Biblioteca pela Cloudflare (14/12/2026, pedido do Alberto 13/12 20h47 e 14/12 00h33)

Antes: o bloco inline `<script id="was-livros-home-js">` no rodapé da home sorteava entre os livros da lista do Webflow, que só trazia 100 de ~465 livros com capa (e nenhum dos marcados "Destaque na home").
Agora: rota do Worker /v1/cms/livros-home-1.json?l= (todos os livros com capa) + script v1/home/livros-home-1.0.0.js, com a MESMA regra de sorteio (o código do bloco antigo está dentro dele, na função montar). Se o Worker falhar, o script usa os 100 da lista do Webflow, como antes.
Rodapé da home: o bloco inline foi trocado por `<script id="was-livros-home-js" src=".../v1/home/livros-home-1.0.0.js"></script>`. Cópia do rodapé anterior: rodape-home-antes.html (bloco inline = montar() de livros-home-1.0.0.js sem a parte do Worker).
Backup do Worker anterior: worker-index-antes.js.
Desfazer: no rodapé da home, voltar o bloco inline (ou apontar para outra versão) e publicar só o espelho.
