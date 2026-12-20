# Tráfego do Webflow, 20/12/2026 (chat WAS Inicial 53)

## Levantamento (só API, nenhuma página aberta)
- `list_assets`: 6.638 arquivos no Webflow. A API dá `size: 0` para todos; o tamanho foi medido pelo workflow **Trafego tamanhos** (`.github/workflows/trafego-tamanhos.yml`, `ferramentas/trafego/tamanhos.py`), que faz HEAD no CDN. Resultado: `ferramentas/trafego/tamanhos.tsv` (do maior para o menor). Total 2,37 GB (WebP 2,0 GB; JSON 110 MB; JPEG 91 MB; SVG 76 MB; JS 56 MB).
- CMS (10 coleções, 1.348 itens, só PT): Destinos somam 1,1 GB de fotos nos corpos (Salvador 31,6 MB; Vernadsky 27 MB; Ushuaia 24,9 MB; Açores 23,4 MB...). Os corpos usam `<img src>` com o ORIGINAL do Webflow.
- Já existia (07/12) o script "fotos leves" no HEAD do site: troca, no navegador, as fotos `loading=lazy` dos corpos pelas cópias WebP do Worker (`v1/leves`). Cobre 3.322 das 3.603 fotos dos corpos. **Robôs (sem JavaScript) baixam o original.**
- WAF e robots.txt pela API: recusados (exigem plano Enterprise). Só pelo painel (Alberto).

## O que foi feito
1. **281 fotos de corpos sem cópia leve** (lista `ferramentas/trafego/sem-leve-2026-12-20.txt`) entraram em `ferramentas/fotos-leves/galerias-lista.txt` (workflow Fotos leves galerias cria 480/960/1600).
2. **Mapa da aventura v93** (`v1/mapa-aventura/`): igual ao v92, com os 19 arquivos de dados (base Natural Earth 3,7 MB, batimetria 3 MB, divisas 1,8 MB, áreas protegidas 1 MB, relevo 2,4 MB, visão mundial, camadas) servidos pelo Worker. CSS v11 também no Worker. Rodapé e cabeçalho da página `mundo-was/mapa-da-aventura` (6b072e4ec1da4130bfc80325) trocados; espelho publicado; conferido no navegador embutido nos temas escuro e claro (mapa monta, camadas e painel ok; nenhum dado do mapa sai mais do Webflow).
3. **500 fotos dos popups do mapa** (`mapa-destaque-*`, `cas-*` etc.) na fila do Fotos leves (para um v94 apontar para o Worker).

## Desfazer
Colar `mapa-da-aventura-head-antes.html` e `mapa-da-aventura-footer-antes.html` na página e publicar só o espelho.
