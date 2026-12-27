
## v77 (15/12/2026) — mapa da WAS no lugar dos mapas desenhados
- = v76 + configs novas: 10 grandes exploradores que tinham mapa SVG desenhado (Langsdorff, J. Piccard, Ellsworth, Pizarro, Torres, Walsh, Johansen, Roosevelt, Weddell, Bonpland) e Darwin (figsvg) passam a ter o mapa interativo da WAS.
- Nordeste da Groenlândia: os 2 mapas desenhados (grade em km) viram UM mapa da WAS em lon/lat (projeção de Lambert 30° O / 77° N invertida, erro < 1 km), vistas "O parque inteiro" / "Os fiordes do sul", legenda nova nas 4 línguas; o 2º mapa fica oculto. Contorno verde do parque (cfg.ar) tirado do SVG antigo (ferramentas/mini/groenlandia_contorno.py), erro ~16 km.
- Usado pelos rodapés dos modelos Grandes exploradores e Destinos. Desfazer: voltar o rodapé para v76 (exploradores) e v75 (destinos).
- Gerador: ferramentas/mini/gerar_v77.py

## v78 (15/12/2026) — um mapa só na reportagem Antártica
- = v77 + reportagem /mundo-was/antarctica (página 6b08b0ee1969eb7b674378a0): 3 mapas viram 1 (o 1º), vistas "Lugares da reportagem" / "Corrida ao Polo Sul" / "Expedição Endurance"; os outros 2 ocultos. Gerador: ferramentas/mini/gerar_v78.py. Desfazer: voltar o rodapé da página para v68.
- Nota: a v77 foi regenerada 3 vezes na manhã de 15/12 já referenciada (Darwin, Groenlândia, contorno), durante a mesma verificação. Daqui em diante, toda mudança vai para versão nova.

