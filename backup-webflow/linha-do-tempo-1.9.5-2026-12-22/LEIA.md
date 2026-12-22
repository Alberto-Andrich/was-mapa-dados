# Linha do tempo 1.9.5 (22/12/2026, pedido do Alberto às 5h13)
Problema: o link do Plantão (/#lt-n717) parava acima da linha do tempo (na Galeria). Causas: folga fixa de 150 px e uma única rolagem aos 300 ms, antes de as seções de cima da home terminarem de carregar.
Correção: `alinhaTopo` realinha a seção logo abaixo do menu fixo até a página assentar (máx. 15 s) ou até a pessoa tocar, rolar ou teclar. Também funciona para quem já está na home (hashchange).
Webflow: embed da home (página 64deae254b5dc28b31804160, elemento 5dc554ad-87d5-9c37-ce6e-cb8e1a700152), F = 1.9.5; reserva do jsDelivr continua no 1.9.4 (@5308ecb).
Desfazer: colar o embed-home-antes-1.9.4.html e publicar só o espelho.
