# Menu Serviços (17/12/2026, 22h15–23h20, pedido do Alberto às 22h01)

Pedido: "um menu novo de serviços. Nele, por enquanto, vão entrar o Radar WAS e o Alerta WAS. Ele pode vir ali depois de Gente."

## O que mudou (só no espelho)
1. Menu do topo: botão **Serviços** depois de Gente. Painel com Radar WAS ("Altos e baixos do mundo da aventura") e Alerta WAS (selo "novo", "Onde ter cuidado extra antes de viajar"), mais 2 cards com foto: Alerta WAS (erupção do Etna vista da ISS, NASA, domínio público, já usada no site) e Radar WAS (abertura do Radar, Himalaia). Celular: Serviços entra na sanfona do menu, entre Gente e Conteúdo. Traduções para EN/ES/FR (Services, Servicios, Services; WAS Alert, Alerta WAS, Alerte WAS).
2. O **Radar WAS saiu de Conteúdo > Séries**, para não aparecer em dois menus. Se o Alberto quiser nos dois, é só voltar a linha `['Radar WAS','/radar'],` no início de Séries numa nova versão.
3. Estrutura: o script e o CSS do menu, que ocupavam ~47 mil dos 50 mil caracteres permitidos no rodapé do site, agora vêm de um arquivo no Worker: `v1/menu/menu-3.27.js`. O rodapé do site ficou com ~2,4 mil caracteres: a regra que esconde o menu antigo do Webflow (continua no rodapé, para não piscar), o `<script src>` do menu e os 3 scripts pequenos de antes (idiomas, fecha menu antigo, lightbox). Daqui para a frente, mudar o menu = criar `menu-3.28.js` (nunca editar um .js publicado) e trocar só o número no rodapé.
   - `menu-3.26.js` (passo intermediário, só o script) ficou sem uso.

## Conferido
- 23h10: /radar no celular (sanfona com Serviços) e no computador (painel Serviços em 2 colunas, cards lado a lado; botão marcado em /radar e /alerta-was); /alerta-was com o texto certo.

## Desfazer
- Voltar o rodapé do site (Custom code > Footer) para `site-footer-antes.html` (menu v3.25 inteiro, inline) e publicar o espelho.
- Arquivos: site-footer-antes.html (v3.25), site-footer-depois.html (v3.26, só referência), site-footer-depois-3.27.html (atual, relido da API).
