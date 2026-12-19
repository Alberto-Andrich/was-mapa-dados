# Perfis novos: Martín Alonso Pinzón e Vicente Yáñez Pinzón + mini mapa v129 + links em Colombo (19/12/2026, 18h55–19h20, chat WAS Inicial 42)

Fila item 0-C (pedido do Alberto, 19/12 18h46): **FEITO**.

## Itens
- Martín Alonso Pinzón: item `6b26fe07fdab2014a6540acd`, /explorers/martin-alonso-pinzon, 4 línguas, isDraft false.
- Vicente Yáñez Pinzón: item `6b26fe086b6ff2376707edd0`, /explorers/vicente-yanez-pinzon, 4 línguas, isDraft false.
- Categoria "Oceanos e navegação" (5f2c7f2625795075578ccbd4266cf7f0), ícone perereca-bússola (6b1edd8d60a1d8f8ab319069, o mesmo de Colombo).
- Geradores: `ferramentas/exploradores/perfis/dupla_pinzon.py` (seção conjunta "Os irmãos Pinzón e a viagem de 1492", texto e foto iguais, só o nome do outro vira link; certezas comuns), `mpinzon.py`, `vpinzon.py`. fieldData e `.envio.json` em `backup-webflow/exploradores-2026-12-13/<slug>-<lang>*.json`; fotos em `<slug>-foto.json`.
- Fontes: Wikipédia en "Martín Alonso Pinzón", en e es "Vicente Yáñez Pinzón" (hemeroteca/busca/perfil-wp*-?pinzon.txt), com Fernández Duro 1892, Manzano 1988, Juan Gil 1987, pleitos colombinos.
- Fotos (licença na API do Commons, perfil-cs-mpinzon/vpinzon; vistas antes do alt): Pradilla 1894 (domínio público; retrato imaginado, dito na legenda), medalhão de Vicente na Plaza de España de Palos (CarlosVdeHabsburgo, CC BY-SA 4.0), monumento aos irmãos em Palos (CarlosVdeHabsburgo, CC BY-SA 4.0). Também geradas e NÃO usadas: `mpinzon-pinta-baiona` e `vpinzon-viaje-1499-mapa` (v1/leves-h).
- "Depende do critério" explicado: codescobridores; Santo Agostinho × Mucuripe; "descobridor do Brasil" (Tordesilhas, Cabral, hipótese Duarte Pacheco). Sensível com tom suave: doença de Martín Alonso (hipótese da sífilis só em "Não confirmado", dita improvável).
- `gerar.py`: o ano da linha do tempo agora aceita L() (datas traduzidas); perfis antigos não mudam (rebuild do Champlain idêntico).

## Colombo (christopher-columbus, 6b0856235f93b80c34cee04c)
- 4 línguas: no parágrafo da viagem de 1492, "Pinta, comandada por [Martín Alonso Pinzón], e Niña, por [Vicente Yáñez Pinzón]" com links; 2 botões novos depois do de Vasco da Gama. Não há campo de relação entre exploradores na coleção (só texto e botões).
- Corpos antes/depois: `colombo-corpo-<lang>-antes.html` / `-depois.html` nesta pasta.

## Mini mapa e rodapé
- `v1/mini/mini-mapa-v129.js` = v128 + os dois. Rodapé do modelo relido (igual ao backup do Champlain, só a quebra de linha final), gravado às 19h01 (comentário do dia), backup `rodape-template-antes.html` / `-depois.html`.

## Publicação e conferência
- Espelho publicado às 19h17 (publishTaskId 3b0b3e29-c87f-4909-b8e8-94f528afc8c9). A página nova deu 404 por ~2 min (cache); com `?v=2` abriu.
- Conferido no navegador na nuvem: Vicente PT (texto, links, certezas, linha do tempo) nos temas claro e escuro (legível; voltou ao escuro); Colombo PT com os 2 links e os 2 botões, no escuro.
- Achado (não é desta mudança): o ligador transforma "San Salvador" no perfil de Colombo em link para /destinations/salvador (Bahia). Fica para a próxima versão do ligador.
- Incidente: um assistente gravou o FR do Martín cortado (2 vezes); consertado por mim às 19h05 com update completo. Lição: corpos de 16–20 mil caracteres, gravar eu mesmo, um por vez, a partir do JSON impresso.

## Desfazer
- Itens: unpublish_collection_items nas 4 línguas; publicar o espelho.
- Colombo: gravar `colombo-corpo-<lang>-antes.html` em cada língua.
- Rodapé: gravar `rodape-template-antes.html` (v128).
