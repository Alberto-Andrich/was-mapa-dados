# Línguas: links sem prefixo e textos sem tradução (25/12/2026, chat 77)
Nada foi gravado no Webflow, publicado nem enviado ao git. Os arquivos novos estão em `v1/`.

**Resultado:** nenhum outro script examinado dobra o prefixo de língua. Um só monta link sem prefixo e pode escapar do corretor: o do fotógrafo, nas galerias em francês. O resto são textos sem tradução.

## Consertos prontos
Base dos endereços: `https://was-mapa-dados.albertoandrich.workers.dev/v1/`. Desfazer = voltar para a versão da última coluna.

| Arquivo novo | Erro | Conserto | Onde trocar a versão | Desfazer |
|---|---|---|---|---|
| `site/wasidiomas-1.0.2.js` | Em /fr os selos de idioma dos livros saíam em português: "Disponível em", nomes das línguas, aria-label | Francês incluído | (1) Rodapé da Home `64deae254b5dc28b31804160`, linha `wasidiomas-1.0.0.js`, com o `integrity`. (2) Código da página Biblioteca, que chamava o 1.0.0 do CDN (backup de 20/12). (3) Embeds "Para ler" dos modelos Destinos `6b0837c91c01a8c7356ac753` e Grandes exploradores `6b0837c0a87db1ef502abea0`: linha do CDN; só pelo Designer | `wasidiomas-1.0.0.js` |
| `home/livros-home-1.0.3.js` | Chamava o wasidiomas 1.0.0 do CDN, sem francês. Sem esta troca, a da linha de cima não resolve a Home | Chama o 1.0.2 do Worker | Rodapé da Home, id `was-livros-home-js` | `livros-home-1.0.2.js` |
| `livros/perfil-livros-1.0.3.js` | O mesmo | O mesmo | Rodapé do modelo Aventureiros `64deae254b5dc28b31804208` | `perfil-livros-1.0.2.js` |
| `livros/perfil-livros-explorador-1.0.3.js` | O mesmo | O mesmo | Rodapé do modelo Grandes exploradores `6b0837c0a87db1ef502abea0` | `perfil-livros-explorador-1.0.2.js` |
| `livros/reportagem-livros-1.0.2.js` | O mesmo | O mesmo | Script registrado `reportagemlivros`, na página Rota Polar `6b08111f9e65b4d1cf73b288`: registrar 1.0.2 e manter os atributos `data-autores` e `data-antes` | `reportagemlivros 1.0.1` |
| `biblioteca/bib-complemento-1.0.2.js` | O mesmo | O mesmo | Script registrado `bibcomplemento`, na página Biblioteca: registrar 1.0.2 | `bibcomplemento 1.0.1` |
| `site/site-registrados-1.0.1.js` | Galerias em /fr: "Por" e data em português ("5 de dezembro de 2026"); link do fotógrafo sem /fr, posto depois de uma consulta à rede, quando o corretor do rodapé já pode ter passado | Francês e /fr no bloco was_galeria_autor_data; o resto do arquivo é igual | Script registrado do site `siteregistrados`: registrar 1.0.1 e trocar no mesmo lugar da lista | `siteregistrados 1.0.0` |
| `home/destinos-atlas-1.0.39.js` | Texto alternativo (alt) das fotos do Worker em português nas outras 3 línguas (tabela FOTOW, cerca de 250 destinos) | Em en, es e fr o alt é o nome do destino, já traduzido; em português fica a descrição | Rodapé da Home, id `was-destinos-atlas-js` | `destinos-atlas-1.0.38.js` |
| `servicos/outros-servicos-1.0.12.js` | Crédito das fotos dos cards: "Foto:" em inglês e francês (8 cards) | "Photo:" e "Photo :" | Rodapés listados em `ferramentas/burocracia/APLICAR-ANTES-DE-EMBARCAR.md`, linha 41 (/news-now, /radar, /alerts, /travel-health, /emergency-numbers, /trip-plan, /packing-lists, /when-to-go, /adventure-calendar, /adventure-calculators), mais /travel-requirements e as fichas. Onde houver `integrity`, trocar junto | `outros-servicos-1.0.11.js` |
| `plantao/plantao-1.0.27.js` | "Arquivos e enciclopédias abertas" na lista de fontes e "Plantão WAS" no texto do botão Compartilhar, sem tradução | Traduzidos | Rodapé de /news-now `6b2863c78efc6ecc106fde90` | `plantao-1.0.26.js` |
| `burocracia/burocracia-1.0.26.js` | Fonte "ICC — ATA Carnet (países)" em inglês e francês | "(countries)", "(pays)" | Rodapé de /travel-requirements `6b2740e198044dd0f43c036a` e das 8 fichas. Já inclui a 1.0.25 (passaporte), do APLICAR.md | `burocracia-1.0.25.js, ou a que estiver no ar` |

