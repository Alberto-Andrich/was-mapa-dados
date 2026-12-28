# Links úteis: página em rascunho (28/12/2026)

Nada foi publicado. Para ver, abra `previa.html` no navegador (português, com botão de tema).

## O que há aqui
- `links-uteis.json`: os 133 links nas 4 línguas; 119 na página, 14 com `na_pagina: false`.
- `v1-links-uteis/`: os 6 arquivos prontos (corpo em en, pt, es, fr, estilo e script).
- `home.json`: os 8 da home. `seo.json`: endereço, H1, abertura, título, descrição e dados estruturados.
- `CONFERENCIA.md`: o que cada fonte de saúde, resgate e lei diz.
- `icones/`: 3 sugestões para o quadrado vermelho.
- Para mudar texto: `textos.py` ou `correcoes.py`, depois `python3 gerar.py`. Não editar os arquivos gerados.

## Os 8 da home
Foreign travel advice, Inmet, Avisos de Mau Tempo da Marinha, GDACS, Animais Peçonhentos, DAN World, Leave No Trace e Worldview.

## Para publicar
1. Alberto responde às dúvidas. Depois do retorno dele, incluir "revisado por Alberto Andrich", com data e hora.
2. Uma pessoa abre no navegador as frases de saúde, resgate e lei; um leitor nativo confere es e fr.
3. Copiar `v1-links-uteis/` para `v1/links-uteis/`.
4. Em `worker/corpos.js`, na lista `SERIES`, acrescentar: `'useful-links': ['was-links-uteis', '/v1/links-uteis/', '1.0.0']`. O porteiro põe o corpo no HTML, logo depois do cabeçalho.
5. No Webflow, criar a página `useful-links` nas 4 línguas, com o cabeçalho padrão (`header.pg-avex-section`), o H1 e a abertura de `seo.json`, título e descrição.
6. No código da página, com o endereço do Worker na frente: o estilo `/v1/links-uteis/links-uteis-1.0.0.css` no head e o script `/v1/links-uteis/links-uteis-1.0.0.js` (defer) no rodapé. O script põe o ícone e, se o porteiro falhar, busca o corpo.
7. Pôr a página no menu Serviços, em `outros-servicos` e na home.
8. Conferir na página real: dois temas, celular e computador, um H1 só, um aviso "Antes de ir" só, dados estruturados no código.

O aviso já vem no corpo; não pôr a página na lista do `aviso-aventura`, para não repetir.
Desfazer: tirar a linha do `corpos.js`, o estilo e o script.

## O que ficou de fora
- 14 links que não abriram: Itamaraty, Anac (drones), Avalanche Canada, Sernanp, SMN Argentina, Meteochile, Senamhi Peru, Meteoalarm, SACE, REDEMET, Cospas-Sarsat, Pega Leve, eBird e Flora do Brasil.
- Distâncias de baleias: não li o texto da portaria de agosto de 2026, alterada em setembro.
- A conferência mensal automática, proposta em `../ESTRUTURA.md`.

## Dúvidas para o Alberto
1. Ícone: (1) elo de corrente, que está na prévia e é a minha sugestão; (2) placa de caminhos; (3) botão com seta?
2. Você pode abrir no navegador o Portal Consular do Itamaraty? Se abrir, ele entra na página e, na home, toma o lugar do aviso britânico.
3. Os 8 da home iguais nas 4 línguas? Três são brasileiros e em português. Sugiro trocá-los em en, es e fr.
4. Endereço `/useful-links`: pode ser?
5. O CONAF, do Chile, abriu com a lista de parques vazia, e as áreas protegidas estão mudando de órgão. Fica ou sai até confirmar?
