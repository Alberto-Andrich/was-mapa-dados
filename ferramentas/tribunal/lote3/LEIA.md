# Tribunal da História, lote 3: os 2 últimos casos (27/12/2026)
**Estado em 27/12, à tarde:** fotos no Worker e conferidas; itens criados em rascunho; ids em `ids.json`; todas as filas prontas em `ferramentas/cms/fila/`. Falta gravar e publicar. Com estes dois, a série chega a 20.

| Caso | Arquivo | Endereço | Balança |
|---|---|---|---|
| O mapa de Vinland é falso? | `casos/mapavinland.py` | /court-of-history/is-the-vinland-map-a-fake | quase todos de um lado |
| Quando chegaram os primeiros humanos à América? | `casos/primeirosamericanos.py` | /court-of-history/when-did-the-first-people-reach-the-americas | pende |

**Não rodar `fila.py preparar`:** ele reescreve listas dos outros lotes. Os comandos são na raiz do repositório. `sobe.sh` leva tudo o que estiver na pasta: olhar `git status` antes, porque há outros assistentes trabalhando.

## Passos
Subir as filas ao `main` primeiro. Depois, uma por vez, na ordem:
```
D=ferramentas/cms/dispara.sh
bash $D monte-verde-correcao.json fim      # 4 línguas
bash $D tribunal-lote3.json fim            # 8 gravações
bash $D series-ordem-home-sobreviventes.json fim   # 36
bash $D series-ordem-home-misterios.json fim       # 56
```
Publicar o espelho, conferir, publicar o oficial. **Com os 2 casos no ar:**
```
for f in monte-verde-ligacao lig-lote3-perfis lig-lote3-guias lig-lote3-casos; do bash $D $f.json fim; done
```
Publicar de novo e atualizar a busca (`ENTRADAS-NO-SITE.md` ou o "Índice da busca" com `forcar` = `/court-of-history,/accidental-discoveries/monte-verde-mastodon`).

- Nenhuma página em comum com as filas `tribunal-lote2-voltas-*`: a ordem entre elas e estas não importa.
- `lig-lote3-casos` troca só o trecho no CMS. `casos/vinland.py`, `casos/brasil.py` e as saídas já têm as ligações: não regravar esses dois casos inteiros antes de os novos estarem no ar.
- `ids.json` vale para os 20 casos: `fila.py ids` sem lista voltou a funcionar, e a fila do lote 2 refeita sai idêntica.
- Se for preciso refazer: `gera.py gera`, `fila.py ids ... mapavinland,primeirosamericanos` e `ligar.py filas`.

## O que mudou nos casos (as cópias de `conta2-c` não foram tocadas)
Os dois foram lidos inteiros nas 4 línguas. `monta.py todos`: 20 OK, e as 18 saídas antigas ficaram idênticas.

| Caso | Mudança | Fonte |
|---|---|---|
| Primeiros humanos | White Sands: escavação publicada em 14/10/2026, 20 camadas com pegadas, 23.500 a 21.700 anos, riscos de varas de carga. "55 datas" virou "dezenas", porque a conta cresceu | [USGS](https://www.usgs.gov/publications/humans-experienced-abrupt-environmental-changes-white-sands-during-last-glacial) |
| | DNA: resposta de Ben Potter, David Reich, Surovell e outros; os artigos seguiram até 6/11/2026. Era só "genes não datam um sítio" | [Meltzer](https://www.tandfonline.com/doi/full/10.1080/20555563.2026.2727824), [Potter](https://www.tandfonline.com/doi/abs/10.1080/20555563.2026.2747537) |
| | DNA: revisão da Universidade do Kansas, 20 mil a 14 mil anos | [Fox News](https://www.foxnews.com/travel/ancient-dna-challenges-theories-about-when-humans-first-reached-north-america) |
| | Macacos-prego: entrou a resposta de Fabio Parenti. O RETORNO-3 dizia não ter achado resposta da equipe; o nosso perfil de Guidon já a trazia | [Correio Braziliense](https://www.correiobraziliense.com.br/ciencia-e-saude/2023/01/5065229-estudo-que-nega-presenca-humana-na-pedra-furada-e-invalido-diz-arqueologo.html) |
| | Cerutti: "a tese mais fraca" virou "a tese com menos apoio" | Tom neutro |
| Mapa de Vinland | es: "Vinlandia" virou "Vinland", como no resto do site; "de Ohio State University" virou "de la Universidad Estatal de Ohio" | Língua |
| | Ligação para o caso dos nórdicos em "Para ir mais longe" | RETORNO-3, item 6 |
| Os dois | `consulta` 27/12/2026, `titulo_curto`, `NOMES` em `nomes_fontes.py` | Como no lote 2 |

Nome e frase do cartão ficaram como vieram: os nomes têm até 57 letras e as frases até 62; os outros casos vão até 61 e 70.

Programas: `monta.py` deixa um caso ligar para outro que já tem id mas ainda não está na busca. `fila.py ids` aceita uma lista de casos no fim; sem ela, segue exigindo id e foto de todos os 20. Testado: a fila do lote 2 refeita assim sai idêntica à que foi gravada.

## Fica para decidir ou olhar
1. **Ordem na home:** com data de 27/12, os 2 casos ficam em 13º e 14º, fora dos 9 da home. Para abrirem a lista, pôr a data do dia da publicação em `PUBS` (`fila.py`), se for outro dia.
2. **Tamanho:** o caso dos primeiros humanos ficou longo, 1.432 palavras em português na página montada, contando fontes. O maior até aqui era o de Cabral, com 1.347.
3. **Mapa de Vinland, licença:** o domínio público vale nos Estados Unidos; o Commons avisa que outros países podem ter outra regra. A legenda diz isso. Se incomodar, trocar pela gravura de Formaleoni (`Nordenskiöld 1897 Figure 07 LOC Image 034.jpg`).
4. **Envelhece rápido:** os observadores da escavação de setembro preparam um artigo. Procurar de novo no dia de publicar.
5. **Achado fora do pedido:** o perfil de Leif Eriksson termina com "terras que ninguém tinha pisado". Havia povos indígenas ali há 6 mil anos. Não mexi.
6. **Leitura das fontes novas:** só trechos da busca; nenhuma página foi aberta. Nenhum falante nativo leu o inglês, o espanhol e o francês.
