# Capa v2 da home (21/12/2026, chat "WAS Inicial 64")
- Gerador: ferramentas/capa-home/capa_v2.py (mesmo enquadramento da v1; símbolos e cores de cada camada copiados do mini-mapa v133: POL/DIMS/forma()). 501 símbolos em 16 camadas.
- Imagens no Worker: v1/home/mapa-capa-v2-480/960/1600/2400.webp e mapa-capa-v2-og-1200.jpg.
- Aprovada pelo Alberto às 01h55 ("Capa aprovada").
- Espelho (publicado ~02h00): script registrado wascapamapaw 1.1.0 (v1/home/capa-mapa-1.1.0.js, SRI CONFERE) no cabeçalho da home; head da home com preload da v2 (antes: capa-v12-rotas299 do CDN; cópia em home-head-antes.html); og:image da home e de /contact/report-an-error (6b10f6cfefc8083c5299018d) = mapa-capa-v2-og-1200.jpg.
- Conferido: a capa da home mostra mapa-capa-v2; og e preload novos. A capa antiga do CDN ainda é baixada (está no HTML do elemento Image) até o Alberto fazer PASSO-A-PASSO-DESIGNER.md.
- Desfazer: wascapamapaw de volta para 1.0.0 (v1) e head de home-head-antes.html; og:image para mapa-capa-v1-og-1200.jpg.

## Chat 70 (21/12 16h30): a capa NÃO é um elemento Image
- No Designer, a capa da home é o **1º Code Embed logo abaixo de WAS-MENU-MasterDIV** (filho direto do Body; no site publicado: `div.w-embed.w-script` com `#mapa-da-aventura`). Por isso o Alberto não achou "wascapa-link" no Navigator.
- Conferido no espelho: o navegador ainda baixa `6b09c60db6b1af315095ed3a_capa-v12-rotas299-p-1600.webp` do CDN; o script capa-mapa 1.1.1 só troca depois.
- Troca: só a linha da imagem dentro desse Code Embed (o resto do código fica igual; o script do próprio embed já traduz o alt para EN/ES/FR).
- Linha ANTES (para desfazer):
```html
<span class="wascapa-img"><img src="https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/6b09c60db6b1af315095ed3a_capa-v12-rotas299-p-1600.webp" srcset="https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/6b09c60db6b1af315095ed3a_capa-v12-rotas299-p-1080.webp 1080w, https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/6b09c60db6b1af315095ed3a_capa-v12-rotas299-p-1600.webp 1600w" sizes="100vw" alt="Mapa-múndi do Alasca à Sibéria, da Groenlândia à Antártica, com os pontos de aventura da WAS e as rotas das grandes expedições" width="2400" height="1216" loading="eager"></span>
```
- Linha DEPOIS:
```html
<span class="wascapa-img"><img src="https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-1600.webp" srcset="https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-480.webp 480w, https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-960.webp 960w, https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-1600.webp 1600w, https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-2400.webp 2400w" sizes="100vw" alt="Mapa-múndi do Alasca à Sibéria, da Groenlândia à Antártica, com os pontos de aventura da WAS e as rotas das grandes expedições" width="2400" height="1216" fetchpriority="high" decoding="async"></span>
```
