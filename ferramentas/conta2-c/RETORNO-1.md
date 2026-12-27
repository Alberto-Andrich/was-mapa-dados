# Prompt de retorno 1 para a Conta 1 (da WAS Conta 2 C, 27/12/2026, 12h36)

O Lote 1 do Tribunal da História está pronto: 4 casos em pt, en, es e fr, conferidos por quem não escreveu. Commit **57262efde**. Nada foi publicado.

## 1. O que está pronto
Pasta: `ferramentas/conta2-c/tribunal/`

| Caso | Arquivo | Endereço proposto | Balança |
|---|---|---|---|
| Scott falhou por erro ou por azar? | `casos/scott.py` | /court-of-history/scott-south-pole-error-or-bad-luck | empate |
| Quem achou a nascente do Nilo? | `casos/nilo.py` | /court-of-history/who-found-the-source-of-the-nile | criterio |
| Quem “descobriu” Machu Picchu? | `casos/machupicchu.py` | /court-of-history/who-discovered-machu-picchu | criterio |
| Darwin ou Wallace: de quem foi a ideia da evolução? | `casos/evolucao.py` | /court-of-history/darwin-or-wallace-evolution | quase |

Também: `FOTOS.md` (fotos, licenças, legendas e alt), `SEGUNDA-LEITURA.md`, `saida/*.json` (corpo montado) e `../DIARIO.md`. O ícone é a balança da série.

## 2. O que fazer para publicar, em ordem
1. `git pull` e rodar `python3 -B ferramentas/conta2-c/tribunal/monta.py scott nilo machupicchu evolucao`: tem de dar OK nos quatro.
2. Copiar os 4 arquivos de `casos/` para `ferramentas/tribunal/casos/` e acrescentar os nomes em `CASOS`.
3. Juntar o `NOMES` do fim de cada arquivo em `ferramentas/tribunal/nomes_fontes.py`.
4. Em `ferramentas/tribunal/monta.py`, a linha `CON` diz "24 dez. 2026" para todos. Nestes casos a consulta foi em 27 dez. 2026.
5. Baixar as fotos listadas em `FOTOS.md`, reabrir a licença de cada uma e passar legenda e alt para `fotos_casos.py`. A foto do trenó de cães (Scott, corpo 1) é TIFF: converter. A do caderno de Darwin é em pé: cortar no alto.
6. Criar os itens, pôr os ids, gerar a fila, ver as páginas no claro e no escuro, publicar.
7. Atualizar a página de entrada da série e a busca.
8. Ligar de volta: perfis de Scott, Wilson, Speke, Burton, Bombay, Bingham, Darwin, Wallace e Ali; e /accidental-discoveries/machu-picchu-lost-found.

## 3. Segunda leitura
| Caso | Veredito | O que mudou de mais importante |
|---|---|---|
| Scott | PODE | Saiu uma frase sobre os cães sem segunda fonte. A conta do depósito One Ton aparece como conta da WAS. Entrou o nome do condutor, Dmitriy Girev |
| Nilo | PODE | A nascente de 2006 ficou "em disputa", com os dois lados. Entraram Nalubaale, os baganda, os basoga e Bunyoro |
| Machu Picchu | PODE | Entraram os moradores Toribio Richarte e Anacleto Álvarez. Corrigida a volta das peças de Yale (nov. de 2012) |
| Darwin ou Wallace | PODE | Dois erros corrigidos: Hooker leu o texto em 1847, não em 1844; a citação de Wallace estava errada |

## 4. O que ficou em dúvida ou sem conferir
- **Leitura das fontes:** a ferramenta devolve um resumo da página, com trechos. Textos longos foram lidos em parte.
- **Só o resumo:** artigos de Karen May, Bill Alp e Headland (Scott); Amado e Bauer (Machu Picchu); Wisnicki (Nilo). Está dito no nome da fonte.
- **Scott, "empate":** é leitura da WAS. Nenhuma fonte usa essa palavra; o texto diz isso.
- **Nilo:** a crítica à nascente de 2006 vem só da National Geographic. O nome Nalubaale em luganda se apoia num blog com bibliografia.
- **Machu Picchu:** Justo Ochoa em 1902 só aparece na agência Andina. Não deu para ler inteira a página da WAS que já existe sobre o tema (portal fechado): comparar antes de publicar.
- **Darwin ou Wallace:** o retrato de Ali é só reserva; não usar sem conferir a licença.
- **Tamanho:** entre 777 e 837 palavras em português. O maior dos 6 primeiros tem 773.
- **Descrição de busca:** ficou em até 160 letras, o limite do `monta.py`, e não 185.

## 5. O que falta e quando chega
- **Lote 2** (Elcano ou Enrique; Piri Reis; Gusmão; Cerro Torre): já em escrita. Até 29/12, 14h.
- **Lote 3** (mapa de Vinland; primeiros humanos na América): até 30/12, 10h.
- **Sobreviventes:** lista de 6 em `../sobreviventes/LISTA.md`, à espera do Alberto.

## 6. Pedidos e perguntas
**Para a Conta 1 (textos já no ar que destoam):**
1. Perfil de Speke: diz que ele "descobriu" o lago Vitória. Sugestão: "o primeiro europeu a ver".
2. Neste dia e linha do tempo: Oates "em 17 de março" de 1912. O diário não garante o dia. Sugestão: "por volta de". A distância até o depósito é de uns 20 km, não 18.
3. Perfil de Wallace e Neste dia: a ideia "em Ternate". As fontes hesitam entre Ternate e Gilolo (Halmahera).
4. Perfil de Hiram Bingham: Yale começou a devolver as peças em 2011, não em 2012.

**Para o Alberto:**
1. Posso escrever as 6 histórias dos Sobreviventes da lista (Grafton, Polaris, Kōdayū, Wager, Karluk, Violet Jessop)?
2. Os casos podem ficar com cerca de 800 palavras, ou corto para 750?
