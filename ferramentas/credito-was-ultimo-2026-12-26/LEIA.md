# Crédito com a WAS sempre por último (Alberto, 26/12/2026, 21h20 e 21h23)
**Nada foi gravado nem publicado. Segunda leitura feita: ver SEGUNDA-LEITURA.md.**
Regra (`regra.py`): "Roy Rudnick e Michelle Weiss / Mundo por Terra / WAS" (aqui a WAS entra onde faltava) e todo "X / WAS / Projeto" vira "X / Projeto / WAS". "Igor Bely / Rota Polar" sem WAS também ganha a WAS (decisão das 19h44, "em todas"). Fora isso, a WAS não é acrescentada: "Alexandre Socci / Rota Polar" sem WAS fica como está, até ele responder. Só crédito com barra: texto corrido, títulos e autoria de livro não mudam.

## Ordem de aplicação
1. Copiar `v1-novos/` para `v1/` **e `i18n-novos/legendas/` para `i18n/legendas/`** (arquivo novo `world_polar-route-2.json`) e esperar 200 nos `.json`, `.js` e `.webp`.
2. Trocar as linhas de script (tabela abaixo), com `waslegendas` primeiro: é ela que mantém a tradução das legendas fixas.
3. Gravar as 5 filas. Cada uma: `gravar.py` em teste, `../uma-foto/confere_trava.py`, gravar só com PODE GRAVAR. Nenhuma depende da outra.
4. Trocar os textos fixos de `paginas-estaticas.json`.
5. Publicar o espelho, olhar no claro, no escuro e no celular; depois o oficial. Por fim, refazer o índice da busca.

