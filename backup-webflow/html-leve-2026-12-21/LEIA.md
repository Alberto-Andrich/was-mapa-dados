# HTML mais leve (21/12/2026, chat 70, Alberto aprovou às 17h02/17h06)

Objetivo: diminuir o tráfego do Webflow (≈90% do tráfego são as páginas HTML, ver dossies/TRAFEGO-WEBFLOW-2026-12-19.md).
Regra: código que ficava escrito dentro das páginas foi para arquivos do Worker (`v1/site/`, cache de 1 ano, SRI), conteúdo igual e na mesma ordem. Comentários de histórico saíram das páginas e ficaram no topo de cada arquivo do Worker. Nunca editar um arquivo de `v1/site/`: fazer versão nova.

## O que mudou (tudo publicado só no espelho, 2× cada vez)
1. **Código do site** (Site settings > Custom code): head 23,1 KB → 1,2 KB; footer 5,3 KB → 1,6 KB. Arquivos `site-head-1.0.0.css`, `site-head-1.0.0.js`, `site-footer-1.0.0.js`. JSON-LD ficou no head (compacto).
   Junto: **tema 1.1.36 ativado** (head 1.1.35 → 1.1.36) e tirados os 5 registros que ele inclui (site: waslinkazul 1.0.5, wascards2e5col 1.1.7, wasrolagemmelhorar 1.0.59; home: wasradarabas 1.0.0, wasinuitcapa 1.0.0).
2. **Modelos do CMS** (código de página): 32,2 KB → 5,3 KB somando os 12 blocos. Filmes (`tpl-filmes-1.0.0.css/js`), Radar (`tpl-radar-1.0.0.js`), Grandes exploradores (`sem-ampliar-1.0.0.js` + `tpl-exploradores-1.0.0.js`), Perrengues (`sem-ampliar-1.0.0.js`), Destinos (`tpl-destinos-1.0.0.js`); Aventureiros e Expedições históricas só sem comentários.
3. **Home** (código de página): head 12,8 KB → 0,9 KB (`home-head-1.0.0.css`); footer 8,6 KB → 1,7 KB (`home-leves-1.0.0.js`, `home-galerias-1.0.0.js`, `home-fr-1.0.0.js`, cada um no lugar do script antigo). Junto: rodapé com **destinos-atlas-1.0.7** (era 1.0.5): fotos dos 12 destinos novos pelo Worker.
4. Antes, no mesmo chat: capa da home direto do Worker (B20), faixa escondida wasreportagenshome tirada (C18).

## Medição (HTML transferido, comprimido; mesma página antes/depois)
| Página | Antes | Depois | Queda |
|---|---|---|---|
| Home | 80 KB | 65 KB | −19% |
| Destino (Aconcágua) | 32 KB | 20,8 KB | −35% |
| Perfil (Humboldt) | 28 KB | 15,5 KB | −45% |
| Reportagem (Inuit) | 40 KB | 31,1 KB | −22% |
| Destino EN (Raja Ampat) | 31 KB | 20,4 KB | −34% |
Filme: 6,1 KB; Radar: 9,7 KB (sem "antes" medido).

## Conferido
Espelho: 7 modelos + home pt/fr; claro e escuro (localStorage e botão, 3 estados); 0 erros de script, 0 respostas 404; SRI de todos os arquivos conferido no navegador; menu (itens Territórios e Heróis), links /en, fotos leves, mapa da capa, destinos com foto do Worker. Tema deixado no escuro.

## Desfazer
- Site: colar `site-head-antes.html` / `site-footer-antes.html` (set_site_freeform_code) e reaplicar os registros de `site-scripts-antes.json`; na home, `add_page_script` wasradarabas 1.0.0 e wasinuitcapa 1.0.0 (header).
- Modelos: `modelos/tpl_<modelo>_<head|footer>.html` (set_page_freeform_code). Ids das páginas-modelo em `modelos/novos.json` (chaves) e no relatório do chat 70.
- Home: `home/home-head-antes.html` / `home/home-footer-antes.html`.
- Publicar só o espelho 2×.

## Falta (Alberto, Designer)
- **Home:** Collection Lists "destinos-home" e "livros-pool" de 100 para 1 item (Limit items). Os scripts já montam tudo pelo Worker (destinos-atlas usa 1 cartão como molde; livros-home cria os cartões). Ganho estimado: ~180 KB de HTML bruto na home (de 271 KB).
- **Modelos (Code Embeds no Designer):** Destinos e Grandes exploradores ainda têm ~9 KB de estilos/scripts em Code Embeds (galeria ds-gal 3,4 KB; "Para ler" 2,7 KB; outros). Só pelo Designer; avaliar depois.
- Registrados inline hospedados no CDN do Webflow (wasidiomas, wasexphistmapas etc.): candidatos a ir para o Worker.