## v79 e v80 (15/12/2026, 19h) — "Ler na página"
- v79 = v78 + (1) com o mapa em tela cheia, "Ler na página" fecha a tela cheia antes de rolar; (2) prefere o parágrafo do corpo ao da abertura (#inicio/cabeçalho). Gerador: ferramentas/mini/gerar_v79.py.
- v80 = v79 + (3) nome com sigla entre parênteses ("São Bento do Sul (SC)") também é procurado sem a sigla; antes só achava a frase da estreia do filme e a página parava no documentário. Gerador: ferramentas/mini/gerar_v80.py.
- Aplicada só em Mundo por Terra (página 6b079f60d5a645e8c1acc3ea), que estava na v68. Desfazer: voltar o script wasminimapa da página para 68.0.0. As outras páginas seguem nas versões delas.

## v81 (16/12/2026) — mapa da WAS no perfil novo de Hercule Florence
- = v80 + config do slug hercule-florence (rota do Rio a Belém pela expedição Langsdorff, pontos Rio, Campinas, Porto Feliz, Cuiabá, Diamantino, Salto Augusto, Santarém, Belém).
- Gerador reutilizável: ferramentas/mini/gerar_perfis.py <base> <nova> <perfis...> (lê perfis/*.py, campo mapa.spec).
- Usado pelo rodapé do modelo Grandes exploradores (antes v77). Desfazer: voltar a linha do mini mapa do modelo para v77.

## v82 (16/12/2026) — mapa da WAS no perfil novo de Euclides da Cunha
- = v81 + config do slug euclides-da-cunha (subida do Purus em 1905: Manaus, Lábrea, Boca do Acre, Santa Rosa do Purus, nascentes). Rodapé do modelo Grandes exploradores: v81 -> v82. Desfazer: voltar para v81.

## v83 (16/12/2026) — mapa da WAS no perfil de Emilie Snethlage
- = v82 + config do slug emilie-snethlage (travessia Xingu–Tapajós de 1909; Belém, foz do Iriri, alto Curuá, alto Jamanxim, Itaituba, Santarém, Porto Velho). Rodapé do modelo Grandes exploradores: v82 -> v83. Desfazer: voltar para v82.

## mini-mapa-v84.js (16/12/2026, ~08h00)
- Base v83 + perfil `alexandre-rodrigues-ferreira` (Viagem Filosófica 1783–1792: Belém → Rio Negro/Barcelos, rio Branco, Madeira/Guaporé → Vila Bela → Cuiabá → Pantanal).
- Desfazer: voltar o rodapé do modelo de exploradores para v83.

## mini-mapa-v85.js (16/12/2026, ~08h15)
- Base v84 + perfil `hiram-bingham` (expedição de 1911: Cusco → Ollantaytambo → Machu Picchu → Quillabamba → Vitcos → Espíritu Pampa).
- Desfazer: voltar o rodapé do modelo de exploradores para v84.

## mini-mapa-v86.js (16/12/2026, ~08h30)
- Base v85 + perfil `alvar-nunez-cabeza-de-vaca` (1528–1536: Tampa → Galveston → Culiacán → Cidade do México; 1541–1542: Ilha de Santa Catarina → Cataratas do Iguaçu → Assunção).
- Desfazer: voltar o rodapé do modelo de exploradores para v85.

## mini-mapa-v87.js (16/12/2026, ~08h55)
- Base v86 + perfil `victor-vescovo` (Five Deeps 2018–2019: Porto Rico → Sandwich do Sul → Java → Challenger Deep; Molloy Deep no Ártico. Linhas = ligação aproximada).
- Desfazer: voltar o rodapé do modelo de exploradores para v86.

## v88 (16/12, 09h20 Brasília)
- mini-mapa-v88.js = v87 + Bill Stone (bill-stone). Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v87.js.

## v89 (16/12, 11h10 Brasília)
- mini-mapa-v89.js = v88 + Nellie Bly (nellie-bly): volta ao mundo 1889–1890, sete trechos; o Pacífico usa longitudes acima de 180 para a linha seguir contínua. Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v88.js.

## v90 (16/12, 11h35 Brasília)
- mini-mapa-v90.js = v89 + Annie Smith Peck (annie-smith-peck): dois trechos aproximados (1908 Nova York–Panamá–Huascarán; 1911 Panamá–Mollendo–Arequipa–Coropuna) e pontos das montanhas (Matterhorn, Orizaba, Popocatépetl, Monte Madison). Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v89.js.

## v91 (16/12, 11h55 Brasília)
- mini-mapa-v91.js = v90 + Gertrude Ederle (gertrude-ederle): travessia a nado do Canal da Mancha em 6/8/1926, Cap Gris-Nez–Kingsdown (curva aproximada), pontos Dover e Calais; bbox apertado no Estreito de Dover. Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v90.js.

## v92 (16/12, 12h28 Brasília)
- mini-mapa-v92.js = v91 + Beryl Markham (beryl-markham): voo solo de 4–5/9/1936, Abingdon–Baleine Cove (Cape Breton) pelo grande círculo (traçado aproximado), segundo trecho Baleine Cove–Nova York (não voado), pontos Abingdon, Baleine Cove, Nova York e Njoro (Quênia); bbox -80 a 42 / -6 a 58. Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v91.js.

## v93 (16/12, 12h55 Brasília)
- mini-mapa-v93.js = v92 + Lynne Cox (lynne-cox): quatro nados com traçados curtos e aproximados — Pequena→Grande Diomedes no Estreito de Bering (7/8/1987; longitudes >180 como em Nellie Bly), Dover→Cap Gris-Nez (1972/1973), Estreito de Cook (4/2/1975), navio→praia em Neko Harbour (15/12/2002); ponto Los Alamitos (Califórnia); bbox -125 a 200 / -70 a 70. Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v92.js.

## v94 (16/12, 13h15 Brasília)
- mini-mapa-v94.js = v93 + Felicity Aston (felicity-aston): travessia solo da Antártida (25/11/2011–23/1/2012), plataforma de Ross/geleira Leverett → Polo Sul → montes Thiel → Hercules Inlet (traçado aproximado); pontos Geleira Leverett, Polo Sul, Montes Thiel, Hercules Inlet e Rothera; spec polar sul (raio 25), como Lincoln Ellsworth. Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v93.js.

## v95 (16/12, ~14h Brasília) — correções de mapa dos perfis novos
- mini-mapa-v95.js = v94 + (1) legenda: cada trecho com o próprio nome (spec['rot'] nos perfis; sem rot, "A → B" pelos pontos ou uma entrada só) — antes o título do mapa se repetia em cada trecho; (2) ficha: os pontos dos perfis novos aparecem como "Lugar" (cfg.tk), Vescovo como "Fossa oceânica"; (3) cfg.mg: margem extra no enquadramento inicial (56 px à esquerda para os botões, 48 px à direita para os rótulos), resolve o Popocatépetl colado na borda (Annie Peck); (4) rotas que ocupam mais de meio mundo (Vescovo, Nellie Bly, Lynne Cox) abrem no Plano (cfg.pl), com todas as rotas à vista — antes o globo de Vescovo abria na África.
- (5) configs polares gravadas com 'globo': 2 (gerar_perfis e gerar_v77) abriam o globo na África e com o hemisfério errado (ficha vazia): agora globo = [média circular das longitudes, latitude média com |lat| entre 65 e 85] — Felicity Aston [-97.2, -84.3], Lincoln Ellsworth [-91.8, -75.8], James Weddell [-46.7, -65], Hjalmar Johansen [65.9, 80]. Estes dois últimos (e Ellsworth) são perfis antigos da v77: só o centro inicial muda.
- Fora o item (5), só mudam as configs dos 14 perfis feitos por ferramentas/mini/gerar_perfis.py (Florence … Aston); os mapas dos perfis antigos e as outras páginas não mudam (tk e mg só valem onde estão definidos). Gerador: python3 ferramentas/mini/gerar_perfis.py 94 95 florence euclides snethlage arferreira bingham cabezadevaca vescovo billstone nellybly annie_peck ederle markham lynne_cox aston
- Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v94.js.

## v96 (16/12, ~13h40 Brasília) — ajustes depois da conferência da v95
- mini-mapa-v96.js = v95 + (1) com cfg.mg, o rótulo de cada lugar muda de lado (esquerda/direita/cima/baixo) em vez de sumir quando bate em outro — o Popocatépetl sumia ao lado do Orizaba (Annie Peck); (2) trecho único ganha nome "A → B" pelos pontos (Florence, Euclides, Snethlage, Ederle, Aston), em vez de repetir o título que já aparece em "lugares citados" na legenda. Ponto mais próximo agora com longitude corrigida pela latitude (Aston, perto do polo).
- Gerador: python3 ferramentas/mini/gerar_perfis.py 95 96 (os mesmos 14 perfis). Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v95.js (ou v94 para desfazer tudo de hoje à tarde).

## v97 (16/12, ~14h Brasília)
- mini-mapa-v97.js = v96 + Hermann Buhl (hermann-buhl): pontos Innsbruck, Piz Badile, Nanga Parbat, Broad Peak e Chogolisa, sem rotas; e o rótulo dos lugares (cfg.mg) tenta direita, cima, baixo e só por último esquerda (na v96 o Popocatépetl ia para a esquerda, embaixo dos botões). Gerador: python3 ferramentas/mini/gerar_perfis.py 96 97 (os 14 perfis + buhl). Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v96.js.

## v98 (16/12, ~14h25 Brasília)
- mini-mapa-v98.js = v97 + Jerzy Kukuczka (jerzy-kukuczka; 15 pontos, sem rotas) + com cfg.mg os rótulos dos lugares são posicionados de oeste para leste (symbol-sort-key = longitude): o lugar mais a oeste escolhe primeiro e fica à direita do ponto, longe dos botões (na v97 o Popocatépetl ainda ia para a esquerda, embaixo dos botões, porque o Orizaba escolhia antes). Gerador: python3 ferramentas/mini/gerar_perfis.py 97 98 (14 perfis + buhl + kukuczka). Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v97.js.

## v99 (16/12, ~14h10 Brasília)
- mini-mapa-v99.js = v98 + Nirmal Purja (nirmal-purja; Dana + os 14 oito mil com o ano de 2019, K2 também 2021, Broad Peak †2026; 3 linhas "Fase 1/2/3" de 2019 com nome por trecho em spec['rot'], 4 línguas; bbox 69–97 / 24–40). Gerador: python3 ferramentas/mini/gerar_perfis.py 98 99 purja. Desfazer: no rodapé do template de exploradores, voltar o src para mini-mapa-v98.js.


## mini-mapa-v100.js (16/12/2026, 20h59)
- Base v99 + perfil `aleksander-doba`: as 3 travessias do Atlântico de caiaque (2010–2011, 2013–2014 e 2017), traçado aproximado; pontos Police, Dakar, Acaraú, Lisboa, Bermudas, New Smyrna Beach, Nova Jersey, Le Conquet e Kilimanjaro. Gerador: ferramentas/mini/gerar_perfis.py 99 100 doba.
- Em uso desde 16/12 21h46 no rodapé do modelo de exploradores (antes v99). Desfazer: voltar para v99.

## mini-mapa-v101.js (16/12/2026, 22h16)
- Base v100 + perfil `salomon-august-andree`: o voo do Örnen (Danskøya → pouso no gelo, 11–14/7/1897) e a marcha no gelo (pouso → Kvitøya, julho–outubro de 1897), com traçado aproximado (as linhas ligam o começo e o fim de cada etapa); pontos Danskøya, pouso no gelo, Kvitøya, cabo Flora (1ª meta) e Sete Ilhas (2ª meta). Gerador: ferramentas/mini/gerar_perfis.py 100 101 andree.
- Em uso desde 16/12 22h19 no rodapé do modelo de exploradores (antes v100; backup: backup-webflow/andree-v101-2026-12-16/rodape-exploradores-antes.html). Desfazer: voltar para v100.

## mini-mapa-v102.js (16/12/2026, 22h44)
- Base v101 + perfil `michael-collins`: só pontos, sem rotas (West Point, Washington, Base Edwards, Houston, Cabo Kennedy, Naples e a amerrissagem da Apollo 11 no Pacífico, 24/7/1969). Gerador: ferramentas/mini/gerar_perfis.py 101 102 collins.
- Em uso desde 16/12 22h47 no rodapé do modelo de exploradores (antes v101; backup: backup-webflow/collins-v102-2026-12-16/rodape-exploradores-antes.html). Desfazer: voltar para v101.

## mini-mapa-v103.js (16/12/2026, 23h11)
- Base v102 + perfil `alexei-leonov`: só pontos, sem rotas (Listvyanka, Kaliningrado, Kremenchuk, Chuhuiv, Baikonur, o pouso da Voskhod 2 na região de Perm, 19/3/1965, e a Cidade das Estrelas com Moscou). Gerador: ferramentas/mini/gerar_perfis.py 102 103 leonov.
- Em uso desde 16/12 23h25 no rodapé do modelo de exploradores (antes v102; backup: backup-webflow/leonov-v103-2026-12-16/rodape-exploradores-antes.html). Desfazer: voltar para v102.

## mini-mapa-v104.js (17/12/2026, 02h32)
- Base v103 + perfil `nikolai-przhevalsky`: quatro rotas aproximadas, cada uma com o nome na legenda (1ª expedição 1870–1873, 2ª 1876–1877, 3ª 1879–1880, 4ª 1883–1885), e 12 pontos (lago Khanka, Kyakhta, Pequim, lago Kukunor, Lop Nor, Kulja, Zaysan, o ponto da volta a 260 km de Lhasa, Lhasa não alcançada, nascentes do rio Amarelo, Khotan, Karakol). Gerador: ferramentas/mini/gerar_perfis.py 103 104 przhevalsky.
- Em uso desde 17/12 02h42 no rodapé do modelo de exploradores (antes v103; backup: backup-webflow/przhevalsky-v104-2026-12-17/rodape-exploradores-antes.html). Desfazer: voltar para v103.

## mini-mapa-v105.js (17/12/2026, 03h12)
- Base v104 + perfil `sven-hedin`: só pontos, sem rotas (Estocolmo, Baku, Teerã, Kashgar, deserto de Taklamakan, Loulan, Leh, lago Manasarovar, Lhasa não alcançada, Pequim). Gerador: ferramentas/mini/gerar_perfis.py 104 105 hedin.
- Em uso desde 17/12 03h21 no rodapé do modelo de exploradores (antes v104; backup: backup-webflow/hedin-v105-2026-12-17/rodape-exploradores-antes.html). Desfazer: voltar para v104.

## mini-mapa-v106.js (17/12/2026, 10h46)
- Base v105 + perfil `freya-stark`: só pontos, sem rotas (Paris, Asolo, Beirute, Bagdá, castelo de Alamut, Cairo, Áden, Sanaa, Hadramaut, minarete de Jam). Gerador: ferramentas/mini/gerar_perfis.py 105 106 stark.
- Em uso desde 17/12 11h00 no rodapé do modelo de exploradores (antes v105; backup: backup-webflow/stark-v106-2026-12-17/rodape-exploradores-antes.html). Desfazer: voltar para v105.

## mini-mapa-v107.js (17/12/2026, 11h40)
- Base v106 + perfis `marie-tharp` e `bruce-heezen`: só pontos, sem rotas (Tharp: Ypsilanti, Athens, Tulsa, Lamont e Nyack, rifte da Dorsal Mesoatlântica, USNS Kane; Heezen: Vinton, Woods Hole, Lamont, Grand Banks, rifte, USNS Kane, perto da Islândia). Gerador: ferramentas/mini/gerar_perfis.py 106 107 tharp heezen.
- Em uso desde 17/12 11h53 no rodapé do modelo de exploradores (antes v106; backup: backup-webflow/tharp-heezen-v107-2026-12-17/rodape-exploradores-antes.html). Desfazer: voltar para v106.

## mini-mapa-destinos-v83.js (24/12/2026, noite)
- Base destinos-v82. Gerador: `python3 -B ferramentas/mini/gerar_destinos_v83.py`. Só o modelo Destinos usa esta família.
- Causa: em 370 guias (369 já no site, mais o de Saqqara, ainda na fila) a imagem reserva de `<figure class="ds-fig-map">` é a foto da capa, com alt de mapa. Em 119 a reserva é um mapa de verdade (svg). Contado na última cópia de 489 guias, nas filas e nos backups.
- Agora: a foto não aparece nem durante a carga. Se o mapa não abrir (sem WebGL, sem MapLibre ou dados fora do ar), entra uma caixa com "O mapa interativo não abriu neste aparelho" e o botão do Mapa da aventura, nas 4 línguas, claro e escuro. O botão da seção vem para dentro da caixa, para não repetir. Sem WebGL, o MapLibre nem é baixado.
- Reserva que é mapa (`.svg`, ou "mapa"/"map" no nome) continua aparecendo como antes.
- `reserva-1.0.0.svg`: desenho neutro para os guias futuros, posto por `reserva()` em `ferramentas/destinos/peruacu-lund/comum.py`. O alt diz o que o desenho é; a descrição do mapa vai em `data-mapa-alt`, que só a v83 em diante lê.
- Limite: sem JavaScript, os 370 guias ainda mostram a foto com o alt de mapa. O Mapa da aventura também usa WebGL, então o botão pode não resolver num aparelho sem ele.
- Em uso: ainda não. Trocar no rodapé do modelo Destinos (`6b0837c91c01a8c7356ac753`) v82 por v83. Desfazer: voltar para v82.

## mini-mapa-destinos-v91.js (27/12/2026)
- Base destinos-v90 + 1 mapa: `franz-josef-land`, com a rota da descoberta (Weyprecht e Payer, navio Tegetthoff, 1872–1874): 4 trechos, 5 pontos novos e os 4 cabos de antes, 4 línguas. Leva `px:1`, então vence o `data-mm` do CMS. Nenhuma outra página mudou.
- Geometria de `v1/mapa-rotas-v3.json`. Gerador, fontes e limites: `ferramentas/mapa-tegetthoff-2026-12-27/guia/`.
- `sha384-LWYmqeS9Xnadwc4CTQAlGmG6SZ/qlf+ni49Y4GaV3uEiQMmSf2Vv3jbQhFEVNSUW`
- Em uso: ainda não. Trocar v90 por v91 no rodapé do modelo Destinos e só depois aplicar `ferramentas/cms/fila/destinos-russia-norte-5.json`. Desfazer: voltar para v90 e desfazer a fila 5.
