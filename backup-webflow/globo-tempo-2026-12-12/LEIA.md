# Backup antes do Globo do Tempo no espelho (12/12/2026)

1. Home (página 64deae254b5dc28b31804160), HTML embed 5dc554ad-87d5-9c37-ce6e-cb8e1a700152 — código anterior:
```
<section id="linha-do-tempo" data-linha-tempo data-fundo="#080b0f" style="min-height:520px;background:#080b0f"></section>
<script>(function(){var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/linha-do-tempo/',J='https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@3f392b0/v1/linha-do-tempo/',F='linha-do-tempo-1.8.4.js';window.WAS_LT_BASES=[W,J];var s=document.createElement('script');s.src=W+F;s.async=true;s.onerror=function(){var r=document.createElement('script');r.src=J+F;r.async=true;document.body.appendChild(r)};document.body.appendChild(s)})();</script>
```
   Mudança: 1.8.4 → 1.8.5 e commit do jsDelivr 3f392b0 → 6974d79. Desfazer: colar o código acima de volta no embed.

2. Mapa da aventura (página 6b072e4ec1da4130bfc80325), código do rodapé anterior:
```
<script src="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.0/dist/maplibre-gl.js"></script>
<script src="https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/6b1ae0aaf0538610d9ecbea2_mapa-aventura-v92.js"></script>
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/fauna/wasespecies-1.0.2.js"></script>
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/fauna/wasfauna-1.0.6.js"></script>
```
   Mudança: acrescentada no fim a linha do globo-tempo-1.0.0.js. Desfazer: apagar essa linha.

3. site-freeform.json: cópia do código geral do site (não foi alterado; só por segurança).
