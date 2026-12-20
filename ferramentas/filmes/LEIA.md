# Capas dos filmes da Filmoteca (20/12/2026, chat WAS Inicial 57, pedido do Alberto 13h45)

- **Gerador:** `capas.py` + `filmes.json` ([id, slug, arquivo do Commons]); workflow `.github/workflows/filmes-capas.yml` (manual; entrada `forca` = `slug=indice ...`). Baixa 6 quadros (miniaturas "seek" do Commons, 1280 px) em 12–75% do vídeo, corta tarjas pretas, escolhe o mais nítido e grava `v1/filmes/capas/<slug>-1280.webp` e `-480.webp` (Worker), candidatos em `v1/filmes/capas/cand/`, escolha e licença do Commons em `capas.json`.
- **Escolhas à mão:** no-paiz-das-amazonas = 3 (floresta; o quadro automático mostrava indígenas nus), the-great-white-silence = 4 (pinguins; o automático pegou um letreiro).
- **Licenças:** os 14 vídeos estão no Commons como domínio público (Chan Chan e Kon-Tiki: PDM da Biblioteca Nacional do Peru).
- **CMS:** `ferramentas/cms/fila/filmes-capas.json` (14 filmes × 4 línguas: capa pela URL do Worker, texto alternativo, crédito, procedência = ficha do Commons). Workflow CMS gravar: teste e gravar às ~14h15, 56 conferidos iguais. Backup em `backup-webflow/cms-gravar/filmes-capas-*.json.gz`.
- **Conferido no espelho:** og:image das páginas /films/... (PT, EN, FR) com a capa. A página do filme não mostra a capa (só o compartilhamento usa), então não há tráfego novo de visitantes.
- **Open Graph do modelo Filmes:** o Alberto ligou "Capa" no Designer (13h40). Perrengues, Descobertas, Radar e Expedições históricas: "Foto principal" (conferido no espelho).
- Desfazer: gravar o backup de volta com `gravar.py`.
