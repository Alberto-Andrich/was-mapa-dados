# Tráfego do Webflow acima do plano (19/12/2026, 23h45, chat WAS Inicial 52)

Aviso do Alberto (23h40): o Webflow informou ~200 GB acumulados num plano de 50 GB, com possível cobrança extra.

## O que foi conferido
1. Espelho (was-mirror.webflow.io) e domínio oficial (worldadventuresociety.org) são o MESMO site no Webflow (`5c8fb586e1e6032286bcf1ef`): dividem a mesma cota.
2. `https://worldadventuresociety.org/robots.txt` tem só a linha do Sitemap: nenhum robô é bloqueado.
3. Arquivos no Cloudflare Worker (v1/…: scripts, JSON, mini mapa) não contam no Webflow. Contam o HTML e as imagens do CMS (cdn website-files).
4. O relatório Analyze do Webflow não está disponível neste plano (403 "Analyze entitlement required"): não há como ver pela API quais páginas ou robôs geram o tráfego.

## Causas prováveis
1. Robôs (IA e buscadores) varrendo milhares de páginas em 4 línguas com fotos grandes.
2. Imagens pesadas no CMS.
3. Conferências nossas no navegador (menor; regra de poucas páginas já vale).

## Para o Alberto fazer (no computador)
### A. robots.txt (Site settings → SEO → robots.txt), colar e publicar
```
# WAS — 19/12/2026: bloqueia robôs de IA e de SEO que gastam banda; buscadores continuam liberados
User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: anthropic-ai
Disallow: /

User-agent: CCBot
Disallow: /

User-agent: Google-Extended
Disallow: /

User-agent: Applebot-Extended
Disallow: /

User-agent: Bytespider
Disallow: /

User-agent: Amazonbot
Disallow: /

User-agent: meta-externalagent
Disallow: /

User-agent: FacebookBot
Disallow: /

User-agent: cohere-ai
Disallow: /

User-agent: Diffbot
Disallow: /

User-agent: ImagesiftBot
Disallow: /

User-agent: Omgilibot
Disallow: /

User-agent: PetalBot
Disallow: /

User-agent: AhrefsBot
Disallow: /

User-agent: SemrushBot
Disallow: /

User-agent: MJ12bot
Disallow: /

User-agent: DotBot
Disallow: /

User-agent: DataForSeoBot
Disallow: /

User-agent: *
Crawl-delay: 10

Sitemap: https://www.worldadventuresociety.org/sitemap.xml
```
Observação: Google e Bing continuam liberados (o site precisa deles). Alguns robôs (ex.: Bytespider) ignoram o robots.txt; para esses, só o Cloudflare (item C) resolve. Bloquear o GPTBot/ClaudeBot tira o site do treino dessas IAs; se o Alberto quiser aparecer nas buscas do ChatGPT, deixar liberado o `OAI-SearchBot` (não está na lista).

### B. Espelho fora dos buscadores
Site settings → SEO → ligar "Disable Webflow subdomain indexing". Publicar.

### C. Cloudflare na frente do domínio oficial (solução para o lançamento)
1. No Cloudflare (mesma conta do Worker), "Add a site" → worldadventuresociety.org → plano Free. Ele importa o DNS.
2. Trocar os nameservers do domínio no registrador pelos 2 que o Cloudflare mostrar.
3. No Cloudflare: SSL/TLS = **Full (strict)**; registros A/CNAME do Webflow com a nuvem laranja (proxy) ligada.
4. Security → Bots: ligar **"Block AI bots"** e **"Bot Fight Mode"**.
5. Caching → Cache Rules, para o próprio domínio: "Eligible for cache", Edge TTL 4 h para páginas HTML, e respeitar o cabeçalho de origem para o resto. Depois de cada publicação, "Purge Everything".
6. Conferir no Webflow (Site settings → Publishing → Custom domains) que o domínio continua "connected" (o Webflow aceita proxy do Cloudflare com SSL Full strict).
Atenção: as imagens do CMS continuam saindo do CDN do Webflow (website-files.com) e contando na cota; o item D cuida delas.

### D. Painel de uso
Site settings → Plans/Usage: anotar se há gráfico por dia e de quando é o pico; Billing: ver como o plano cobra o excesso (ou perguntar ao suporte).

## Para o Claude fazer (fila, logo depois do piloto da Burocracia)
- Levantamento pela API das imagens do CMS (tamanho em bytes por item, maiores primeiro) e troca das mais pesadas por versões comprimidas (processo "Fotos leves"), aos poucos.
- Conferir com o Alberto se o pico coincide com a abertura do domínio oficial ou com o crescimento do conteúdo.
