# A descoberta da Terra de Francisco José no Mapa da aventura, no globo e na linha do tempo (27/12/2026)
Nada foi publicado. Nenhum arquivo antigo foi mexido. Gerador: `gerar.py`. Este guia: `leia-modelo.txt` + `monta_leia.py`.

## 1. Quem lê o quê
| Lugar | Script no ar | Lê |
|---|---|---|
| Mapa da aventura | `mapa-aventura-v110.js` | `mapa-rotas-v2.json`, `mapa-paradas.json`, `i18n/dados-v7-en, -es e -fr .json` |
| Globo (mapa cronológico) | `globo-tempo-1.8.6.js` | `globo-tempo/globo-tempo-dados.json` |
| Linha do tempo (home) | `linha-do-tempo-1.10.2.js` ou anterior | `linha-do-tempo-dados.json`, `-detalhes.json`, `-fr.json` |

`rotas-indice*.json` e `rotas-paradas.json` só são lidos pelos geradores. Não foram mexidos.

## 2. Arquivos novos em `v1/`
| Arquivo | Base | O que muda | sha384 |
|---|---|---|---|
| `mapa-rotas-v3.json` | v2 | só `payer-tegetthoff` e a latitude em `payer-treno` | `sha384-0HMY73WSR9+swgYUXmxtnawRDo1NBKngFi0KlSBZFsIjgbW2w6nQMgUtWTHw+smr` |
| `mapa-paradas-v2.json` | `mapa-paradas.json` | paradas da rota; latitude do trenó | `sha384-dOse0qP0ExFeYaQdrZ8DYC0XW2ugV9FO+3z3V+9On8675CZ0alf7Q7uGCM0ePmNb` |
| `i18n/dados-v8-en.json` | v7 | saem 3 textos, entram 4 | `sha384-v28QMmV8pablJAmercXCai5XiPqdkapbB+z6Dw8Bpt3U2W9i8NApWkN4xUfQAkO7` |
| `i18n/dados-v8-es.json` | v7 | idem | `sha384-sioOY2WPBlNZsuPd82a08zePztyZ3slTDFSZRo7wfLLjmPTbIb/ZS+a2pAqw1XK5` |
| `i18n/dados-v8-fr.json` | v7 | idem | `sha384-QJr3lTjTt9iuCNQBqVQvebQiEIGYcsnsbuMNqzeRvHbrzDX5/JorU33MMRzM0+Ns` |
| `mapa-aventura/mapa-aventura-v111.js` | v110 | 3 endereços; a busca lê também o campo `bu` da rota | `sha384-1FSvSuZC8yysXJbqV4/985shjcRHJ5skf1a9g0E75I8Rz1ETlDSMwOAdzK4ZOfWY` |
| `globo-tempo/globo-tempo-1.8.7.js` | 1.8.6 | corrige as duas rotas ao carregar, como a 1.8.6 já fazia | `sha384-a5ccQEQ1RdNqs50tslMfouw+7Q85h/qaINvjrYWllNJj9WtqCeUvGlHfHGjnqdSP` |
| `linha-do-tempo/linha-do-tempo-1.10.3.js` | 1.10.2 | idem | `sha384-ejGcVCyrvdy/rxztbQtGgtii4Bi6aMOxJy432Sn13giw7VcnyR1mcLupnrmiRFAl` |

## 3. O que muda na tela (4 línguas)
- Nome "A descoberta da Terra de Francisco José", 1872–1874, "Karl Weyprecht e Julius Payer", texto novo. O botão continua "Conheça Julius Payer".
- Paradas: 1872, 1872, 1873–1874, 1874, 1874. Partida "em julho de 1872" e chegada "em setembro de 1874", sem o dia.
- Trenó: 81°51′ N no mapa, no globo e na linha do tempo.

**Além do pedido, na mesma rota:**
- A 3ª parada se chamava "Tegetthoff". Agora é "Terra de Francisco José", com o avistamento e o abandono no texto.
- A linha tinha um buraco de uns 130 km entre "Preso no gelo" e o começo da deriva. Entrou um ponto (62,5 E 76,4 N) e a linha ficou contínua, também no globo e na linha do tempo.
- Com o nome novo, a busca do mapa deixaria de achar "Tegetthoff". O campo `bu` resolve.

## 4. O que trocar no Webflow
**Antes: enviar os 8 arquivos e esperar 200 nos 5 `.json`.** Sem eles, as rotas ou as paradas somem, e en, es e fr ficam em português.

| Página | Onde | Trocar | Por |
|---|---|---|---|
| Mapa da aventura (`6b072e4ec1da4130bfc80325`) | rodapé, 2 linhas | `mapa-aventura/mapa-aventura-v110.js` | `mapa-aventura/mapa-aventura-v111.js` |
| | | `globo-tempo/globo-tempo-1.8.6.js` | `globo-tempo/globo-tempo-1.8.7.js` |
| Home (`64deae254b5dc28b31804160`) | embed `5dc554ad-87d5-9c37-ce6e-cb8e1a700152`, 4 línguas | `F='linha-do-tempo-1.10.2.js'` (ou a versão que estiver lá) | `F='linha-do-tempo-1.10.3.js'` |

