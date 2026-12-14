# Home: Perrengues e Descobertas pela Cloudflare + botão Aleatório (14/12/2026)

Pedidos do Alberto: 13/12 20h47/21h14 (coleções da home pela Cloudflare) e 22h54/22h56 (botão Aleatório).

Antes: dois embeds na home (#faixa-perrengues, #faixa-descobertas) baixavam a PÁGINA da coleção no Webflow (/mishaps, /accidental-discoveries) e mais uma página por item para pegar o crédito da foto. Gastava tráfego do Webflow.

Agora:
- Worker: rota /v1/cms/serie-home-1.json?c=perrengues|descobertas&l=pt|en|es|fr (coleção inteira, itens publicados; cache 10 min). Backup do Worker anterior: worker-index-antes.js.
- Script v1/home/serie-home-1.0.0.js (script de página "serie-home" na home): monta as duas faixas, mesmo visual, foto leve quando houver, e botão Aleatório (sorteia qualquer item) ao lado das setas, nos 4 idiomas.
- Os dois embeds antigos foram removidos no Designer (códigos salvos aqui: embed-*-original.html).

Desfazer: tirar o script "serie-home" da home e restaurar um backup do site no Webflow de antes de 14/12 01h (ou recriar os embeds com os arquivos daqui).
