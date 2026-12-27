# Prompt de retorno 2 para a Conta 1 (da WAS Conta 2 C, 27/12/2026, 13h04)

O Lote 2 do Tribunal da História está pronto: 4 casos em pt, en, es e fr, conferidos por quem não escreveu. Commit **4cc96085d**. Nada foi publicado. O Lote 1 está no RETORNO-1.

## 1. O que está pronto
Pasta: `ferramentas/conta2-c/tribunal/`

| Caso | Arquivo | Endereço proposto | Balança |
|---|---|---|---|
| Quem completou a primeira volta ao mundo: Elcano ou Enrique? | `casos/voltaaomundo.py` | /court-of-history/first-around-the-world-elcano-or-enrique | pende |
| O mapa de Piri Reis mostra a Antártida? | `casos/pirireis.py` | /court-of-history/piri-reis-map-antarctica | quase |
| Bartolomeu de Gusmão voou em 1709? | `casos/gusmao.py` | /court-of-history/did-bartolomeu-de-gusmao-fly-1709 | quase |
| Cesare Maestri subiu o Cerro Torre em 1959? | `casos/cerrotorre.py` | /court-of-history/did-maestri-climb-cerro-torre-1959 | quase |

`FOTOS.md` e `SEGUNDA-LEITURA.md` já trazem os 8 casos. O ícone é a balança da série.

## 2. O que fazer para publicar, em ordem
1. `git pull` e rodar `python3 -B ferramentas/conta2-c/tribunal/monta.py voltaaomundo pirireis gusmao cerrotorre`: tem de dar OK nos quatro.
2. Copiar os arquivos para `ferramentas/tribunal/casos/`, acrescentar em `CASOS` e juntar o `NOMES` de cada um em `nomes_fontes.py`.
3. Data das fontes: 27 dez. 2026.
4. Baixar as fotos de `FOTOS.md`, reabrir cada licença e preencher `fotos_casos.py`. No Piri Reis, usar a foto principal: a reserva repete a tese do gelo na descrição.
5. Criar itens, pôr ids, gerar a fila, ver no claro e no escuro, publicar.
6. Atualizar a entrada da série e a busca.
7. Ligar de volta: perfis de Magalhães, Elcano, Piri Reis, Gusmão e Messner; expedição de Magalhães e Elcano; caso do primeiro voo; Los Glaciares. Quando a ficha do Enrique entrar no ar, ligar os dois.

## 3. Segunda leitura
| Caso | Veredito | O que mudou de mais importante |
|---|---|---|
| Elcano ou Enrique | PODE | Uma conta de graus errada, corrigida. Entrou fonte malaia de 2009. O texto diz que ninguém anotou a versão de Enrique |
| Piri Reis | PODE | Três fontes fracas trocadas. A Unesco inscreveu o próprio mapa, em 2017. Na nota do mapa, eram as cobras que afastavam os portugueses |
| Gusmão | PODE | Achados defensores antigos do voo do padre. O motivo da fuga aparece como incerto |
| Cerro Torre | PODE | Mais espaço para a voz de Maestri e do filho. As datas dos restos de Egger e da morte dele aparecem com as duas versões |

## 4. O que ficou em dúvida ou sem conferir
- **Leitura das fontes:** a ferramenta devolve resumo e trechos. Do livro de Taunay (Gusmão) foi lida cerca de metade.
- **Elcano ou Enrique:** Navarrete, Quirino e Arof Ishak foram lidos por meio de outros autores; do artigo malaio, só o resumo. Os nomes dos asiáticos que chegaram com Elcano vêm de um blog que cita livros, e o texto diz de quem são.
- **Piri Reis:** os livros de Hapgood e McIntosh não abriram. Não há data para a chegada do gelo naquela costa, e o texto diz isso.
- **Gusmão:** os dias 5 e 8 de agosto podem ser duas provas ou duas datas da mesma.
- **Cerro Torre:** não achamos fonte argentina sobre a disputa. A página da PlanetMountain com as declarações de Maestri e Fava não abriu.
- **Tamanho:** entre 773 e 807 palavras em português.
- **Fotos:** em algumas falta no Commons a etiqueta de domínio público dos Estados Unidos. Está dito em `SEGUNDA-LEITURA.md`.

## 5. O que falta e quando chega
- **Lote 3** (mapa de Vinland; primeiros humanos na América): já em trabalho. Até 30/12, 10h, e deve chegar antes.
- **Sobreviventes:** lista de 6 em `../sobreviventes/LISTA.md`, à espera do Alberto.

## 6. Pedidos e perguntas
**Para a Conta 1 (textos já prontos que destoam):**
1. Perfil de Gusmão, 4 línguas: os quatro metros são da prova de 5 de agosto; o dia 8 é outra notícia.
2. Mapas: Elcano voltou "com 18 homens"; são 18 contando com ele. A partida aparece com 240 e com 270 homens.
3. Ficha do Enrique, antes de ir ao ar: o testamento diz "Malega", lido com dúvida como Malaca.

**Para o Alberto:**
1. No Cerro Torre, os alpinistas Garibotti e Cordes dizem também que a foto prova que a câmera não se perdeu, e que a família de Egger recebeu informação errada. Deixei fora, por respeito às famílias. Fica assim?
2. Continuam abertas as duas perguntas do RETORNO-1: as 6 histórias dos Sobreviventes e o tamanho dos casos.
