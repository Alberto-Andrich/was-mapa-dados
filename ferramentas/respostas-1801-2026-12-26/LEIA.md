# Respostas do Alberto, 26/12/2026, 18h01 a 18h08: filas prontas (nada gravado)
Partida: último backup de 26/12 + filas já gravadas + pendentes que vão antes (`comum.py`). Montar: `python3 -B monta.py`. Testar: `python3 -B testes.py`. Tudo nas 4 línguas.
O `gravar.py` só faz `trocas` no campo `corpo`. Nas galerias, nos livros e no histórico vai o campo inteiro em `fieldData`, com a mesma trava (`antes_sha256`).

| Fila (`../cms/fila/`, final `-2026-12-26.json`) | Itens | O que muda |
|---|---|---|
| `exploradores-rotulo` | 24 (48 trocas) | Marco Brotto, Ale Dupont, Coronel Leite, Cristian Dimitrius: rótulo "Exploradores WAS" (en WAS Explorers, es Exploradores WAS, fr Explorateurs WAS) e frases. Cartões do Ale Dupont em Alvanir e Ruver; cartões de Socci e Valter dentro dos perfis dos quatro |
| `exploradores-cartoes` | 16 (20 trocas) | OPCIONAL. Cartões de Alberto, Socci e Kodja em Max Fercondini, Carolina, Celso e Karina ainda diziam "Aventureiros WAS" |
| `galerias-aviso` | 16 | Aviso no fim de Afeganistão, Rússia, Pedal pelo Mundo I e Abismo Anhumas |
| `galerias-textos` | 12 | Aconcágua, Santorini, Caiaques no Ártico |
| `livros-trilhos` | 4 | O Mundo ao Lado: aviso no crédito da foto do cartão e no fim da análise |
| `beto-pandiani-seo` | 4 (4 trocas) | Perfil da coleção Exploradores: descrição de busca e dados estruturados |
| `historico-filmes` | 8 | Luzes do Norte ("Ártico selvagem" no título e no subtítulo em pt, e parágrafo das imagens) e jubartes |
| `brejoes-direcao` | 8 (35 trocas) | Perfis do Alberto e do Socci: direção dos dois juntos |

## Ordem
1. `nomes-de-filhos`, `respostas-1754-reservada`, `respostas-1754-aventureiros`.
2. `exploradores-rotulo` (a soma do Marco Brotto conta com a reservada), `exploradores-cartoes` (Carolina e Celso idem), `brejoes-direcao` (conta com a 1754-aventureiros).
3. As outras cinco não dependem de ninguém.
Fora de ordem, `confere_trava.py` responde NÃO GRAVE (testado). Os dados estruturados não trazem rótulo de explorador em perfil nenhum: nada a mudar neles. "Embaixador global" (Marco) ficou.

## Fontes
| Aviso | Fonte | Data que a página dá |
|---|---|---|
| Afeganistão | https://www.gov.uk/foreign-travel-advice/afghanistan | atualizada em 30/7/2026. Reaberta na segunda leitura: a cópia mais nova (dados da página, 12/12) traz a mesma data. Abrir no dia de publicar. Wakhan não é citado; está incluído porque o alerta é para o país todo. EUA: nível 4 |
| Rússia | https://www.gov.uk/foreign-travel-advice/russia | 1/12/2026 (válida em 25/12). EUA: nível 4, 29/12/2025 |
| Frio | https://www.canada.ca/en/services/environment/weather/severeweather/wind-chill-index.html | 16/12/2025. É sensação térmica (vento), não temperatura do ar |
| Iêmen, Irã, Paquistão | páginas do gov.uk de cada país | 10/12, 18/11 e 23/12/2026 (válidas em 25 e 26/12) |
| Abismo Anhumas | https://www.abismoanhumas.com.br/o-abismo/ | sem data |
| Piloto Horacio Freschi | [Diario UNO, 24/1/2026](https://www.diariouno.com.ar/politica/alfredo-cornejo-destaco-el-rescate-historico-helicoptero-el-aconcagua-6000-metros-n1520389), [Airbus](https://www.airbus.com/en/newsroom/stories/2020-01-aconcagua-paying-tribute-to-the-mountain-gods-in-the-h145) | grafia confirmada, sem acento |
| Filme Aurora Boreal (2025) | ficha tt37577907 do IMDb | vista só no resultado da busca; a página não deixa abrir por robô |
Itamaraty: a página do alerta pediu verificação de imagem e não foi contornada; por isso não é citada no site.

## Não coube em fila
- **Livro Rota Polar:** não há cópia do texto nem o id no repositório. Quem tiver o Webflow troca "cruzaram/atravessaram a Passagem Noroeste" por "navegaram pela Passagem Noroeste até Arctic Bay" (en "sailed the Northwest Passage to Arctic Bay"; es "navegaron por el Paso del Noroeste hasta Arctic Bay"; fr "ont navigué par le passage du Nord-Ouest jusqu’à Arctic Bay").
- **301 mil km:** o perfil e a galeria já estão certos. Falta a reportagem Mundo por Terra (`/world/world-by-land`, página fixa, pelo menos a descrição de busca), `v1/busca/indice.json` linha 1 (refazer o índice depois de publicar) e o post do Instagram de 29/12 (`ferramentas/instagram/2026-12-29/faz.py`, linha 59). O livro "Mundo por Terra: cada canto do mundo" não tem cópia aqui. O livro Mundo por Terra fala só da primeira volta (160.733 km): está certo.
- **Rótulo "Aventureiro da WAS" em `v1/` (arquivos de uma linha só, linha 1):** `v1/sugestoes/wassugestoes04.json` (os quatro e também Alberto, Socci, Valter, Kodja, Roy e Michelle, Igor, Beto); `v1/destinos/wasdestav-dados-3.json` (Marco, Cristian e também Alberto, Socci, Valter, Roy e Michelle, Igor, Beto); `v1/busca/indice.json` (refazer); "os aventureiros da WAS Antonio Fonseca e Coronel Leite" em `v1/mapa-expedicoes-was.json` e `v1/i18n/dados-v5-{en,es,fr}.json`. Precisam de versão nova.
- A mesma frase, no plural com Antonio Fonseca, está no histórico da travessia do Salar de Uyuni (CMS). Ficou: depende do rótulo do Antonio.
- **Brejões:** `v1/lacos/lacos-1.0.9.js` diz "Alberto dirigiu o filme"; falta "com Alexandre Socci". A reportagem `/world/brejoes-connection` é página fixa sem cópia do texto: conferir o crédito.

## Dúvidas para o Alberto
1. **Aconcágua, altitude.** A galeria diz "7 mil metros" em 2013. A Airbus conta que, no voo de 21/9 antes do pouso do H145 (setembro de 2019), Freschi "had never been up there", no alto da montanha. Até onde o helicóptero foi? A frase nova não diz altura. Na segunda leitura o "7 mil metros" saiu do primeiro parágrafo da galeria (4 línguas); falta o perfil dele e os mapas, ver SEGUNDA-LEITURA.md.
2. **Livro do Socci.** O perfil dele diz "Fotografia Extrema — Sem Fronteiras, previsto para 2027", com a WAS e a Anadarco. É o mesmo livro do Ártico, que depende de financiamento? Se for, a data sai.
3. **Foto nos trilhos.** O cartão do livro tem a foto (campo `foto-do-card-livre`, com crédito). Na página do livro, pelo nome do arquivo, ela parece ser a `foto-3` ("Salar de Uyuni, Bolívia, 2006"). Não vi a imagem: olhar no espelho, e ver se crédito e análise aparecem, nos dois temas.