### SRI
| Arquivo | integrity |
|---|---|
| `site/wasidiomas-1.0.2.js` | `sha384-ycg4SECu4EpVhq6jSCSZDz1FcocIEAp0Bw355NqT55HYRySWRDlG/VVzN4GFFLmg` |
| `home/livros-home-1.0.3.js` | `sha384-4pKpaVDKZDdutPIf5X/OXC6zC1RQqvZuAmAzHObKzl4AoqYux3jBiJOxpTuJwv5C` |
| `livros/perfil-livros-1.0.3.js` | `sha384-TG1yxfSGTln1nBKatdZ59KXbbI7N4vetPamzTteWyPG6zSULL3LwmNc4L3/3psBE` |
| `livros/perfil-livros-explorador-1.0.3.js` | `sha384-waiJIG2qsPBy9ERj3LhWE8gHbtBUq14SPvRJkd3GJTtpyyoZ3TNQH9jjAxAXdkgH` |
| `livros/reportagem-livros-1.0.2.js` | `sha384-N5IYAOCB4HoZkytZdVqnY2Fd0Cp7LAuExqqkaqGijp/dx9Igt28bTvyZ95blY+uU` |
| `biblioteca/bib-complemento-1.0.2.js` | `sha384-Jdvc5tPU3xzU8gfBqDYrEU/T07JuJH56HtAkfsI92G0MDcu0C/uRgcxR9amhPthZ` |
| `site/site-registrados-1.0.1.js` | `sha384-I6yEd8ZnQHKNskjWxC9DZXSD6AFsegifhZdkKir0HHhu0WGPgWF9P9/9K7cPGaLx` |
| `home/destinos-atlas-1.0.39.js` | `sha384-+mCajDqMdAqp9COXud0WW7bNCnsa9gFN/T61zW5vZSMrcqT6/H6D+bqPsxB8+iov` |
| `servicos/outros-servicos-1.0.12.js` | `sha384-p0IP0SEO44zmfhyURZ2fXYnRlF/SyGkQPv8Vr4NU81JpoHaViJmezqQhnWZ90QwF` |
| `plantao/plantao-1.0.27.js` | `sha384-fkzsQrCKcj9MkDrE8FpE9ZoejX6OektJGeNLol8Ih0rUwHlm176nksu6f26xXwJo` |
| `burocracia/burocracia-1.0.26.js` | `sha384-dhoQZlC6tkE++PdXDxY8qsc92Ojk4b3LGtz4WQIo4Z4salnN0QzeqlxV1LU5ntY3` |

### Ordem
1. Enviar os 11 arquivos ao git e esperar `ferramentas/cms/espera-worker.sh` dizer PRONTO. O `wasidiomas-1.0.2.js` tem de estar no ar antes dos cinco de livros que o chamam.
2. Em cada lugar: ler o valor de hoje, guardar o antes, trocar só o que está na tabela. Se houver `integrity`, trocar junto; só o número faz o navegador recusar o arquivo.
3. Publicar o espelho uma vez e olhar, em /fr: Home (Biblioteca), um explorador com livros, uma galeria, /news-now. Em /en: /alerts.

## Outro script já corrige (não fiz versão nova)
- `site/emb-expl-para-ler-1.0.0.js` e `site/emb-expl-xc-1.0.0.js` não conhecem o francês: textos em português e links sem /fr. No modelo Grandes exploradores, o `wasparalerfr` 1.0.1 traduz todas essas frases e põe o /fr logo depois. Se um dia o `wasparalerfr` sair, o erro aparece.
- Links fixos do HTML (`href="/..."`): o `site-footer-1.0.0.js` põe a língua quando a página monta e de novo quando termina de carregar. Não alcança link criado depois disso; foi o caso do atlas.
- `mapa-aventura-v100.js` monta endereços em português (tabela GUIAS e "Voltar ao site"). O tradutor do próprio mapa põe a língua depois de ver se a página existe; o "Voltar ao site" depende do rodapé.
- `sugestao-1.0.11.js` não tem francês; o `site-registrados` acrescenta ao carregar.

