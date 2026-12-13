# Backup antes do tema claro (13/12/2026)

Copia do que estava no Webflow (site 5c8fb586e1e6032286bcf1ef) antes de ligar o tema claro.
Nada aqui foi alterado pelo assistente: so leitura. Quem liga o tema e o coordenador, pondo UMA linha no HEAD do site.

## Como desfazer
Tirar a linha do tema do custom code do site (Site settings > Custom code > Head code):

    <script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/tema/tema-1.0.0.js"></script>

e publicar. Mais nada muda: o tema nao mexe em classes, variaveis nem CMS do Webflow.
(O pedido original dizia "rodape"; a linha foi pensada para o HEAD, para nao piscar. Se tiver sido posta no rodape, tirar de la.)
Quem tiver escolhido um tema fica com a chave `wasTema` no localStorage; sem o script ela nao faz nada.

## Arquivos
- `site-head.html` / `site-footer.html`: custom code livre do site (head 18 015 car., footer 46 569 car.) em 13/12/2026 ~12h.
- `site-scripts.json`: scripts registrados aplicados ao site (15).
- `paginas-custom-code.md`: custom code das paginas-modelo inspecionadas (nao e alterado pelo tema).
- `estilos-cores.md`: inventario das cores fixas das classes dw-/ds-/eq- e das variaveis.
