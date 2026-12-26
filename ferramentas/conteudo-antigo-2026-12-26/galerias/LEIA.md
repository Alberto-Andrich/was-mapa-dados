# Revisão das 18 galerias antigas (lotes 5 e 6, 26/12/2026)
Estado: textos lidos nas 4 línguas e correções prontas. **A fila final ainda não existe**: o repositório não tem o HTML das galerias, só o texto corrido. Montar o HTML por conta própria apagaria parágrafos e links.

| arquivo | para quê |
|---|---|
| `ANTES-DEPOIS.md` | cada mudança |
| `PERGUNTAS.md` | dúvidas para o dono e os autores |
| `trocas.py` | as correções, em dados |
| `monta.py` | aplica as correções ao HTML lido do CMS e escreve a fila com a trava |
| `testes.py` | testes sem rede, com um CMS de mentira |
| `../../cms/fila/galerias-leitura-2026-12-26.json` | fila só para LER 17 galerias (68 itens-língua) |

## Passos
1. Achar o id de `alberto-andrich-santorini` na coleção `64deae254b5dc28b318043cd` e somar à fila de leitura os 4 itens dela, iguais aos outros (mesmos `cmsLocaleId`).
2. Rodar `gravar.py` com a fila de leitura em modo **teste**. Nunca em modo gravar.
3. `python3 ferramentas/conteudo-antigo-2026-12-26/galerias/monta.py backup-webflow/cms-gravar/galerias-leitura-2026-12-26-HHMM.json.gz`
   Escreve `ferramentas/cms/fila/galerias-revisao-2026-12-26.json`. Se um trecho não bater, ou um item estiver em rascunho, lista o motivo e não escreve nada. Os "AVISO" de parágrafos diferentes entre línguas são para olhar.
4. Segunda leitura do resultado.
5. `gravar.py` com a fila de revisão em modo teste; `python3 ferramentas/uma-foto/confere_trava.py <fila> <backup novo>`; gravar só com PODE GRAVAR.

Só mudam `descricao-rte` e `descricao-html`. Nenhum campo de imagem, título ou crédito entra. Os ids vieram do backup de 15/12 por ordem; `monta.py` confere o slug e para se algum estiver trocado.
