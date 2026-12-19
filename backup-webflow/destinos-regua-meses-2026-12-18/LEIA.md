# Destinos: régua de meses de "Quando ir" alinhada à coluna (18/12/2026, chat WAS Inicial 22)

- Antes: a classe `.ds-months` (régua de 12 meses de "Quando ir") tinha `max-width: 1100px`; a coluna de leitura (`.dw-p`) tem 820 px, então a régua saía 140 px para cada lado (medido em /destinations/lake-baikal).
- A linha do tempo de "História" (`.dw-tl`) já tem 820 px, igual à coluna: nada a mudar.
- 21h40 estilo `.ds-months` no Webflow: `max-width` 1100px → **820px** (o resto igual: grid de 12 colunas, gap 6px, margin 24px auto 12px). Vale para todas as páginas de destino. Espelho publicado 21h41.
- Conferido 21h44 em /destinations/salar-de-uyuni: régua 842..1662, igual à coluna; escuro e claro escolhido no botão (tema devolvido ao escuro).
- Desfazer: no Webflow, estilo `.ds-months` com `max-width: 1100px`, e publicar só o espelho.
