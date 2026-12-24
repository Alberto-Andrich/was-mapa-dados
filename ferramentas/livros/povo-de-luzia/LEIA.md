# O povo de Luzia: atualizar o livro que já existe (24/12/2026)
**Não criar item novo.** O livro está no site desde 07/12/2026, em `/indicacoes-de-literatura/o-povo-de-luzia`, com capa (`ENTRADAS-NO-SITE.md`, `v1/busca/indice.json`, `v1/livros/wasmos47.json`). Outro item seria página repetida. A pasta melhora o texto e liga ao Tribunal.

**Erro no ar hoje:** a frase do livro chama Piló de geólogo, nas 4 línguas. Era geógrafo (`FONTES.md`).

## Arquivos
- `povo_de_luzia.py`: textos nas 4 línguas, conferência e fila. `livro-4-linguas.json`: o resultado, para ler.
- `FONTES.md`; `PROPOSTA-caso-brasil.md`: a ligação no sentido caso → livro.
- `ferramentas/cms/fila/livro-povo-de-luzia-1.json`: 4 línguas, com `__ID_o-povo-de-luzia__` no lugar do id. O id não está no repositório.

## Passo a passo
1. Segunda leitura: feita em 24/12/2026 (`SEGUNDA-LEITURA.md`).
2. Na coleção `64deae254b5dc28b318043cb`, achar o item de slug `o-povo-de-luzia`. Anotar o id e ler `analise`, `link-do-card`, `exploradores-ligados`, `edicao-em-portugues` e `editora-no-brasil`. **Se `analise` já tiver texto, comparar antes: a fila a substitui.** O `gravar.py` guarda cópia.
3. `python3 -B ferramentas/livros/povo-de-luzia/povo_de_luzia.py <id>` refaz a fila com o id.
   Tribunal ainda fora do ar: acrescentar `sem-tribunal`, senão a ligação dá página não encontrada. Rodar de novo, sem essa palavra, quando ele sair.
4. Rodar a fila com `gravar.py`: `teste`, depois `gravar`. Com o marcador, ele falha.
5. Aplicar `PROPOSTA-caso-brasil.md`.
6. Publicar só o espelho. Abrir a página do livro, em claro e escuro, e clicar nas duas ligações.
7. Linha em `ENTRADAS-NO-SITE.md`: a do livro já existe (07/12); não repetir.

## O que a fila grava
`nome-completo`, `autor-es`, `ano`, `por-que-ler`, `analise`, `edicao-em-portugues` (`pt*`), `editora-no-brasil`.
Ficam como estão: nome, slug, estante, ordem, capa, fotos, exploradores ligados e `link-do-card`. O card aceita um destino só; trocar o atual pelo caso é decisão da conversa principal.
A análise tem uns 1.300 a 1.500 sinais, mais que os cerca de 500 dos 20 livros: precisa contar a hipótese e o que mudou em 2018.

## Capa
O site já tem a capa, com crédito "Capa: Editora Globo, 2008". Nada foi baixado. **Não preencher `foto-de-compartilhamento-worker`**: ela tomaria o lugar da capa. Não há no repositório registro de licença da capa.

## Desfazer
Gravar de volta a cópia que o `gravar.py` deixa em `backup-webflow/cms-gravar/`.
