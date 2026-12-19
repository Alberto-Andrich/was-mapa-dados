# Home: perrengue de Xuanzang com os dois rostos (rodízio 2.2.6), 19/12/2026 (chat WAS Inicial 32)

Pedido do Alberto às 09h39 (print da faixa Perrengues da Aventura): na foto de "A água que ficou no deserto" (/mishaps/xuanzang-gobi-water) o rosto do monge não aparecia.

- Causa: a faixa (serie-home 1.0.0, prefixo .pgh) põe toda foto num quadro 16:10 com object-position 50% 60%; o retrato do MET é vertical (1600 × 2593), então aparecia o corpo e cortava a cabeça do monge.
- Correção: `v1/home/rodizio-capas-2.2.6.js` (= 2.2.5 + 1 regra): `.pgh-fig img[src*="Portrait_of_Xuanzang"]{object-position:50% 30%!important}`. Testado no lugar em 24%, 33% e 30%; 30% mostra a cabeça inteira do monge e o rosto do ajudante. O quadro é sempre 16:10, então vale também no celular.
- Por que no rodízio e não no serie-home: o rodízio é carregado pelo rodapé livre (troca barata, sem hash SRI); o serie-home é script registrado. Se um dia o serie-home ganhar versão nova, levar a regra para lá (enquadramento por item).
- Rodapé da Home: src 2.2.5 → 2.2.6 + comentário (antes/depois aqui). Conferido depois de publicar (~09h44): 50% 30% aplicado; textos da faixa sem contraste abaixo de 4,5 nos temas escuro e claro. Tema voltou ao escuro.
- Desfazer: src do rodapé da Home para rodizio-capas-2.2.5.js e publicar.
