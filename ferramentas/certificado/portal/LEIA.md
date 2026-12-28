# Certificados da WAS: página de retirada e painel

Worker **separado** do site (`was-certificados`). Nome, e-mail, telefone, PDF, assinatura e senha **nunca** entram neste repositório, que é público: ficam no cofre (Durable Object `Cofre`) e nos segredos da Cloudflare.

- Pública: `https://certificates.worldadventuresociety.org/` (pede nome e e-mail; resposta sempre igual, para não revelar quem está na lista) e `/c/<código>` (link único: ver, baixar, pedir correção).
- Painel do Alberto: `/painel`, com senha. Pessoas, listas 1 e 2, pedidos, mensagens, arquivos, histórico, relatório CSV.
- Segredos: `SENHA_PAINEL` e `BREVO_API_KEY`. Trocar a senha derruba todas as sessões.
- Limite de e-mails por dia: 290 (o grátis da Brevo é 300), ajustável no painel. A newsletter gasta a mesma cota.
- Nome novo ou corrigido: `lista-de-pessoas.json` (n, nome, lingua, apelido, mem, lista, porque) + PDF com o mesmo número, em Arquivos. Importar não apaga registros; o link da pessoa não muda.
- Bloqueio por pessoa (`trava`): não recebe e-mail, some o botão do WhatsApp, e o pedido pela página fica em Pedidos. O link de quem já o tem continua abrindo.
- In Memoriam: fora da busca pública e dos envios em grupo.
- `keep_names: false` no wrangler.jsonc é obrigatório: o programa do painel vai como texto para o navegador.
- Não apagar o binding `COFRE` nem a migração: é onde estão os dados.
- Teste local: copiar a pasta para fora do repositório, criar `.dev.vars` com os segredos falsos e `BREVO_URL`, rodar `npx wrangler dev`.
- Entrada automática (`/entrada/estado|lista|pdf/NNN`, cabeçalho Bearer): só com o interruptor do painel ligado. Chave perdida: gerar outra e trocar a impressão ENTRADA em cofre.js.
- Conselhos (28/12/2026): cada conselho tem uma sigla (`ED` = Editorial) e uma página no painel (`/painel#ED`). Número `ED-2027-001`, sem o 13. Criar: POST `/entrada/conselho` `{g,pt,en,es,fr}`; pessoas entram pela mesma lista; `PUT /entrada/pdf/N` (original), depois `/entrada/assinado/N` (assinado pelo gov.br, guardado byte a byte) e `/entrada/imagem/N` (JPEG de prévia). A pessoa baixa o assinado; se o original muda depois, o painel pede nova assinatura e o link volta ao original.
