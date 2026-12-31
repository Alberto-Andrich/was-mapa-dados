# Ligações internas do relato do Aconcágua (preparadas em 31/12/2026)
**APLICADAS e no OFICIAL desde 31/12/2026, 13h58 e 14h: as 3 filas (perfis, guia, galeria). NÃO aplicada: a ligação no relato do Silvio, que exige ensaio com 0 falhas. O que segue foi escrito antes.**

Nada foi gravado nem publicado. Destino: `/world/hanging-over-aconcagua` (en, es e fr com `/en`, `/es`, `/fr`).
**O relato está liberado:** não está em `EM_LEITURA` em `worker/porteiro.js` (cópia local), e o BASTAO diz que foi para o oficial em 30/12, 11h16. O oficial não foi aberto para conferir.

| # | Ligação | Já existe? | Onde fica | Arquivo |
|---|---|---|---|---|
| 1 | Perfil do Alberto → relato | Não | CMS, coleção `64deae254b5dc28b3180428d`, item `64deae264b5dc28b318046fb`, campo `corpo`, fim do parágrafo do Aconcágua em "Quem é" | `aconcagua-ligacoes-perfis.json` |
| 2 | Perfil do Celso → relato | Não | mesma coleção, item `64deae264b5dc28b31804700`, campo `corpo`, fim do parágrafo do voo em "Na World Adventure Society" | `aconcagua-ligacoes-perfis.json` |
| 3 | Guia → relato | Não | CMS, coleção `6b0837c81c01a8c7356ac72e`, item `6b08534b6a462c6b86fb4629`, campo `corpo`, seção Galeria, ao lado do cartão da galeria | `aconcagua-ligacoes-guia.json` |
| 4 | Galeria → relato | Não | CMS, coleção `64deae254b5dc28b318043cd`, item `64deae264b5dc28b318046ce`, campo `descricao-rte`, última linha | `aconcagua-ligacoes-galeria.json` |
| 4b | Relato → galeria | **Sim** | "Veja também" do relato, nas 4 línguas | nada a fazer |
| 5 | Relato do Silvio → relato | Não | arquivo no Worker, "Veja também", último item | pasta `silvio/` |

## Textos ([ ] = o link)
| # | Português | Inglês | Espanhol | Francês |
|---|---|---|---|---|
| Título | Pendurado na porta, sobre o Aconcágua | Hanging out of the door, over Aconcagua | Colgado de la puerta, sobre el Aconcagua | Suspendu à la porte, au-dessus de l’Aconcagua |
| 1 | Ele conta esse voo no relato [título]. | He tells the story of that flight in [título]. | Él mismo cuenta ese vuelo en el relato [título]. | Il raconte ce vol dans le récit [título]. |
| 2 | Alberto conta como foi no relato [título]. | Alberto tells the story in [título]. | Alberto cuenta cómo fue en el relato [título]. | Alberto le raconte dans le récit [título]. |
| 3, etiqueta | Relato · Março de 2013 | First-hand account · March 2013 | Relato · Marzo de 2013 | Récit vécu · Mars 2013 |
| 3, texto | Alberto Andrich conta o voo de 25 de março de 2013, de porta aberta, em torno da montanha. | Alberto Andrich tells the story of the flight around the mountain on 25 March 2013, with the door open. | Alberto Andrich cuenta el vuelo del 25 de marzo de 2013, con la puerta abierta, alrededor de la montaña. | Alberto Andrich raconte le vol du 25 mars 2013, porte ouverte, autour de la montagne. |
| 3, botão | Ler o relato › | Read the account › | Leer el relato › | Lire le récit › |
| 4 | Leia o relato deste voo: [título]. | Read the story of this flight: [título]. | Lea el relato de este vuelo: [título]. | Lisez le récit de ce vol : [título]. |
| 5 | [título] | [título] | [título] | [título] |

Nenhuma frase nova fala de altitude. O cartão do guia usa uma foto do voo que o guia já mostra (Alberto Andrich / WAS).

## Passos: 1 a 4 (CMS)
1. Copiar os três `aconcagua-ligacoes-*.json` para `ferramentas/cms/fila/`.
2. Em cada um: "CMS gravar" em `teste`; depois `python3 ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>`; gravar só com PODE GRAVAR.
3. Se der NÃO GRAVE, alguém mudou o texto: refazer com `monta.py` sobre a cópia nova. Não forçar.
4. Publicar só o espelho e conferir nas 4 línguas. O oficial fica para quem está com o bastão.

**Desfazer:** a fila `desfaz-` de mesmo nome, pelo mesmo caminho. Ela só vale se nada mais mudar no campo depois. Na galeria, se o Webflow reescrever o HTML do texto, a trava recusa: usar a cópia do teste.

## Passos: 5 (Silvio)
1. Copiar os 5 arquivos de `silvio/` para `v1/series/relatos/` (são nomes novos; nada é substituído).
2. Em `worker/corpos.js`, trocar `buried-in-antarctic-ice-1.0.3-` por `buried-in-antarctic-ice-1.0.4-` (aparece uma vez). Rodar o ensaio da abertura: 0 falhas.
3. No rodapé da página do relato do Silvio, no Webflow, trocar o número do `relatos-1.0.X.js` por `relatos-1.0.5.js`. Ler o rodapé antes e guardar cópia. O do Aconcágua pode ficar no 1.0.4.
4. Publicar o espelho e conferir. O espelho usa o rodapé; o oficial usa o `corpos.js`.

**Desfazer:** voltar os dois números. Os arquivos antigos continuam lá.
**Atenção:** o Silvio ainda pode mandar correções (prazo de 31/12, 14h). Se vierem antes, juntar tudo no mesmo 1.0.4.

## Conferido
- Português no espelho, 31/12: os pontos 1, 2, 4 e 5 ainda não têm o link. O guia foi visto em inglês e também não tem. O relato abre em francês e já aponta para a galeria.
- Nas cópias locais, os textos dos pontos 1 a 4 não têm o link em nenhuma das 4 línguas; no arquivo do Silvio, também não.
- Simulação local das 3 filas e das 3 `desfaz-`, com a trava: PODE GRAVAR em todas, e o desfazer devolve o texto de antes.
- Cartão do guia desenhado no Chrome local com o CSS guardado do modelo e uma base aproximada: 2 colunas em 1440 px, 1 em 390 px.

## Dedução, a confirmar no `teste`
- Que o CMS está hoje como nas cópias (a última cópia mais a última fila gravada). Do Celso não há cópia depois da `celso-cavallini-2`; foi usado o texto da própria fila.
- Que o rodapé da página do Silvio ainda chama o `relatos-1.0.3.js`.
- A aparência final do cartão, no espelho.

## Achados fora do pedido (nada foi mexido)
- Galeria do Aconcágua: em inglês e espanhol, o campo `guia-do-lugar` estava vazio na cópia local; em português e francês, preenchido. Pode faltar o cartão do guia nessas duas línguas.
- Perfil do Alberto em francês: no CMS, os links antigos não têm `/fr` (ex.: `/destinations/aconcagua`). Pode haver script que corrige; não foi conferido.
