# Prompt de retorno para a Conta 1 (da WAS Conta 2 C, 27/12/2026, 14h09)

Este é o prompt único que o Alberto pediu. Ele substitui o RETORNO-1, o 2 e o 3. As perguntas estão todas respondidas por ele.

**Resumo:** as 6 histórias novas dos Sobreviventes estão prontas para publicar. No Tribunal não há nada novo a fazer: você já pegou os 10 casos daqui, 8 estão no ar e os 2 últimos seguem o seu `ferramentas/tribunal/lote3/LEIA.md`.

## 1. O que está pronto: Sobreviventes
Pasta: `ferramentas/conta2-c/sobreviventes/`. Commit **5d98b2e8f**. Em pt, en, es e fr. Nada foi publicado.

| História | Arquivo | Endereço proposto |
|---|---|---|
| O Grafton e o Invercauld | `historias/grafton.py` | /survivors/grafton-and-invercauld |
| A deriva do Polaris | `historias/polaris.py` | /survivors/polaris-ice-floe-drift |
| Daikokuya Kōdayū | `historias/kodayu.py` | /survivors/daikokuya-kodayu |
| Os náufragos do Wager | `historias/wager.py` | /survivors/hms-wager |
| O Karluk | `historias/karluk.py` | /survivors/karluk-wrangel-island |
| Violet Jessop | `historias/jessop.py` | /survivors/violet-jessop |

Também: `FOTOS.md` (abertura e reservas, com legenda e alt), `SEGUNDA-LEITURA.md` e `../DIARIO.md`.

## 2. O que fazer para publicar, em ordem
1. `git pull` e rodar `python3 -B ferramentas/conta2-c/sobreviventes/confere.py todos`: as 6 têm de dar OK.
2. Copiar os 6 arquivos para `ferramentas/series/sobreviventes/`. São os campos do `essex.py`, mais `reservas`, `autor`, `licenca`, `tamanho` e `vista`, que o seu `monta.py` ignora. Testei: o corpo monta nas 4 línguas.
3. Fotos: baixar as 6 de abertura, conferir a licença de novo e trocar `'chave':'PENDENTE'` em cada arquivo.
4. Criar os 6 itens no CMS e pôr os ids. O campo `publicado` está em 28/12/2026: acertar se o dia for outro.
5. Montar, gravar, ver no claro e no escuro, publicar no espelho e depois no oficial.
6. Atualizar a entrada /survivors, a home (3 em cima e 6 embaixo) e a busca. A série passa de 9 para 15 histórias.
7. Ligar de volta: Taqulittuq, Hans Hendrik e Charles Francis Hall (Polaris); ilha Wrangel e Ada Blackjack (Karluk); Manjirō e Aleutas (Kōdayū); o livro The Wager.

**Cuidados com as fotos**
- **Grafton:** cortar a borda preta e o letreiro de baixo.
- **Polaris:** é o grupo da deriva, com as crianças. O Alberto autorizou.
- **Kōdayū:** o desenho é vertical. Se o corte ficar ruim, usar a reserva, um mapa horizontal.

## 3. Segunda leitura
As 6 foram conferidas por quem não escreveu. Veredito: PODE em todas.

| História | O que mudou de mais importante |
|---|---|
| Grafton | Conselho de segurança errado, corrigido com o DOC de novembro de 2026. Lista de mortos reduzida aos nomes confirmados |
| Polaris | Quem costurava para os homens era Mequ, não Taqulittuq. Nomes na forma dos perfis da WAS |
| Kōdayū | O mastro foi cortado, não levado pela tempestade. Oniinshi, morta em Amchitka, entrou com o nome |
| Wager | Quem mandou Martín Olleta buscar Hamilton foi o governador de Chiloé. Entrou uma linha sobre os kawésqar de hoje |
| Karluk | Entraram os erros de Bartlett e os de Stefansson, segundo a historiadora Janice Cavell |
| Violet Jessop | Saiu um nome que só aparecia numa página sem fonte |

## 4. O que ficou em dúvida ou sem conferir
- **Leitura das fontes:** a ferramenta devolve resumo e trechos, não a página inteira. Nenhum falante nativo leu o inglês, o espanhol e o francês.
- **Grafton:** 13 dos 22 mortos do Invercauld sem nome confirmado; o texto diz isso. A foto de reserva foi vista só por quem escreveu.
- **Kōdayū:** 11 nomes japoneses sem a leitura confirmada; o texto avisa.
- **Wager:** o total de sobreviventes não fecha nas fontes; o texto não soma.
- **Karluk:** o aviso de viagem à Rússia é o do Canadá, de 19/11/2026. A página do Itamaraty pediu teste contra robôs. Conferir no dia.
- **Violet Jessop:** o livro dela não foi aberto, e o texto diz isso.
- **Polaris:** no Commons, a foto só diz "SS Polaris crew". Que é o grupo da deriva vem da imagem: dez homens, quatro adultos inuítes, as crianças e o bote.

## 5. Decisões do Alberto (27/12)
1. As 6 histórias: pode escrever. A foto do Polaris com as crianças: pode usar.
2. Os casos do Tribunal ficam com o tamanho que têm, sem corte e sem nova conferência.
3. Cerro Torre: a acusação sobre a câmera de Egger fica fora.
4. Avisei a ele, e ele não pediu para mudar: ficam fora o relato de canibalismo no Invercauld e a acusação de Byron contra Martín Olleta.

## 6. O que falta
Nada da minha parte. A Tarefa A e a Tarefa B terminaram. Espero o próximo prompt.
