# Biblioteca: 15 livros citados nos perfis (15/12/2026)

Coleção "Indicações de literatura" (64deae254b5dc28b318043cb), nas 4 línguas.

## O que entrou
- 15 itens novos, publicados no espelho. Não havia estado anterior (itens novos). Ids em `livros-criados.json`; textos PT/EN/ES/FR em `livros-novos-4-linguas.json`; gerador em `ferramentas/livros/livros_perfis_2026_12_15.py`.
- Fora da lista: Flora Brasiliensis (pedido do Alberto) e "O mundo sem sol" (é um filme de 1964, não um livro). A lista de 14/12 tinha 16 títulos, não 17.
- Foto do card: nunca a capa; retrato livre do autor ou foto do lugar (Commons, 1280 px ou original).
- Campo `livros-para-ler` de 12 exploradores (coleção 6b0837c0a87db1ef502abe95), nas 4 línguas: os livros novos foram acrescentados no fim da lista de cada língua. Listas anteriores em `livros-para-ler-antes-4-linguas.json` (Amundsen tinha 1 livro a mais em PT que nas outras línguas; mantido).

## Como desfazer
1. Exploradores: devolver `livros-para-ler` de cada língua ao valor de `livros-para-ler-antes-4-linguas.json` (null = vazio).
2. Livros: despublicar os 15 itens (ids em `livros-criados.json`) e marcar `publicar` = false. Não apagar.
3. Publicar o espelho.
