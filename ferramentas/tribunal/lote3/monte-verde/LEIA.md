# Monte Verde: a idade está em disputa (27/12/2026)
**Nada foi gravado no Webflow nem publicado.** Página: `/accidental-discoveries/monte-verde-mastodon`, item `6b1ee25d884bd409ec94eada`, coleção `6b0aca1b35836e83e4c4dfc8`.
**27/12, à tarde:** o CMS foi lido, `decisoes.json` está preenchido e as filas estão prontas: `monte-verde-correcao.json` (já) e `monte-verde-ligacao.json` (depois da correção e com o caso no ar). Os passos abaixo servem para refazer.

## Passos
1. Ler o CMS (modo `teste`, não muda nada):
```
gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/cms-gravar.yml/dispatches -f ref=main -f 'inputs[arquivo]=ferramentas/cms/fila/dados-2026-5-monte-verde-SO-LER.json' -f 'inputs[modo]=teste'
```
   Esperar o fim (`gh run list -R Alberto-Andrich/was-mapa-dados -w "CMS gravar" -L 1`) e `git pull --rebase --autostash`. **Não usar `dispara.sh` nesta fila:** ele grava.
2. `python3 -B ferramentas/tribunal/lote3/monte-verde/gera.py ver` mostra cada frase com a idade, com 2026, 1997 ou Clovis.
3. `python3 -B ferramentas/tribunal/lote3/monte-verde/gera.py gera` grava `ferramentas/cms/fila/monte-verde-correcao.json`, ou para e diz o que não casou. Acrescentar `com-caso` só se o caso novo for ao ar na mesma publicação.
4. Se parar, preencher `decisoes.json` com o texto exato (com HTML) e repetir. Modelo para cada frase: "tem 14.500 anos" vira "foi datado em 14.500 anos por quem o escavou". Frase já certa vai em `pode_ficar`.
5. Subir a fila e `bash ferramentas/cms/dispara.sh monte-verde-correcao.json fim`. Esperado: 4 vezes "igual". A trava só olha o `corpo`: gravar logo depois de ler.
6. Ver no espelho, claro e escuro, pt e fr. A busca muda sozinha em até 3 horas.

## O que o gerador faz
- Troca a descrição de busca, exigindo o texto antigo.
- Põe "Quantos anos tem Monte Verde?" antes das fontes: o que se dizia, o que está em disputa, o que falta. E 5 fontes novas.
- Troca "um acampamento de 14.500 anos" onde aparecer. **Para** se sobrar qualquer frase com a idade, se o corpo já falar de 2026 ou se não achar o parágrafo das fontes. O corpo real passou.
- `gera.py prova` testa tudo isso com uma página inventada: passou.

## Os dois acertos do RETORNO-3
| Pedido | Conferido por busca em 27/12/2026 |
|---|---|
| Escavação de setembro | Confere: 25 a 27/9, autorizada pelo Conselho de Monumentos, com observadores. A Fundação diz que não achou a cinza. [El Insular](https://elinsular.cl/2026/10/04/monte-verde-la-evidencia-sigue-en-su-lugar/), [Ciencia en Chile](https://www.cienciaenchile.cl/monte-verde-la-evidencia-sigue-en-su-lugar/) |
| Carta de 5/5/2026 | Confere: encabeçada por Michael Waters; Davis e Holliday assinam com ele. São três cartas, de 4 e 5/5: as outras são de Dillehay e de Meltzer. [As três cartas](https://liberalarts.tamu.edu/csfa/wp-content/uploads/sites/14/2026/05/Three-Critiques.pdf), [Live Science](https://www.livescience.com/archaeology/americas/speculation-and-egregious-failure-30-researchers-publish-scathing-critiques-of-study-that-questioned-date-of-early-human-occupation-of-monte-verde-in-chile) |

**Não conferi:** o artigo com os resultados de setembro (não achei) e uma resposta de Surovell à escavação (não achei). Li trechos da busca, não as páginas inteiras.

## Outras páginas que afirmam o mesmo
Procurei "Monte Verde", "14.500" e "primeiros americanos" em `backup-webflow`, nas filas e em `v1`.
| Lugar | Situação |
|---|---|
| Linha do tempo, `det.r67` | Já corrigida em 25/12. Não cita a escavação de setembro, e não precisa. Diz que a costa ficou livre do gelo há uns 16 mil anos; o caso diz "talvez há 17 mil". Não mexi |
| `v1/busca/indice.json` | Repete a descrição velha nas 4 línguas; muda sozinho |
| Estreito de Bering | "há mais de 15 mil anos, os primeiros humanos". Não cita Monte Verde e segue de pé |
| Perfil de Niède Guidon, livro First Peoples in a New World, guias de Lund e do Peruaçu | Falam do debate, sem a idade de Monte Verde. Nada a trocar |
| Corpos que não estão no repositório (Radar, por exemplo) | Não deu para ver |
