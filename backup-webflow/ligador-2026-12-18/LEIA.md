# Ligador automático: Piccard e Spitsbergen (18/12/2026, chat WAS Inicial 22)

- 21h28 `v1/ajustes/ajustes-1.0.46.js` = 1.0.45 + correção no navegador dos links que o ligador (xclinks1 1.0.3, tabela #xc-var de /dados-lugares) cria:
  - /explorers/brian-jones (4 línguas): "Piccard" sozinho ia para /explorers/auguste-piccard; agora vai para /explorers/bertrand-piccard (o Piccard da volta ao mundo de 1999).
  - /explorers/andrew-irvine (4 línguas): "Spitsbergen" ia para /mundo-was/o-salto (expedição de caiaque da WAS a Svalbard, sem relação com 1923); agora é texto simples. Não há destino Svalbard no CMS. No perfil de Willem Barentsz o link para o-salto continua (lá o texto fala de Alexandre Socci em Svalbard).
- 21h35 carregador `wasrolagemmelhorar` 1.0.54 → **1.0.55** (só troca ajustes 1.0.45 por 1.0.46), aplicado no header do site; espelho publicado 21h35.
- Conferido 21h38: /en/explorers/brian-jones (2 links "Piccard" → bertrand-piccard) e /explorers/andrew-irvine (Spitsbergen 3 vezes, nenhum link).
- Pendente: levar a regra para a tabela #xc-var ou para o xclinks (o código do xclinks não foi lido neste chat).
- Desfazer: aplicar `wasrolagemmelhorar` 1.0.54 no site e publicar só o espelho.
