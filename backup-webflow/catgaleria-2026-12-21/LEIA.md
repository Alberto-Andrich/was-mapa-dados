# Galeria Grandes exploradores: "Explore por categoria" lê o CMS (21/12/2026, 00h30)

Pedido do Alberto (20/12 21h15): Beto Pandiani e Igor Bely na galeria de Grandes exploradores.

Diagnóstico: os perfis existem desde 13/12 (itens 6b1ef1d1308ef738e3eb5076 e 6b1ef28b324727c95a9bd9ca), publicados nas 4 línguas, categoria Oceanos e navegação, e já aparecem na página da categoria. Faltavam só no bloco "Explore por categoria" da página principal (página 6b06eba4a94eb08bc36d10e3, /mundo-was/grandes-exploradores → /world/great-explorers), que estava parado desde ~13/12 (Oceanos tinha 41; faltavam também Doba, Gabart, Tharp, Heezen, os Pinzón, Gabeira etc.).

Feito:
- `v1/exploradores/catgaleria-1.0.0.js` (Worker, SRI sha384-Yg1ZufVcdVLN4h7EPevJpdHOxQ242LS9GrhmdMIygdxVh14JTo8Z9D1483SbzOxU, conferido no navegador sobre o arquivo do Worker).
- Script registrado `wascatgaleria` 1.0.0 (hospedado), aplicado no rodapé da página (depois de wasultimospublicados, wascards101, gpcomplemento, wascartelaherois).
- Mesma fonte das páginas de categoria: `v1/exploradores/cat/<categoria>.json` (gerar_cat.py). Card Heróis Invisíveis não é tocado.
- Espelho publicado 21/12 00h27. Conferido: Oceanos 69 (Pandiani e Bely), Aviação 20, Ciência 39, Desertos 29, Espaço 14, Montanhas 33, Polos 48, Rios 18, Selvas 19, Sertão 17, Cavernas 6; sem repetidos; temas escuro e claro legíveis.

Para atualizar as listas: regerar v1/exploradores/cat (ferramentas/exploradores/categorias/gerar_cat.py) e dar push; o script não muda.
Desfazer: remove_page_script wascatgaleria na página 6b06eba4a94eb08bc36d10e3 e publicar só o espelho.
