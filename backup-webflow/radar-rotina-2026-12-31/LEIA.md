# Radar WAS: rotina semanal de 31/12/2026 (tarefa agendada)

## O que mudou
- `v1/radar/radar-dados.json` (versao 2026-12-31):
  - `super-el-nino-2026`: resumo novo nas 3 línguas, `atu` 2026-12-29. Fato: rio Paraguai passou em Assunção o recorde de 9,01 m (1983); Peru (Puno) 73 mortos e 60 desaparecidos; Equador, 18 mortos em Esmeraldas; Bolívia, 13 mortos pelo calor de até 42 °C em Tarija; OMM: 80% de chance de durar até maio. Fonte: O Povo e AFP, 29/12/2026, https://www.opovo.com.br/noticias/mundo/2026/12/29/impacto-do-fenomeno-el-nino-no-mundo-nesta-semana.html . s/i/r mantidos (neg, 3, sem).
  - `travel-safely-in-tense-times`: resumo novo, `atu` 2026-12-28, ritmo men → sem. Fato: ataques dos EUA a Havana em 28/12; FAA fechou o céu de Cuba às companhias americanas, quase 80% dos voos de Havana cancelados, voos para Jamaica e México desviados; UE recomenda evitar o espaço aéreo cubano até 4/1. Fonte: AP via PBS NewsHour, 28/12/2026, https://www.pbs.org/newshour/world/flight-disruptions-ripple-across-americas-after-u-s-attack-on-cuba . O CMS já tinha o parágrafo de Cuba (gravado em 29/12 por outra sessão); só o JSON mudou.
  - `portugal-rei-dom-carlos-marine-reserve`: resumo novo, `atu` 2026-12-29. Fato: o presidente António José Seguro promulgou o decreto da reserva em 29/12; ambientalistas e o CNADS seguem criticando as regras de pesca. Fonte: Observador e Lusa, 29/12/2026, https://observador.pt/2026/12/29/presidente-da-republica-promulga-diploma-que-cria-reserva-marinha-rei-dom-carlos/ . Tirei do resumo a data "11 de novembro" (o Observador diz 12/11 para o Conselho de Ministros; o CMS cita o comunicado de 11/11).
  - Os outros 12 assuntos: nada novo e relevante entre 24 e 31/12.
- `v1/radar/radar-fr.json`: resumos FR dos 3 assuntos (mesmas chaves 0dbed114, 299d42b1, 7eed7a3d: títulos não mudaram); `base` 2026-12-31.
- `v1/radar/radar-propostas-2026-12-31.json`: 2 propostas (precisam do OK do Alberto e de foto): tempestade de Ano-Novo fecha Yosemite e esvazia o Vale da Morte (neg) e plano da Indonésia de área marinha de 12,4 milhões de ha ao sul de Java e Bali (pos).
- CMS: fila `ferramentas/cms/fila/radar-2026-12-31.json` (workflow "CMS gravar"): parágrafo "Atualização de 29 de dezembro", carimbo e fonte nas 4 línguas de `super-el-nino-2026` (item 6b09896d46bc592a9d3549ce) e de `portugal-rei-dom-carlos-marine-reserve` (item 6b3170c1e7c2f941f5f51d69); `atualizado-em` 2026-12-29. Publicar só o espelho.
- "Última semana": 14 de 15 assuntos hoje (só os corais, 17/12, ficam fora). Os 11 com `atu` 25/12 saem da aba em 02/01/2027; ficam El Niño, viagem e Portugal até 04–05/01.

## Como desfazer
- JSON: `git revert` do commit desta rotina (o Worker republica em 2–5 min).
- CMS: o estado anterior das 4 línguas está em `super-el-nino-2026-antes.json` e `portugal-rei-dom-carlos-marine-reserve-antes.json` (aqui) e no backup do workflow em `backup-webflow/cms-gravar/`. Grave de volta o `corpo` e o `atualizado-em` (El Niño 2026-12-23T12:00:00.000Z; Portugal 2026-12-27T12:00:00.000Z) e publique só o espelho (`publish_site` com `customDomains: []`, `publishToWebflowSubdomain: true`).

## Depois da rotina: data e hora na Home (31/12/2026, pedido do Alberto)
- Novo `v1/radar/radar-home-1.0.15.js` (base 1.0.14): abaixo da legenda do bloco do Radar aparece "Atualizado em 31 de dezembro de 2026, às 19h22 (horário de Brasília)" nas 4 línguas. Lê o campo novo `hora` de `radar-dados.json` (hora de Brasília, como foi escrita); sem `hora`, mostra só a data de `versao`. Não aparece na Memória.
- `radar-dados.json` ganhou `hora` = 2026-12-31T19:22:00-03:00 (hora do push da rotina).
- Script registrado wasradarhome9 passa para 1.0.15 na Home e no Radar; publicado só no espelho.
- Desfazer: aplicar de novo a versão 1.0.14 do wasradarhome9 nas duas páginas e publicar só o espelho; o campo `hora` pode ficar (a 1.0.14 o ignora).
