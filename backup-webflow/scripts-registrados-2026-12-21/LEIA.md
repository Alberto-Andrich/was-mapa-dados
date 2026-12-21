# Scripts registrados e de página: do CDN do Webflow para o Worker (21/12/2026, chat 70)

Pedido do Alberto: "Leve os outros scripts ao worker... Sempre faça backup antes."

## Antes (backup)
- `site-e-home-scripts-antes.json`: os scripts registrados e os scripts aplicados no site e na Home.
  - Site: wasseletoridioma 1.0.0, was_galeria_autor_data 1.0.1, was_setas_lightbox 1.2.0, was_tela_cheia_fotos 1.1.0, xclinks2 1.0.1, xcfotografos 1.2.1, wassugestao 1.0.13, xcparecidos1 1.0.2, xcparecidos2 1.0.2, waslinkfix 1.0.0, xclinks1 1.0.4, waslegendas 1.0.24.
  - Home: wasnestedialoader 1.1.6, wasgecred 1.0.0, was300rotas 1.0.0, gehomerodizio5 2.2.0, seriehome 1.0.0, alertawas117 1.1.7, wasradarhome9 1.0.13, wasplantaohome 1.0.6 (todos no rodapé).
- `historic-footer-antes.html`: rodapé do modelo Expedições históricas (wasexphistmapas 1.11.0 vinha do CDN).
- Rodapé da Home antes desta etapa: `../home-imagens-2026-12-21/home-footer-antes.html`, com wasidiomas e wasidiomascss vindos do CDN.

## Depois
- Site: `siteregistrados 1.0.0` (= `v1/site/site-registrados-1.0.0.js`, os 11 scripts do CDN juntos e na mesma ordem) e waslegendas 1.0.24.
- Home: `homeregistrados 1.0.0` (= `v1/site/home-registrados-1.0.0.js`: nestedialoader, gecred e 300rotas) e depois os outros 5, como antes.
- Expedições históricas: `v1/site/wasexphistmapas-1.11.0.js`, com o mesmo conteúdo e integrity.
- Rodapé da Home: `v1/site/wasidiomascss-1.0.0.js` e `v1/site/wasidiomas-1.0.0.js`.

## Desfazer
- Site: set_site_scripts com a lista antiga (as versões estão acima e no JSON).
- Home: set_page_scripts com a lista antiga.
- Páginas: colar de volta os arquivos `*-antes.html`.
- Depois, publicar só o espelho.

## Modelos (21/12, 20h40)
- Antes: `modelos-scripts-antes.json` (destinations, explorers, aventureiros, historic e films).
- Depois: os mesmos scripts, na mesma ordem, trocados pelas cópias do Worker (ids novos, terminados em "w"): wasmapatelacheiaw 1.1.0, wasmapatoquew 1.0.12, wasaudiosnaspaginasw 1.0.0, wasmapasfrw 1.0.0, wasancorasw 1.0.0, waslivrobotoes101w 1.0.1, wasparalerfrw 1.0.1, avfundow 1.1.0. O conteúdo é idêntico, e o integrity confere com o dos originais hospedados.
- Desfazer: set_page_scripts com a lista do JSON e publicar só o espelho.
