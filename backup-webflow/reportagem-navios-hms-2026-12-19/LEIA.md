# Grande reportagem "Navios da ciência" (navios HMS a serviço da ciência) — 19/12/2026

Pedido do Alberto (19/12, 06h23 e 06h27, chat WAS Inicial 29). Página Webflow **6b2650aa507dee01bda269d8**, /mundo-was/navios-da-ciencia (EN/ES/FR em /en, /es, /fr). Criada duplicando a página de Astrofotografia (6b217d8fbfa5a36009395d01); as 15 seções herdadas foram removidas SÓ da cópia e trocadas por 14 seções novas (data_whtml_builder). Publicada só no espelho was-mirror.webflow.io.

- **Texto PT:** `ferramentas/hms/partes.py` (gera /tmp/hn-parts.json e `ferramentas/hms/pt.html`). 10 viagens: Endeavour, Resolution/Adventure, Resolution/Discovery, Bounty, Discovery/Chatham, Investigator, Beagle, Erebus/Terror (Ross e Franklin), Rattlesnake, Challenger; mais "Por que a Marinha", "Acertos e fracassos", "O legado", "Fontes e créditos".
- **Links:** perfis (/explorers/james-cook, joseph-banks, john-harrison, william-bligh, george-vancouver, robert-fitzroy, charles-darwin, james-clark-ross, john-franklin, jane-franklin), destinos (cape-horn, tahiti, great-barrier-reef-marine-park, fiordland-national-park, marquesas-islands, alaska, fernando-de-noronha-marine-national-park, salvador, abrolhos-marine-national-park, ushuaia, galapagos-national-park, torres-strait), Perrengues e Descobertas ligados, reportagens (previsao-do-tempo, antarctica) e datas na Linha do tempo (`/sobre-a-was/linha-do-tempo#lt-<id>`: n480, n752, lt-a14, n238, n325, n32, n88, n236, n332, n311, n402, n262, n285, n727, n521, n554, n661, x-jcross, n279, n495, n714, n55) e Neste dia (/on-this-day).
- **Infográficos e fotos (4 línguas):** `v1/hms/hms-1.0.0.js`, gerado por `ferramentas/hms/gera_js.py`: linha do tempo das 10 viagens, rota do Beagle parada por parada (com links de destinos), Challenger em números, tabela navios × capitães × ciência × missão, idades na partida (capitães × naturalistas), cartões de ganhos e custos. Só HTML com variáveis de tema (sem SVG), seletor `html[data-tema="claro"][data-tema-pag]` como na Astrofotografia.
- **Fotos (16, todas domínio público, licença lida pela API do Commons em 19/12; olhadas numa folha de contato antes dos alts):** v1/leves-h (lista em `ferramentas/fotos-leves/commons-capas.txt`). Abertura: Beagle no estreito de Magalhães (R. T. Pritchett). Mapas históricos: rota do Endeavour e rota do Challenger.
- **Head da página:** CSS da abertura + JSON-LD (`head.html` aqui). Rodapé: `footer.html` (carrega hms-1.0.0.js) e scripts registrados wasassinatura 1.1.0 e wasparalerreportagens 1.1.6, como na Astrofotografia.
- **Traduções:** `ferramentas/hms/tr_en.py`, `tr_es.py`, `tr_fr.py` + `monta.py` → `ferramentas/hms/envio/hn-<lg>-nodes.json`, enviados por update_static_content. Título, SEO e imagem de compartilhamento nas 4 línguas.
- **Fatos com mais de um critério** (seção "Acertos e fracassos"): espécies novas do Challenger (~4.700; "mais de 4.500"; "quase 5 mil") e número de sondagens (492; 374 na contagem do Royal Museums Greenwich).
- **Sensibilidade:** mortes de Pringle Stokes (1828) e Robert FitzRoy (1865) sem a causa.
- **Correção durante a montagem:** "estreito de Flinders" (impreciso) trocado por "cordilheira de Flinders" (parágrafo refeito, elemento 93f0cce1-…ebefb7).
- NÃO está no menu nem nas listas de reportagens (como a Astrofotografia): pergunta ao Alberto no fim da fila.

## Como desfazer
1. Tirar do ar: `update_page_settings` draft=true na página 6b2650aa507dee01bda269d8 e publicar só o espelho.
2. Infográficos: tirar a linha do hms-1.0.0.js do rodapé da página (o resto do texto fica).
3. A página de Astrofotografia não foi alterada (a remoção de seções foi só na cópia).

## Publicação e conferência (19/12, 06h55–07h03)
- Espelho publicado 3 vezes (06h55 com 1.0.0; 06h59 com 1.0.1; 07h02 com 1.0.3). Rodapé hoje: hms-1.0.3.js. 1.0.1–1.0.3: o tema claro repintava o texto secundário em #5f6873 (contraste 4,46 sobre #e9e4d8); agora #4a5361 com seletor forte, inclusive no crédito `wc-cred` e na legenda das idades.
- Verificador de contraste (v1/verificador): PT 0 problemas no claro e no escuro; EN 0 no claro, 2 no escuro = botão "Compartilhar esta reportagem" do script do site (wasparalerreportagens), não do conteúdo novo; aparece nas reportagens copiadas do mesmo modelo.
- Conferido em PT e EN: 21 slots/fotos preenchidos, 15 fotos carregadas (nenhuma quebrada), seções alternando cores sem vizinhas iguais, abertura com a foto do Beagle, links de destino com prefixo /en no infográfico.
- Achado à parte: a página 404 do site no tema claro tem texto cinza-claro sobre bege (contraste 1,15). Fica para a fila (não é desta reportagem).
