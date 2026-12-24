# Caso Brasil: ligação para o livro (proposta, nada foi editado)
Arquivo: `ferramentas/tribunal/casos/brasil.py`. Testado em memória: `monta.confere` sem erro nas 4 línguas.

**1. Na parte "O caso", primeiro parágrafo, logo depois da frase que termina como abaixo** (cada uma aparece uma vez só). Um espaço antes.

| Língua | Depois de | Acrescentar |
|---|---|---|
| pt | `estava numa camada de terra de cerca de 11 mil anos.` | `A pesquisa sobre ele está no livro [[/indicacoes-de-literatura/o-povo-de-luzia\|O povo de Luzia]].` |
| en | `lay in a layer of earth about 11,000 years old.` | `The research on it is told in the book [[/indicacoes-de-literatura/o-povo-de-luzia\|O povo de Luzia]], in Portuguese.` |
| es | `estaba en una capa de tierra de unos 11.000 años.` | `El libro [[/indicacoes-de-literatura/o-povo-de-luzia\|O povo de Luzia]], en portugués, cuenta esa investigación.` |
| fr | `reposait dans une couche de terre vieille d’environ 11 000 ans.` | `Le livre [[/indicacoes-de-literatura/o-povo-de-luzia\|O povo de Luzia]], en portugais, raconte cette recherche.` |

A barra invertida antes de `|` é só da tabela: no arquivo, escrever `|` puro.

**2. Em `'ligacoes'`**, depois de `'/indicacoes-de-literatura/1499-o-brasil-antes-de-cabral',` acrescentar `'/indicacoes-de-literatura/o-povo-de-luzia',`.

Depois: `python3 -B ferramentas/tribunal/monta.py brasil`, e refazer a fila do Tribunal com `fila.py`, como em `APLICAR.md`.
