# Contagens direto do CMS — proposta (13/12/2026)

Esta proposta ainda não está no ar. A pasta `dev/` não é publicada pelo Worker, porque está no `.assetsignore`, e o `wrangler.jsonc` não foi alterado.

## Por que
- O Webflow mostra no máximo 100 itens por Collection List, e as contagens do site eram feitas sobre os itens exibidos. Por isso a página mostrava "Todos 100" com 141 destinos.
- Outros números estão escritos à mão no texto e ficam velhos sem ninguém perceber. A auditoria completa está em `backup-webflow/auditoria-contagens-2026-12-13.md`.
- A solução é o Worker perguntar ao próprio CMS quantos itens publicados existem e devolver os números num arquivo.

## Arquivos
- `worker.js` cria a rota `/v1/cms/contagens-1.json`, com cache de 10 minutos. Qualquer outro endereço continua servindo os arquivos do repositório, como hoje.
- `contagens-cliente-1.0.0.js` é o script do site. Ele troca o número de qualquer elemento com `data-was-conta="total.destinos"` (por exemplo). Se o arquivo não vier, nada muda na página.

## O que só o Alberto faz (a gente nunca vê nem guarda o token)
1. **Criar o token no Webflow.** No painel do site WAS, ir em Site settings → Apps & integrations → API access → Generate API token. Dar um nome, como "contagens-somente-leitura". Em permissões, marcar só **CMS: Read-only** e deixar todo o resto em "No access". Copiar o token.
2. **Guardar o token na Cloudflare.** Em dash.cloudflare.com, ir em Workers & Pages → `was-mapa-dados` → Settings → Variables and Secrets → Add. O tipo é **Secret**, o nome é `WEBFLOW_TOKEN` e o valor é o token colado. Salvar.
3. **Avisar o Claude.** O Claude então:
   - acrescenta `"main": "dev/worker-cms/worker.js"` e `"assets": { "directory": "./", "binding": "ASSETS" }` ao `wrangler.jsonc`;
   - publica e confere que todos os arquivos de hoje continuam saindo iguais;
   - testa `/v1/cms/contagens-1.json`;
   - só depois liga o script nas páginas.

## Formato da resposta
```json
{"v":1,"gerado":"…","fonte":"Webflow CMS (itens publicados)",
 "total":{"destinos":146,"exploradores":139,"livros":464,…},
 "por":{"destinosPorContinente":{"Ásia":31,…},
        "exploradoresPorCategoria":{"Polos":35,…},
        "guiasPorCategoria":{"vulcoes":21,…},
        "destinosSemCategoriaDeGuia":["tortuguero-national-park",…]}}
```

## Como desfazer
- Antes de ligar: não há nada a desfazer, porque nada está no ar.
- Depois de ligar:
  - tirar a linha `"main"` do `wrangler.jsonc` e dar push, e o Worker volta a só servir arquivos;
  - tirar o script das páginas;
  - apagar o segredo na Cloudflare e revogar o token no Webflow, o que o Alberto faz.
