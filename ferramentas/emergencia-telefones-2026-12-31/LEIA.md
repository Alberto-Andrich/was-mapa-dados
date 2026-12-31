# Telefones de emergência: Namíbia e Uruguai (31/12/2026)
**APLICADA e no OFICIAL em 31/12/2026, 13h58 e 14h (Conta 2). O que segue foi escrito antes.**
**Nada foi aplicado.** Tudo pronto para a conversa principal enviar, gravar e publicar.

## O que muda
- Namíbia: sai o 10177 (ambulância da África do Sul). Entram 10111 e, em Windhoek, 211111. O 112 continua.
- Uruguai: sai o 02911. Entra "911 direto, sem prefixo, ou aplicativo 911".
- Guia Colonia del Sacramento, 4 línguas: a mesma troca do 02911 e a fonte nova.

## Aplicar, nesta ordem
1. Copiar `telefones-3.json` desta pasta para `v1/plano/telefones-3.json`. Sem ele, a lista de países some do plano.
2. Enviar `v1/emergencia/paises-4.json`, `v1/emergencia/emergencia-1.0.5.js`, `v1/plano/plano-1.0.3.js` e `v1/plano/telefones-3.json`. Conferir que os 4 abrem no Worker.
3. Reler o rodapé (footer) de cada página no Webflow e trocar só a linha abaixo. O rodapé vale para as 4 línguas.

/emergency-numbers, page_id `6b2be9bca2411284e6fabf24`
```
antes:  <script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/emergencia/emergencia-1.0.4.js" defer></script>
depois: <script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/emergencia/emergencia-1.0.5.js" integrity="sha384-arZjQ50IWTbVcUm5dmupId0cHP98AnNFR1M2k+lEkRmLTV9l8GcI2BmeZ8cwTlHc" crossorigin="anonymous" defer></script>
```
/trip-plan, page_id `6b2c5f149e124f13db34d015`
```
antes:  <script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/plano/plano-1.0.2.js" defer></script>
depois: <script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/plano/plano-1.0.3.js" integrity="sha384-AOy0nvqi46WZG0XYilkDn8MO32nsCkZ353alysbaREXYJkAoNI22o9/cLhk+rFh5" crossorigin="anonymous" defer></script>
```
4. Rodar a fila `ferramentas/cms/fila/uruguai-telefone-1.json`. Ela trava se o guia mudou depois da cópia de 31/12.
5. Ver no espelho: `/emergency-numbers?pais=na`, `?pais=uy`, `/trip-plan` e o guia, nas 4 línguas.

## Desfazer
- Páginas: voltar a linha "antes". Os arquivos antigos continuam em v1/.
- Guia: rodar `desfaz.json` desta pasta como fila.

## Testes
`python3 -B ferramentas/emergencia-telefones-2026-12-31/teste.py` (Chromium local, Worker simulado). Só Namíbia e Uruguai mudaram. As duas fichas e o plano abriram nas 4 línguas, sem erro. Falta ver no espelho.

## Pendências
- O guia Fish River Canyon (Namíbia) também traz o 10177 na cópia de 31/12. A fila `fish-river-revisao-1.json` já corrige isso, mas consta como não gravada.
- A página da Austrália ainda mostra o 02911. O link continua nas fontes da ficha e do guia.
- Quem já abriu a Namíbia guarda a ficha antiga no aparelho. Ela só aparece se os dados não carregarem.
