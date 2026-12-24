# Mapa mais rápido e ícones nítidos: diagnóstico pelo código da v98 (24/12/2026)
Ainda não medido no aparelho do Alberto. Hipóteses em ordem.

1. **Os dois problemas podem ter a mesma causa.** O "modo leve" liga sozinho quando metade dos quadros passa de 50 ms ao arrastar. Ele baixa a nitidez do mapa inteiro para 1,25 (`levMapa`, `visDesenhar`) e não volta mais até recarregar. Se o mapa engasga, os ícones ficam mal desenhados. Pedir ao Alberto para abrir o mapa com `?leve=0` e comparar.
2. Ícones são imagens prontas com escala fixa 2 (`PR=2`). Com o zoom do navegador acima de 100% numa tela Retina, a escala passa de 2 e eles perdem nitidez. Desenhar na escala real, com teto de 3.
3. Na visão mundial, cada quadro redesenha o fundo e todos os marcadores num canvas do tamanho da tela (até 2x). Em tela grande são muitos milhões de pixels. Medir e, durante o movimento, esticar a imagem pronta e só redesenhar ao parar, como já faz na pinça.
4. Linhas: a sombra das rotas (`line-blur`) e o halo pesam. Desligar durante o zoom.
5. `backdrop-filter: blur` sobre o mapa obriga a refazer o desfoque a cada quadro. Trocar por fundo opaco.
6. Se o modo leve ligar, voltar à nitidez cheia quando o mapa parar.

Método: medir antes e depois (tempo de quadro ao aproximar, 390 e 2560 de largura), mudar uma coisa por vez, versão nova (v100), v99 antes.
