# Boas-vindas da newsletter (1/1/2027)
Inscrição no site → Webflow (confere o reCAPTCHA e guarda) → aviso assinado a `/v1/newsletter/gancho` → `worker/boas-vindas.js` → Brevo: contato nas listas geral e da língua, e um e-mail de boas-vindas.

**Desligado** enquanto faltar: segredo `BREVO_API_KEY`, segredo `WEBFLOW_GANCHO_SEGREDO` ou um número em `LISTAS`. Chaves só na Cloudflare, nunca aqui.

| Regra | Valor |
|---|---|
| Boas-vindas por endereço | 1, para sempre |
| Por minuto / por 24 h | 10 / 100 (a Brevo grátis dá 300 por dia, somando as campanhas); o resto espera na fila |
| Variações do mesmo endereço (`+1`, pontos do Gmail) | 3 por 24 h |
| Brevo fora do ar | tenta em 1, 4, 30, 120 e 360 min, por 7 dias; depois apaga os dados da fila (a inscrição está no Webflow) |
| Inscreveu-se de novo em outra língua | muda de lista, sem novo e-mail; quem está em várias listas fica em todas |
| Já tinha cancelado | não volta; só ganha a data em `NOVO_PEDIDO`, para uma pessoa decidir |
| Cancelar | link próprio, `/v1/newsletter/sair`; a página tem um botão e bloqueia o contato para campanhas na Brevo |

Por que o link próprio: o cancelamento padrão de e-mail transacional na Brevo bloqueia só os transacionais daquele remetente, e a pessoa continuaria a receber a newsletter.

Mudar texto: `gerar.py`, depois `python3 gerar.py` (refaz os 8 arquivos e `worker/boas-vindas-html.js`).
Testar: `MF=/tmp/mf node ferramentas/boas-vindas-2027-01-01/teste.mjs`. Não usa rede nem chave.
Não apagar a classe `BoasVindasWAS`, o vínculo `BOASVINDAS` nem a migração `boas-vindas-1`: sem elas a Cloudflare recusa o envio.
