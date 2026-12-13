# Ajustes do site (v1/ajustes)
Arquivo para pequenas correções de CSS do site inteiro, carregado pelo script de site wasrolagemmelhorar (desde a 1.0.5). Evita reescrever o HEAD a cada ajuste. Nunca editar uma versão publicada: criar ajustes-1.0.x novo e um loader novo.

## ajustes-1.0.0 (13/12/2026, 20h30)
1. Mini mapa em tela cheia ocupa a altura toda (o limite 61.5vh e a proporção 2:1 do tema 1.1.19 valem só fora da tela cheia). Pedido do Alberto, 20h23.
2. Em tela cheia a ficha volta à largura original, clamp(280px,32%,380px); na página continua com 2/3. Pedido do Alberto, 20h25.
Conferido no espelho (Inuit, 1600 px): mapa com 842 de 950 px de altura (o resto é a legenda), ficha com 380 px em tela cheia e 254 px na página.
Desfazer: aplicar de novo o wasrolagemmelhorar 1.0.4 e publicar só o espelho.