## Dúvidas (só relato)
- **wasidiomas 1.0.1:** existe no CDN do Webflow (5/12, 200 bytes maior que o 1.0.0; talvez já fosse o francês). Não sei quais páginas o usam. Ver em /fr a página de um livro: se aparecer "Disponível em", trocar também ali.
- **Galerias:** o modelo tem ainda o `wasgalidiomas` 1.0.0, só no CDN, que não pude ler. Pode já traduzir a data e o "Por". O link sem /fr continua sendo erro.
- **Mapa da aventura:** a frase "Área protegida registrada no Wikidata. A WAS ainda não escreveu uma ficha completa..." não está no dicionário do mapa. Só aparece em área sem ficha. Conserto pelo gerador, em `ferramentas/mapa/`.
- **Dados, não script:** `plantao/notas.json`, nota eef6f19add, fonte "EurekAlert! (Universidade de Helsinque)" igual nas 4 línguas; `recordes/recordes-dados.json`, foto de La Rinconada com autor "Autor do Commons" (falta o nome verdadeiro).
- **Corrida possível:** enquanto os embeds dos modelos chamarem o wasidiomas 1.0.0 do CDN, ele pode marcar um selo novo antes do 1.0.2 e deixá-lo em português. Some quando o embed for trocado.
- **Nome:** "Heróis Invisíveis" é "Invisible Heroes" nos scripts, e o endereço em inglês é `unsung-heroes`. "Plantão" fica em português no espanhol. Parecem escolhas; não mexi.

## Examinado e certo
Links e textos, com o script rodando nas 4 línguas em jsdom: menu 3.58, serie-home 1.1.0 (inclui Tribunal, Sobreviventes, Mistérios e Planeje), wasreportagenshome 1.1.10, gehomerodizio5 2.2.0, home-plantao 1.0.8, recordes 1.0.3 (página e home), neste-dia 1.1.7, calendario do Neste dia 1.2.3, saude 1.0.7, emergencia 1.0.4, quando 1.0.1, calendario 1.0.0, listas 1.0.0, calculadoras 1.0.1, plano 1.0.2, herois 1.0.4, cartela-herois 1.0.0, destaque 1.0.3, alerta 1.1.9 e 1.0.1 (home), radar-home 1.0.14, entrada de Uma foto 1.0.1, livros 1.3.0, wasaudiosnaspaginas 1.0.0, aviso-aventura 1.0.0. Só no primeiro desenho da tela: busca 1.1.5, busca-assunto 1.2.3, linha-do-tempo 1.10.0.

Só pela leitura do código: rodizio-capas 2.3.0, contagens-destinos 1.0.4, capa-mapa 1.1.1, home-galerias 1.0.2, home-fr 1.1.0, home-cedo, home-leves, home-registrados 1.0.1, cards 1.0.1, rostos 1.0.0, wasultimospublicados 1.1.1, catgaleria 1.0.2, categorias-exploradores 1.0.2, explorador-foto 1.0.0, gp-complemento 1.0.2, cards-cel 1.1.0, livros-foto 1.0.0, wasmosaicolivros 1.2.48, series 1.1.0 (inclui /court-of-history), historia de Uma foto 1.0.2, filmes-capa 1.0.1, tpl-filmes, tpl-destinos, tpl-exploradores, tpl-radar, capa-foco 1.0.2, emb-dest-para-ler, emb-dest-xc, emb-galeria 1.0.2, waslivrobotoes 1.2.12, wasmosaico 1.0.5, medicao, site-head, site-footer, wasancoras, wasmapasfr, wasmapatelacheia, wasmapatoque 1.0.12, wasparalerfr, avfundo, sem-ampliar. No wasexphistmapas 1.11.0 e no mapa v100, só varredura automática: chaves de língua que faltam e, no mapa, frases fora do dicionário.

Dados: linha do tempo com francês completo (as 10 faltas são nomes de pessoas); Radar com francês nos 101 assuntos; os outros dados lidos não têm língua faltando nem link prefixado por engano.

Não há script próprio em `v1/tribunal` (a pasta não existe) nem em `v1/expedicoes` (só mapas).

## Como foi testado
- `node --check` nos 11 arquivos.
- jsdom, versão antiga contra nova, nas 4 línguas, em wasidiomas, site-registrados, destinos-atlas, outros-servicos, plantao e burocracia: português sem mudança e só os textos da tabela trocados nas outras línguas. No atlas também varia o destino sorteado.
- Os cinco de livros: pt e fr, com livros de mentira. Selos em francês e nenhum pedido ao CDN do Webflow.
- O texto do botão Compartilhar do Plantão foi conferido só na leitura.
- Cor, tamanho e posição não mudam em nenhum arquivo; por isso não houve teste de tema claro e escuro.

## Não conferido
Nada foi visto no site nem em navegador de verdade. As versões "em uso" vêm do dossiê, dos LEIA.md e dos rodapés guardados às 12h45; onde não havia registro, usei a maior. Não examinei os scripts que só existem no CDN do Webflow (`waslitfr`, `wasparalerreportagens`, `wasgalidiomas`) nem os escritos dentro das páginas. No mapa, nenhum clique foi testado.
