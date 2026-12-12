# Linha do tempo 1.8.6 na home (12/12/2026)
Embed da home (página 64deae254b5dc28b31804160, elemento 5dc554ad-87d5-9c37-ce6e-cb8e1a700152) passou a carregar linha-do-tempo-1.8.6.js
(reserva jsDelivr fixada no commit 266a5ce).

Desfazer: no mesmo embed, voltar F='linha-do-tempo-1.8.5.js' e o commit da reserva para 6974d79. Código anterior, completo:

<section id="linha-do-tempo" data-linha-tempo data-fundo="#080b0f" style="min-height:520px;background:#080b0f"></section>
<script>(function(){var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/linha-do-tempo/',J='https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@6974d79/v1/linha-do-tempo/',F='linha-do-tempo-1.8.5.js';window.WAS_LT_BASES=[W,J];var s=document.createElement('script');s.src=W+F;s.async=true;s.onerror=function(){var r=document.createElement('script');r.src=J+F;r.async=true;document.body.appendChild(r)};document.body.appendChild(s)})();</script>

Obs.: a Linha do tempo da aventura fica na HOME (#linha-do-tempo). A página /sobre-a-was/linha-do-tempo é a história da WAS, outra coisa.
