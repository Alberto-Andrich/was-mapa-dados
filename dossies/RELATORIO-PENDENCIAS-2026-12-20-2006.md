# Relatório do que falta, 20/12/2026 20h06 (fim do chat "WAS Inicial 60")

## A. Prioridade
0. **PLANTÃO WAS (prioridade nº 1, pedido do Alberto 20h06):** página "Notícias de agora / Plantão WAS" pelo prompt em `dossies/PEDIDO-PLANTAO-WAS-2026-12-20.md` (na íntegra no prompt do chat 61). Fora do menu; entregar o link direto do espelho para ele avaliar; padrão do portal, design caprichado, 4 línguas.
1. **Capa da home (Mapa da aventura achatado nos polos):** feito em parte. Imagens no Worker (`v1/home/mapa-capa-v1-480/960/1600/2400.webp`, og `mapa-capa-v1-og-1200.jpg`; gerador `ferramentas/capa-home/capa.py`). Script registrado `wascapamapaw` 1.0.0 (Worker, `v1/home/capa-mapa-1.0.0.js`) no cabeçalho da home troca a imagem; og:image da home e de /contact/report-an-error trocados; espelho publicado 20h03. **Falta:** (a) conferir no espelho se a troca aparece (o print das 20h04 ainda mostrava a capa antiga, talvez antes de a publicação valer; o Alberto interrompeu a conferência); (b) a imagem nova é mais pobre que a antiga: a antiga tem os símbolos de cada camada (triângulos, pentágonos etc.) e a nova só bolinhas e quadrados; fazer versão 2 com as formas e cores dos ícones (POL/DIMS/forma() do mini-mapa) antes de mostrar ao Alberto; (c) depois de aprovada: passo a passo para o Alberto trocar o elemento Image (`span.wascapa-img`) por Code Embed com `<img srcset>` do Worker, tirar o preload antigo do head da home e o script provisório.
2. Reenquadrar 1.0.11 com alças tipo Lightroom.
3. Revisão das categorias dos exploradores no CMS e regerar `v1/exploradores/cat`.
4. Europa (Bielorrússia em modo alerta, Bósnia etc.).

## B. Feito neste chat (não refazer)
- REGRA DE OURO dos mapas: mini-mapa **v132** (exploradores + 11 páginas da Burocracia) e **destinos-v80** (modelo de Destinos) nos rodapés; espelho publicado 19h58. LEIA: `backup-webflow/mini-mapa-v132-2026-12-20/LEIA.md`. Flávio Leão 540 km / ~1.400 no mini-mapa.

## C. Esperando o Alberto: ver `dossies/PENDENTES-ALBERTO.md`.

## D. Do relatório anterior, ainda abertos
- /guias-de-destino; /e-commerce/was-store 404 no espelho; 2 assets sem uso no CDN (apagar só com ordem); itens A1.2/A1.3 e C do relatório 2026-12-20-1620.
