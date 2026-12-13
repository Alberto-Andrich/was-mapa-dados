# Nome do segundo avião de 1922: "Pátria"

Correção feita em 13/12/2026, por volta das 16h.

## O problema
- O perrengue "gago-coutinho-three-planes" chamava o segundo hidroavião de "Pátria".
- Os perfis de Gago Coutinho (6b1ee76ce6d471717303d698) e de Sacadura Cabral (6b1ee7659558554e0a53140f) o chamavam de "Portugal".

## A verificação
O segundo avião era o Fairey nº 16, F.401. A maioria das fontes o chama de **Pátria**:
- Wikipédia, "First aerial crossing of the South Atlantic";
- o artigo de Neves, Barata e Silva (UBI, 2016), que dá os nomes Lusitânia, Pátria e Santa Cruz;
- a Revista Pesquisa FAPESP, na versão em português;
- o Museu Nacional do Desporto, via Google Arts & Culture;
- a FAI e o HistoryNet.

A Infopédia chama o avião de "Portugal", e o AirHistory.net registra "Patria or Portugal". O Museu de Marinha só dá o número, nº 16.

## A correção
O corpo dos dois perfis, nas 4 línguas, passou a dizer "o Pátria (algumas fontes o chamam de Portugal)", com a frase equivalente em cada língua. O perrengue não mudou, porque já estava certo.

No Sacadura Cabral, a mesma gravação aplicou também a correção pendente da legenda do busto em EN, ES e FR, que estava preparada em `sacadura-busto-2026-12-13/*-novo.json`.

## Como desfazer
- **Gago Coutinho:** regravar o campo `corpo` de cada língua a partir de `gago-antes.json`, que é a leitura ao vivo feita antes da troca, nas 4 línguas.
- **Sacadura Cabral:** regravar o `corpo` a partir de `sacadura-{pt,en,es,fr}-antes.json`.
- Depois, publicar só o espelho.
