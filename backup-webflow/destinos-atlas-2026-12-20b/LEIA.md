# destinos-atlas 1.0.3 (20/12/2026, chat 59)

Pedido do Alberto (16h21): em Destinos de Aventura (home), "Sortear outros cinco" não carregava nenhuma foto.

Causa: os 151 destinos que vêm do Worker (a lista do Webflow para em 100) eram copiados do 1º item da lista como molde. Esse item hoje é `saxon-switzerland-national-park`, que está sem foto no CMS; o Webflow marca a `<img>` dele com `w-dyn-bind-empty` (display:none) e a classe ia junto para todas as cópias. Só as ~100 fotos do próprio Webflow apareciam.

Correção (`v1/home/destinos-atlas-1.0.3.js`): molde = item com foto; a cópia perde `w-dyn-bind-empty`; destino sem foto (high-fens, saxon-switzerland-national-park) aparece sem `<img>` e o palco não tenta carregar endereço vazio.

Desfazer: no rodapé da Home (`64deae254b5dc28b31804160`, footer) voltar o src para `destinos-atlas-1.0.2.js`. Rodapé antes/depois nesta pasta.

Pendente: pôr foto em `high-fens` e `saxon-switzerland-national-park` no CMS (estão sem imagem principal).
