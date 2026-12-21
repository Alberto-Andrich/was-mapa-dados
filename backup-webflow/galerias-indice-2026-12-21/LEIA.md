# Galerias de Fotos: capas pelo Worker (21/12/2026, chat 70)

Antes, o código da página (id 64deae254b5dc28b31804266, /conteudo/galerias-de-fotos) estava vazio no cabeçalho e no rodapé, e não havia scripts de página.
Cada visita baixava do Webflow as 30 capas grandes, cerca de 7 MB.

Depois: o cabeçalho tem só a linha de `v1/site/galerias-indice-cedo-1.0.0.js`, e as capas vêm de `v1/leves` em 480 ou 960 px.

Desfazer: apagar o cabeçalho da página e publicar só o espelho.
