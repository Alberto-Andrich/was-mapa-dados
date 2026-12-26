# Revisão das 18 galerias antigas (lotes 5 e 6, 26/12/2026)
Estado: fila pronta, feita sobre o HTML real lido do CMS em 26/12 às 12h16. **Falta a segunda leitura.** Nada foi gravado.

| arquivo | para quê |
|---|---|
| `ANTES-DEPOIS.md` | cada mudança |
| `PERGUNTAS.md` | dúvidas para o dono e os autores |
| `trocas.py` | as correções, em dados |
| `monta.py` | aplica as correções ao HTML do backup e escreve a fila com a trava |
| `testes.py` | testes sem rede, sobre o HTML real |
| `../../cms/fila/galerias-revisao-2026-12-26.json` | a fila |

## Passos
1. Segunda leitura. Para mudar algo: editar `trocas.py`, rodar `monta.py <backup>` e `testes.py`.
2. `gravar.py` com a fila em modo **teste** (guarda um backup novo).
3. `python3 ferramentas/uma-foto/confere_trava.py ferramentas/cms/fila/galerias-revisao-2026-12-26.json <backup novo>`.
4. Gravar só com PODE GRAVAR. Publicar só o espelho e olhar uma ou duas galerias, em tema claro e escuro.

Só mudam `descricao-rte` (página) e `descricao-html` (busca). Nenhum campo de imagem, título ou crédito entra.
