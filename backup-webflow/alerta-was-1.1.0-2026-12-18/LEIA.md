# Alerta WAS 1.1.0 → 1.1.2 (18/12/2026, pedido do Alberto às 13h29)

## O que mudou na página /alerta-was (espelho)
1. **Ícone:** a montanha com bandeira (herdada da página de Recordes) virou o triângulo de atenção, no mesmo quadrado vermelho (1.1.1 troca o `src` da imagem por um SVG).
2. **Níveis:** a lista vem separada em Nível máximo, Nível médio e Nível mínimo. Cada nível tem uma faixa com as barrinhas, o título, a contagem e uma frase que explica o nível, nas 4 línguas. Entre um nível e outro há uma linha e espaço. Os filtros e a busca escondem o nível que ficar vazio e atualizam a contagem.
3. **Minimapas novos:** a pasta `v1/alerta/mapas2` (gerador `ferramentas/alerta/gerar_mapas2.py`) traz o país um pouco à esquerda e abaixo, e um quadro do continente no alto à direita com o país marcado. A Rússia fica sem quadro, porque o quadro cobriria o Extremo Oriente. As bandeiras passaram para o canto de baixo à direita.
4. **Fundo da seção (1.1.2):** com o tema claro escolhido no botão, a seção da lista ficava com fundo preto e o título escuro. Agora ela tem fundo próprio: claro #e9e4d8, escuro #0d1117.
5. O workflow `alerta-base.yml` também gera `mapas2`.

## Versões e arquivos
- `v1/alerta/alerta-was-1.1.0.js`, `-1.1.1.js`, `-1.1.2.js` (a 1.1.0 punha o triângulo grande fora do quadrado; a 1.1.1 corrigiu).
- Rodapé da página (6b247dc9699b26eac907a3bb): antes em `rodape-pagina-antes.html`; agora chama a 1.1.2.
- A Home e as páginas de destino continuam com o script registrado no site (alertawas7, 1.0.7), com os minimapas antigos (pasta `mapas`). Passar a Home para a 1.1.x é um passo à parte.

## Como desfazer
No rodapé da página Alerta WAS, voltar o `src` para `alerta-was-1.0.9.js` (o conteúdo antigo está em `rodape-pagina-antes.html`) e publicar o espelho. As pastas `mapas` e `mapas2` podem ficar.

## Minimapa da Rússia (18/12/2026, 16h00, Brasília)
Pedido do Alberto às 15h59: no card da Rússia o país saía pequeno e espremido no alto, com a África e o mar vazio à direita (a Rússia cruza 180° e a Chukotka ia para o outro lado do mapa), e não havia o quadro do continente.
- `ferramentas/alerta/gerar_mapas2.py`: só para `ru`, as partes a oeste de -100° somam 360° (no país, nos vizinhos e no quadro); todas as ilhas contam no enquadramento; margem de 4% em vez de 85%; o país encostado no alto, sobrando uma faixa embaixo (Mongólia e China; a Índia e a África saem). Quadro da Eurásia (-12° a 192°, 0° a 82°), 56 de largura, embaixo no centro, sobre a Mongólia e a China, para não cobrir o país nem a bandeira.
- Só `v1/alerta/mapas2/ru.svg` mudou (os outros 236 saíram iguais). Conferido pintando o SVG com rsvg-convert.
- Desfazer: `git revert` do commit "Alerta: minimapa da Rússia grande".
