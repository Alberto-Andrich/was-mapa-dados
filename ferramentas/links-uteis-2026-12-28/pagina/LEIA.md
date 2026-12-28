# Links úteis: página pronta para publicar (28/12/2026)

Nada foi publicado. Para ver, abra `previa.html` no navegador (português, com botão de tema).

## O que há aqui
- `v1-links-uteis/`: os 7 arquivos finais (corpo em en, pt, es, fr, estilo, script e ícone).
- `links-uteis.json`: os 133 links nas 4 línguas; 118 na página, 15 com `na_pagina: false`.
- `home.json`: os 8 da home em cada língua. `seo.json`: endereço, H1, abertura, título, descrição e dados estruturados.
- `CONFERENCIA.md`: o que cada fonte de saúde, resgate e lei diz.
- `icones/`: as 3 sugestões. O Alberto escolheu a 2, placa de caminhos.
- Para mudar texto: `segunda_leitura.py`, `textos.py` ou `correcoes.py`, depois `python3 gerar.py`. Não editar os arquivos gerados.

## Os 8 da home
- Português: Foreign travel advice, Inmet, Avisos de Mau Tempo da Marinha, GDACS, Animais Peçonhentos, DAN World, Leave No Trace e Worldview.
- Inglês, espanhol e francês: no lugar dos três brasileiros entram Severe Weather Information Centre (OMM), Rip Current Safety (NOAA) e Snakebite envenoming (OMS).
- O Leave No Trace abre na língua da página.

## Para publicar
1. Copiar `v1-links-uteis/` para `v1/links-uteis/`, menos o ícone. O `links-uteis-1.svg` vai para `v1/icones-cabecalho/`.
2. Em `worker/corpos.js`, na lista `SERIES`, acrescentar: `'useful-links': ['was-links-uteis', '/v1/links-uteis/', '1.0.0']`.
3. No Webflow, criar a página `useful-links` nas 4 línguas, com o cabeçalho padrão (`header.pg-avex-section`), o ícone em `img.ds-head-icon`, o H1 e a abertura, o título e a descrição de `seo.json`.
4. No head da página:
   `<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/links-uteis/links-uteis-1.0.0.css">`
5. No rodapé da página:
   `<script defer src="https://was-mapa-dados.albertoandrich.workers.dev/v1/links-uteis/links-uteis-1.0.0.js"></script>`
6. Pôr a página no menu Serviços, em `outros-servicos` e na home.
7. Conferir na página real: dois temas, celular e computador, um H1 só, um aviso só no fim, dados estruturados no código.

O script não mexe no cabeçalho: liga os filtros e, se o corpo não vier do Worker (espelho do Webflow), busca o corpo.
O aviso de aventura já vem no corpo; não pôr a página na lista do `aviso-aventura`, para não repetir.
Desfazer: tirar a linha do `corpos.js`, o estilo e o script.

## O que ficou de fora
- 14 links que não abriram: Itamaraty, Anac (drones), Avalanche Canada, Sernanp, SMN Argentina, Meteochile, Senamhi Peru, Meteoalarm, SACE, REDEMET, Cospas-Sarsat, Pega Leve, eBird e Flora do Brasil.
- Conaf (Chile): fora até confirmar quem responde pelos parques.
- Distâncias de baleias: não li o texto da portaria de agosto de 2026.
- A conferência mensal automática, proposta em `../ESTRUTURA.md`.

## Ainda em aberto
1. Portal Consular do Itamaraty: se abrir no navegador, entra na página e, na home em português, toma o lugar do aviso britânico.
2. Ninguém nativo leu o espanhol e o francês.
3. Depois que o Alberto revisar, incluir "revisado por Alberto Andrich", com data e hora.
