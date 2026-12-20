# Radar WAS: rotina semanal de 20/12/2026 (domingo, tarefa agendada recriada às 17h)

## O que mudou
- `v1/radar/radar-dados.json` (versao 2026-12-20):
  - `super-el-nino-2026`: resumo novo nas 3 línguas e `atu` 2026-12-19. Fato: em 18/12, enchentes mataram 11 em Manabí (Equador; 74 mortes por chuva desde fim de agosto; emergência nacional de 90 dias); rio Paraguai a 7,5 m em Assunção, 32.830 famílias fora de casa. Fonte: HNGN, 19/12/2026, https://hngn.com/articles/274177/20261219/floods-landslides-kill-least-32-ecuador-peru.htm . s/i/r mantidos (neg, 3, sem).
  - Ritmo `sem` → `men` (sem fato novo há 2–3 semanas): `bird-flu-subantarctic-wildlife`, `travel-safely-in-tense-times`, `antarctic-expedition-season-2026-27`.
  - Os outros 9 assuntos: nada novo e relevante entre 13 e 20/12 (o achado mais perto: 2 corpos na trilha do Mera Peak, 13/12, Rising Nepal; não muda o assunto do Langtang).
- `v1/radar/radar-fr.json`: resumo FR do El Niño (mesma chave 0dbed114, título não mudou); `base` 2026-12-20.
- `v1/radar/radar-propostas-2026-12-20.json`: 3 propostas novas (precisam do OK do Alberto e de foto): dias grátis nos parques dos EUA (neg), seca de neve nos EUA (neg), Refúgio da Onça-Pintada no Pantanal (pos).
- CMS (item `6b09896d46bc592a9d3549ce`, 4 línguas): parágrafo "Atualização de 19 de dezembro", carimbo "Atualizado em 19 de dezembro de 2026", fonte HNGN na lista de fontes e `atualizado-em` 2026-12-19, gravados pelo workflow "CMS gravar" com `ferramentas/cms/fila/radar-2026-12-20-el-nino.json`. Espelho publicado (só was-mirror.webflow.io).
- "Última semana" na Home: 1 assunto (El Niño).

## Como desfazer
- JSON: `git revert` deste commit (o Worker republica em 2–5 min).
- CMS: o estado anterior das 4 línguas está em `super-el-nino-2026-antes.json` (aqui) e no backup do workflow em `backup-webflow/cms-gravar/radar-2026-12-20-el-nino-*.json.gz`. Grave o `corpo` e o `atualizado-em` (2026-12-04T12:00:00.000Z) de volta e publique só o espelho (`publish_site` com `customDomains: []`, `publishToWebflowSubdomain: true`).

## Observações para não perder (pedido do Alberto, 20/12/2026 à noite)
Sessão: tarefa agendada "Radar WAS semanal" (rodada extra de 20/12, 17h), https://claude.ai/code/session_01CrTZQfWroLCrwEbHCqfe95 . NÃO é o chat "WAS Inicial 59".
1. Fora do combinado: a ordem de mexer só em `v1/radar/` e `backup-webflow/radar-rotina-*` chegou depois do push. Ficaram fora dessas pastas a fila `ferramentas/cms/fila/radar-2026-12-20-el-nino.json` e o backup automático do workflow em `backup-webflow/cms-gravar/`. Não foram apagados (o backup serve para desfazer). Decisão de apagar: do Alberto.
2. Não deu para conferir a Home do espelho nem a página do El Niño desta sessão (rede bloqueia was-mirror.webflow.io e o Worker pelo terminal; o WebFetch é barrado pelo robots do espelho). O Worker respondeu versao 2026-12-20 e o workflow conferiu o CMS "igual" nas 4 línguas. Falta olhar a aba "Última semana" no navegador.
3. Equilíbrio: antes das propostas, 6 em alta, 6 em baixa e 1 neutro. Com os 5 novos aprovados: 9 em alta e 8 em baixa.
4. Aprovados pelo Alberto em 20/12 (no chat desta rotina): os 5 assuntos novos — dias grátis nos parques dos EUA, seca de neve nos EUA, Refúgio da Onça-Pintada (propostas de 20/12) e Lago Manly e Wiinipaakw (propostas de 12/12).

## Os 5 assuntos aprovados: onde parou (20/12/2026, noite)
- Rascunho completo, 4 línguas, com campos do CMS: `novos-itens-rascunho.json` (aqui). Faltam só as fotos: marcadores `{{IMG}}`, `{{LEGENDA}}` e `{{CREDITO}}` (Manly e Wiinipaakw usam `{{IMG}}` e já têm legenda e crédito).
- Bloqueio: esta sessão não abre o Wikimedia Commons, e o modo automático barrou baixar os dados de licença pelo workflow "Baixar arquivos" do GitHub. Sem licença conferida, nada foi criado no CMS e nada entrou em `radar-dados.json`.
- `foto-principal` fica vazio de propósito (nada novo no CDN do Webflow); a foto vai no corpo e no `img` do JSON, pelo Worker.
- Próximos passos com as fotos: pôr as imagens no Worker → criar os itens no CMS (PT e depois EN/ES/FR com o mesmo id) → publicar só o espelho → mover as 5 propostas para `ativos` e pôr o FR em `radar-fr.json`.
