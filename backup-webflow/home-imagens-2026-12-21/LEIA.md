# Home: imagens pelo Worker (21/12/2026, chat 70)

Pedido do Alberto: economia de tráfego do Webflow. Antes, cada visita à Home baixava cerca de 2,4 MB de fotos do CDN do Webflow: as 6 galerias (baixadas duas vezes, a original e depois a cópia leve), a capa sorteada e o mosaico.

## O que mudou
- Cabeçalho da Home: no topo, `v1/site/home-cedo-1.0.0.js`. Ele põe a classe `was-gal-bloq` e troca toda `<img>` do CDN pela cópia WebP do Worker (`v1/leves`). Se a cópia faltar, a imagem volta sozinha à original.
- `home-head-1.0.0.css` → `home-head-1.0.1.css` (bloqueia o fundo original das galerias).
- Rodapé: `home-galerias-1.0.0.js` → `1.0.1` (fundo das galerias só pela cópia leve, com !important).
- Cópias leves novas: 14 capas e galerias, mais 134 fotos do mosaico (`ferramentas/fotos-leves/galerias-lista.txt`).

## Desfazer
Colar de volta `home-head-antes.html` e `home-footer-antes.html` (desta pasta) no código da página Home e publicar o espelho.

## 21/12 21h35
- Rodapé da Home: home-galerias 1.0.1 → 1.0.2. O 1.0.1 cortava endereços com parênteses, como "(450x750px)", e essas fotos voltavam ao Webflow.
- Novas cópias leves: a foto do Denali em 480 px e 3 capas de galerias.
- Teste: Home carregada 3 vezes no espelho, 0 fotos do Webflow (fora os logos e ícones).
- Desfazer: voltar o rodapé para 1.0.1 (o texto está em home-imagens-2026-12-21).
