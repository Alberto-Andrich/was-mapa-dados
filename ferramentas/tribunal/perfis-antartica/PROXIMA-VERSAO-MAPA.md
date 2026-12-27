# Próxima versão do Mapa da aventura: lista exata de trocas (27/12/2026)
**Feito em 27/12/2026, falta enviar:** ver `ferramentas/mapa-tegetthoff-2026-12-27/resgate/LEIA.md`. Os mini-mapas ficaram na v148, destinos v92 e aventureiros v8. O texto abaixo é o pedido original. São duas coisas para a mesma versão: (A) o ponto de Bellingshausen e (B) o lugar do resgate do Tegetthoff.
A `v111` lê `mapa-rotas-v3.json`, `mapa-paradas-v2.json`, `dados-v8-*`, `exploradores-2-*` e `exploradores-vida-2-*`. Se ela já estiver no ar, criar `mapa-rotas-v4`, `mapa-paradas-v3` e `mapa-aventura-v112`. Se ainda não estiver, ver com quem cuida dela se dá para refazer a v3 e a v2.

## A. Bellingshausen
### A1. `v1/mapa-paradas-v2.json` e `v1/rotas-paradas.json` (rota `bellingshausen`, parada em -2.3, -69.4; aparece 1 vez em cada)
| Língua | Nome hoje → novo | Data hoje → nova | Texto hoje → novo |
|---|---|---|---|
| pt | Primeira vista do continente → À vista do continente | 28 jan. 1820 → 27 jan. 1820 | Barreira de gelo a 69° S, perto de 2° O. → Muito gelo a 69° S, perto de 2° O. A Rússia comemora no dia 28. |
| en | First sight of the continent → Within sight of the continent | 28 Jan. 1820 → 27 Jan. 1820 | An ice barrier at 69° S, near 2° W. → A great deal of ice at 69° S, near 2° W. Russia marks the 28th. |
| es | Primera vista del continente → A la vista del continente | 28 ene. 1820 → 27 ene. 1820 | Barrera de hielo a 69° S, cerca de 2° O. → Mucho hielo a 69° S, cerca de 2° O. Rusia celebra el día 28. |
| fr | Première vue du continent → En vue du continent | 28 janv. 1820 → 27 janv. 1820 | Barrière de glace par 69° S, vers 2° O. → Beaucoup de glace par 69° S, vers 2° O. La Russie retient le 28. |

### A2. Ficha: `ferramentas/mapa-exploradores/fichas/fichas.json` (`feito`) → campo `ft` de `exploradores-2-{pt,en,es,fr}.json`
| Língua | Hoje | Novo |
|---|---|---|
| pt | Avistou a Antártida em 28 de janeiro de 1820, com… | Avistou a Antártida em janeiro de 1820, com… |
| en | Sighted Antarctica on 28 January 1820, with… | Sighted Antarctica in January 1820, with… |
| es | Avistó la Antártida el 28 de enero de 1820, con… | Avistó la Antártida en enero de 1820, con… |
| fr | Aperçut l’Antarctique le 28 janvier 1820, avec… | Aperçut l’Antarctique en janvier 1820, avec… |

O campo `t` do mesmo arquivo é o resumo do CMS: refazer depois de gravar `perfis-antartica-1.json`.

### A3. Lugar da vida: `fichas/vida.json` → `exploradores-vida-2-{pt,en,es,fr}.json` (-2.3, -69.4)
| Língua | Nome novo (sai "primeira vista") | Data nova | Texto novo |
|---|---|---|---|
| pt | Costa da Antártida | 27 jan. 1820 | Em 27 de janeiro de 1820 (28, na data comemorada na Rússia) os russos avistaram muito gelo no que hoje é a plataforma Fimbul. |
| en | Antarctic coast | 27 Jan. 1820 | On 27 January 1820 (the 28th, the date marked in Russia) the Russians sighted a great deal of ice at what is now the Fimbul Ice Shelf. |
| es | Costa de la Antártida | 27 ene. 1820 | El 27 de enero de 1820 (el 28, en la fecha que celebra Rusia) los rusos avistaron mucho hielo en lo que hoy es la plataforma Fimbul. |
| fr | Côte de l’Antarctique | 27 janv. 1820 | Le 27 janvier 1820 (le 28, à la date que retient la Russie), les Russes aperçurent beaucoup de glace à l’emplacement de l’actuelle plate-forme Fimbul. |

A2 e A3: mudar a fonte e rodar `ferramentas/mapa-exploradores/gerar_exploradores.py`; conferir que só Bellingshausen muda.

### A4. `v1/i18n/dados-v8-{en,es,fr}.json`: não precisa
A frase "A rota aproximada dos navios Vostok e Mirny… em 28 de janeiro de 1820" é sobra: o texto da rota em `mapa-rotas-v3.json` hoje é outro e não dá o dia. Em `v1/`, a frase só existe nos dicionários. Pode sair na próxima limpeza.

## B. Resgate do Tegetthoff (rota `payer-tegetthoff`)
Hoje o ponto está em 52,6 E 73,3 N. O resgate foi no cabo Britvin, logo ao sul do estreito de Matochkin, em 24/8/1874 (William Barr, Polar Record). O índice do Open Polar (openpolar.no, registro do artigo de Barr) dá o cabo em **72,713 N, 52,405 E**. O contorno do nosso mapa tem uma ponta de terra em 52,53 E 72,74 N, que combina. O ponto de hoje fica cerca de 66 km ao norte. Lido em trecho de busca; a página não foi aberta.

**Ponto novo: `[52.4, 72.71]`** (no mar, junto ao cabo).
- **Linha (`mapa-rotas-v3.json`):** depois de `[52.6, 73.3]`, que vira ponto de passagem, tirar os 13 pontos de `[52.556, 73.279]` a `[45.413, 72.072]` e pôr `[52.5, 73.0], [52.4, 72.71]`; segue em `[45.243, 72.043]`. São 177 → 166 pontos; `pc` passa de `[[0,57],[1,31],[1,89]]` para `[[0,57],[1,31],[1,78]]`. Testei esse trecho contra o contorno do nosso mapa: nenhum ponto cai em terra.
- **Parada (`mapa-paradas-v2.json`, `rotas-paradas.json`):** só as coordenadas, `52.6,73.3` → `52.4,72.71`. Em `rotas-paradas.json` a data ainda é "1872": deve ser 1874.
- **Mudar junto, para os mapas não discordarem:**
  - Globo: `globo-tempo-dados.json` (`x-payer-tegetthoff`, parada em `st` e linha). O `globo-tempo-1.8.7.js` troca, ao carregar, as frações das 5 paradas por números fixos (`0.0, 0.4475, 0.5603, 0.77, 1.0`): com a linha nova, recalcular.
  - Linha do tempo: `linha-do-tempo-detalhes.json` (`g`, 1 casa).
  - Mini-mapas: perfil de Julius Payer (linha simples e ponto "Pescadores russos"), perfil de Karl Weyprecht (v147 e v148) e guia Terra de Francisco José (destinos v91 e v92). A família aventureiros também traz a rota de Payer. Pedem mini-mapa v149, destinos v93 e aventureiros v9.
- "Posição aproximada" continua certo na ficha.
- Fica como está: "Preso no gelo" em 62,5 E (Weyprecht deu 62°3′ E, 12 km de diferença).
