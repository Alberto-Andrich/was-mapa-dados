# Missão permanente: tráfego, SEO e gente feliz no site (Alberto, 21/12/2026, 21h43)

Vale para todo chat e entra em TODO prompt gerado. Palavras do Alberto, resumidas: combater o **excesso de tráfego dos robôs** (nunca o tráfego orgânico, que é bom); todo o SEO construído de forma inteligente; tudo o que entrar no site precisa de SEO e precisa estar **fora do Webflow** (Cloudflare, que já pagamos; se for preciso pagar o GitHub, pagamos). O objetivo é um site que atenda bem todo mundo, não pese para o nosso lado, atraia muitas visitas e deixe as pessoas felizes por terem vindo.

## O que fazer em cada entrega
1. **Peso fora do Webflow:** foto, dado, script e estilo novos no Worker. No Webflow fica só o HTML com o texto, que o buscador precisa ler.
2. **HTML enxuto:** cerca de 90% do tráfego é HTML lido por robôs. Nada de lista escondida, bloco repetido ou estilo embutido sem uso.
3. **SEO em toda página nova, nas 4 línguas:** título e descrição próprios, um H1, H2 claros, texto alternativo, dados estruturados na língua da página, links internos que fazem sentido, data de conferência.
4. **Velocidade:** foto principal com prioridade, largura e altura declaradas e versão menor para o celular; as outras fotos só quando aparecem.
5. **Robôs:** Google, Bing e as buscas que citam o site continuam livres. Bloquear só treino de IA e ferramentas de SEO (robots.txt, item 33-A; Cloudflare na frente do domínio, item 33-B).
6. **Amostragem por tipo de página:** a cada tipo de página trabalhado, olhar aquela e mais 2 ou 3 da mesma categoria, procurar o que otimizar e anotar abaixo. Poucas páginas: a regra de não abrir muitas continua.

## Achados por tipo de página

### Destinos (`/destinations/*`), 21/12/2026, chat 71
Amostra: Parque Nacional Suíço, Grand Canyon, Hekla, Victoria Falls e os 9 novos.
- HTML leve: 12 KB transferidos (37 a 41 KB abertos). Os antigos com galeria têm 53 a 70 KB abertos.
- **Feito:** og:image dos destinos sem Foto principal (`backup-webflow/og-destinos-2026-12-21/LEIA.md`).
- **Feito:** 5.577 links internos em 8 coleções iam por 301; agora apontam para o endereço final. Ferramenta `ferramentas/trafego/otimiza_corpos.py`, workflow "Trafego otimiza corpos" (teste ou gravar). Backup em `backup-webflow/trafego-corpos-otimiza-2026-12-22*`.
- **Feito:** 1.127 fotos principais (nos destinos, 4 línguas) sem `lazy`, com `fetchpriority="high"` e versão menor quando existe.
- **Feito no gerador:** foto de 800 px para celular, dados estruturados com o endereço na língua da página, BreadcrumbList.
- **Falta:** versão de 800/960 px para as fotos antigas de `v1/leves-h` e `v1/leves` que só têm 1600 (cerca de 700 e 1.950); dá para gerar a partir do próprio 1600 e rodar o otimiza de novo.
- **FEITO 23/12 (chat 73):** canonical pelo porteiro, no domínio oficial.
- **Falta:** aplicar o truque do og:image nos outros modelos que não têm imagem de compartilhamento (Recordes e os que a nota de 17/12 lista).

### Home, 21/12/2026, chat 71
- **Feito:** 20 destinos (e49 a e70) não tinham foto de reserva no script, e 9 apareciam sem foto. `destinos-atlas-1.0.11`.
- **FEITO 23/12 (chat 73):** o Worker entrega a lista guardada na hora e refaz por trás; botão do mapa sem 301; texto das áreas protegidas corrigido (mais de 10 mil). Antes: logo depois de publicar, a primeira visita podia esperar mais de 8 s pela lista de destinos (o Worker refaz `v1/cms/destinos-home-1.json` na hora). Fazer o Worker servir a lista antiga enquanto refaz (stale-while-revalidate) em `worker/index.js`, ROTA_DEST.

