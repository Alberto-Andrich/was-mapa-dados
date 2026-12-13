# Rodízio da home com todos os destinos (13/12, pedido do Alberto 17h44/18h02)

- Worker: nova rota `/v1/cms/destinos-home-1.json?l=pt|en|es|fr` com todos os destinos publicados (slug, nome, continente, categorias, resumo, foto), cache de 10 min. Código anterior: `worker-index-antes.js`.
- Home, rodapé: o bloco inline `was-destinos-atlas-js` foi trocado por `<script src=".../v1/home/destinos-atlas-1.0.0.js">`. O arquivo é o mesmo código, que antes de montar a faixa acrescenta os destinos que a lista do Webflow (limite 100) não trouxe. Se o Worker falhar ou demorar mais de 2,5 s, monta como antes.
- Bloco antigo: `atlas-inline-antes.html`.

## Como desfazer
1. No rodapé da Home, substituir a linha do `destinos-atlas-1.0.0.js` pelo conteúdo de `atlas-inline-antes.html`; publicar só o espelho.
2. (Opcional) Worker: voltar `worker/index.js` para `worker-index-antes.js`.
