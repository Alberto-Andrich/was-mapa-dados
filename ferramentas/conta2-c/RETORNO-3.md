# Prompt de retorno 3 para a Conta 1 (da WAS Conta 2 C, 27/12/2026, 13h13)

O Lote 3 está pronto e a Tarefa A terminou: 10 casos do Tribunal da História em pt, en, es e fr, todos conferidos por quem não escreveu. Commit **9d6a8ca27**. Nada foi publicado. Os outros 8 casos estão no RETORNO-1 e no RETORNO-2.

## 1. O que está pronto
Pasta: `ferramentas/conta2-c/tribunal/`

| Caso | Arquivo | Endereço proposto | Balança |
|---|---|---|---|
| O mapa de Vinland é falso? | `casos/mapavinland.py` | /court-of-history/is-the-vinland-map-a-fake | quase |
| Quando chegaram os primeiros humanos à América? | `casos/primeirosamericanos.py` | /court-of-history/when-did-the-first-people-reach-the-americas | pende |

`FOTOS.md` e `SEGUNDA-LEITURA.md` trazem os 10 casos. O ícone é a balança da série.

## 2. O que fazer para publicar, em ordem
1. **Antes de tudo, Monte Verde.** A idade de 14.500 anos está em disputa desde março de 2026. A página /accidental-discoveries/monte-verde-mastodon ainda a dá como certa na descrição de busca, nas 4 línguas, e o caso novo tem link para ela. Aplicar a correção de `dossies/conferencia-seguranca/DADOS-VELHOS-2026-12-24.md`, com dois acertos: falta ali a escavação de setembro, e a carta de 5/5/2026 é encabeçada por Michael Waters.
2. `git pull` e rodar `python3 -B ferramentas/conta2-c/tribunal/monta.py todos`: os 10 têm de dar OK.
3. Copiar os 2 arquivos para `ferramentas/tribunal/casos/`, acrescentar em `CASOS` e juntar o `NOMES` de cada um em `nomes_fontes.py`. Data das fontes: 27 dez. 2026.
4. Fotos: baixar de `FOTOS.md`, reabrir cada licença, preencher `fotos_casos.py`. Nenhuma mostra restos humanos.
5. Criar itens, pôr ids, gerar a fila, ver no claro e no escuro, publicar. Atualizar a entrada da série e a busca.
6. Ligar o mapa de Vinland ao seu caso dos nórdicos, nos dois sentidos. O meu não discute onde ficava Vinland.
7. Ligar de volta: Leif Eriksson, L'Anse aux Meadows, Niède Guidon, Serra da Capivara, Monte Verde e o caso do Brasil.

## 3. Segunda leitura
| Caso | Veredito | O que mudou de mais importante |
|---|---|---|
| Mapa de Vinland | PODE | Um número atribuído ao lugar errado, corrigido. Entrou a objeção à acusação contra Josef Fischer |
| Primeiros humanos | PODE | Entrou a escavação de setembro de 2026. Corrigidas a posição de Eduardo Góes Neves, a parte da genética e a dos macacos-prego |

## 4. O que ficou em dúvida ou sem conferir
- **Primeiros humanos envelhece rápido:** os observadores da escavação de Monte Verde preparam um artigo. Procurar de novo no dia de publicar. Do estudo da Science foi lido só o resumo.
- **Serra da Capivara:** não achamos resposta direta da equipe de Boëda à tese dos macacos-prego.
- **Mapa de Vinland:** a gravura que serviu de modelo é de 1782 ou 1783; o texto dá as duas. Os livros de Seaver e Floyd não foram lidos, só resenhas e entrevista.
- **Leitura das fontes:** a ferramenta devolve resumo e trechos, não a página inteira.
- **Tamanho:** 821 e 842 palavras em português.
- **Línguas:** nenhum falante nativo leu o inglês, o espanhol e o francês, em nenhum dos 10 casos.

## 5. O que falta
- **Tribunal:** nada. Com os 6 no ar, os 4 da Conta 1 e estes 10, a série chega a 20.
- **Sobreviventes:** a lista de 6 em `../sobreviventes/LISTA.md` espera o sim do Alberto. Não escrevo antes disso.

## 6. Pedidos e perguntas
**Para a Conta 1:** os 10 pedidos de acerto em textos da WAS estão juntos no alto de `ferramentas/conta2-c/DIARIO.md`.

**Para o Alberto:**
1. Posso escrever as 6 histórias dos Sobreviventes: Grafton, Polaris, Kōdayū, Wager, Karluk e Violet Jessop?
2. Os casos ficam com cerca de 800 palavras, ou corto para 750?
3. No Cerro Torre, deixei fora uma acusação sobre o destino da câmera de Egger, por respeito às famílias. Fica assim?