- Trocar só o número. As linhas do mapa não têm `integrity`; se puser, juntar `crossorigin="anonymous"`.
- Não achei registro de qual versão da linha do tempo está no ar (1.10.0, 1.10.1 ou 1.10.2). Anotar antes de trocar. A 1.10.3 contém as três.
- A reserva da home no jsDelivr (1.9.4) fica como está, com o texto antigo.

**Desfazer:** voltar para v110, 1.8.6 e a versão anotada da linha do tempo.

## 5. Endereço direto
- **Globo, já com a rota e a ficha abertas:** `/world/adventure-map?modo=tempo&fato=x-payer-tegetthoff` (com `/en`, `/es` ou `/fr` na frente nas outras línguas). Trenó: `fato=x-payer-treno`. Já funciona hoje, com o texto antigo.
- **Linha do tempo:** `/#lt-x-payer-tegetthoff` (`/en#lt-...`).
- **Mapa plano:** não há. `?lugar=` procura lugares, não rotas; `?f=rotas` liga todas as rotas.

## 6. Fontes
| Fato | O que as fontes dizem | No site |
|---|---|---|
| Partida de Tromsø | 13/7 (Wikipédia em inglês); 14/7 (Polarforschung 1948) | julho de 1872 |
| Preso no gelo | 20/8 (prefácio do livro de Payer, trad. 1876); 21/8 (Polarforschung 1948); fim de agosto (Wikipédia, Austria-Forum) | fim de agosto de 1872 |
| Lugar | 76°22′ N, 62°3′ E (relatório de Weyprecht, 1874) | 76,4 N 62,5 E, já era assim |
| Terra avistada | 30/8/1873, a 79°43′ N, 59°33′ E (livro de Payer). A revista Profil diz 23/8, sozinha | 30 de agosto de 1873 |
| Abandono | 20/5/1874 (William Barr, Polar Record, com o diário de Weyprecht) | 20 de maio de 1874 |
| Resgate | 24/8/1874, cabo Britvin, escuna Nikolai (Barr; Polarforschung 1974; Arctic 44) | 24 de agosto de 1874 |
| Vardø | 3/9/1874 (Barr) | setembro de 1874 |
| Cabo Fligely | 12/4/1874. 81°51′ (Wikipédia, expedição); 81°50′35″ (Wikipédia, cabo); 81°50′ (Austria-Forum); Payer mediu 82°5′ | 81°51′ N, igual ao guia |

Endereços: en.wikipedia.org/wiki/Austro-Hungarian_North_Pole_expedition · gutenberg.org/files/60258 · epic2-clone.awi.de/27614 e /28042 · doi.org/10.1017/S0032247409990568 · pubs.aina.ucalgary.ca/arctic/Arctic44-2-165.pdf · opac.geologie.ac.at (Weyprecht e Payer, 1874) · austria-forum.org. Lidos pelos trechos da busca, não por inteiro.

**A deriva desenhada é aproximada.** Em 1º/10/1872 o navio estava a 76°50′ N, 65°22′ E (relatório de Weyprecht), a leste da linha do mapa. O curso dia a dia foi publicado por Wüllerstorf-Urbair (opac.geologie.ac.at, DS_AkaWis_Band_35_001): dá para redesenhar a deriva com ele, em outra tarefa.

## 7. Conferido
- `teste_dados.py`: 301 rotas, só as 2 mudam; nos dicionários, o resto é igual. `teste_scripts.js`: no globo e na linha do tempo, só as 2 rotas mudam. `node --check` nos 3 scripts; JSON válido.
- `teste_tela.py` (Chromium, MapLibre 5.24.0, arquivos do repo): pt claro 390, pt escuro 1440, en claro 1440, es escuro 390, fr claro 1440, sem erro de script. A busca acha "tegetthoff" e "weyprecht". Capturas em `/home/claude/w80/tegetthoff-mapa/`, fora do repo.

**Não conferido:** o site de verdade (satélite, menu e tema do site por cima, tutorial novo do mapa) e o que está hoje no Webflow.

## 8. Cuidados
- Na linha do tempo e no globo já havia o fato `n487`, de 30/8/1873, com o mesmo título. Agora são dois itens com o nome igual: a rota (1872–1874) e o dia. Na barra da linha do tempo a rota aparece como "Weyprecht e Payer · Descoberta da Terra de Francisco José".
- `rotas_derivados.py` e `globo_tempo.py` ainda leem `mapa-rotas.json`, `rotas-indice.json` e `rotas-paradas.json`, com o texto antigo. O globo 1.8.7 e a linha 1.10.3 corrigem por cima. Se a linha do dado for refeita já sem o buraco, tirar o `unshift` dos dois scripts.
- Quando Weyprecht tiver perfil, falta pôr o link dele.
