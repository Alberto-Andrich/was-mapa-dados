# Links "na Wikipédia" que abrem outra língua (31/12/2026)
**Nada foi gravado.** Fila parcial preparada; o resto fica para janeiro.

**Contagem** (só itens no ar; links visíveis cuja Wikipédia não é a da língua da página): 3.900.
| Caso | Destinos | Exploradores | Expedições | Aventureiros |
|---|---|---|---|---|
| b: fonte citada, não mudar | 3.584 | 11 | 0 | 0 |
| a: "leia na Wikipédia", e o texto avisa a língua | 0 | 134 | 9 | 0 |
| **a: não avisa a língua (o defeito)** | 0 | **161** | **1** | 0 |

O defeito por língua: en 77, es 77, fr 6 (todos abrem a portuguesa), pt 2 (abrem a espanhola e a inglesa). Um link por item. Fora do ar: 18 links, não mexidos.

**Na fila** `links-wikipedia-exploradores-1.json`: 30 itens, 30 links (en 16, es 12, fr 2). `provas.json` diz de onde veio cada endereço: 28 já são usados por outro item no ar do portal; 2 (Peary e Henson, en) apareceram na busca.
**Fora da fila** `nao-resolvidos.json`: 132 links (en 61, es 65, fr 4, pt 2). Inclui Peary e Henson em espanhol: a busca não mostrou a página deles.

**Passos:** 1) copiar a fila para `ferramentas/cms/fila/`; 2) `gravar.py` em teste; 3) `ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>`; 4) gravar só com PODE GRAVAR; 5) abrir os 30 links.
As travas supõem gravadas as filas perfis-indice, perfis-item3 e links-parques. Se outra fila mexer nesses itens antes, rode `monta.py` de novo sobre cópias novas.

**Saída para os 132:** achar o endereço, ou avisar a língua no texto ("(in Portuguese)", "(en portugués)"), como 66 perfis em francês já fazem.
**Desfazer:** gravar de volta a cópia `backup-webflow/cms-gravar/links-wikipedia-exploradores-1-HHMM.json.gz` feita na gravação.
