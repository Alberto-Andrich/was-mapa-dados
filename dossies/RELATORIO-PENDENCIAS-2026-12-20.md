# Relatório do que ainda falta fazer (20/12/2026, 08h32, fim do chat WAS Inicial 53)

Pedido do Alberto (chat 47): **resolver primeiro os problemas do site que não precisem dele no computador (ele está no celular), antes de conteúdo novo** (África e o resto ficam depois).

## A. Esperando o Alberto
1. **Semáforo do "Quando ir" (tema 1.1.30):** teste visual dele; ajustes, se vierem, passam na frente de tudo.
2. ~~Serviços 2 e 3: aprovar o escopo~~ **DECIDIDO no chat 51 (23h30): prioridade = Serviço 2, Burocracia, começando pelo piloto de 10 países; passaportes Brasil (padrão), EUA, França e Espanha** (outros entram depois sem retrabalho). Serviço 3 (Saúde) fica para depois.
3. **Perguntas abertas:** 30 (chat 52): criar a pasta "servicos" no Designer para mover a Burocracia para /servicos/burocracia, ou deixar na raiz como /radar e /alerta-was? 1 a 20 do dossiê 2014 (menos a 18); 26 (script `wasfotossecoes` no Designer, opcional); 27 (pôr "Navios da ciência" no menu ou não); **29 (chat 48): regravar os 52 corpos com links para os perfis conjuntos antigos (vários chats) ou deixar a correção no navegador?** (A 28, página 404, RESOLVIDA no chat 47: tema 1.1.31.)
4. **Só ele, no Designer:** apagar o Curaçao duplicado; contagem de destinos parada em 100; imagem Open Graph em 5 modelos; H1 e textos fixos de /alerta-was.
5. **Fim da fila (item 11):** textos de conflito do Alerta; onde fica a página Megaflash; e-mail à BnF (oferecido).

## B. Problemas do site (fila atual, na ordem) — andamento do chat 48
1. ~~Mini mapa com apóstrofo reto~~ **FEITO**: Banc d'Arguin e Karthala (chat 47), The Baths (chat 48, 21h37).
2. ~~Páginas especiais no tema claro~~ **FEITO** (21h44): a busca ficava preta no claro quando o tema era trocado a partir do escuro/automático; tema 1.1.32 no HEAD. 404 e destino ok. Página de senha: só aparece com o site protegido (não conferível daqui).
3. ~~Link "San Salvador" no perfil de Colombo~~ **FEITO** (21h53; ajustes 1.0.50, carregador 1.0.59).
4. **Links para slugs antigos nos corpos → FIM DA FILA (pergunta ao Alberto):** levantamento em `backup-webflow/migracao-duplas-2026-12-18/levantamento-links-antigos-2026-12-19.md`: 52 corpos (13 itens × 4 línguas, ~1,2 milhão de caracteres) + os 3 livros; vários pedem mudar também o texto do link. Funciona no navegador. Regravar = vários chats.
5. ~~Ligador~~ **FEITO** (22h03): xclinks1 1.0.4 + campo `o` no `grupos.json` (Svalbard/Spitsbergen → destino Svalbard em todo o site; San Salvador → ilha). Piccard/Jones fica no ajustes (correção de uma página).
6. ~~Perfis sem ícone do cabeçalho~~ **FEITO** (22h09): 35 perfis, 4 línguas.
7. ~~`build.py` com datas fixas~~ **FEITO** (22h10): gerador da África com datas automáticas (`WAS_DATA`).
8. Para o Alberto olhar no computador: mapas da Sodebo (`pl=1`) e dos perfis v114 a v117 (pergunta 10).

## B0. Tráfego do Webflow (~200 GB num plano de 50 GB) — chat 53 FEZ a parte do Claude; falta a parte do Alberto
Registro completo: `backup-webflow/trafego-2026-12-20/LEIA.md`. Levantamento: `ferramentas/trafego/tamanhos.tsv`.
**Feito no chat 53 (só no ESPELHO):**
- 17.150 fotos de 2.265 corpos do CMS (4 línguas) apontam para as cópias leves do Worker (workflow manual "Trafego corpos leves", segredo `WEBFLOW_TOKEN_CMS`; backup `backup-webflow/trafego-corpos-2026-12-20/`).
- Mapa da aventura v93 (dados ~13 MB no Worker) + 500 fotos dos popups no Worker; mini mapa v78 (destinos) e v130 (perfis) com camadas no Worker.
- WASlegendas 1.0.24: créditos dos cards (300 KB em toda página) no Worker.
- 280 fotos sem cópia leve geradas.
**Falta (Alberto, no computador) — itens 2 e 3 são a PRIORIDADE do chat 54 (pedido de 08h58):**
1. ~~Publicar no domínio oficial~~ **NÃO precisa (Alberto, 20/12 08h58):** o domínio oficial ainda tem o site antigo, estático e pequeno; o portal pesado só existe no espelho. Logo, **o tráfego de ~200 GB vem do espelho (was-mirror.webflow.io)**, e as mudanças do chat 53 já valem onde o tráfego acontece. O passo mais importante do Alberto passa a ser **"Disable Webflow subdomain indexing"** (o Cloudflare não fica na frente do webflow.io).
2. ~~robots.txt e indexação do subdomínio~~ **FEITOS (09h05)**: a indexação do espelho já estava desligada; robots.txt colado e salvo (vale no domínio oficial no lançamento). "Allow Artificial Intelligence Bots" = Off (09h10, espelho publicado). Cloudflare só no lançamento; Cloudflare na frente do domínio (e-mail Google: MX/SPF/DKIM/DMARC/verificação com nuvem cinza), painel de uso (gráfico por dia).
**Falta (Claude, pequeno):**
3. 11 páginas da Burocracia ainda com mini mapa v129 → v130.
4. 80 fotos de corpos sem cópia leve (quase todas localizadas -pt/-en/-es/-fr) e 1 de Manaslu (`lugar-manaslu-monal`).
5. Home: `wasmos6.txt` (92 KB, mosaico de livros, registrado no Webflow) e fotos de campos de imagem do CMS (srcset do Webflow) — avaliar depois do Cloudflare.
6. Conferir em uma semana no painel do Webflow se o tráfego caiu.
Regra reforçada: nada de fotos ou dados novos no CDN do Webflow; tudo novo vai para o Worker.

