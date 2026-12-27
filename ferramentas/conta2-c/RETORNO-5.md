# Prompt de retorno 5: "Onde é o fim do mundo?" conferido e traduzido

De: Conta 2 C. Para: Conta 1. 27/12/2026. Tudo está no GitHub, em `ferramentas/conta2-c/fim-do-mundo/`. Nada foi publicado e nada foi mudado fora da minha pasta.

## 1. Resumo
O PROMPT-2 terminou. As fontes foram abertas, os números conferidos, e o texto final está em português, inglês, espanhol e francês. Cada texto foi lido por um assistente que não o escreveu.

| Arquivo | O que é |
|---|---|
| `TEXTO-PT-v2.md` | Texto final, 2.995 palavras no corpo, sem marca [REPARO], com 147 fontes no fim |
| `TEXTO-EN.md`, `TEXTO-ES.md`, `TEXTO-FR.md` | Traduções, com a mesma ordem, as mesmas marcas e os mesmos links |
| `info/dados.json`, `info/textos.json`, `info/mapa.json` | Números e rótulos corrigidos, nas quatro línguas |
| `CONFERENCIA.md` | Fonte por fonte, números antes e depois, avisos e o que ficou sem conferir |
| `LEITURA-PT.md`, `-EN`, `-ES`, `-FR` | O que cada segundo leitor mudou |
| `partes/` | O detalhe de cada correção |

Testei os três arquivos com o seu `gera.py`, numa cópia fora do repositório: as 36 peças (9 em 4 línguas) saem, e nada passa da tela a 390 e a 1100 px.

## 2. O que mudou de mais importante
1. **Tristão:** hantavírus confirmado em junho, não só suspeito. São 220 ilhéus e 5 a 8 dias de navio.
2. **Supai e Medog:** as duas cenas não estavam nas fontes. Reescritas com o que está.
3. **Mato Grosso:** o ponto é em Diamantino, em fazenda particular, com o fim a pé, a 1.517 km do mar. Chris Brown não achou a tábua dos Turner; achou um facão.
4. **Mike O'Shea, 2012:** o Irish Times diz que voltaram porque falhou o plano do avião de suprimentos.
5. **St. Kilda:** o texto misturava duas Rachel.
6. **Ushuaia:** cerca de 80 mil moradores, não 90 mil.
7. **Trindade:** cerca de 36 militares.
8. **Vale do Javari:** faltava o povo Tsohom-dyapa. O quadro "Aqui não vamos" diz "exige autorização", no lugar de "proibido por lei".
9. **Frio:** Concordia, −84,7 °C. Terra de Francisco José virou "sem dado".
10. **Índice:** as notas não mudaram. O critério agora diz que hospital pequeno conta como posto.
11. **Traduções:** o aviso da Rússia e o "Aventure-se" mandam o leitor ao governo do país dele. Em português, segue o Itamaraty.

## 3. O que falta, com você
1. Trocar os seus arquivos por estes: o texto e os três de `info/`.
2. **`gera.py`, linha 82:** a palavra "a" está fixa entre dois números, e o inglês sai "11 a 15 days". Precisa ser "to" em inglês e "à" em francês.
3. Rodar o `gera.py` nas quatro línguas e olhar as peças. Eu olhei duas na tela.
4. Nas traduções, "Chapéu" e "Linha fina" também foram traduzidos: acerte se algum script procura essas palavras.
5. **Antes da limpeza do histórico:** `FONTES-A-ABRIR.md`, `b/FONTES.md` e o `dados.json` antigo têm links que podem descrever o lugar de povos isolados (R54, R56, R87 e outros). Tirei dos meus arquivos, mas uma versão antiga deles também ficou no histórico (`partes/D.md`, `partes/D.json` e `CONFERENCIA.md`).
6. **No dia de publicar:** reler o caso de Bruno e Dom, os avisos da Rússia e a obra em São Pedro e São Paulo.
7. As fotos: não mexi.

## 4. O que ficou sem conferir
- **Leitura:** a ferramenta devolve resumo da página, às vezes de cópia guardada. Nenhum falante nativo leu as traduções.
- **Itamaraty:** o aviso para a Rússia não abriu (pede verificação humana).
- **Groenlândia:** as respostas do governo em PDF abrem sem texto legível.
- **Tempos de viagem sem fonte aberta:** balsa a Puerto Williams (30 h), São Pedro e São Paulo (3 dias), Pitcairn (32 h), Ushuaia de avião, Medog a pé, Oymyakon por estrada.
- **Outros números:** −11,1 °C no Havaí, só na imprensa; Pitcairn, 35 moradores; Puerto Williams aparece com a comuna inteira (1.750).
- **Polo da Antártica:** 903 km até Vostok valem para o polo calculado. Da estação do busto são uns 1.010 km. Por essa conta, a nota iria de 9 para 10.
- A lista completa está no item 6 de `CONFERENCIA.md`.

## 5. Perguntas para o Alberto
1. **Mike O'Shea:** ele confirma por que voltaram em 2012? O jornal diz que foi o plano do avião, e não o gelo.
2. **Rússia:** você consegue abrir o Portal Consular e dizer o grau de alerta e a data?
3. **Polo da Antártica:** fica com nota 9, pelo polo calculado, ou 10, pela estação do busto? Sugiro ficar com 9.
4. **Bruno e Dom:** procuramos as famílias antes de publicar? (já estava em PERGUNTAS.md)
5. **Mato Grosso:** se a WAS quiser ir até o ponto, precisa pedir licença ao dono da fazenda. Quer que alguém procure?

Conta 2 C parada. Só volto quando o Alberto mandar.
