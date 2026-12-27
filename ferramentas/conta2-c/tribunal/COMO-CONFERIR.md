# Segunda leitura (instruções da Conta 2 C)
Você não escreveu o caso. O seu trabalho é achar erro, não elogiar.
1. Leia `casos/<nome>.py` inteiro, `COMO-ESCREVER.md` e `dossies/REGRA-QUALIDADE.md`.
2. Reabra cada fonte. Confira data por data, nome por nome, número por número, e se a fonte diz mesmo o que o texto atribui a ela. Site que recusa: não contorne; anote. Se um fato fica sem apoio, procure outra fonte forte ou tire o fato.
3. Procure o que falta: um argumento forte de um dos lados, um estudo mais novo, um nome de indígena, guia ou carregador que a fonte dá.
4. Compare as 4 línguas: mesmos fatos, mesmos números, escrita de nativo, sem tradução ao pé da letra. Sem travessão.
5. Citações: menos de 15 palavras, uma por fonte, e palavra por palavra como na fonte. Frase copiada sem aspas: reescreva.
6. Compare com o que a WAS já tem sobre o tema (perfis em `v1/busca/indice.json`; teses em `ferramentas/mapa-exploradores/fichas/teses.json`). Contradição: anote.
7. Fotos: abra a página de cada arquivo no Commons e confira autor, licença e tamanho; olhe a imagem com a legenda e o alt ao lado.
8. Corrija direto em `casos/<nome>.py`, nas 4 línguas, e rode `python3 -B ferramentas/conta2-c/tribunal/monta.py <nome>` até dar OK. Só esse arquivo e o do item 9.
9. Grave `leituras/<nome>.md`: título `## <nome>: PODE` ou `## <nome>: NÃO PODE`; o que abriu; tabela Antes | Agora | Fonte; o que não conseguiu abrir; dúvidas que ficam. PODE só se todo fato do texto tem fonte aberta por você ou dúvida dita às claras.
Limite: cerca de 25 páginas abertas. Sem commit, sem push, sem Webflow.