## Diário do consumo do Webflow (prints do Alberto; meta: menos de ~1,6 GB por dia)
| Quando | Dia | Acumulado do ciclo (4/12 a 3/1) | Nota |
|---|---|---|---|
| 22/12 06h08 | 22/12 parcial: 374,68 MB | 261,23 GB (522% de 50 GB) | Dia anterior: 4,8 GB (Alberto). Pico do ciclo: 37,72 GB em 15/12. No ritmo, fecharia entre ~1,0 GB (dia contado em UTC) e ~1,5 GB (dia em Brasília); o painel pode atrasar |
| 22/12 19h52 | 22/12 parcial: 1,1 GB | 261,95 GB | O painel mostra "Assets" = 20,93 GB no ciclo: o resto são páginas (HTML). Domínio oficial atrás do porteiro desde 19h58 |
| 23/12 17h54 | 23/12 parcial: 1,15 GB (com várias publicações) | 263,59 GB (527%) | 22/12 fechou perto de 1,6 GB. Mês anterior (3/11 a 3/12): cerca de 38 GB, abaixo do limite; dezembro é o 1º mês acima. O ciclo que decide é 4/1 a 3/2: precisa fechar abaixo de 50 GB |
| 23/12 20h25 | 23/12 parcial: 1,67 GB | 264,11 GB (528%) | Subiu 0,52 GB desde 17h54, com 2 rodadas do robô da busca no meio. **Achado:** ele relia as 7.108 páginas (1.777 em 4 línguas) sem compressão, ~0,3 GB por rodada, 5 a 6 vezes neste dia. **Corrigido 20h35:** lê comprimido e só páginas novas + rodízio de 1/56 (tudo em 7 dias). Esperado: poucos MB por rodada. Conferir no print de 24/12 à noite |
| 24/12 06h26 | 24/12 parcial: 44,89 MB | 264,69 GB (529%) | 23/12 fechou em 2,2 GB (Alberto). Na mesma hora de 22/12 o parcial era 374,68 MB: cerca de 8 vezes menos. Primeira manhã depois da correção do robô da busca (23/12 20h35). Falta ver um dia com publicações: print à noite |
| 25/12 12h21 | 25/12 parcial: 71,09 MB | 264,94 GB | **24/12 fechou em 224,05 MB (Alberto), num dia com várias publicações: cerca de 90% abaixo de 23/12.** No ritmo, perto de 7 GB por mês com o portal ainda escondido. Próximo print: dia 30 |
| 25/12 20h10 | 25/12 parcial: 401,46 MB | 265,27 GB | Subiu cerca de 330 MB desde 12h21, com várias publicações, gravações e o robô da busca no meio. Neste ritmo, cerca de 12 GB por mês, com o portal ainda escondido. Próximo print: dia 30 |

Conta de 23/12: uma leitura completa da busca pesa cerca de 230 a 250 MB (medido em 26 páginas de 13 tipos). Foram 6 rodadas completas no dia: cerca de 1,4 a 1,5 GB, ou perto de 85% dos 1,67 GB do painel. Estimativa.

### 24/12/2026, 8h20 (chat 74)
- Busca: 158 fichas de /staff tinham pedaço de código (`'+esc(n)+'`) no lugar do nome, em 636 registros. O gerador do índice (`ferramentas/busca/gerar_indice.py`) agora ignora os scripts e limpa os restos sem reler as páginas (sem gasto no Webflow).
- Descrições com número velho corrigidas (vão ao ar na próxima publicação): /world/routes-and-trails (pt, "mais de 130" para "cerca de 300"; são 301) e /world/historic-expeditions (4 línguas, sem número). Desfazer: textos antigos em v1/busca/indice.json do commit bb387270.

### 25/12/2026, 01h16 (chat 76): línguas
- O H1 da home e do mapa saía em português nas 4 línguas. O porteiro agora entrega na língua da página (`H1` e `titulo` em worker/porteiro.js), sem mexer no Webflow.
- Título de busca dos Aventureiros traduzido em en, es e fr. Francês completo em /about/what-we-do e em 4 itens do Histórico.
- Falta: H1 em /downloads/was-logo, /world/explorers-and-adventurers, /world/itineraries e /about/activity-history.

### 25/12/2026, 08h45 (chat 76)
- Plantão em francês: 2 títulos saíam em inglês; corrigidos, e o robô também. Rótulo da fonte traduzido.
- Amostra vista no site: home (claro e escuro, 500, 768, 1440), /fr/news-now (escuro, 1440), /on-this-day (escuro, 500).

