# Mapa único das travessias de Beto Pandiani (14/12/2026)

Pedido do Alberto às 10h52: no perfil de aventureiro (/aventureiros-e-exploradores/beto-pandiani), deixar só o mapa "As travessias no mapa", com todas as expedições, seletor por expedição, ficha com início, fim e paradas, e a Rota Polar completa (estrada de Seattle/Port Townsend a Tuktoyaktuk + barco até Arctic Bay, com Paulatuk, Kugluktuk, Cambridge Bay etc.).

- `v1/mini/mini-mapa-v69.js`, gerado por `ferramentas/mini/gerar_v69.py`: = v68, só muda a config "beto-pandiani" (os dois primeiros mapas ficam ocultos; o terceiro ganha chips por expedição, linha da estrada e paradas). Código igual ao da v68.
- Template Aventureiros (64deae254b5dc28b31804208), rodapé: v68 -> v69.

## Rodapé antes
```
<!-- 13/12 mini mapa v68: ficha fixa à direita, mapa na largura da coluna (desfazer: voltar para v65; backup-webflow/mini-mapa-v68-2026-12-13) -->
<!-- WAS mini mapa interativo dos mapas dos perfis de aventureiros (27/11; v58 05/12 = francês; v59b 05/12 = sem rótulo repetido; v60 05/12 = textos dos mapas em francês; v61 05/12 = ficha fechada no celular; v62 05/12 = um dedo move o mapa; v65 06/12 = sem faixas da calota no mapa plano; 07/12 mesmo v65 servido pela Cloudflare) -->
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/mini-mapa-v68.js" defer></script>
```
Desfazer: colar o rodapé de antes no template Aventureiros e publicar só o espelho.

## 14/12 11h45–12h05
- v70 (gerar_v70.py) = v69 + ao escolher uma expedição no seletor, a ficha abre nessa expedição. Template Aventureiros passou para v70 (desfazer: voltar o rodapé para v68).
- ajustes 1.0.12 (seletor com 3+ opções quebra em linhas sem partir nomes) e 1.0.13 (no celular, faixa única com rolagem lateral); loader wasrolagemmelhorar 1.0.18. Desfazer: loader 1.0.16.
- Conferido no espelho: 1440 px (Rota Polar com estrada desde Port Townsend/Seattle e paradas; ficha com início, fim e paradas) e 390 px.
- Pendente: paradas das expedições antigas (Entre Trópicos, Rota Boreal, Pacífico etc.) só com início e fim; escalas precisam de fonte.
