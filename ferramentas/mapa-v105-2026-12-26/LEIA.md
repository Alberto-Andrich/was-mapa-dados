# Mapa da aventura v105 (26/12/2026)
**Nada foi publicado.** Gerador: `gerar.py`. Teste: `node teste/teste.js`. Nenhum arquivo antigo foi mexido.

## O que muda (v105 = v104 + isto)
1. **Cavernas em francês.** O endereço da camada passou de `mapa-cavernas-v4` para `mapa-cavernas-v5`. Português, inglês e espanhol iguais.
2. **Dicionários `dados-v5`** no lugar de `dados-v4`: mais 9 continentes e regiões. No Mapa da aventura a tela fica igual, porque a v104 já traduzia essas palavras de outro jeito. A busca do mapa em en, es e fr passa a achar o destaque pelo continente na língua da página.
3. **Três textos corrigidos nas 4 línguas**, na tabela `COR105` do script:

| Onde aparece | Antes | Agora |
|---|---|---|
| Ficha "Rota Polar", camada Expedições da WAS (`mapa-expedicoes-was.json`) | cruzaram a Passagem Noroeste no Igloo | navegaram pela Passagem Noroeste no Igloo |
| Ficha da rota "Rota Polar" (`mapa-rotas.json`, id `rotapolar`) | atravessaram a Passagem Noroeste a vela | navegaram a vela pela Passagem Noroeste |
| Pantanal, Destaques WAS, item Fauna (`mapa-destaques-v5.json`) | A maior densidade de onças-pintadas do mundo | Uma das maiores densidades de onças-pintadas do mundo |

As frases já diziam "chegaram a Arctic Bay". Amundsen, Fraternidade, Ousland, Franklin e os outros não mudaram.

## Por que corrigir ao carregar
São 3 frases. Copiar os dados pediria versões novas de `mapa-rotas.json` (1,1 MB) e dos 3 dicionários (0,6 MB cada). O script troca o texto **antes** da tradução e já põe a frase na língua da página. Assim a chave em português não se perde, e a frase certa aparece mesmo se o dicionário não carregar. Se um dia os dados vierem certos, a tabela não faz nada e pode sair.

## Arquivos novos em `v1/`
| Arquivo | sha384 |
|---|---|
| `mapa-aventura/mapa-aventura-v105.js` | `sha384-JuuLpCjGNkdo0Ax0wzjLGulQt99aqmHjNqmmXOESHJTN+3EJ3OhUudzr09Jx9PIF` |
| `mapa-aventura/mapa-cavernas-v5.json` | `sha384-fg9ceSqXlZJw+zcEUgqknf+7u9CNY/GRmIeEtafKbBY8QM5N1ZBSeSjeo+LrKZIm` |
| `i18n/dados-v5-en.json` | `sha384-qZ/YmxP1hpKB2w35ypWDvg93xRjtn8luhCeAre3bLjYqAOmBXY1ezL+w5Pab1S4l` |
| `i18n/dados-v5-es.json` | `sha384-0X5qEkRjljADvfoNjyvWTlPm9LV2FDMkeAdBVv+dh9I/ln6rjpcU8v5P13XCUm3I` |
| `i18n/dados-v5-fr.json` | `sha384-kX/mhfxsc6KopEMOEGr1eS9dcby/n2YpQZAS/13YH3CHfwnLB1R5IM58roirF2Fl` |

Os 4 `.json` só existiam em `ferramentas/mapas-linguas-2026-12-26/v1/`. O gerador os copiou para `v1/`, byte a byte. Os dicionários v5 ainda têm as frases antigas: quem corrige é o script.

## Onde trocar
1. Enviar os 5 arquivos e esperar 200 em todos. **Se o script entrar antes dos `.json`, a camada Cavernas some e as fichas ficam em português em en, es e fr.**
2. Rodapé da página do mapa (`6b072e4ec1da4130bfc80325`): `mapa-aventura-v104.js` por `mapa-aventura-v105.js`. Só essa linha. A linha de hoje não tem `integrity`; se puser, precisa também de `crossorigin="anonymous"`.

**Desfazer:** voltar a linha para `mapa-aventura-v104.js`. Os `.json` novos podem ficar.

## Quem chama cada arquivo
Pelo repositório; os rodapés, pela cópia de 26/12 em `backup-webflow/rodada-2026-12-26/`. O Webflow não foi aberto.