### 25/12/2026, 13h (chat 77)
- **H1:** resolvido em /downloads/was-logo, /world/explorers-and-adventurers, /about/activity-history e nas páginas de autor (/autores/*), pelo porteiro (`SEM_H1` e `AUTOR_H1`). Teste: ferramentas/robos/h1_teste.mjs.
- **Páginas de autor:** o HTML ainda traz o texto inteiro de cada história e galeria (na tela aparecem 3 linhas). Conserto de verdade: campo de resumo curto no CMS, ver ferramentas/autores/LEIA.md.
- **Links internos:** a home aponta para /mundo-was/ e /conteudo/ (desvio 301). Trocar depois do lançamento: scripts antigos reconhecem a página por esse endereço.

- 25/12, 14h30 (chat 77): Biblioteca com 19 mil letras de código a menos na página do Webflow. Histórico de atividades: 2 links para o site antigo was-2019 consertados e 27 resumos em francês. Fotos novas em 20 destinos, todas no Worker, com alt em 4 línguas.

- 25/12, 14h52 (chat 78): **texto alternativo** certo nas 4 línguas em 62 destinos (lista da home) e 12 histórias, pelo Worker (worker/alts.js). Cada página de história repetia textos inteiros no alt de até 15 fotos: menos HTML para robôs e leitura melhor para quem usa leitor de tela. Conferir com a rotina "Ver fotos no HTML". 273 destinos não têm alt na foto principal do CMS: a lista da home usa o nome do lugar no lugar.
- 25/12, 16h30 (chat 78): 143 fotos novas em 38 guias, todas no Worker, com alt em 4 línguas. Amostra vista: /en/destinations/ephesus (galeria com 6 fotos, créditos e licenças certos).

- **26/12/2026, 12h09 (gráfico enviado pelo Alberto):** 135,72 MB no dia até 12h09; acumulado 265,43 GB. No pico (cerca de 12 a 20/12) eram, pelo desenho, 15 a 20 GB por dia. O portal ainda está fechado: comparar com 2 e 5/1/2027.
- **26/12/2026, 13h50 (tela do Webflow, no computador):** ciclo de 4/12/2026 a 3/1/2027; 265,48 GB (530% de 50 GB); média 11,54 GB por dia; pico 37,72 GB em 15/12 e 26,75 GB em 16/12 (corrige a estimativa pelo desenho, de 15 a 20 GB); hoje 185,53 MB até 13h50. O aviso do painel sugere o plano Enterprise: não clicar.
- **26/12/2026, 21h16 (tela do Webflow, no computador):** 326,21 MB no dia até 21h16 (eram 185,53 MB às 13h50), num dia com 15 rodadas publicadas, mais 4 publicações do espelho à noite. Acumulado 265,62 GB (531% de 50 GB); média 11,07 GB por dia, puxada pelo pico de 15/12 (37,72 GB). Neste ritmo, cerca de 10 GB por mês com o portal fechado. O aviso laranja "Upgrade plan": não clicar.
- 27/12: a home pede ao Webflow 3 páginas de entrada (Tribunal, Mistérios, Sobreviventes) por visitante que rola até elas. A FAZER: gerar as três listas no Worker (json diário pelo Actions) e trocar a origem no serie-home.
- 27/12: "O que fazemos" e "/lives" saem inteiras do Worker; no Webflow fica uma linha. Fotos dos guias novos nos cartões também.
- 27/12, 15h46 (print do Alberto, painel do Webflow): tráfego do dia 150,54 MB até aquela hora, com 3 publicações do espelho, 2 do oficial e os testes; acumulado do período 265,79 GB, com a curva quase plana nos últimos dias. Referência para comparar com a abertura de 31/12.
- 27/12, 18h35: **FEITO: a home não pede mais as 3 páginas ao Webflow.** serie-home 1.5.0 lê `v1/series/listas-home-1.json` do Worker, refeito todo dia às 6h47 pela rotina "Listas da home". Conferido no espelho em francês: zero pedido às páginas de entrada. Galeria do Thistlegorm: capas e fotos novas todas no Worker.
- 27/12, 18h45: série Encontros nasce leve: o texto das histórias mora no Worker, no Webflow só cartão e SEO; no domínio oficial o texto sai no código da página, para o buscador ler.

- 27/12/2026, 23h27 (painel do Webflow, print do Alberto): total do ciclo 266 GB (limite 50); pico 37,72 GB em 15/12; **27/12: 341 MB**. Curva reta desde 23/12 (fotos e cópia das páginas na Cloudflare). Neste ritmo, ~10 GB por mês. Pedir novo print em 2/1.
- 28/12, 15h30: Duelo de ideias entrou com texto servido pelo Worker, 4 línguas, título e descrição próprios, imagem de compartilhamento, busca, RSS e ligação nos dois sentidos com o Tribunal. Amostra da mesma categoria: Encontros (faltava na busca e no RSS; corrigido) e Tribunal.
- **28/12/2026, 21h19 (tela do Webflow, no computador):** 448,28 MB no dia até 21h19, com muitas publicações; acumulado 266,44 GB (532% de 50 GB); média 10,25 GB por dia, puxada por 15/12 (37,72 GB). Novembro ficou perto de 38 GB: dezembro é o 1º mês acima. O ciclo que decide é 4/1 a 3/2.