## Versões novas de `v1/`
| Novo | Sai | Onde | O que muda | sha384 |
|---|---|---|---|---|
| `legendas/wascredcards-14.json` | wascredcards-13.json | waslegendas | ordem do crédito da Rota Polar | `sha384-7obSfWZZgVkGlHiJ/o7lV7irqp8TrrCswyYLVj2PGbwmpYXEFgmKdnHSY9qkYQqt` |
| `legendas/waslegendas-1.0.27.js` | waslegendas-1.0.26.js | script registrado waslegendas (site) | crédito dos cartões (texto pronto "mpt") e tradução das legendas fixas | `sha384-V+DyIY2Dj9RRx/EDqOERtWIdwE55POeJXLmS1iDcgWAK0IVv/KX15roYwJPsMLT7` |
| `livros/wasmos50.json` | wasmos49.json | wasmosaicolivros-1.2.51.js | créditos | `sha384-q+AQqTnBDW/8TegQVV7+OICQjkdrrSZU6eP9zdGm8EIIEBWkGTa+pLaLJzy3Nmjo` |
| `livros/wasmosaicolivros-1.2.51.js` | wasmosaicolivros-1.2.50.js | script registrado wasmosaicolivros (Biblioteca, Grandes exploradores, Destinos, Rota Polar) | dados novos; "e" vira and, y, et | `sha384-hKhB796UmiJTtOqj4zew6nAQcWV2UTxBoYCnQxxm43eLDS4FjavDl81Dzm3TRmEU` |
| `livros/wasmos6-2.json` | wasmos6.json | wasmosaicolivros-1.2.5.js | créditos | `sha384-ITXW44PKY+/Q+8zZBdiYJivhwm6cMBoOe2fCBL3DmFt9wpNxgmMjM/UVIpIrj4qD` |
| `livros/wasmosaicolivros-1.2.5.js` | wasmosaicolivros-1.2.4.js | livros-home (home) | dados novos; "e" vira and, y, et; créditos em francês, que saíam em português | `sha384-okASSsFpOww9AI+/U7Wr39ciVyBan5jfnsGBklau4tb6SyZzWZQT3DGLZ5HwXdTn` |
| `home/livros-home-1.0.4.js` | livros-home-1.0.3.js | home, rodapé, <script id="was-livros-home-js"> | chama o mosaico novo | `sha384-7zDq+WpYLr8tT0bos9PNn+2wpWhnNWMJ+5KQq1nzXd/w/7TfJ4k3ZFRRu/C8vrva` |
| `livros/perfil-livros-1.0.7.js` | perfil-livros-1.0.6.js | modelo Aventureiros, rodapé | chamava wasmosaicolivros-1.2.49.js; passa ao mosaico novo | `sha384-8DVU9H+e/+CjdBA3hyw2KBQOT+2MU6hfwl6Mg+PSogLcL1wd24GRIgEBihhSHCR7` |
| `livros/perfil-livros-explorador-1.0.5.js` | perfil-livros-explorador-1.0.4.js | modelo Grandes exploradores, rodapé | chamava wasmosaicolivros-1.2.49.js; passa ao mosaico novo | `sha384-yVmnEZzI+0QkQMnYMSOpKTwX/fbIqdFH3PQd/tvAFc2gilLURSJJNHEIjcZY74Mt` |
| `livros/reportagem-livros-1.0.4.js` | reportagem-livros-1.0.3.js | script registrado reportagemlivros (Rota Polar) | chamava wasmosaicolivros-1.2.49.js; passa ao mosaico novo | `sha384-3HdkB/Y0J4wIwWDP2qaOw0BO3R683gfT1ctvvXHTdn22OtrW/9ErxYka4qJyT5H5` |
| `biblioteca/bib-complemento-1.0.4.js` | bib-complemento-1.0.3.js | script registrado bibcomplemento (Biblioteca) | chamava wasmosaicolivros-1.2.49.js; passa ao mosaico novo | `sha384-zPlsNcN0yz0ewNa+Bf4od3lQg1utpsSlwq5Lte9xCOzs6zEMCk9bSb2tcY++spdT` |
| `site/wasmosaico-1.0.9.js` | wasmosaico-1.0.8.js | home, elemento 33052793-ae7c-236c-2a26-1f9da0f724f6 | 11 créditos de Roy e Michelle e a Rota Polar | `sha384-ODmKwM/dWZ9R9wsY/4U8FSQkn5kcuDfjaR1Nvfyr0XgpHwSU0w/lwGXQkaL80Ar4` |
| `home/wasreportagenshome-1.1.11.js` | wasreportagenshome-1.1.10.js | home, script registrado wasreportagenshome (faixa hoje oculta atrás do rodízio) | crédito de Mundo por Terra e da Rota Polar (Igor Bely), 4 línguas | `sha384-YKolXJSBwIr3rAAKLcLD5gQc92ygutBQW367KyKQbKMX7WRXVGuKiZ0/jBRmZ8zB` |
| `linha-do-tempo/linha-do-tempo-1.10.2.js` | linha-do-tempo-1.10.1.js | home, embed 5dc554ad-87d5-9c37-ce6e-cb8e1a700152 (F='linha-do-tempo-...js') | 2 fatos de Mundo por Terra e 1 da Rota Polar (Igor Bely) | `sha384-jEkcbSUcYNS3MHEy8Sr+kxC9rYjxP/OobyNRL1o9JaHJEtvOVCAPjEfxFH1q9cH+` |
| `infograficos/infograficos-1.0.1.js` | infograficos-1.0.0.js | script registrado wasinfograficos (Rota Polar e World by Land) | 80 imagens novas (Três barcos não muda) | `sha384-t6oKujgo7S7ieJ1XTdVzD5ZniYSyyTjxskUF0mz6bikbYmKdS+6Fle5ySkSMHfkZ` |
| `teaser/teaser-3.1.20.js` | teaser-3.1.19.js | OPCIONAL: teaser, sai do ar em 31/12 | 10 fotos do mosaico e 2 reportagens | `sha384-wdKcnhP/UDq5AmZVkut2Yuq1Bh74+PcVzPvTxDvIlmHF5guHat0W9eR5hXwMhFoJ` |
- "Sai" é a versão mais alta do repositório: conferir a que está no ar. Só `waslegendas`, `wasmosaicolivros`, `wasmosaico` e `infograficos` foram conferidas com o registro da 16ª rodada.
- **`perfil-livros`, `perfil-livros-explorador`, `reportagem-livros` e `bib-complemento` ainda chamavam o mosaico 1.2.49**, com "Igor Belly / Rota Polar". Trocar só o script registrado não bastava.
- Home: `wasmos6-2` também corrige "Igor Belly" para "Igor Bely" e põe em francês os créditos dos livros, que saíam em português em /fr.
- Linha do tempo: o crédito é acertado no carregamento; o arquivo de 6,8 MB não foi copiado.
- Infográficos: 80 imagens novas, nome com "-2". "Três barcos" não tem crédito com barra e fica igual. Só o crédito muda na imagem.
- Legendas traduzidas da Rota Polar: `i18n-novos/legendas/world_polar-route-2.json` (46 créditos do Igor Bely com WAS, en e es). A `waslegendas` 1.0.27 já chama esse arquivo; se ele faltar, volta sozinha ao antigo.
- **Rodapé do modelo Aventureiros:** trocar só `perfil-livros-1.0.6.js` por `perfil-livros-1.0.7.js` e o `integrity`. A linha `<style>.av2-sub{...padding-inline:20px}` e o mini-mapa ficam.
- Teaser: opcional, sai do ar em 31/12. A entrada do domínio oficial é `worker/teaser-html.js`, que chama a 3.1.19: para trocar, é preciso gerar esse arquivo de novo com `ferramentas/teaser/porteiro_html.mjs`.
- `worker/`, mini-mapas, Mapa da aventura e globo: nenhum crédito destes. Nada foi tocado neles.

