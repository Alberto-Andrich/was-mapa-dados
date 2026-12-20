# Plantão WAS (20/12/2026, 20h11–20h58, chat "WAS Inicial 61"; pedido do Alberto 20h06)
- Página **/news-now** (id `6b2863c78efc6ecc106fde90`), duplicada da Alerta (`6b247dc9699b26eac907a3bb`) com create_page + duplicateOf. **Fora do menu.** Títulos: Plantão WAS / WAS Newswire / Plantão WAS / Fil WAS; SEO e OG nas 4 línguas.
- Textos fixos trocados pela API: H1 `029b97b6-9ae0-93fe-d849-21645a9b14f9`, abertura `f69bc8ee-e7c3-6134-c730-db563fa65c7b`, nota `f69bc8ee-e7c3-6134-c730-db563fa65c8a` (PT por set_text; EN/ES/FR por update_static_content). Ícone do cabeçalho: o herdado (bandeira na montanha).
- Rodapé da página: `v1/plantao/plantao-1.0.2.js` (1.0.0 e 1.0.1 ficaram sem uso). Sem scripts registrados.
- Dados: `v1/plantao/notas.json` (17 notas, 20/12, resumos originais nas 4 línguas; gerado por `ferramentas/plantao/curadoria-2026-12-20.py`). Imagens livres em `v1/plantao/img/` (NASA domínio público; ESA/Hubble CC BY 4.0).
- Coleta: `.github/workflows/plantao.yml` (a cada 2 h) → `ferramentas/plantao/candidatos.json`. Feeds que falharam na 1ª rodada: Gripped e GearJunkie (sem resposta), ESA e InDEPTH e Scuba Diving vieram com 0 itens no prazo de 10 dias; ScienceDaily Environment e NASA Science corrigidos pelo conserta() (conferir na próxima rodada).
- Projeto completo (esquema CMS, layout, Make/n8n, system prompt): `ferramentas/plantao/PROJETO-PLANTAO.md`.
- Conferido: espelho 20h58, PT escuro (barra de filtros fica abaixo do menu fixo de 70 px) e EN claro; celular testado localmente (Playwright, 390 px) nos 2 temas.
- Nova rodada de notas: ler candidatos.json, escrever `curadoria-AAAA-MM-DD.py` (mesmo formato; resumos só com fatos do feed) e dar push (o workflow baixa as imagens livres).
- Desfazer: pôr a página em rascunho (draft) ou apagar a linha do rodapé; apagar o workflow plantao.yml.
