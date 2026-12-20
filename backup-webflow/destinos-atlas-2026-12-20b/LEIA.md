# destinos-atlas 1.0.3 (20/12/2026, chat 59)

Pedido do Alberto (16h21): em Destinos de Aventura (home), "Sortear outros cinco" não carregava nenhuma foto.

Causa: os 151 destinos que vêm do Worker (a lista do Webflow para em 100) eram copiados do 1º item da lista como molde. Esse item hoje é `saxon-switzerland-national-park`, que está sem foto no CMS; o Webflow marca a `<img>` dele com `w-dyn-bind-empty` (display:none) e a classe ia junto para todas as cópias. Só as ~100 fotos do próprio Webflow apareciam.

Correção (`v1/home/destinos-atlas-1.0.3.js`): molde = item com foto; a cópia perde `w-dyn-bind-empty`; destino sem foto (high-fens, saxon-switzerland-national-park) aparece sem `<img>` e o palco não tenta carregar endereço vazio.

Desfazer: no rodapé da Home (`64deae254b5dc28b31804160`, footer) voltar o src para `destinos-atlas-1.0.2.js`. Rodapé antes/depois nesta pasta.

Pendente: pôr foto em `high-fens` e `saxon-switzerland-national-park` no CMS (estão sem imagem principal).

## 1.0.4 (20/12/2026 ~16h50, pedido do Alberto 16h34)
Textos dos destinos em no máximo 3 linhas com "…" e altura estável. O `-webkit-line-clamp` antigo (2 linhas) não funcionava no Chrome atual; o corte agora é por medida (`wasCorta`). Lista: resumo 3 linhas reservadas, nome 1 linha (2 no celular); destaque: nome 2 linhas, resumo 3, linha continente/categoria em 1. Altura mínima do item 163 px (127 no celular) para crédito de foto em 2 linhas (o crédito não é cortado). Conferido: computador 163 px em todos os sorteios, claro e escuro; celular 127 px (140 só quando o crédito tem 3 linhas). Rodapé: `rodape-home-depois-1.0.4.html` / `gravado-1.0.4.html`. Desfazer: src de volta para 1.0.3.
