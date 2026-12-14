# Levantamento: listas do site presas ao limite de 100 itens do Webflow (14/12/2026, 09h00)

Método: contagens das coleções pela API (rota do Worker contagens-1.json), estrutura das páginas pela API do Designer (157 páginas listadas pela API) e HTML de 6 páginas por amostragem (sem imagens), conforme a regra de tráfego.

## Coleções com mais de 100 itens publicados
| Coleção | Itens |
|---|---|
| Fotos (galerias) | 565 |
| Livros (Biblioteca) | 465 |
| Grandes exploradores | 194 |
| Destinos | 154 |
As demais coleções têm menos de 100 (aventureiros 38, territórios 43, perrengues 60, descobertas 40, expedições históricas 37, galerias 29, filmes 14, radar 13, categorias de guias 12).

## Onde o limite afeta (ou vai afetar)
1. Biblioteca (/conteudo/literatura-recomendada): 8 listas, uma por estante. "Ciência e natureza" tem 99 itens, a 1 do limite; o próximo livro dessa estante não aparece. A página pesa 500 KB de HTML (tráfego). PRIORIDADE 1.
2. Grandes exploradores (/mundo-was/grandes-exploradores): já usa 2 listas (100 + 94 = 194). Quebra quando passar de 200 (faltam 6 perfis; há ~40 na fila). PRIORIDADE 2.
3. Home: Destinos, Grandes exploradores, Biblioteca, Perrengues e Descobertas já passaram para a Cloudflare (13-14/12).
4. Fotos (565): cada galeria lista só as suas fotos (máx. 48), sem problema hoje.
5. Destinos (154): por continente o maior grupo tem 32; páginas de guia e territórios mostram poucos itens. Sem problema hoje.
6. Páginas de categoria dos exploradores (Polos 45, Oceanos 55...): abaixo de 100.

## Sem lista de coleção (já por script/Worker)
Mapa da aventura, Territórios de Aventura, Busca.
