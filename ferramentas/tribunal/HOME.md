# O Tribunal da História na home: 3 casos + 6 cartões de texto (27/12/2026)
Pedido do Alberto às 12h45. **Nada foi gravado no Webflow, publicado nem enviado ao GitHub.**

Arquivo novo: `v1/home/serie-home-1.3.0.js` = 1.2.0 + a faixa nova (16 KB em gzip; antes 14).
integrity: `sha384-XejvhmIr5YbTXrSgXPu4LPjhDc0NkfeGgB6yVQX1d6FRPZ1s20inkJnmhizZy7xJ`

## O que muda
- Em cima, os 3 casos mais novos: foto, etiqueta da balança, título e chamada. Sem o resumo.
- Embaixo, os 6 seguintes, só título e chamada. Computador 3 x 2, tablet 2 x 3, celular 1 coluna (e os 3 de cima deslizam para o lado, como a Filmoteca).
- Botão "Ver todos os casos (10)", nas 4 línguas. O total é contado na página de entrada.
- Mistérios, Sobreviventes, Serviços, Para onde ir e Filmoteca: iguais (HTML e altura comparados com a 1.2.0).

## De onde vêm os casos
Do HTML de `/court-of-history` (e /en, /es, /fr), lido quando a pessoa chega perto da faixa e guardado por 10 minutos na aba. **Caso novo entra sozinho**, na ordem da página: campo "Atualizado em", do mais novo para o mais velho. Mudar essa data num caso antigo leva o caso para o topo.
Se a página falhar: os 6 casos do `series-home-1.0.0-<língua>.json`, sem o total. Se ele também falhar, a faixa some. Foto que falhar some, e o cartão fica só com texto.
Depende de `#casos a.ds-card[data-slug]`, `data-foto`, `[data-selo]`, `.dw-card-h` e `[data-frase]`: não mudar esses nomes na página de entrada.

## Corte da foto
Lista `TP` em `ferramentas/home/src/tribunal.js` (Colombo 50% 12%, Bonatti 50% 0%, Cabral 50% 26%). Caso novo fora da lista fica centrado; se precisar de outro corte, versão nova.

## Aplicar
1. Enviar o arquivo ao GitHub e esperar o Worker servir (`bash ferramentas/cms/espera-worker.sh`).
2. `data_scripts_tool` > `register_hosted_script`, site `5c8fb586e1e6032286bcf1ef`:
   `displayName` = `seriehome`, `version` = `1.3.0`,
   `hostedLocation` = `https://was-mapa-dados.albertoandrich.workers.dev/v1/home/serie-home-1.3.0.js`,
   `integrityHash` = `sha384-XejvhmIr5YbTXrSgXPu4LPjhDc0NkfeGgB6yVQX1d6FRPZ1s20inkJnmhizZy7xJ`
3. Ler os scripts da Home (`64deae254b5dc28b31804160`). `set_page_scripts` com a mesma lista e a mesma ordem, trocando **só** `seriehome` 1.2.0 por 1.3.0 (footer). Em 26/12 a lista era: homeregistrados 1.0.1, gehomerodizio5 2.2.0, seriehome 1.2.0, alertawas117 1.1.7, wasradarhome9 1.0.14, wasplantaohome 1.0.8. Vale a lida na hora.
4. Publicar o espelho e conferir a home em pt e fr, claro e escuro: 3 + 6, total certo no botão, sem o aviso "lista de reserva" no console. Depois, o oficial.

## Desfazer
`set_page_scripts` com `seriehome` 1.2.0 de volta (já registrado, `sha384-lWOS32xOkRVl/0z6De1JPtZdjfkffrh/5H6HcYfGSAGhVtEQgJWgbVqhhThzD7wf`) e publicar.

## Testado
Chromium local, tema 1.1.44, com a página de entrada **simulada** a partir das filas do CMS (10 casos) e dos textos do lote 2 (18; fotos trocadas de propósito). 1440, 820 e 390 em pt, claro e escuro; en, es e fr no escuro; alturas de 360 a 1920 px. Contraste mínimo 6,13. Alvos de 46 px ou mais, foco visível, nada vaza para os lados. Falhas: página 500, página vazia, tudo fora do ar, fotos fora do ar.
**Falta:** ver na home e na página de entrada de verdade (o site não abre daqui).
Telas e testes: `/home/claude/w80/tribunal-home/` (`roda.py`, `roda2.py`, `roda3.py`). Fonte: `ferramentas/home/monta-tribunal.py`.
