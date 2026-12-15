# Grande reportagem "Astrofotografia" — 15/12/2026

Página Webflow 6b217d8fbfa5a36009395d01, /mundo-was/astrofotografia (duplicada da página Auroras; seções da Auroras removidas da CÓPIA e trocadas por 14 seções novas). Publicada só no espelho was-mirror.webflow.io.

- Texto PT: ferramentas/astrofoto/partes.py (gera /tmp/af-parts.json e pt.html; cópia aqui). Apuração: ferramentas/astrofoto/apuracao.md.
- Infográficos, calculadora (regra dos 500 e NPF) e fotos: v1/astrofoto/astrofoto-1.0.1.js (1.0.0 fica como está). Rodapé da página carrega 1.0.1.
- Cabeçalho: CSS da abertura (ESO/S. Brunier, CC BY 4.0) e JSON-LD no código de head da página.
- Traduções EN/ES/FR enviadas por update_static_content; SEO e título nas 4 línguas.
- Fotos leves (v1/leves-h): ESO Milky Way, Draper Lua 1840, Draper Órion 1882, Hubble Órion 2006, Milky Way Arch (Bruno Gilli/ESO), rastros sobre o 3,6 m do ESO (A. Santerne).
- Datas com mais de um critério apresentadas com as opções: data da foto da Lua de Draper (23 ou 26/3/1840); temporada da Via Láctea no hemisfério sul (fev. ou mar. a out.; auge abr.–jul. ou jun.–ago.).
- Verificação de contraste nos dois temas (v1/verificador): 0 problemas em PT, EN e FR.
- NÃO está no menu nem nas listas de reportagens: aguarda revisão do Alberto.

## Como desfazer
1. Tirar do ar: update_page_settings draft=true na página 6b217d8fbfa5a36009395d01 e publicar só o espelho.
2. Voltar o script: no rodapé da página, astrofoto-1.0.1.js -> astrofoto-1.0.0.js.
