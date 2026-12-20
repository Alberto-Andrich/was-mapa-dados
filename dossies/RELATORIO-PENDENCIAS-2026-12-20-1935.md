# Relatório do que falta, 20/12/2026 19h35 (fim do chat "WAS Inicial 59")

## A. Prioridade (pedidos do Alberto neste chat, ainda não feitos)
1. **REGRA DE OURO DOS MAPAS (Alberto 18h58): todo mapa plano do portal achatado nos polos, como o Mapa da aventura** (Groenlândia e Antártica não podem ficar gigantes). Achado: o mini-mapa (`v1/mini/mini-mapa-v130.js`, 2,9 MB, gerado de `project-files/mapa-aventura/mini-mapa/src/mini.js`, fonte NÃO está no repo) usa MapLibre com `proj=z0=>... 'vertical-perspective' → 'mercator'`; o MapLibre só tem globo e Mercator. O Mapa da aventura desenha o plano num canvas próprio (`.visao`, imagem `v1/mapa-visao-mundial-4096.jpg` em equiretangular + marcadores em DOM). Plano: mini-mapa v131 com um "Plano" próprio em equiretangular (canvas 2D com a imagem-base + linhas das rotas + pontos), testar em 2–3 páginas (ex.: /explorers/fernao-dias-pais, um destino, um perfil polar), depois trocar a referência v130→v131 nos rodapés que usam o mini-mapa (template de exploradores, destinos, Burocracia etc.: ver `grep -rl mini-mapa-v130 backup-webflow`). No v131, corrigir também os textos do mapa de Flávio Leão (740→540 km, 1.600→1.400) que estão dentro do mini-mapa.
2. **Imagem nova do Mapa da aventura para a home** (autorizado 18h57). Captura no navegador falhou: o canvas `.visao` fica "tainted" (imagens de gibs.earthdata.nasa.gov e cdn do Webflow sem crossOrigin) e o canvas do MapLibre só tem fundo. Caminho novo: montar a imagem aqui (Python/cairo) com `v1/mapa-visao-mundial-4096.jpg` + `v1/mapa-rotas.json` + pontos (mapa-paradas, áreas), recorte [-168,-60]–[192,80] ou o enquadramento da capa atual `capa-v12-rotas299`; gerar WebP 480/960/1600/2400 em `v1/home/mapa-capa-*.webp`; depois passo a passo para o Alberto trocar o elemento Image (span.wascapa-img) por um Code Embed, trocar o preload do head da home e o og:image da home e de /contact/report-an-error (bulk_update_pages openGraph.imageUrl).
3. **Ferramenta Reenquadrar com alças tipo Lightroom** (bordas = escala, quinas = rotação) no lugar das duas barras: versão 1.0.11.
4. **Pesquisa de exploradores por categoria** (pedido junto com Bill Stone): revisar o campo "Categorias" do CMS (251 perfis) e incluir categorias que faltam a quem merece (as páginas já leem o campo).

## B. Esperando o Alberto (ver dossies/PENDENTES-ALBERTO.md; lembretes 9h, 14h e 19h)
- #10 Pedir ao Igor a foto de Oleg e Sophie Bely.
- #3 Aprovar/recusar as propostas da rotina do Radar (rodada disparada 18h23; conferir o resultado da sessão cse_01CrTZQgzM3kFpvUYxghmruF).
- #7 Apagar no claude.ai a tarefa agendada antiga "Radar WAS atualização semanal" (ele não achou; lembrar).

## C. Do relatório anterior, ainda abertos
- Europa: Bielorrússia (modo alerta com e48.py), Bósnia etc. (fluxo dicas 168/177).
- /guias-de-destino (renomear exige Designer + coleção); links antigos em menus/dados para os endereços novos.
- /e-commerce/was-store abre 404 no espelho (página de loja; ver se já era 404 antes).
- Assets sem uso no CDN do Webflow: 2 fotos (Bastei e Hautes Fagnes, fileId 6b284840d0c722767ccaa82e/…831): apagar só com ordem.
- Itens A1.2/A1.3 e C do relatório 2026-12-20-1620.