## CMS, item a item
"Trocas" soma as 4 línguas. A última coluna é o português de hoje.
| Fila | Item | Campo | Trocas | Hoje |
|---|---|---|---|---|
| `credito-was-ultimo-aventureiros` | igor-bely | `corpo` | 20 | Foto: Igor Bely / WAS / Rota Polar; Fotos: Igor Bely / WAS / Rota Polar |
| `credito-mundo-por-terra-aventureiros` | roy-rudnick-e-michelle-weiss | `corpo` | 20 | Foto: Roy Rudnick e Michelle Weiss / WAS / Mundo por Terra; Fotos e vídeos: acervo de Roy Rudnick e Michelle Weiss / Mundo por Terra |
| `credito-was-ultimo-aventureiros` | karina-oliani | `corpo` | 16 | Foto: Alexandre Socci / WAS / Green Pixel; Fotos: Alexandre Socci / WAS / Green Pixel |
| `credito-was-ultimo-aventureiros` | beto-pandiani | `corpo` | 20 | Foto: Igor Bely / WAS / Rota Polar; Fotos: Igor Bely / WAS / Rota Polar |
| `credito-was-ultimo-aventureiros` | alexandre-socci | `corpo` | 16 | Foto: Alexandre Socci / WAS / Rota Polar; Alexandre Socci / WAS / Rota Polar; (foto do cartão da reportagem: Igor Bely / WAS / Rota Polar |
| `credito-was-ultimo-livros` | rota-polar | `creditos-do-mosaico` | 4 | Fotos: Igor Bely / WAS / Rota Polar |
| `credito-mundo-por-terra-livros` | mundo-por-terra-cada-canto-do-mundo | `creditos-do-mosaico` | 4 | Fotos: Roy Rudnick e Michelle Weiss / WAS / Mundo por Terra |
| `credito-mundo-por-terra-livros` | mundo-por-terra-onde-terminam-as-estradas | `creditos-do-mosaico` | 4 | Fotos: Roy Rudnick e Michelle Weiss / WAS / Mundo por Terra |
| `credito-mundo-por-terra-livros` | mundo-por-terra | `credito-da-foto-do-card` | 4 | Foto: Roy Rudnick e Michelle Weiss / WAS / Mundo por Terra |
| `credito-mundo-por-terra-livros` | mundo-por-terra | `creditos-do-mosaico` | 4 | Capa e fotos: Roy Rudnick e Michelle Weiss / WAS / Mundo por Terra |
| `credito-mundo-por-terra-livros` | jupiters-travels | `creditos-do-mosaico` | 4 | Fotos: Roy Rudnick e Michelle Weiss / WAS / Mundo por Terra |
| `credito-mundo-por-terra-livros` | in-siberia | `creditos-do-mosaico` | 4 | Fotos: Roy Rudnick e Michelle Weiss / WAS / Mundo por Terra |
| `credito-mundo-por-terra-livros` | lusage-du-monde | `creditos-do-mosaico` | 4 | Fotos: Roy Rudnick e Michelle Weiss / WAS / Mundo por Terra |
| `credito-was-ultimo-livros` | um de rota-austral, rota-boreal, travessia-do-drake (77175) | `credito-da-foto-do-card` | 4 | Foto: Igor Bely / WAS / Rota Polar |
| `credito-was-ultimo-livros` | um de rota-austral, rota-boreal, travessia-do-drake (7716d) | `credito-da-foto-do-card` | 4 | Foto: Igor Bely / WAS / Rota Polar |
| `credito-was-ultimo-livros` | nas-terras-do-vento | `credito-da-foto-do-card` | 4 | Foto: Igor Bely / WAS / Rota Polar |
| `credito-was-ultimo-livros` | nas-terras-do-vento | `creditos-do-mosaico` | 4 | Fotos: Alexandre Socci / WAS / Rota Polar |
| `credito-was-ultimo-livros` | travessia-do-pacifico | `credito-da-foto-do-card` | 4 | Foto: Alexandre Socci / WAS / Rota Polar |
| `credito-was-ultimo-livros` | um de rota-austral, rota-boreal, travessia-do-drake (77159) | `credito-da-foto-do-card` | 4 | Foto: Igor Bely / WAS / Rota Polar |
| `credito-was-ultimo-livros` | o-mar-e-minha-terra | `creditos-do-mosaico` | 4 | Fotos: Igor Bely / WAS / Rota Polar |
| `credito-mundo-por-terra-galerias` | roy-rudnick-e-michelle-weiss-russia | `copyright` | 4 | Fotos: Roy Rudnick e Michelle Weiss / WAS |
| `credito-mundo-por-terra-galerias` | roy-rudnick-e-michelle-weiss-afeganistao | `copyright` | 4 | Fotos: Roy Rudnick e Michelle Weiss / WAS |
| `credito-mundo-por-terra-galerias` | roy-rudnick-e-michelle-weiss-manguistau | `copyright` | 4 | Fotos: Roy Rudnick e Michelle Weiss / WAS |
| `credito-was-ultimo-aventureiros` | leonardo-papini | `corpo` | 8 | Foto: Igor Bely / WAS / Rota Polar; placa de gelo e Arctic Bay: Igor Bely / WAS / Rota Polar |
- **O projeto Green Pixel também estava com a WAS no meio** (perfil da Karina Oliani). Não há outro projeto nas cópias.
- Partida: cópias do CMS de 22 a 27/12 (UTC) com as filas gravadas por cima, inclusive as `respostas-1944-*`. Em 12 dos 13 livros não há cópia depois da troca de 24/12, 23h45: o texto foi refeito com o mesmo programa e bate com o relatório daquela gravação (85 de 85 créditos). A trava decide.
- Perfil de Roy e Michelle: a linha final "Fotos e vídeos: acervo de Roy Rudnick e Michelle Weiss / Mundo por Terra" também ganha a WAS. É a única que diz "acervo": se não for para mudar, tirar a última troca de cada língua na fila.

## Textos fixos do Webflow (`paginas-estaticas.json`)
| Página | Nós | Situação |
|---|---|---|
| Rota Polar | 17 | id, atual e novo nas 4 línguas. "Atual" = cópia de antes da 16ª rodada mais a troca que ela registrou |
| Home | 1 | id, atual e novo nas 4 línguas (cópias de 24 e 25/12) |
| World by Land | 48 legendas | **Não há cópia da página:** faltam os ids e os textos em português e francês. Vai o par a trocar por língua e as legendas em inglês e espanhol. Olhar também se há linha de créditos no fim |

## Onde o projeto aparece SEM a WAS (não mudei)
| Lugar | O que tem |
|---|---|
| `livros/wasmos6-2.json` (home) | Alexandre Socci / Rota Polar: 5 (4 nas 3 línguas de antes e 1 no francês novo) |
| `i18n/legendas/world_polar-route-2.json` | Alexandre Socci / Rota Polar: 12 (en e es). Na página, o crédito acompanha o português, que já tem a WAS |
| `legendas/wascredcards-14.json` | Alexandre Socci / Green Pixel: 1 |

**Perguntar ao Alberto:** pôr a WAS também nestes do Alexandre Socci? Nos outros lugares (Biblioteca, perfis, galeria da home, legendas da Rota Polar) o crédito dele já tem a WAS; nos livros da home, não.

## Refazer
`npm i @fontsource/playfair-display @fontsource/lato @fontsource/montserrat` numa pasta fora do repositório; `python3 -B infografico.py <pasta>/node_modules/@fontsource` (1 minuto; as imagens soltas não ficam guardadas aqui; sem elas, `monta_v1.py` usa as de `v1-novos/`); `monta_v1.py`; `monta_filas.py`; `estaticas.py`; `leia.py`. Testes: `testes_filas.py` e `testes_v1.py`. Depois de publicar, `monta_v1.py` parte sozinho das versões mais altas, mas `wasmos6-2.json` tem nome fixo: mudar no programa.

## Conferido
- Filas: `gravar.py` e a trava de verdade contra um CMS de mentira. Passam, gravam igual, recusam repetir e recusam texto mexido. Fora o crédito, nada muda; nenhum "/ WAS /" no meio sobra.
- Scripts: `node --check`, comparação com a versão que sai e, num navegador local, legendas, cartões, livros, home e infográficos nas 4 línguas. Na linha do tempo, só a função do crédito com os dados reais.
- Imagens: comparação com as publicadas (só o crédito muda) e leitura dos créditos. Nada cortado.

## Não conferido
O CMS e o site de hoje, a tela nos dois temas e o teaser na tela (só sintaxe e comparação).
