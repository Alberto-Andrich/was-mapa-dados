# Mini mapa v122 (18/12/2026, rodapé gravado e espelho publicado às 18/12 22h44, Brasília)

Item técnico do dossiê 2210 (seção 4, item 2): "perfis antigos de um trecho só (ex.: Ellsworth): título repetido na legenda e tipo 'Cidade'".

- Gerador: `ferramentas/mini/gerar_v122.py` (v121 → v122). Só mexe nas camadas k='V' sem `tk` cujo único trecho tem o nome igual ao título.
- 8 perfis: lincoln-ellsworth (Ilha Dundee → Little America), barao-de-langsdorff (Porto Feliz → Belém), francisco-pizarro (Panamá → Cusco), luis-vaz-de-torres (Callao → Manila), don-walsh (San Diego → Challenger Deep), theodore-roosevelt (Cáceres → Manaus), james-weddell (Órcadas do Sul → Malvinas); jacques-piccard mantém o título na legenda (a rota não termina num ponto nomeado). Todos passam a dizer "Lugar/Place/Lugar/Lieu" na ficha em vez de "Cidade".
- Rodapé do modelo de Grandes exploradores: `rodape-template-antes.html` (v121) e `rodape-template-depois.html` (v122), relido pela API e idêntico.
- **Desfazer:** gravar `rodape-template-antes.html` no rodapé do modelo (page_id 6b0837c0a87db1ef502abea0) e publicar o espelho.
Conferido às 18/12 22h46 no lincoln-ellsworth (PT), temas escuro e claro escolhido: ficha "LUGAR" e legenda "Ilha Dundee → Little America".
