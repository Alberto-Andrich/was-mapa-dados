# Alerta WAS 1.1.3 e 1.1.4: busca por país e continente (18/12/2026, 14h22–14h40 de Brasília)

Pedido do Alberto às 14h09 (chat WAS Inicial 12). Proposta enviada no mesmo chat, sem resposta ainda; foi construída por ser reversível. Ajustar se ele preferir o menu suspenso continente → país.

## O que mudou na página /alerta-was (espelho)
1. Novo quadro **"Busque um país"** logo abaixo dos filtros por tipo, nas 4 línguas.
2. **Botões de continente:** Todos, África, América do Sul, América do Norte e Central (com o Caribe), Europa, Ásia, Oceania, Antártica. Filtram a lista de alertas e as sugestões. O botão escolhido fica vermelho (#c62828) nos dois temas.
3. **Campo com sugestões** (combobox ARIA, setas, Enter e Esc): acha o país pelo nome nas 4 línguas, sem ligar para acento, pelo código ISO (BR, BRA) e por apelidos (EUA, USA, Inglaterra, Reino Unido, Holanda, Birmânia, Costa do Marfim etc., lista `APEL` no script). Cada sugestão mostra a bandeira e, se houver, ⚠ e o número de alertas na cor do nível mais alto. O texto digitado continua filtrando os cards como a busca antiga (lugar, vulcão…).
4. **Quadro do país escolhido:** bandeira, "N alertas para X" e o nível mais alto; sem alerta, "Nenhum alerta para X agora", com conselho de conferir o governo e a hora da última atualização. Nos dois casos, links para os destinos da WAS no país (`/destinations/<slug>`, com /en, /es, /fr). Botão Limpar.
5. **Endereço compartilhável** `?pais=BR` (ISO alfa-2, maiúsculo ou minúsculo). O `?p=` antigo continua valendo quando não houver `?pais=`.
6. Cards ganharam o atributo `data-p` (códigos dos países).

## Arquivos
- `v1/alerta/alerta-was-1.1.3.js` (nota: o cabeçalho do arquivo diz "14h40", mas foi feito às 14h22–14h26; o arquivo já estava no Worker e não foi trocado).
- `v1/alerta/paises-busca.json`: `c` = continentes de cada um dos 254 países e territórios; `d` = destinos da WAS por país (84 países), com nome nas 4 línguas.
- Gerador `ferramentas/alerta/gerar_paises_busca.py <ne_50m_admin_0_countries.geojson>`: base no campo CONTINENT do Natural Earth 1:50m; territórios fora do NE e os de "Seven seas" decididos à mão (lista `MAO`); transcontinentais nos dois continentes (Turquia, Chipre, Geórgia, Armênia, Azerbaijão, Rússia, Cazaquistão, Egito); ilhas subantárticas também em Antártica (Geórgia do Sul, Heard, Kerguelen, Bouvet); Christmas e Cocos em Oceania e Ásia. Refazer quando entrarem destinos novos (depois de refazer `destinos-paises.json` e o índice da busca).
- Rodapé da página (6b247dc9699b26eac907a3bb): `rodape-alerta-antes.html` (1.1.2), `rodape-alerta-depois.html` (1.1.3) e `rodape-alerta-depois-1.1.4.html` (atual) nesta pasta. Script atual: `v1/alerta/alerta-was-1.1.4.js`.
- A Home e os destinos continuam no script registrado alertawas7 (1.0.7): nada muda lá.

## Conferência
- Teste local (Chrome sem interface, servidor local com o script e os dados): EUA, Holanda, Afeganistão (Enter), América do Sul + "ch" → Chile com 5 destinos, `?pais=BR` (sem alerta, 8 destinos), claro e escuro, sem erros.
- No espelho (1.1.3, 14h32): a busca funcionou, mas apareceram 2 defeitos, corrigidos na **1.1.4** (14h31 no cabeçalho, no rodapé às 14h35):
  1. cards e níveis escondidos pelos filtros continuavam na tela: o `display:flex` do card vencia o atributo `hidden` (vinha desde a 1.1.0, também no filtro por tipo). Regra nova `.aw [hidden]{display:none!important}`;
  2. quem digitava antes de os dados dos países chegarem via "Nenhum país com esse nome"; agora a lista aparece quando os dados chegam.
- No espelho (1.1.4, 14h39): `?pais=US` no tema claro escolhido no botão (3 cards, 13 destinos), África + "mo" no escuro (Marrocos, Moçambique ⚠ 1), bandeiras carregadas.

## Como desfazer
No rodapé da página Alerta WAS, voltar o `src` para `alerta-was-1.1.2.js` (conteúdo em `rodape-alerta-antes.html`); não voltar para a 1.1.3, que tem o defeito dos cards e publicar o espelho. O `paises-busca.json` pode ficar.
