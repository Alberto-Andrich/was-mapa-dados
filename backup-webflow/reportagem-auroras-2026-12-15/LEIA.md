# Grande reportagem "Auroras boreal e austral" — 15/12/2026

Página Webflow 6b215f3d78cd091d87000ce2, /mundo-was/auroras (criada duplicando a de continentes). Publicada só no espelho was-mirror.webflow.io.

- Corpo: 15 seções dw-* (texto PT em `ferramentas/aurora/pt.html`, cópia aqui em `pt.html`).
- Infográficos e fotos: `v1/aurora/aurora-1.0.1.js` (Worker), carregado no rodapé da página. 1.0.0 fica como está.
- Traduções EN/ES/FR: `ferramentas/aurora/tr_en.py`, `tr_es.py`, `tr_fr.py` + `monta_traducao.py` (update_static_content). SEO nas 4 línguas.
- Fotos leves: v1/leves-h (Commons, licença livre, crédito em cada legenda).
- Ainda NÃO está no menu nem nas listas de reportagens (aguarda revisão do Alberto).

## Como desfazer
1. Tirar do ar: update_page_settings draft=true na página 6b215f3d78cd091d87000ce2 e publicar o espelho.
2. Voltar o mapa antigo: no rodapé da página, trocar aurora-1.0.1.js por aurora-1.0.0.js.
3. Traduções: reenviar os nós antigos não é possível (não havia texto próprio — era cópia de continentes); para desfazer, apagar a página no Designer (só com ordem do Alberto).
