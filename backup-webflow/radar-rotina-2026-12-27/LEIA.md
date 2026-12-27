# Radar WAS: rotina semanal de 27/12/2026 (domingo, 7h38, tarefa agendada)

## O que mudou
- `v1/radar/radar-dados.json` (versao 2026-12-27):
  - `super-el-nino-2026`: resumo novo nas 3 línguas e `atu` 2026-12-23. Fato: em 23/12 o Paraguai decretou catástrofe climática nacional por 120 dias (mais de 200 mil pessoas fora de casa ou sob risco de evacuação, cerca de 70 mil em Assunção, ao menos 25 mortes); no Peru, deslizamento em Puno na noite de 21/12 (ao menos 54 mortos, 60 desaparecidos); na Bolívia, 34 mineiros presos numa mina ao norte de La Paz. Fonte: Al Jazeera e Reuters, 23/12/2026, https://www.aljazeera.com/news/2026/12/23/record-el-nino-unleashes-deadly-south-american-floods-ahead-of-holidays . s/i/r mantidos (neg, 3, sem).
  - Os outros 12 assuntos: nada novo e relevante entre 20 e 27/12 que já não esteja na página. `travel-safely-in-tense-times`: o alerta dos EUA de 22/12 (Doha, ataques do Irã no Bahrein e no Kuwait, houthis na Arábia Saudita) já entrou no CMS na revisão de 25/12; JSON não mexido.
- `v1/radar/radar-fr.json`: resumo FR do El Niño (mesma chave 0dbed114, título não mudou); `base` 2026-12-27.
- `v1/radar/radar-propostas-2026-12-27.json`: 2 propostas novas (1 em baixa, 1 em alta; precisam do OK do Alberto e de foto): previsão de branqueamento de corais até maio de 2027 (Carbon Brief, 16/12/2026) e reserva marinha Rei Dom Carlos, em Portugal (DeeperBlue, 07/12/2026).
- CMS (item `6b09896d46bc592a9d3549ce`, 4 línguas): parágrafo "Atualização de 23 de dezembro", carimbo "Atualizado em 23 de dezembro de 2026", fonte Al Jazeera na lista de fontes e `atualizado-em` 2026-12-23, pela fila `ferramentas/cms/fila/radar-2026-12-27-el-nino.json` (workflow "CMS gravar", trocas antes/depois). Publicar só o espelho.
- "Última semana" na Home: 13 de 13 assuntos (12 com `atu` 25/12 da releitura de 25/12, mais o El Niño em 23/12). Os de 25/12 saem da aba em 02/01/2027.

## Como desfazer
- JSON: `git revert` do commit desta rotina (o Worker republica em 2–5 min).
- CMS: o estado anterior das 4 línguas está em `super-el-nino-2026-antes.json` (aqui) e no backup do workflow em `backup-webflow/cms-gravar/radar-2026-12-27-el-nino-*.json.gz`. Grave de volta o `corpo` e o `atualizado-em` (2026-12-19T12:00:00.000Z) e publique só o espelho (`publish_site` com `customDomains: []`, `publishToWebflowSubdomain: true`).
