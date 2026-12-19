# Perfil novo: Samuel de Champlain + mini mapa v128 (19/12/2026, 01h17–01h31, chat WAS Inicial 27)

Item 4 da fila (os 4 mais conhecidos: Whymper, Ride, Blériot, Champlain). Este é o 4º e último: **item 4 FEITO**.

- Item 6b260668b937f350565a420b (samuel-de-champlain), coleção Grandes exploradores, categoria Rios e grandes descidas (3ca7ba1b1cf47e2951658d73e2dd0901), ícone perereca-caiaque (o Webflow reaproveitou o asset 6b1edd8e60a1d8f8ab319083), países "fr ca", 4 línguas, isDraft false (rascunho PT 01h22; a foto só pegou na 2ª tentativa, 01h23, depois do deploy do Worker; 4 línguas por um subagente, um só).
- Gerador `ferramentas/exploradores/perfis/champlain.py`; fieldData em `backup-webflow/exploradores-2026-12-13/samuel-de-champlain-<lang>.json` (+ `.envio.json`); foto em `samuel-de-champlain-foto.json`.
- Fonte: Wikipédia en "Samuel de Champlain" (hemeroteca/busca/perfil-wp-champlain.txt, 19/12).
- Imagens: não existe retrato autêntico (dito na legenda e em "Não confirmado"). Usadas a gravura `Abitation de Québecq du Sieur de Champlain, 1613 (49729412217).jpg` (chave `champlain-habitation-1613`) e o mapa `Samuel de Champlain Carte geographique de la Nouvelle France.jpg` (1612, chave `champlain-carte-1612`), ambos domínio público (perfil-cs-champlain3 e 5).
- Sensível, com tom suave: o contrato de casamento de 1610 com Hélène Boullé, de 12 anos, e as guerras com os Haudenosaunee. Nascimento: as 3 datas (1567, c. 1574, c. 1580) explicadas.
- Mapa com a rota de 1613/1615 (São Lourenço, Ottawa, Nipissing, French, lago Huron).
- Mini mapa v128 = v127 + Champlain. Rodapé relido (igual ao do Blériot), gravado às 01h25 e relido igual a `rodape-template-depois.html`.
- Espelho publicado às 01h28 (publishTaskId bf204d29-afed-400e-ab11-c9a07dd4318d).
- Conferido (PT, Claude in Chrome): título, 14 h2, ícone, números, mapa da seção, mini mapa v128 (ficha "Brouage"); tema escuro e claro escolhido (voltou ao escuro).

## Desfazer
- Item: unpublish_collection_items nas 4 línguas; publicar o espelho.
- Rodapé: gravar `rodape-template-antes.html` (v127).
