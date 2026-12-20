# Relatório do que ainda falta fazer (20/12/2026, 10h30, fim do chat WAS Inicial 54)

**Mudou no chat 54:** B0 quase fechado (painel lido; Burocracia v130; últimas 76 fotos; logos; mosaico da home); Santa Helena e Mayotte publicadas no espelho; workflow novo **CMS gravar** (corpos longos pelo GitHub, sem gastar tokens).

## B0. Tráfego do Webflow — situação em 20/12 10h30
**Painel (Alberto, 09h13–09h27):** mês 4/12–3/1: 245 GB; **92% são páginas (HTML), só ~20 GB são arquivos**; duas ondas (4–7/12 e 13–19/12) que NÃO acompanham nosso trabalho → robôs. 1º mês acima do limite = sem cobrança ("surge protection"); se 4/1–3/2/2027 passar de 50 GB, o plano sobe sozinho e é cobrado. Detalhes e tabela dia a dia: `backup-webflow/trafego-2026-12-20/LEIA.md`.
**Feito no chat 54:** Burocracia v130 (11 páginas); 76 fotos (31 localizadas + 15 retratos + piloto) no Worker; logos do topo e do rodapé 170/200 px (Alberto no Designer); mosaico da Biblioteca da home: dados `wasmos6` e fotos no Worker (`wasmosaicolivros-1.2.4`, `livros-home-1.0.1`; ver item 3).
**Falta:**
1. **Alberto, 21 e 22/12:** mandar o número do dia no "View details" do painel (meta: perto de 1–3 GB/dia). Se uma onda nova passar de ~5 GB/dia: estudar senha no espelho (pergunta 31).
2. **Mosaico 1.2.47 (o maior que sobrou):** perfis de exploradores, biblioteca e reportagens chamam `wasmosaicolivros-1.2.47.js` (CDN), que baixa `wasmos46/47.txt` (~333 KB cada). Fazer como no 1.2.4: copiar os dados para `v1/livros/`, versão nova no Worker com fotos leves, e trocar o MOS em versões novas de `perfil-livros`, `perfil-livros-explorador`, `reportagem-livros`, `bib-complemento` (e o rodapé/script registrado de quem os chama).
3. **Conferir a home** se o rodapé com `livros-home-1.0.1` não tiver sido gravado no fim do chat 54 (ver LEIA do tráfego, "Mosaico da home").
4. `lugar-manaslu-monal.jpg`: o arquivo não existe mais no Webflow; a foto está quebrada em 4 corpos (fila de conteúdo).
5. Campos de imagem do CMS (cards/og:image) continuam no CDN do Webflow: avaliar depois.

## C. Conteúdo novo
1. ~~Santa Helena~~ **FEITA** (chat 54, 10h05) · ~~Mayotte~~ **FEITA** (chat 54, 10h14). Falta **Saara Ocidental** (alerta, nome neutro; gerador `e48.py` copiando o `e47.py`; criar pelo MCP só PT + línguas com nome/slug e gravar corpos pelo workflow CMS gravar).
2. Conferir no celular os mini mapas de Santa Helena e Mayotte (com o navegador fora da tela não montam) e o "Compartilhar este guia" de Mayotte no escuro (1,09 na 1ª medida, provavelmente animação).

## A. Esperando o Alberto
1. **Semáforo do "Quando ir" (tema 1.1.30):** teste visual dele; ajustes, se vierem, passam na frente de tudo.
2. ~~Serviços 2 e 3: aprovar o escopo~~ **DECIDIDO no chat 51 (23h30): prioridade = Serviço 2, Burocracia, começando pelo piloto de 10 países; passaportes Brasil (padrão), EUA, França e Espanha** (outros entram depois sem retrabalho). Serviço 3 (Saúde) fica para depois.
3. **Perguntas abertas:** **31 (chat 54): pôr senha no espelho até o lançamento, se o tráfego não cair (antes, confirmar que não afeta o domínio oficial)?** 30 (chat 52): criar a pasta "servicos" no Designer para mover a Burocracia para /servicos/burocracia, ou deixar na raiz como /radar e /alerta-was? 1 a 20 do dossiê 2014 (menos a 18); 26 (script `wasfotossecoes` no Designer, opcional); 27 (pôr "Navios da ciência" no menu ou não); **29 (chat 48): regravar os 52 corpos com links para os perfis conjuntos antigos (vários chats) ou deixar a correção no navegador?** (A 28, página 404, RESOLVIDA no chat 47: tema 1.1.31.)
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

## C (continuação, sem mudança)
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
