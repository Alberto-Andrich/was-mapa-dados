# Worker com script: rota de contagens do CMS (13/12/2026, 14h55)

## Por que mudou
O Alberto tentou guardar o segredo WEBFLOW_TOKEN no Cloudflare. O painel recusou com a mensagem "Variables cannot be added to a Worker that only has static assets": um Worker só de arquivos estáticos não aceita variáveis nem segredos.

## O que mudou
- `wrangler.jsonc` ganhou `"main": "worker/index.js"` e o binding `ASSETS`.
- O código `worker/index.js` é uma cópia de `dev/worker-cms/worker.js`.
- `.assetsignore` passou a ignorar `worker/`.

## Efeito
- Todo arquivo que existe continua sendo servido direto como asset, como antes, com os mesmos cabeçalhos de `_headers`.
- O script só roda para endereços que não são arquivos.
- A rota `/v1/cms/contagens-1.json` responde 503 enquanto o segredo não existir.

## Como desfazer
1. Copie de volta `wrangler.jsonc` e `.assetsignore` desta pasta para a raiz do repositório.
2. Faça o commit e o push. O Workers Builds volta a publicar o Worker só de arquivos estáticos.

## 13/12 17h40: contagens reais na home (Destinos de Aventura)
- Token WEBFLOW_TOKEN colocado pelo Alberto em Runtime variables; a rota responde 200 (154 destinos).
- Home (página 64deae254b5dc28b31804160), head: no fim, script `v1/home/contagens-destinos-1.0.0.js` (abas e "5 de N" com o total do CMS, 4 línguas). Um script inline provisório das 17h35 foi trocado por este arquivo.
- Como desfazer: apagar o bloco "contagens destinos" do fim do head da Home e publicar só o espelho.
- 17h55: contagens-destinos 1.0.1 = + item ativo/hover do Índice de campo claro no tema claro (pedido do Alberto 17h50). Desfazer: no head da Home, voltar 1.0.1 para 1.0.0.
- 17h58: contagens-destinos 1.0.2 = + troca de fundos no tema claro: Mapa da aventura #efece5, Altos e baixos (.rdh) #f7f5f0 (Alberto 17h50). Desfazer: voltar para 1.0.1 ou 1.0.0 no head da Home.
- 18h25: contagens-destinos 1.0.3 = + título da faixa de livros da home "Biblioteca" (Library, Biblioteca, Bibliothèque), pedido do Alberto 18h19. Desfazer: voltar para 1.0.2 no head da Home.
- 18h30: contagens-destinos 1.0.4 = + barra vertical vermelha (#a3180f) nos títulos das faixas da home no tema claro (Alberto 18h21). Desfazer: voltar para 1.0.3.
