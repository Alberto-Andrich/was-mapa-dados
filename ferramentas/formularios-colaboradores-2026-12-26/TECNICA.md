# Como receber os arquivos

## O que o Webflow permite
- Envio de arquivo existe no plano Premium, que é o do site segundo `dossies/plano-acervo/PLANO.md`.
- **10 MB por arquivo, um arquivo por botão, até 20 botões por formulário.**
- 10 GB guardados de graça; depois US$ 0,50 por GB ao mês. **Teto de 100 GB, que não aumenta: ao chegar nele, o Webflow para de receber formulários.**
- Aceita JPG, PNG, TIFF, WEBP, HEIC, PDF, DOCX, MP4, ZIP e outros; recusa programas (.exe, .bat, .jar...). Dá para limitar os tipos em cada botão.
- Por padrão, só abre o arquivo quem está logado no Webflow. **Manter assim.** Os links chegam no aviso por e-mail.

Fontes: [envio de arquivo](https://help.webflow.com/hc/en-us/articles/33961307228947), [preços](https://webflow.com/pricing).

**Conta:** 8 fotos de 10 MB são 80 MB por envio. Os 10 GB grátis dão uns 125 envios cheios; os 100 GB, uns 1.250. Um ataque de robôs poderia chegar lá e derrubar também o "Enviar mensagem". Por isso: reCAPTCHA obrigatório, só JPG, PNG e HEIC, e apagar o que já foi baixado.

## Opções para arquivo grande
| Opção | Custo | Risco | Para o dia 31? |
|---|---|---|---|
| **Link colado** (Google Drive etc.) | zero para a WAS | link vencido, fechado ou malicioso | **Sim** |
| WeTransfer grátis | zero | [vence em até 3 dias](https://wetransfer.com/resources/comparison/wetransfer-vs-google-drive) | Só como alternativa |
| Google Forms com arquivo | zero | [exige conta Google de quem envia](https://www.jotform.com/google-forms/google-form-file-upload-without-sign-in) (fonte de terceiro) | Não |
| Cloudflare R2 com Worker | baixo | é código novo aberto ao público | Não. Estudar em janeiro |

### R2, para janeiro
- [Preço](https://developers.cloudflare.com/r2/pricing/): 10 GB grátis; depois US$ 0,015 por GB ao mês, que sobe para US$ 0,0185 (assinaturas atuais mudam em 15/03/2027). Baixar não paga tráfego. 100 GB dariam cerca de US$ 1,70 por mês no preço novo.
- O arquivo não deve passar pelo Worker: o corpo do pedido tem [limite de 100 MB nos planos Free e Pro](https://developers.cloudflare.com/workers/platform/limits/). O Worker entrega um [endereço de envio temporário](https://developers.cloudflare.com/r2/api/s3/presigned-urls/) e o celular manda direto ao R2.
- Exige: Turnstile conferido no Worker, limite de tamanho verificado depois do envio, limite por pessoa, balde fechado, apagamento automático e alerta de gasto. Sem isso, um robô enche o balde e a WAS paga.

## Recomendação para o dia 31
**Fotos pelo botão do Webflow, que já existe, e todo o resto por link.** Nada de R2, nada de serviço novo.

- **Peso:** nenhum script novo, nenhuma imagem nova. Tirar os blocos de estilo `.file-upload-label` repetidos e deixar um.
- **Robôs:** manter o reCAPTCHA. O Webflow também oferece [bloqueio por Turnstile](https://help.webflow.com/hc/en-us/articles/34277758554771), mas vale para todos os formulários do site de uma vez. **Não ligar antes do dia 31:** pode atrapalhar o "Avise-me" do teaser, e isso não foi testado.
- **Ao abrir links recebidos:** só de Drive, Dropbox, WeTransfer, YouTube ou Vimeo; não abrir programa nem digitar senha.
- Não encontrei na página do Webflow se o envio de arquivos conta no limite de tráfego do plano.
