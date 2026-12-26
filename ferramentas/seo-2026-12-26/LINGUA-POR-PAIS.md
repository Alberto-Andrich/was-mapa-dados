# O site abre na língua do país (decisão do Alberto, 25/12/2026, 23h10)
> "Eu quero que abra no idioma falado por cada país. Para países que não falam um dos idiomas disponíveis, o site deve abrir em inglês."

Sem faixa. Vale só para a entrada (`/`), a partir da abertura: 31/12/2026, 23h59 UTC (20h59 em Brasília). **Nada foi aplicado:** está em `porteiro/porteiro.js`, com `ENTRADA = true`.

## Como decide, nesta ordem
1. Robô de busca, leitor de prévia e pedido sem língua: `/` em português.
2. Clique de dentro do site, ou script lendo a página: nunca desvia.
3. Escolha feita no menu (`was_lg`): vale ela, em qualquer país.
4. Língua do país. País fora das listas, Tor (`T1`), desconhecido (`XX`) ou sem código: inglês. O aparelho não conta: um brasileiro nos Estados Unidos vê inglês e troca no menu.
5. **Só em 11 países** o aparelho decide, e só entre as línguas da tabela: vale a primeira delas na lista do aparelho. Sem nenhuma, a primeira da tabela.

| País | Línguas | Sem sinal do aparelho | Por quê |
|---|---|---|---|
| Canadá | en, fr | inglês | CLDR: en 87%, fr 29% |
| Suíça | en, fr | inglês | uso regular: en 45%, fr 39% (governo suíço, 2019). O inglês não é oficial lá |
| Bélgica | fr, en | francês | OIF: 76% falam francês; CLDR: en 59%. O inglês não é oficial lá |
| Camarões | fr, en | francês | CLDR: fr 68%, en 38% |
| Burundi | fr, en | francês | OIF: fr 9%; CLDR: en menos de 1% |
| Maurício | fr, en | francês | CLDR: fr 73%, en 72%, quase empate |
| Ruanda | en, fr | inglês | censo de 2022, sabem ler: en 21%, fr 8% |
| Seicheles | en, fr | inglês | língua do governo e do comércio. O CLDR diz o contrário (fr 53%, en 38%) |
| Vanuatu | en, fr | inglês | CLDR: en 83%, fr 31% |
| Porto Rico | es, en | espanhol | CLDR: es 87%, en 49% |
| Guiné Equatorial | es, fr, pt | espanhol | CLDR: es 87%, fr 29%, pt quase zero |

Lista completa, com os 249 códigos da ISO 3166-1: **`lingua/TABELA.md`**. Português 8, espanhol 20, francês 37, aparelho decide 11, inglês 173.

## Casos discutíveis
**Decididos pelo Alberto em 26/12/2026, 07h16.** Só o Líbano mudou (era inglês). Para mudar um país: mover o código de lista em `porteiro/monta.mjs` e em `lingua/dados.mjs`, e rodar os dois.

| País | Decisão | O que se sabia |
|---|---|---|
| Macau | inglês | O português é oficial, mas o censo de 2021 dá 22,7% para o inglês, e o CLDR dá 2,3% para o português |
| Marrocos, Argélia, Tunísia, Mauritânia | francês | Não é oficial, mas é a mais falada das nossas (36%, 33%, 52% e 13%, OIF) |
| Líbano | **francês** | Só o árabe é oficial. Quase empate: en 40%, fr 38% |
| Bélgica e Suíça | aparelho decide | Pela regra ao pé da letra (só o francês é oficial) abririam sempre em francês, também para quem fala holandês ou alemão |

**Resolvidos pela regra:** Timor-Leste, português (oficial; 59% dos jovens alfabetizados leem português e 19% inglês, censo de 2022, lido em reportagem). Luxemburgo, francês (92%, OIF). Andorra, espanhol (a oficial é o catalão; es é a língua materna de 43%). Haiti, francês (oficial, 42%). Madagascar, francês (o CLDR ainda marca o inglês como oficial). Mali, Burkina Fasso e Níger, francês: mudaram o estatuto da língua há pouco, mas segue a mais falada das nossas. Belize, Gibraltar, Filipinas e Estados Unidos, inglês. Saara Ocidental e Vaticano, sem dado no CLDR, inglês.

## O teaser não mudou
Tem listas próprias (`PAIS` e `MISTO`) e continua com elas. Diferenças para o site:

