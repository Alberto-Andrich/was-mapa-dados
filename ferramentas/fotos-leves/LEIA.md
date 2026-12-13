# Fotos leves e capas — de onde o Webflow busca as fotos

## Aviso de 13/12/2026: não use mais o jsDelivr para arquivos novos

Desde 13/12/2026 o jsDelivr recusa este repositório com a mensagem
"Package size exceeded 50 MB": o repositório passou de 50 MB, principalmente por causa
das cópias de `linha-do-tempo-detalhes.json` guardadas em `backup-webflow/`
(cerca de 6,4 MB cada).

- Endereços `@<commit>` que já eram usados antes continuam funcionando (testado em 13/12).
- Endereços `@main` e qualquer arquivo novo dão erro 403 no jsDelivr.

## O que usar no lugar

- **Worker (recomendado):** `https://was-mapa-dados.albertoandrich.workers.dev/<mesmo caminho>`.
  Exemplo de capa: `https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/<chave>-1600.webp`.
  - Só serve caminhos dentro de `v1/` (por exemplo, `/revisao/...` dá 404).
  - Serve o que está no `main`, depois que o Workers Builds termina o deploy, o que leva de 5 a 15 minutos e às vezes trava. Um commit pequeno costuma destravar.
  - Antes de pôr o endereço no Webflow, confira que ele responde 200.
- **raw.githubusercontent.com (reserva):**
  `https://raw.githubusercontent.com/Alberto-Andrich/was-mapa-dados/main/<caminho>`.
  Também serve o `main`, mas pode mandar o tipo de arquivo errado e não serve para scripts carregados com `<script src>`.

## Capa nova de destino (pipeline)

1. Ponha o nome do arquivo do Commons em `commons-capas.txt`.
2. O GitHub Action `fotos-leves.yml` (ou `fotos-capas.yml`) gera `v1/leves-h/<chave>-1600.webp`.
3. Espere o deploy do Worker.
4. No campo de imagem do CMS (`foto-principal`), passe a URL do Worker, e não a do jsDelivr. O Webflow baixa a foto e passa a hospedá-la no CDN dele.
