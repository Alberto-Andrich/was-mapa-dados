# Mini mapa v68 (13/12/2026, 15h20)

Pedido do Alberto às 15h02, com prioridade absoluta.

## O que mudou
- O mapa ocupa a largura da coluna de conteúdo, a mesma da faixa "Roteiros sugeridos" (.dw-cards). Antes eram 1100 px no máximo.
- O mapa só vai de borda a borda no celular (≤ 600 px). Antes isso acontecia até 1440 px.
- A ficha fica sempre aberta e fixa à direita, ocupando a altura toda do mapa e encostada em cima, embaixo e à direita.
- A ficha não tem mais o x e não fecha: clicar fora ou apertar Esc não fecha.
- O mapa abre com a ficha principal ("Esta página"). Se a página não tiver uma ficha principal, abre a primeira.
- O botão de tela cheia saiu do canto do mapa e foi para o canto de cima à direita da ficha, onde ficava o x.
- Quando o mapa tem menos de 640 px de largura, a ficha vai para baixo do mapa, na largura toda, ainda sem fechar.
- Na ficha estreita (≤ 350 px), os botões Anterior e Próximo ficam só com a seta.

## Arquivos
- `v1/mini/mini-mapa-v68.js`: gerado por `ferramentas/mini/gerar_v68.py` a partir da v66. A v66 tem os dados da v65 com as correções da Igor Bely, e o código é igual ao da v65.
- `v1/mini/mini-mapa-v67.js`: primeira versão. Não foi usada em nenhuma página e foi substituída pela v68.

## Páginas trocadas
São 11, e todas carregavam a v65, menos uma, que carregava a v55.
- Templates: Destinos, Grandes exploradores, Expedições históricas e Aventureiros.
- Páginas estáticas:
  - Rotas e caminhos (6b0999d3)
  - Castelos (6b0a1cca)
  - Joias vivas da Costa Rica (6b0ad216), que carregava a v55
  - 6b0999d8, 6b09554a, 6b08b0ee e 6b089d97

O código anterior do rodapé de cada uma está em `footers-antes.json`.

## Como desfazer
1. Para cada página, cole de volta no rodapé o conteúdo dela em `footers-antes.json`.
2. Publique só o espelho.

## Publicação
- 13/12, 15h45: publicado só no espelho, tarefa 04b3b355. Domínio oficial não publicado.
- Conferido no espelho:
  - Bwindi em PT, a 1440, 1024 e 390 px
  - Tikal em ES, a 1440 px, no tema claro
  - Joias vivas da Costa Rica, que estava na v55, no tema escuro
  - Rotas e caminhos, que tem painel próprio ao lado do mapa

## 13/12 17h20: ficha 2/3 e altura 75% (pedido do Alberto 17h17)
- Feito no tema 1.1.19 (v1/tema/tema-1.1.19.js), que vale para todos os mini mapas: ficha lateral clamp(200px,21.5%,254px) (antes clamp(280px,32%,380px)); mapa 2/1 (antes 3/2), max-height 61.5vh (antes 82vh), min-height 225px (antes 300px). Celular (.estreito) sem mudança.
- Motivo de ir no tema: o site já tem 15 scripts registrados (limite do Webflow); o script registrado "was_mini_mapa_ficha_e_altura" ficou sem uso.
- Como desfazer: no HEAD do site, trocar tema-1.1.19.js por tema-1.1.18.js e publicar só o espelho.

## Inuit (13/12, 20h08)
A reportagem Inuit (página 6b0795e60a3b807f6c93d7e3) usava o script registrado wasminimapa 65.1.0 (não estava no rodízio das 11 páginas). Registrada a versão 68.0.0 do wasminimapa (hospedada, mini-mapa-v68.js, SRI sha384-wywS28j2...) e aplicada nessa página. Publicado só no espelho. Desfazer: add_page_script wasminimapa 65.1.0 na página e publicar só o espelho. Outras reportagens com o script registrado 65.1.0 ainda não foram verificadas.

## Reportagens com script registrado wasminimapa antigo (13/12, 20h48)
Varredura do espelho (sitemap, páginas PT): 11 páginas ainda carregavam wasminimapa 65.0.0/65.1.0/66.0.0 por script de página: socotra (6b0758ef), territorios-de-aventura (6b079163, 65.0.0), yellowstone (6b078f9b), rota-polar (6b08111f), mundo-por-terra (6b079f60, 66.0.0), brejoes-connection (6b08132c), northeast-greenland (6b0862d8), pantanal (6b089005), northwest-passage (6b08a0f2), incendios-do-pantanal-2020 (6b08a285), o-salto (6b0867da). Todas passaram para wasminimapa 68.0.0 (add_page_script). Publicado só no espelho.
As páginas de parques nacionais em /mundo-was/parque-nacional-* têm figura de mapa sem script de mini mapa (mapa estático), fora desta troca.
Desfazer: add_page_script wasminimapa com a versão antiga (65.1.0; territorios 65.0.0; mundo-por-terra 66.0.0) em cada página e publicar só o espelho.
Obs.: a varredura de 1481 páginas fez o Cloudflare do webflow.io bloquear temporariamente o navegador (erro 1015). Próximas varreduras: mais lentas.