| País | Teaser | Site |
|---|---|---|
| Argélia, Marrocos, Tunísia, Luxemburgo, Líbano | francês se o aparelho começar em francês; senão, inglês | francês |
| Mauritânia, Terras Austrais Francesas | inglês | francês |
| Camarões | francês | aparelho: fr ou en |
| Porto Rico, Guiné Equatorial | espanhol | aparelho decide |
| Canadá, Suíça, Bélgica, Burundi, Ruanda, Maurício, Seicheles, Vanuatu | francês só se for a **primeira** língua do aparelho; senão, inglês | olha a lista inteira do aparelho; sem sinal, a coluna da primeira tabela |

## Menu 3.60 e a escolha da pessoa
- Escolher PT grava `was_lg=pt` por 30 dias, no computador e no celular (navegador de verdade, 144 de 144). Em todos os países, quem tem essa escolha fica em português.
- No teaser, o cookie também só é gravado no **clique** nos botões de língua. O desvio automático não grava nada, e nenhum outro arquivo de `v1/` grava. Não há como uma língua errada ficar presa sozinha.
- **Por que o menu vai antes:** sem o 3.60, quem está fora, escolhe PT e depois digita o endereço volta à língua do país.
- **Limites:** com cookies bloqueados acontece o mesmo. O Safari costuma apagar em 7 dias este tipo de cookie (não testei). Quem usa o endereço antigo `pt.worldadventuresociety.org` de fora do Brasil também cai na língua do país.

## Conferido
| Pergunta | Resposta |
|---|---|
| Muda algo para o público antes da hora? | Não. 18.288 pedidos, todos os países, até 1 milésimo antes: iguais ao porteiro de hoje. A exceção já conhecida são alguns leitores do Google e de assistentes de IA na entrada do teaser |
| O link secreto já mostra? | Sim, sem fazer nada. No Brasil abre em português; `/?ensaio-lingua=FR` finge a França (ou US, AR, JP). Digitar o endereço, não clicar. Se você já escolheu língua no menu, vale a escolha: usar janela anônima, abrindo antes o link secreto |
| Laço de desvio? | Não. Só `/` desvia, e `/en`, `/es` e `/fr` nunca desviam no porteiro. Falta ver o Webflow: o desvio automático do painel Localize tem de estar desligado |
| Cópia na borda na língua errada? | Não. O desvio vem antes da cópia e não é guardado; cada endereço tem a sua |
| `/en`, `/es`, `/fr` e páginas de dentro | Abrem na língua do endereço, em todos os países |

Teste: `testes/lingua_teste.mjs`, 48.815 de 48.815 (Worker de verdade, sem rede). `testes/roda.sh`: TUDO CERTO.
**Consertado no caminho:** o navegador de dentro do Telegram no Android e os celulares da marca Cubot passavam por robô por causa do nome, e veriam português. O nome usado pelo Telegram é de memória; não achei fonte.

## Google, em 3 linhas
1. O Google não perde nada: seu robô lê `/` em português e cada língua no próprio endereço, porque [não manda língua](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages) e nós o reconhecemos pelo nome.
2. O x-default deve ser `/`: o Google o [recomenda](https://developers.google.com/search/docs/specialty/international/localized-versions) para entradas que desviam sozinhas. Se o porteiro escrever as etiquetas (`HREFLANG`, ainda desligado), já sai assim; se for o Webflow, conferir.
3. O Google [desaconselha](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) desviar pela língua presumida. O risco é pequeno aqui, porque só a entrada desvia; por isso as etiquetas entre as 4 línguas importam mais.

## Desligar
`const ENTRADA = false;` em `worker/porteiro.js` e enviar. Vale na hora: o desvio nunca fica guardado.

## Fontes
[Unicode CLDR 49.1.0](https://github.com/unicode-org/cldr-json) (todos os países; tem falhas, por isso os casos acima) · [OIF 2022](https://observatoire.francophonie.org//wp-content/uploads/2022/03/Francophones-stats-par-pays-2022.pdf) · [Suíça](https://swissinfo.ch/eng/society/the-swiss-become-even-more-multilingual/46315082) · [Macau](https://www.plataformamedia.com/en/2022/06/17/what-languages-are-spoken-in-macau/) · [Ruanda](https://en.wikipedia.org/wiki/Languages_of_Rwanda) · [Seicheles](https://www.wikipedia.org/wiki/Languages_of_Seychelles) · [Timor-Leste](https://seasia.co/2026/08/11/why-timor-leste-chose-portuguese-as-an-official-language) · [códigos XX e T1](https://developers.cloudflare.com/support/network/configuring-ip-geolocation). Suíça, Macau, Ruanda, Seicheles, Timor e os códigos: lidos no resumo da busca, não na página inteira.