| Arquivo | Quem usa | O que trocar |
|---|---|---|
| `mapa-expedicoes-was.json` | só o Mapa da aventura | nada além da v105 |
| `mapa-rotas.json` | Mapa da aventura (texto da rota) | nada além da v105 |
| | mini mapas (v74, v142, v143, destinos v86/v87, reportagens v5, aventureiros v1): só o nome e o traçado | nada: a frase errada não aparece neles |
| | `ferramentas/globo_tempo.py` e `rotas_derivados.py` (só o traçado) | nada |
| `rotas-indice.json` | **nenhum script do site**; só `ferramentas/globo_tempo.py` e `rotas_derivados.py` | nada na tela. Continua com a frase antiga nas 4 línguas: corrigir quando sair uma versão nova dele |
| `mapa-destaques-v5.json` | Mapa da aventura (item Fauna) | nada além da v105 |
| | mini-mapa v142 e v143, destinos v86/v87, reportagens v5: não mostram o item Fauna | nada |
| `mapa-cavernas-v4.json`, `dados-v4-*.json` | Mapa da aventura v104 | v105 |
| | os mesmos mini mapas | ver abaixo |
| `globo-tempo-dados.json` (texto próprio da Rota Polar) | globo-tempo, na mesma página do mapa | 1.8.6, já pronta em `ferramentas/lacos-igor-logo-2026-12-26/` |
| `busca/indice.json` | busca do site | não lê nenhum dos arquivos acima. Diz que Beto e Igor "cruzaram a Passagem Noroeste": gerar de novo depois de corrigir o CMS |

**Mini mapas: podem ficar no v4.** Nada quebra, porque os arquivos v4 continuam no ar. Só perdem Cavernas em francês e o continente traduzido nas fichas dos Destaques:
- **Destinos:** a `v87` já resolve os dois pontos com dicionário próprio. Não precisa de outra versão.
- **Reportagens (v5) e exploradores (v142 ou v143):** na próxima versão, trocar `dados-v4-` por `dados-v5-` e `mapa-cavernas-v4` por `mapa-cavernas-v5`. Sem pressa.
- **Aventureiros (v74, ou `aventureiros-v1`):** usa dados mais antigos. Fora desta troca.

## Conferido
- `node --check` certo. O diff com a v104 mostra só: cabeçalho, `dados-v5`, `mapa-cavernas-v5`, a tabela com a função `cor105` e a chamada dela.
- `teste/teste.js` roda o carregador verdadeiro da v104 e da v105 nas 12 camadas com texto, nas 4 línguas, com os arquivos de `v1/`: mesma estrutura, mesmos números, 11.025 valores de texto por língua, **0 traduções perdidas**. Mudam só os 3 textos, os continentes (iguais na tela) e, em francês, 408 trechos das Cavernas.
- Com o dicionário fora do ar: a frase corrigida da ficha Rota Polar aparece nas 3 línguas.
- Segunda leitura dos 215 textos franceses de `cavernas-fr-resto.txt` contra o português: lidos todos, sem erro de sentido, número ou aviso. As informações das cavernas em si não foram conferidas em fonte.

## Não conferido
- Nada foi visto na tela: nem claro e escuro, nem celular, nem o site no ar.
- "Uma das maiores" segue a decisão já tomada na linha do tempo 1.10.1. Não abri fonte nova.

## O que ver na tela depois de trocar
1. `/fr`, camada Cavernas: abrir Hang Sơn Đoòng e Gruta do Lago Azul. Ficha, filtros e nível de dificuldade em francês. Claro e escuro, computador e celular.
2. Rota Polar em pt, en, es e fr: a ficha da expedição da WAS e a da linha da rota.
3. Pantanal nos Destaques: item Fauna nas 4 línguas, e "Destaque WAS · continente" no alto, na língua da página.
4. Rota do Gjøa (Amundsen): continua "a primeira travessia".

## Achados fora da tarefa
- **Castelos e fortalezas não têm francês**: `mapa-castelos-v3.json` só traz en e es, como era o caso das Cavernas. Em `/fr` as 30 fichas saem em português, menos as palavras que a tela traduz sozinha. Precisa de um `mapa-castelos-v4.json`.
- Cartão de Igor Bely na camada Exploradores (`exploradores-2-pt`, `en` e `es.json`; em francês o cartão não tem essa frase): "cruzou o Pacífico, o Atlântico e o Ártico canadense". É a mesma dúvida já anotada para "atravessaram o Ártico canadense": não mexi.