## B2. Serviço 2, Burocracia — PILOTO FEITO no chat 52 (23h55)
`/burocracia` + 10 fichas `/burocracia-<país>` (Nepal, Peru, Tanzânia, Argentina, Chile, Islândia, Quênia, Austrália, Indonésia, Canadá), passaportes BR/US/FR/ES, mapa da WAS pintado, 4 línguas, SEO, menu 3.33, Outros serviços 1.0.1, workflow semanal. LEIA `backup-webflow/burocracia-2026-12-19/LEIA.md`.
Falta (próximas etapas, na ordem):
1. **Alberto olhar no celular** (mapa enquadrando os países; com o navegador embutido fora da tela não deu para ver a animação).
2. Pasta `/servicos/` no Designer (só o Alberto) se ele quiser o endereço `/servicos/burocracia`; depois mover as 11 páginas e pôr 301 (pergunta 30).
3. Etapa 2: mais países (os 199) — página por país custa 1 chamada de criação + textos; pensar em criar em lote (10 por chamada) e só para países com destino WAS primeiro.
4. Mais passaportes (lista `PASS` no gerador; ex.: Portugal, Argentina, Alemanha, Reino Unido).
5. Etapa 3: licenças de aventura (curadoria WAS, fonte oficial, por destino: Nepal TIMS/parques, Aconcágua, Kilimanjaro, Denali, Galápagos, Torres del Paine, Antártica, Svalbard).
6. Etapa 4: bloco "Burocracia" em cada destino.
7. Open Graph com imagem nas 11 páginas (hoje sem imagem).

## C. Conteúdo novo (depois do B0)
1. África: ~~Nigéria (`e43`)~~ **FEITA no chat 49** (22h40, alerta alto, EUA nível 3); ~~Camarões (`e44`)~~ **FEITO no chat 50** (23h01, alerta regional, EUA nível 2 com 3 regiões no nível 4); ~~Guiné~~ **FEITA no chat 51** (23h21): destino **Futa Jalom (Fouta Djallon)**, `e45.py`, gerador comum.
2. Territórios da África: **Santa Helena e Mayotte** (gerador comum, `e46.py`/`e47.py` copiando o `e45.py`); **Saara Ocidental** (alerta, nome neutro). Depois do Serviço 2.
3. Depois da África: Europa, Ásia, Oceania e territórios (listas em `PERGUNTAS-PENDENTES.md`, 17/12).
4. Pauta: grande reportagem sobre aventura e deficiência.
5. Mapas do espaço: globo e viagem do artefato; Voyager com sistema solar animado.
6. Doações e campanhas no site: estudo e opções.

## C2. Fim da fila (chats 49 a 52)
- Chat 52: Santa Helena, Mayotte e Saara Ocidental NÃO começados (o chat foi do piloto da Burocracia e do diagnóstico do tráfego).
- Chat 51: perfis de **Gaspard Mollien** e **René Caillié** não existem (citados sem link no Futa Jalom); candidatos a novos perfis.
- Conferir os avisos do Reino Unido e da Austrália para a Nigéria (citados sem data; não conferidos na busca de 19/12) e acrescentar a data nas fontes, se o Alberto quiser.
- Camarões cita EUA, Reino Unido e **Canadá** (a busca não trouxe a Austrália). Se o Alberto quiser a Austrália também, acrescentar.

## D. Condicionais e só se o Alberto pedir
- Se o Neste dia ou a Linha do tempo forem regerados: `ferramentas/migrar_duplas/migrar.py`. Corpos PT de Peck, Markham e Buhl quando regravados.
- Novos perfis da lista de 42; desdobramentos dos "Navios da ciência"; próximos lotes da Hemeroteca.

## E. Ritmo
Cada corpo regravado custa ~2 chamadas grandes (o retorno ecoa o corpo). Um destino (4 línguas) gasta boa parte de um chat: contar com 1 a 2 destinos consertados por chat.
