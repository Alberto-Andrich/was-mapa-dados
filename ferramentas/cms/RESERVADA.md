# Fila reservada: tirar dado pessoal sem mostrar o que sai
Para o `gravar.py`. O repositório é público e a fila, a cópia e o registro também.

```json
{"id": "...", "cmsLocaleId": "...", "slug": "...", "lingua": "pt", "fieldData": {},
 "reservadas": {"corpo": [{"pos": 120, "ate": ", texto que continua", "depois": "texto novo"}]},
 "mascarado_sha256": {"corpo": "..."}}
```
- `pos`: posição em caracteres (não bytes) no texto MASCARADO, com cada trecho anterior já valendo `[RETIRADO]`.
- `ate`: começo do texto público que vem logo depois do trecho. O trecho vai de `pos` até ele.
- `depois`: o que entra. Pode ser vazio.
- `mascarado_sha256`: soma do campo inteiro com `[RETIRADO]` no lugar dos trechos.
- As trocas ficam na ordem do texto. Serve para qualquer campo de texto, não só `corpo`.

## Por que não há tamanho nem soma do texto antigo
O resto do campo continua público. Quem tem o resto, a posição e a soma do campo inteiro testa os 366 dias do ano e descobre a data. O tamanho também ajuda: em quatro línguas, ele pode dizer o mês. A soma do texto mascarado confere tudo em volta e não diz nada sobre o que saiu.

## O que o `gravar.py` faz
- Texto em volta diferente: recusa, nada é gravado, e o campo fica fora da cópia.
- Texto novo e cópia são montados em separado, os dois a partir do texto lido do CMS. Qualquer fila com `[RETIRADO]` como texto é recusada: a cópia mascarada nunca volta para o CMS.
- A cópia do item leva só `name`, `slug` e os campos que mudam. O registro não mostra trecho nem tamanho.
- Se só o trecho a retirar tiver mudado, a troca segue: ele sai do mesmo jeito.
- **Não dá para desfazer pela cópia.** É de propósito.

`confere_trava.py` entende o modo. Montar: `reservada.trechos(texto, [(antes, depois), ...])`, com a fila de origem fora do repositório. Teste: `python3 -B ferramentas/cms/teste_reservada.py`.
