# Ficha e lugares marcantes dos exploradores (24/12/2026)

Dados do card de cada explorador no Mapa da aventura. Alberto aprovou a ideia em 24/12. Aqui só há dados; o código é de outra tarefa. `teses.json` também.

## Arquivos
| Arquivo | O que é |
|---|---|
| `fichas.json` | 270 fichas: ano de nascimento, morte, se está vivo e o grande feito, em 4 línguas |
| `vida.json` | 1209 lugares marcantes, em 4 línguas |
| `faltas.md` | O que faltou, contradições e datas suspeitas |

## fichas.json
- `nasc_ano`: número. Negativo é antes de Cristo. `null` quando o perfil não diz.
- `nasc_aprox` e `morte.aprox`: `true` pede "c." antes do ano.
- `morte`: `null` para quem está vivo e para quem não tem morte conhecida. **Use `vivo` para separar os dois casos.**
- `morte.lugar`: pode ser `null` (desconhecido, ou só se sabe o país). Já vem pronto quando é desaparecimento: "Desaparecido no Atlântico Norte". Não ponha "em" antes; use um rótulo, como "Local da morte".
- `morte.pais`: país de hoje. É `null` no mar e quando não se sabe.
- `feito`: até 105 letras em português.
- **Idade:** só calcule quando `nasc_aprox` e `morte.aprox` forem `false`, e mesmo assim pode errar em um ano, porque aqui só há o ano. Diga "cerca de". Não há ano zero: de antes para depois de Cristo, tire 1.

## vida.json
- Em ordem de data. `data` às vezes é "infância" ou "hoje".
- 0 a 6 lugares por pessoa: 76 com 6, 69 com 5, 54 com 4, 58 com 3 e 13 com menos de 3.
- O lugar de nascimento não se repete. Exceção: lugares vizinhos em que houve outra coisa (Kew, Freiburg, Annapurna, Montespan, Henne Morte e a reserva de Augusto Ruschi, todos a menos de 20 km).
- Longitudes entre -180 e 180.

## De onde veio
Cópia do CMS de 24/12 (`cms270.json`) com as filas `corrige-*-2026-12-24.json` por cima, e os pontos de `v1/mini/mini-mapa-v136.js`. Quase todas as frases já estão no perfil ou no mini-mapa, nas 4 línguas. Escrevi de novo as frases que não funcionavam sozinhas e os feitos compridos, sem companheiros ou que faltavam.

Coordenadas: mini-mapa, mapas do repositório ou GeoNames local. São aproximadas, pela localidade vizinha: Sikkim, Nalanda, Claygate, Down House, Georges Head, Garden Island, costa da Caramânia, Serra Nevada (Fossett), Suriname, Potonchán, Quinta do Sumidouro, serra da Apucarana e Nova Zelândia (Tupaia).

## O que foi conferido
- 270 fichas e 1209 lugares com as 4 línguas preenchidas.
- Números iguais nas 4 línguas. Restam 14 avisos falsos, como "cerca de 20" e "vingtaine".
- Todo número e todo nome próprio do texto em português aparece no perfil ou no mini-mapa da pessoa. Exceção: Cabo Kennedy em Buzz Aldrin, que está nos perfis de Armstrong e Collins.
- Idade entre 18 e 101 anos, e igual à que o perfil diz.
- País de cada ponto: contorno do mapa contra a cidade mais perto. As diferenças são montanhas e cidades de fronteira, ou defeito do contorno, que dá o Ártico do Canadá à Rússia e El Alto a Fiji. Os 333 pontos no mar, no gelo ou na beira da costa não têm país para comparar; esses foram olhados pelo nome.
- Francês com espaço que não quebra. Nenhum tratamento ao leitor em espanhol.
- Releitura de 45 perfis sorteados, em português, contra a ficha, a linha do tempo e o mapa.

## Mudar uma ficha
Edite o JSON direto, nas 4 línguas. Gente nova: acrescente nos dois arquivos com o mesmo `slug` de `nascimentos.json`.

**Atualização (24/12/2026):** com os lotes W75, Mariette, W75b e W75c são 301 fichas e 297 pessoas com lugares. Em perfis de mais de uma pessoa, ou com morte desconhecida, `nasc_ano` e `morte.ano` podem ser texto nas 4 línguas em vez de número (ver `faltas.md`).
