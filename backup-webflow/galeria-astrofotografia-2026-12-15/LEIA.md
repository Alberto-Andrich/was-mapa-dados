# Galeria "O céu que o olho não vê: astrofotografia" — 15/12/2026

## O que foi feito
1. CMS Galerias de Fotos: item `6b21af201de85af3181e8391` (slug `astrofotografia`), 4 línguas, tipo Foto, exibir = sim, grande-reportagem = /mundo-was/astrofotografia (com /en, /es, /fr nas outras línguas). Capa: Perseidas (thumb), Pilares da Criação (vertical), laser do ESO (1x1).
2. CMS Fotos: 24 itens `astrofotografia-01` a `-24` (IDs em `fotos-ids.json`), legenda, assunto, licença e nome nas 4 línguas; crédito e link da fonte (Wikimedia Commons). Dados de origem: `gal-astro.json` e `ferramentas/astrofoto/galeria.py`.
3. Página Astrofotografia (`6b217d8fbfa5a36009395d01`): seção `#galeria` antes de Fontes e créditos, botões Ver a galeria / Auroras / Mapa da aventura, 4 línguas.
4. Página Auroras (`6b215f3d78cd091d87000ce2`): seção `#leia-tambem` ("Para fotografar o céu") antes de Fontes e créditos, botões Astrofotografia / Galeria do céu noturno / Mapa da aventura, 4 línguas.
5. Publicado só no espelho (was-mirror.webflow.io).

## Verificação (amostra)
- /galerias/astrofotografia: 24 fotos carregam; contraste 0 problemas nos temas claro e escuro (após a página assentar).
- /conteudo/galerias-de-fotos: card "Astrofotografia" aparece em primeiro.
- /en/mundo-was/astrofotografia e /fr/mundo-was/auroras: links com o prefixo da língua; tema claro conferido por captura de tela.
- Obs.: o verificador acusa falsos positivos se rodar durante a transição de tema; repetir após 2–3 s.

## Como desfazer
- Galeria: no CMS, marcar `exibir` = não ou pôr o item em rascunho (não apagar). Fotos: pôr em rascunho.
- Seções nas páginas: no Designer, remover a seção `#galeria` (astrofotografia) e `#leia-tambem` (auroras). Publicar o espelho.
