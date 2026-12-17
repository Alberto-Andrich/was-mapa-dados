# Perfis novos de Grandes exploradores (lista aprovada em 16/12/2026)

Regra do Alberto (16/12, 07h01): fazer um perfil atrás do outro, sem perguntar; cada perfil com o mapa da WAS (mini mapa interativo,
rotas e pontos do perfil); fotos só em Creative Commons ou domínio público, com crédito; dúvida vai para a fila de pendências (abaixo) e o trabalho segue.

## Como cada perfil é feito
1. ferramentas/exploradores/perfis/<nome>.py (dados nas 4 línguas, campo mapa.spec com rotas e pontos).
2. Fotos do Commons: linha em ferramentas/fotos-leves/commons-recortes.txt -> workflow "Recortes avulsos" grava v1/leves-h/<chave>-1600/-960.webp.
3. python3 ferramentas/exploradores/build.py <nome> -> payloads em backup-webflow/exploradores-2026-12-13/<slug>-<lg>.json e SVG de reserva.
4. Item no CMS (coleção 6b0837c0a87db1ef502abe95) nas 4 línguas.
5. Mapa da WAS: python3 ferramentas/mini/gerar_perfis.py <base> <nova> <perfis...>; rodapé do modelo (página 6b0837c0a87db1ef502abea0) passa para a versão nova.
6. Publicação só no espelho; conferência por amostragem (1 página), temas claro e escuro, verificador de contraste.
Desfazer um perfil: arquivar o item (não apagar). Desfazer o mapa: voltar o rodapé do modelo para a versão anterior.

## Feitos
- Hercule Florence — item 6b22633398c300e6ac7330b7, slug hercule-florence, foto 6b22633398c300e6ac7330b2. Mini mapa v81 (modelo exploradores: v77 -> v81). Conferido 16/12 07h20: mapa da WAS carregado, verificador sem itens novos nos dois temas (só o texto oculto do mapa, já conhecido).
- Euclides da Cunha — item 6b2265c258f7983692d3a01d, slug euclides-da-cunha, foto 6b2265c258f7983692d3a018. Mini mapa v82. Conferido 16/12 07h35 (mapa da WAS e verificador nos dois temas).
- Emilie Snethlage — item 6b2268a5f8f1cf08e326f839, slug emilie-snethlage, foto 6b22698d4a17539a48c4aca0. Mini mapa v83. Conferido 07h50 (mapa da WAS; verificador achou anos da linha do tempo e legenda com pouco contraste em fundo dw-alt, corrigido no rodapé do modelo; depois zero itens nos dois temas).

## Pendências para perguntar depois
1. [RESOLVIDO 07h24: usar o que tem] Florence: o único retrato livre é uma foto pequena (340 x 462 px, c. 1875). Há uma pintura de Sílvia Basílio de Matos no Centro de Memória da Unicamp, mas sem licença clara. Fica a foto pequena até haver opção melhor.
2. [RESOLVIDO 16/12 13h50: rota "Expedição Langsdorff" (id langsdorff) no mapa-rotas.json, rotas-indice.json e i18n; traçado aproximado: Rio → Porto Feliz → Tietê, Paraná, Pardo, Taquari, Paraguai → Cuiabá → Diamantino → Arinos/Juruena/Tapajós → Santarém → Belém, e o ramo Guaporé/Madeira até o Amazonas; backup em rota-langsdorff-antes/] Florence: rota da expedição ainda não estava no Mapa da aventura (mapa-rotas.json não tem a expedição Langsdorff). Sugerir criar a rota "Expedição Langsdorff" no mapa principal.
3. [RESOLVIDO 07h25: perfis separados; cada perfil menciona o parceiro com link e, se possível, uma foto da dupla] Duplas da lista (Tharp e Heezen, B. Piccard e Jones, Mallory e Irvine, Herzog e Lachenal): um perfil para a dupla ou um para cada pessoa? Vão para o fim da fila até a resposta.

## Fila (lista de 28 do Alberto, em lista-28-do-alberto.txt; depois as 43 sugestões aprovadas)
Ordem: a da lista, com as duplas no fim. - 4. Alexandre Rodrigues Ferreira (16/12 07h56): item 6b226d1b4b132b938ed6bb72, foto 6b226d1b4b132b938ed6bb6d, mini-mapa v84. Fotos: retrato atribuído (domínio público) e corte de canoa por Codina. Testado nos dois temas: só o alt oculto do mapa (já conhecido). Desfazer: arquivar o item e voltar o rodapé para v83.
- Pendência 4 [RESOLVIDA 16/12 13h50, mini mapa v95–v98: cada trecho com nome próprio, spec['rot'] nos perfis; sem rot, "A → B"] (menor): a legenda do mini mapa repete "A Viagem Filosófica" nas 4 linhas (um nome por trecho seria melhor).

- 5. Hiram Bingham (16/12 08h15): item 6b2270a3ee5134d8c8837742, foto 6b2270a1ee5134d8c8837715, mini-mapa v85, categoria Montanhas. Fotos: retrato 1916 (Harris & Ewing) e Machu Picchu 24/07/1911 (H. L. Tucker), domínio público. Testado nos dois temas: só o alt oculto do mapa. Desfazer: arquivar o item e voltar o rodapé para v84.
- Nota: o ID da categoria Aviação no resumo antigo estava errado; a lista certa está em ferramentas/exploradores/CATEGORIAS.md.

- 6. Álvar Núñez Cabeza de Vaca (16/12 08h30): item 6b2274102a601c22cedd3e90, foto 6b2274102a601c22cedd3e66, mini-mapa v86, categoria Desertos e grandes travessias. Fotos: monumento em Jerez (CC0) e mural da Praça Rio Iguaçu, Curitiba (CC BY-SA 4.0). Não há retrato da época. Testado nos dois temas: só o alt oculto do mapa. Desfazer: arquivar o item e voltar o rodapé para v85.
- Pendência 4 vale também aqui: a legenda do mini mapa repete o título do mapa em cada trecho.

- 7. Victor Vescovo (16/12 08h55): item 6b2279fbf058631b837b2ed5, foto 6b2279fbf058631b837b2ed0, mini-mapa v87, categoria Oceanos e navegação. Pessoa viva: sem retrato; fotos do submarino Limiting Factor e do fundo do Challenger Deep (CC BY-SA 4.0). Primeiro perfil de pessoa viva: o build agora omite a linha "Morte" quando morte=''. Testado nos dois temas: só o alt oculto do mapa. Desfazer: arquivar o item e voltar o rodapé para v86.
- Pendência 5 [RESOLVIDA 16/12 13h50, v95: rotas de mais de meio mundo abrem no Plano; pontos com tipo "Fossa oceânica"; nos outros perfis novos, "Lugar"]: no mapa de Vescovo, o globo abre centrado na África (centro do bbox mundial) e as rotas só aparecem ao girar ou no modo Plano; e a ficha chama as fossas de "Cidade". Ver se dá para abrir no Plano e usar outro rótulo.



## Regra do Alberto (16/12, 07h31) — duplas
- Grandes exploradores que fizeram algo em dupla têm perfis SEPARADOS (cada um é uma personalidade e merece destaque próprio).
- Em cada perfil: uma seção sobre o trabalho da dupla (pode ser o mesmo texto nos dois perfis), com a mesma foto dos dois juntos quando houver, e link para o perfil do outro. Quando um aparece, o outro sempre aparece.
- Fim da fila: separar perfis de dupla que já existem no portal (ex.: Hillary e Tenzing) e outros iguais.
- Exceção: exploradores e aventureiros da WAS que são casal ficam sempre juntos num perfil só (Roy Rudnick e Michelle Weiss, Alcides Falanghe e Tatiana Zanardi, Danilo Espanha e Luá Galvão etc.).
- Lição técnica: esperar o Worker publicar as fotos novas (deploy concluído) antes de criar o item no CMS; se a URL der 404, o campo foto-principal fica vazio.

## 8. Bill Stone (09h25 Brasília)
- Item 6b227fc2028de15c3ba3961b (pt/en/es/fr), slug bill-stone, categoria Cavernas. Pessoa viva: sem retrato; fotos do Sistema Huautla (Kasia Biernacka, CC BY-SA 4.0). foto fileId 6b227fc2028de15c3ba39616.
- Mini mapa v88 no rodapé do template. Espelho publicado.
- Correção FR: "plus bas que là où sont allés les explorateurs".
- Desfazer: isDraft true no item; rodapé voltar para v87.
- Pendente: conferência claro/escuro da página.

Próximo: cartela Heróis invisíveis (pedido 09h19), depois Nellie Bly.
- 16/12 10h48 Bill Stone conferido no espelho: claro e escuro sem alertas; mini mapa v88 carrega.

## 9. Nellie Bly (11h10 Brasília)
- Item 6b2299fb98b8a080f4066eae (pt/en/es/fr), slug nellie-bly, categoria Desertos e grandes travessias (também Oceanos e navegação no texto). foto fileId 6b2299fb98b8a080f4066ea9.
- Fotos (domínio público, Commons): retrato c. 1890 por H. J. Myers (LoC cph.3b22819, "Nellie Bly 2.jpg", sem recorte, rosto já em evidência); jogo "Round the World with Nellie Bly", página do The World de 26/01/1890 ("Round the world with Nellie Bly 1890.jpg").
- Mapa: volta ao mundo para o leste, bbox -100 a 260 com wrap (SVG) e longitudes acima de 180 no Pacífico (mapa da WAS); a linha sai no Kansas pela direita e volta pela esquerda.
- Mini mapa v89 no rodapé do template. Espelho publicado ~11h08.
- Conferido 11h12: verificador sem itens no claro e no escuro; #mapa com canvas e src mini-mapa-v89.js (globo abre centrado na Ásia, rota inteira visível).
- Desfazer: isDraft true no item (4 línguas); rodapé voltar para v88.
- Pendência 6 [RESOLVIDA 16/12 13h50: frase nova nas 4 línguas, item atualizado] (menor): o texto do mapa fala em "borda direita/esquerda", que vale para o modo Plano; no Globo a linha é contínua. Pendência 4 também aqui (legenda repete o título em cada trecho).

## 10. Annie Smith Peck (11h40 Brasília)
- Item 6b22a02950091ad6eba6bc67 (pt/en/es/fr), slug annie-smith-peck, categoria Montanhas. foto fileId 6b22a02950091ad6eba6bc63.
- Fotos (domínio público, Commons): retrato com roupa de escalada, estúdio Chickering, carimbo New York Herald Syndicate 24/05/1911 (LoC LCCN 97504565), recortado (0.10,0.09,0.90,0.62) para tirar carimbos e destacar o rosto; Peck e os dois guias suíços no convés, 29/06/1908.
- Mapa: bbox -114 a 14 (Américas e Alpes); trechos aproximados 1908 (Nova York–Panamá–Chimbote–Yungay–Huascarán) e 1911 (Panamá–Mollendo–Arequipa–Coropuna); pontos Providence, Matterhorn, Orizaba, Popocatépetl, Monte Madison.
- Botões: Hiram Bingham (subiu o pico mais alto do Coropuna em 15/10/1911) e Nellie Bly. Fanny Bullock Workman não tem perfil.
- Mini mapa v90 no rodapé do template. Espelho publicado ~11h35.
- Conferido 11h38: verificador sem itens no claro e no escuro; #mapa com canvas e src mini-mapa-v90.js; as duas fotos carregam.
- Desfazer: isDraft true no item (4 línguas); rodapé voltar para v89.
- Pendência 7: a licença das duas fotos não foi lida na página do Commons (o Commons está bloqueado nesta sessão); as duas são anteriores a 1929 e vêm da LoC/Commons, mas vale abrir as páginas e confirmar a marca de domínio público.
- Pendência 8 (menor): o item PT usa a foto do retrato pelo Worker no corpo (criado antes do fileId); EN/ES/FR usam o CDN. As duas URLs funcionam.
- Pendência 4 também aqui (legenda do mini mapa repete o título em cada trecho). No mapa da WAS, o rótulo Popocatépetl fica perto da borda esquerda no zoom inicial.

## 11. Gertrude Ederle (11h56 Brasília)
- Item 6b22a4800cdfccb6b2743894 (pt/en/es/fr), slug gertrude-ederle, categoria Oceanos e navegação. foto fileId 6b22a4800cdfccb6b274388f.
- Fotos (licença lida na API do Commons pelo navegador embutido: LicenseShortName "Public domain" nas duas): "Gertrude Ederle.jpg" (Bain News Service, LoC; ela nadando, rosto em evidência, sem recorte) e "Gertrude Ederle parade NYWTS.jpg" (desfile na Broadway, 27/08/1926, fotógrafo do New York World-Telegram and the Sun).
- Mapa: bbox 0,95–2,15 / 50,74–51,32 (Estreito de Dover); curva aproximada Cap Gris-Nez → Kingsdown; pontos Dover e Calais. No SVG de reserva a costa é grosseira (Natural Earth) e Dover cai no mar; no mapa da WAS (satélite) fica certo.
- Certezas: tempo (14 h 39 oficial; 14 h 31/14 h 34 na imprensa), largada 7h05/7h08, distância nadada (~35 milhas), Kingsdown x Deal, motivo da retirada em 1925, ano de nascimento (1905 pela certidão; 1906 em muitas fontes).
- Botões: Amelia Earhart (também mulher recordista dos anos 1920, desfile em Nova York) e lista. Lynne Cox e Matthew Webb não têm perfil.
- Correção no build.py: a elisão francesa ("de Ederle" -> "d’Ederle") pegava "Gertrude Ederle" e gerava "Gertrud’Ederle"; agora usa limite de palavra (\b). Não afeta perfis anteriores (nenhum tinha nome terminado em "de" antes do nome curto com vogal).
- Mini mapa v91 no rodapé do template. Espelho publicado ~11h54.
- Conferido 11h56: verificador sem itens no claro e no escuro; #mapa com canvas e src mini-mapa-v91.js; as duas fotos carregam (1600 px).
- Desfazer: isDraft true no item (4 línguas); rodapé voltar para v90.
- Pendência 9 (menor): Lynne Cox e Matthew Webb seriam bons perfis para ligar a este (nadadores do canal).

## 12. Beryl Markham (12h33 Brasília)
- Item 6b22ad5291b1a885a70cdf78 (pt/en/es/fr), slug beryl-markham, categoria Aviação. foto fileId 6b22ad5191b1a885a70cdf57.
- Fotos (licença lida na API do Commons pelo navegador embutido): "Beryl Markham (12990136984).jpg" (LicenseShortName "CC BY 2.0", Artist Tekniska museet, c. 1930; ela ao lado de um biplano, rosto em evidência, sem recorte) e "M. Percival (auteur de l'avion piloté par Mme Markham) et Mme Beryl Markham dînent ensemble - btv1b9045336m.jpg" ("Public domain", Agence de presse Meurisse/BnF, out. 1936; recorte 0.08,0.09,0.95,0.94 para tirar a moldura do arquivo, chave markham-percival-jantar).
- Descartadas: "Beryl Markham före start över nordatlanten.jpg" (domínio público, mas é a mesma foto do retrato, girada e escaneada de revista; o avião é um biplano, não o Vega Gull; chaves markham-partida-1936 e markham-percival-1936 ficaram sem uso no v1/leves-h). Não há foto livre do Vega Gull em Baleine Cove no Commons.
- Mapa: bbox -80 a 42 / -6 a 58; R1 Abingdon–Baleine Cove pelo grande círculo (passa pela Irlanda; aproximado), R2 Baleine Cove–Nova York (não voado); pontos Abingdon, Baleine Cove, Nova York e Njoro (Quênia). No mapa da WAS o globo abre mostrando o Atlântico e o Quênia.
- Certezas: duração (20 h / 21 h 35 / 24 h) e distância (2.612 / 2.700 milhas); idade na chegada ao Quênia e ano da licença de treinadora (1920/1921); autoria de West with the Night (Raoul Schumacher x conclusão de Mary S. Lovell) em "Especulação"; "primeira pessoa da Inglaterra à América do Norte".
- Botões: Amelia Earhart e lista. Tom Campbell Black, Bror Blixen e Denys Finch Hatton não têm perfil.
- FR revisado: nome sem elisão errada ("de Markham"); trocado "qu’elle ne vola jamais" por "qu’elle ne parcourut jamais" antes de criar o item.
- Mini mapa v92 no rodapé do template. Espelho publicado ~12h32.
- Conferido 12h33: verificador sem itens no claro e no escuro (duas medições); #mapa com canvas e src mini-mapa-v92.js; as duas fotos carregam (1300 e 1600 px).
- Desfazer: isDraft true no item (4 línguas); rodapé voltar para v91.
- Pendência 10 (menor): o item PT usa as fotos pelo Worker no corpo (criado antes do fileId); EN/ES/FR usam o CDN no retrato (igual à pendência 8).

## 13. Lynne Cox (12h56 Brasília)
- Item 6b22b22a2458349da2c13aaf (pt/en/es/fr), slug lynne-cox, categoria Oceanos e navegação. Pessoa viva (morte vazia, sem linha de morte). foto fileId 6b22b22a2458349da2c13aaa.
- Fotos (licença lida na API do Commons pelo navegador embutido): "Lynne Cox.jpg" (LicenseShortName "CC BY-SA 2.0", Artist TEDxMonterey, 13/04/2012; retrato livre dela, recortado 0.08,0.15,0.92,0.70 = chave cox-retrato-busto) e "Orlova(js).jpg" ("CC BY 3.0", Jerzy Strzelecki, 2000; o navio Lyubov Orlova em Neko Harbour, o mesmo navio de onde ela nadou em 2002). Chave cox-retrato (inteira) ficou sem uso no v1/leves-h. Fotos das Diomedes no Commons são pequenas (640 px) e não foram usadas.
- Mapa: bbox -125 a 200 / -70 a 70 (mundo); Diomedes com longitude >180 (191,06/190,95), como em Nellie Bly; quatro traçados curtos e aproximados (Pequena→Grande Diomedes 1987; Dover→Cap Gris-Nez 1972/1973; Estreito de Cook 1975; navio→praia em Neko Harbour 2002) e ponto Los Alamitos (Califórnia).
- Certezas: temperatura em Bering (38 °F/3,3 °C a 44 °F/6–7 °C) e tempo (2 h 5 / 2 h 6 / 2 h 16); distância e temperatura na Antártida (1,22 mi/1,96 km; 1.900 m; 1,06 mi; 0–0,5 °C); largura do Cook (16 km x 13,5 mi) e ano no International Swimming Hall of Fame (1992 na Encyclopedia.com x 2000 no IMSHOF). Especulação: peso político do nado; fontes (HISTORY.com) que põem o brinde "no ano seguinte" (o INF foi assinado em 8/12/1987).
- Botões: Gertrude Ederle e lista. Matthew Webb e Diana Nyad não têm perfil.
- FR/ES revisados antes de criar os itens (sem elisão errada; "traité FNI").
- Mini mapa v93 no rodapé do template. Espelho publicado ~12h51.
- Conferido 12h55: #mapa com canvas e src mini-mapa-v93.js; as duas fotos e o SVG carregam (1600/1600/1000 px). Verificador: escuro sem itens; claro acusou só o span .wmm-sr do mapa (texto para leitor de tela, 1×1 px recortado, invisível; falso positivo, repetido 1,5 s depois). localStorage 'was-tema' e data-tema removidos.
- Desfazer: isDraft true no item (4 línguas); rodapé voltar para v92.
- Pendência 11 (menor): o verificador de contraste conta o span .wmm-sr (invisível) do mini mapa no tema claro; vale ensinar o verificador a ignorar elementos recortados (clip rect 0) — vale para todos os perfis com mapa.

## 14. Felicity Aston (13h20 Brasília)
- Item 6b22b7561ad67f6d48b1353c (pt/en/es/fr), slug felicity-aston, categoria Polos. Pessoa viva (morte vazia, sem linha de morte). foto fileId 6b22b7561ad67f6d48b13538.
- Fotos (licença lida na API do Commons pelo navegador embutido; as duas com LicenseShortName "CC BY-SA 4.0" e Artist "Felicity Aston", ou seja, do acervo dela): "Felicity Aston portrait.JPG" (2005, rosto em evidência, sem recorte = chave aston-retrato-2005) e "Felicity Aston in Antarctica.JPG" (03/12/2009, Antártida, durante a expedição da Commonwealth; esquiadora pequena com trenó vermelho = chave aston-antartida-2009). Chaves aston-estacao-2000 ("Felicity Aston weather station.JPG", 2000, estação meteorológica e Twin Otter do BAS) e aston-gelo-2010 ("Felicity Aston frozen breath.JPG", 2010, rosto coberto de gelo) ficaram sem uso no v1/leves-h. Sem foto livre de Hercules Inlet no Commons.
- Mapa: spec polar sul (raio 25), como Lincoln Ellsworth; rota aproximada plataforma de Ross/geleira Leverett → Polo Sul → montes Thiel → Hercules Inlet; pontos Geleira Leverett, Polo Sul, Montes Thiel, Hercules Inlet, Rothera.
- Direção da travessia: Ross/Leverett → Polo Sul → Hercules Inlet (GWR, AP, site dela) — o contrário do pedido original (Hercules → Polo → Leverett).
- Certezas: distância e número de mulheres da expedição de 2009 (900/904/911 km/562 mi; 7 ou 8); tamanho da equipe de 2018 (10 + ela; 11 ou 12); isqueiros (2 na AP, 3 na Smithsonian). Especulação: "sem ajuda" x dois reabastecimentos por avião e parte do caminho na SPoT. A "Eurasian Arctic Ice Team (2018)" do pedido é a Women's Euro-Arabian North Pole Expedition (chegada ao Polo Norte em 21/04/2018).
- Botões: Børge Ousland (borge-ousland, travessia solo da Antártida em 1996–97, com pipa) e lista.
- FR/ES revisados antes de criar os itens (elisão "d’Aston" correta).
- Mini mapa v94 no rodapé do template (depois outro agente fez o v95, que inclui Aston). Espelho publicado ~13h17.
- Conferido 13h19 em /explorers/felicity-aston: verificador sem itens no escuro; no claro só o span .wmm-sr (falso positivo conhecido), repetido 1,5 s depois; #mapa com canvas e src mini-mapa-v94.js; as duas fotos (1600 px) e o SVG (1000 px) carregam. localStorage 'was-tema' e data-tema removidos.
- PROBLEMA: o mini mapa abre mostrando a África, não a Antártida, e a ficha à direita fica vazia. Mesmo comportamento em lincoln-ellsworth (conferido). Causa provável: ferramentas/mini/gerar_perfis.py põe 'globo': 2 para proj 'sul'/'norte', mas o mini mapa espera cfg.globo = [lng, lat] (centro do globo); com 2, cfg.globo[0] e [1] ficam undefined. Correção sugerida: no gerador, globo = [lon médio da rota, -82] para 'sul' (ou ler spec['globo']), numa versão nova do mini mapa.
- Desfazer: isDraft true no item (4 línguas); rodapé voltar para v93.

## 15. Hermann Buhl (13h36 Brasília)
- Item 6b22bc191a750cd2c2127725 (pt/en/es/fr), slug hermann-buhl, categoria Montanhas. foto fileId 6b22bc191a750cd2c212770b.
- Fotos (licença lida na API do Commons pelo navegador embutido): "USIS - Hermann Buhl im Wiener Konzerthaus (cropped).jpg" (LicenseShortName "Public domain", Artist fotógrafo a serviço da United States Information Agency/USIS, 28/10/1953, Biblioteca Nacional da Áustria; retrato, 1025 px, chave buhl-retrato-1953) e "Nanga Parbat-upper rakhiot face and summit.jpg" ("CC BY-SA 2.0", Guilhem Vellut; chave buhl-nanga-rakhiot). Fotos dos anos 1950 com outras licenças não foram usadas.
- Mapa: só pontos (sem rotas): Innsbruck, Piz Badile, Nanga Parbat, Broad Peak, Chogolisa; bbox 2 a 90 / 24 a 52 (alargado depois da primeira versão, que cortava o rótulo "Broad Peak").
- Certezas: hora da saída para o cume (1 h / 2 h / 2 h 30); altura do bivaque (~7.900 / ~8.000 m); tempo no Piz Badile (4 h 30 / 5 h) e ano do Watzmann no inverno (fev. 1953 / 1952); altura do Chogolisa (7.665 x 7.654 m). Especulação: efeito do Pervitin.
- Botões: Reinhold Messner (reinhold-messner) e lista. Kurt Diemberger não tem perfil.
- FR/ES revisados antes de criar os itens ("de Hermann Buhl" sem elisão, h aspirado).
- Mini mapa NÃO mexido (outro agente cuida do v95/v96): Buhl pendente de entrar no mini mapa. A página carrega mini-mapa-v95.js.
- Espelho publicado ~13h31. Conferido ~13h33 (mapa revisto depois do deploy do SVG alargado) em /explorers/hermann-buhl: verificador 1.0.1 sem itens no claro e no escuro; retrato (1025 px), foto do Nanga Parbat (1600 px) e SVG (1000 px) carregam. localStorage 'was-tema' e data-tema removidos.
- Desfazer: isDraft true no item (4 línguas).
- Pendência (menor): o item PT usa o retrato pelo Worker no corpo (criado antes do fileId); EN/ES/FR usam o CDN (igual às pendências 8 e 10).

## Correção dos mapas (16/12, 13h50 Brasília)
- Mini mapa: v94 → v95 → v96 → v97 → v98 no rodapé do modelo (detalhes em v1/mini/LEIA.md). Gerador ferramentas/mini/gerar_perfis.py: legenda com spec['rot'] (rótulos por trecho, 4 línguas; adicionados em arferreira, bingham, cabezadevaca, vescovo, billstone, nellybly, annie_peck, markham, lynne_cox) ou "A → B" automático; cfg.tk (tipo na ficha; spec['tipo'] em vescovo); cfg.mg (margem para botões e rótulos, rótulos mudam de lado, de oeste para leste); cfg.pl para rotas com mais de 180° de longitude; globo [lon, lat] para configs polares.
- Conferido 13h45–13h50 no espelho: Vescovo (abre no Plano com as 4 rotas, legenda por trecho, ficha "Fossa oceânica"), Annie Peck (Popocatépetl visível; legenda 1908/1911), Nellie Bly (Plano, 7 trechos com nome, frase nova), Bill Stone (4 trechos com nome), Felicity Aston e Lincoln Ellsworth (abrem na Antártida, ficha preenchida), Amelia Earhart (perfil antigo, igual a antes). Verificador de contraste 1.0.1 em Vescovo: zero itens no claro e no escuro; tema restaurado.
- Pendência 12 (menor): em Annie Peck, Orizaba e Popocatépetl ficam a 1,3° um do outro; com o zoom inicial um dos dois rótulos fica à esquerda, perto dos botões (na v98 é o Orizaba). Solução possível: zoom inicial maior no México ou rótulo fixo por ponto.
- Pendência 13 (menor): perfis antigos da v77 com um trecho só (ex.: Lincoln Ellsworth) ainda repetem o título na legenda ("A travessia de 1935" duas vezes) e chamam todos os pontos de "Cidade" na ficha (Ilha Dundee). O gerador novo resolve só os perfis feitos por gerar_perfis.py.
- Pendência 14 (menor): nos mapas com cfg.pl (Vescovo, Nellie Bly, Lynne Cox), o círculo de destaque inicial ("radar") aparece por 5 s no centro do bbox (África/Ásia), não num lugar do perfil.
- Pendência 15 (menor): rota Langsdorff no Mapa da aventura sem paradas (mapa-paradas/rotas-paradas) e sem item na linha do tempo; traçado simplificado (31 + 21 pontos).

## 16. Jerzy Kukuczka (13h56 Brasília)
- Item 6b22c0f3cb31e247ef524af8 (pt/en/es/fr), slug jerzy-kukuczka, categoria Montanhas. foto fileId 6b22c0f3cb31e247ef524aef. O item PT foi criado sem corpo e atualizado em seguida com o corpo que já usa o CDN (sem a pendência do retrato pelo Worker).
- Fotos (licença lida na API do Commons pelo navegador embutido): "Jerzy Kukuczka Mount Everest 1980.jpg" (LicenseShortName "Public domain" — PD-Poland, foto publicada antes de 1994 sem aviso de direitos; Artist Andrzej Heinrich, primavera de 1980; recorte do Commons a partir de "Mount Everest - Kukuczka Czok.jpg"; 1101 px; chave kukuczka-everest-1980) e "Memorial - Rafal Cholda, Czeslaw Jakiel and Jerzy Kukuczka.jpg" ("CC BY-SA 3.0", Surendra Pai, 16/05/2012; memorial perto de Chukhung com a face sul do Lhotse; chave kukuczka-memorial-lhotse). Chave kukuczka-czok-everest-1980 (foto original com Czok) ficou sem uso no v1/leves-h. Murais e monumentos de Katowice (CC BY-SA 4.0) não foram usados.
- Mapa: só pontos, bbox 12 a 112 / 18 a 55: Katowice + os 14 oito mil com o ano. Os cumes ficam colados, então os rótulos são deslocados com linha-guia: novo 5º elemento opcional em pts, (lon, lat) do rótulo, em ferramentas/exploradores/mapa.py (não muda os outros perfis). Conferido em PNG (rsvg) sem rótulo cortado.
- Pesquisa: 7 anos, 11 meses e 14 dias confirmado (Lhotse 4/10/1979 → Shishapangma 18/9/1987); 10 vias novas e 4 no inverno (3 primeiras: Dhaulagiri, Kangchenjunga, Annapurna; Cho Oyu foi a 2ª de inverno, por via nova); oxigênio só no Everest. "Mineiro" NÃO confirmado: as fontes dizem eletricista (e pintor de chaminés para pagar expedições); ficou só eletricista.
- Certezas: datas divergentes (Everest 18/19 mai 1980; Gasherbrum II 23/6 ou 1/7/1983; Cho Oyu 13/15 fev 1985); altura da queda (~8.200 / 8.350 m) e corda (6 / 7 mm); 10 ou 9 vias novas; revisão de 2023 do 8000ers.com/Guinness ("cumes verdadeiros") que não lhe conta as 14. Especulação: quanto houve de rivalidade com Messner.
- Botões: Reinhold Messner, Hermann Buhl e lista.
- FR/ES revisados antes de criar os itens (FR: "d’Andrzej", "de Kukuczka" sem elisão; ES: corrigido "ya la había intentado").
- Mini mapa NÃO mexido: Kukuczka pendente de entrar no mini mapa. A página carrega mini-mapa-v98.js.
- Espelho publicado ~13h53. Conferido ~13h55 em /explorers/jerzy-kukuczka: verificador 1.0.1 sem itens no claro e no escuro; retrato (1101 px), memorial (1600 px) e SVG (1000 px) carregam; botões certos; FR abre com título e lead certos. localStorage 'was-tema' e data-tema removidos.
- Desfazer: isDraft true no item (4 línguas); mapa.py: o 5º elemento é opcional (pode ficar).

## 17. Nirmal Purja (14h15 Brasília)
- Item 6b22c499ba7e1d2755e749cb (pt/en/es/fr), slug nirmal-purja, categoria Montanhas. foto fileId 6b22c499ba7e1d2755e749c6. PT criado sem corpo e atualizado com o corpo que já usa o CDN.
- ATENÇÃO: a tarefa dizia "pessoa viva", mas Purja MORREU em 30/07/2026 numa avalanche no Broad Peak (Paquistão), com outros nove alpinistas (Elite Exped, Reuters, AFP, Al Jazeera, Kathmandu Post; corpo achado em 02/08). O perfil segue o modelo de Kukuczka (com morte): kicker 1983–2026, linha de morte, seção "A avalanche no Broad Peak".
- Fotos (licença lida na API do Commons pelo navegador embutido; só havia 2 arquivos com o nome dele): "Nirmal Purja.jpg" (LicenseShortName "CC BY-SA 4.0", Artist Gwrthanesh / Thaneswar, Katmandu, 30/10/2019, chegada depois do Shishapangma; chave purja-retrato-2019) e "K2 2006b.jpg" ("CC BY 3.0", Svy123, agosto de 2006; chave purja-k2). Não usado: "NIRMAL PURJA "NIMS".jpg" (CC BY-SA 4.0, Iamthanes, acampamento-base do Everest, 2021). A foto do trânsito no Everest (2019) é dele e não tem licença livre: só citada no texto.
- Mapa: bbox 69–97 / 24–40; Dana + os 14 oito mil com 2019 (K2 "2019 e 2021 (inverno)", Broad Peak "2019 (†2026)"), rótulos deslocados com linha-guia (p[4]) e 3 linhas tracejadas = fases de 2019 na ordem dos cumes (não é o caminho), spec['rot'] "Fase 1/2/3" nas 4 línguas. Conferido em PNG (rsvg).
- Certezas: confirmado (14 de 2019 com O2; K2 no inverno 16/01/2021; cumes verdadeiros Manaslu 27/09 e Dhaulagiri 08/10/2021; morte); não confirmado (K2 sem O2 — só a palavra e fotos dele, fotógrafo não subiu, Urubko duvidou; recorde de 2019 inválido para o 8000ers.com como 14 cumes verdadeiros, Guinness conta o tempo com os de 2021; números da avalanche); especulação (valor do estilo). Legado cita, de forma neutra, as acusações publicadas pelo NYT em 2024 e a negação dele.
- Botões: Jerzy Kukuczka, Reinhold Messner e lista.
- Mini mapa v99 (v98 + purja); rodapé do modelo v98 → v99.
- Espelho publicado ~14h11. Conferido ~14h14 em /explorers/nirmal-purja: verificador 1.0.1 sem itens no claro e no escuro; #mapa com canvas, src v99, legenda com as 3 fases, globo abrindo no Himalaia; retrato (1600 px), K2 (1600 px) e SVG (1000 px) carregam; FR com título e lead certos. localStorage 'was-tema' e data-tema removidos.
- Desfazer: isDraft true no item (4 línguas); rodapé de volta para mini-mapa-v98.js.


## 18. Aleksander Doba (16/12; iniciado ~14h, parado às 14h30; completado no CMS às 20h59 pela conta que recebeu o dossiê das 20h30)
- Item 6b22ca84f08bcd1e634fb5f4 (slug aleksander-doba), Grandes exploradores, categoria Oceanos e navegação, país pl. O item PT tinha sido criado às 14h29 com o corpo vazio. Corpo PT gravado às 20h55; EN, ES e FR criados às 20h56, 20h57 e 20h59 (isDraft false). Ainda não publicado.
- Gerador: ferramentas/exploradores/perfis/doba.py. Payloads: backup-webflow/exploradores-2026-12-13/aleksander-doba-{pt,en,es,fr}.json e aleksander-doba-foto.json (foto principal no CDN, fileId 6b22ca84f08bcd1e634fb5ef). atualizado-em 2026-12-16T14:00.
- Fotos: retrato em Busko-Zdrój, 26/7/2020, Jarosław Roland Kruk, CC BY-SA 4.0 (Commons "JKRUK 20200726 ALEKSANDER DOBA BUSKO DSC 8583 (cropped).jpg"); caiaque Olo em 2013, Kapitel, CC0 (recorte).
- Correções feitas às ~20h52 (regra de apresentar todas as versões): distâncias das travessias com as versões do Guinness (1ª: 3.175 km, 1.714 milhas náuticas; 2ª: 6.558 km, 3.541 mn), da Gripped (1ª: 5.394 km), da National Geographic (1ª: 3.400 mn, ~6.300 km) e da Wikipédia (2ª: 10.140 km); a distância saiu do parágrafo da 1ª viagem e foi para "Não confirmado". Causa da morte com as duas versões (notícias de 2021: suspeita de ataque cardíaco; o filho Czesław ao NYT: asfixia por edema pulmonar de altitude). Lema como na fonte (Explorersweb, 2017: "95 percent of people die in bed, why should I lie down?"); antes dizia "brincava que quase todo mundo morre dormindo". Créditos: + National Geographic e Gripped.
- Conferido: morte em 22/2/2021 no cume do Kilimanjaro (Polskie Radio, Explorersweb, Guinness, TVN24); 387 dias no mar (Guinness, recorde "most days at sea by a trans-oceanic kayaker").
- Mini mapa: v100 gerada (gerar_perfis.py 99 100 doba). Push às 21h43 (commit 0f95d8a), deploy do Worker às 21h45, rodapé do modelo de exploradores (página 6b0837c0a87db1ef502abea0) de v99 para v100 às 21h46 (backup: backup-webflow/doba-v100-2026-12-16/rodape-exploradores-antes.html), espelho publicado às 21h46.
- Conferido às 21h49 no navegador da nuvem (amostra: só o Doba e o Purja): texto e fotos certos nas correções, temas claro e escuro legíveis. O mapa interativo não aparece nesse navegador porque o WebGL está desligado lá (get.webgl.org); o Purja, que tem o mapa funcionando, mostra a mesma figura estática. Falta conferir o mapa num aparelho com WebGL (celular ou computador do Alberto).
- Desfazer: isDraft true no item (4 línguas); doba.py e os JSONs voltam pelo git.

## 19. Salomon August Andrée (16/12, 21h56–22h21, conta que recebeu o dossiê das 20h30)
- Item 6b2336967f9a01a704887e3c (slug salomon-august-andree), Grandes exploradores, categoria Polos (texto: "Polos, Aviação"), país se, ícone do cabeçalho perereca-polo (fileId 6b0c6be3a39f7805db18bf2a, o mesmo de Ellsworth e Johansen). Item PT criado às 22h10 como rascunho, só para o Webflow hospedar o retrato; corpo PT gravado e isDraft false às 22h11; EN, ES e FR criados às 22h13, 22h14 e 22h15. Releitura pela API às 22h15: as 4 línguas iguais aos JSONs.
- Gerador: ferramentas/exploradores/perfis/andree.py (fontes e versões diferentes no cabeçalho). Payloads: backup-webflow/exploradores-2026-12-13/salomon-august-andree-{pt,en,es,fr}.json e salomon-august-andree-foto.json (retrato no CDN, fileId 6b2336967f9a01a704887e36). publicado-em e atualizado-em 2026-12-16T22:00.
- Fotos (licença lida na API do Commons): retrato de 27/5/1896, Gösta Florman, Nordiska museet, domínio público ("Mansporträtt. Andrée, Salomon August - Nordiska Museet - NMA.0033031 (cropped).jpg", chave andree-retrato-1896); o Örnen no gelo, 1897, Nils Strindberg, domínio público ("Eagle-crashed.jpg", chave andree-ornen-gelo-1897). A descrição do Commons não diz quem são os dois homens na foto, então a legenda e o alt não dão nomes.
- Versões diferentes, todas no cartão "Não confirmado": entrada no Escritório de Patentes (1884: Lachambre e Machuron, 1898, e Lex; 1885: Wikipédia); hora da decolagem (13h46 ou 13h50); ponto do pouso (82°56′ N, 29°52′ L pelos diários e por Lantz; 82°52′ N pelo This Day in Aviation); causa da morte com todas as hipóteses (triquinose, monóxido de carbono, urso-polar, escorbuto, botulismo, chumbo, vitamina A, morfina, frio e exaustão), sem escolher nenhuma. Não há suicídio confirmado.
- Mapa (estático e mini mapa): Danskøya → pouso no gelo (voo, 11–14/7/1897) e pouso → Kvitøya (marcha, julho–outubro de 1897), linhas retas que ligam o começo e o fim de cada etapa ("traçado aproximado" na legenda e no texto); pontos cabo Flora (1ª meta) e Sete Ilhas (2ª meta). Projeção merc, bbox 4–57 / 78–83,5.
- Push às 22h08 (commit a7c8fb5, deploy às 22h10) e às 22h16 (mini mapa v101, commit 8bd7b76, deploy às 22h18). Rodapé do modelo de exploradores (página 6b0837c0a87db1ef502abea0) de v100 para v101 às 22h19, releitura igual ao arquivo (backup: backup-webflow/andree-v101-2026-12-16/rodape-exploradores-antes.html). Espelho publicado às 22h19 (publishTaskId ac370e9e-b377-46d5-9344-0a40fb0adf74).
- Conferido às 22h20 no navegador da nuvem, só a página PT (?v=102; a ?v=101 ainda dava 404 logo depois de publicar): texto, retrato e foto do Örnen certos, temas claro e escuro legíveis. O mapa interativo não aparece nesse navegador (sem WebGL), como no Doba.
- Observação: o link automático do site leva "Spitsbergen" e "Svalbard" para /mundo-was/o-salto. Já era assim em outros perfis? Conferir se é o destino certo (não mexi).
- Desfazer: isDraft true no item (4 línguas); rodapé de volta para v100; andree.py e os JSONs voltam pelo git.

## 20. Michael Collins (16/12, 22h22–22h50, conta que recebeu o dossiê)
- Item 6b233d9188b49a46743e721e (slug michael-collins), Grandes exploradores, categoria Espaço e estratosfera, país us, ícone do cabeçalho perereca-globo (fileId 6b1edd8e60a1d8f8ab31908b, o mesmo de Aldrin, Armstrong e Gagarin). Item PT criado às 22h40 como rascunho (para hospedar o retrato); corpo PT e isDraft false às 22h41; EN, ES e FR às 22h42, 22h43 e 22h44. Releitura pela API às 22h44: as 4 línguas iguais aos JSONs.
- Gerador: ferramentas/exploradores/perfis/collins.py (fontes e versões no cabeçalho). Payloads: backup-webflow/exploradores-2026-12-13/michael-collins-{pt,en,es,fr}.json e michael-collins-foto.json (retrato no CDN, fileId 6b233d9188b49a46743e7216). publicado-em e atualizado-em 2026-12-16T22:30.
- Pessoa morta: morreu de câncer em 28/4/2021, em casa, em Naples, Flórida, aos 90 anos (família; Wikipédia). Nasceu em 31/10/1930 (não 1931), em Roma.
- Fotos (licença lida na API do Commons): retrato de 16/4/1969, NASA, restaurado por Coffeeandcrumbs, domínio público ("Michael Collins (S69-31742, restoration) (3x4 cropped).jpg", chave collins-retrato-1969); o módulo lunar Eagle fotografado da Columbia, 20/7/1969, NASA, domínio público ("Apollo 11 Lunar Module Eagle in landing configuration in lunar orbit from the Command and Service Module Columbia.jpg", chave collins-eagle-orbita-1969). A descrição do Commons não dá o nome do fotógrafo, então a legenda não diz que foi Collins quem tirou a foto.
- Versões diferentes, no cartão "Não confirmado": os "primeiros" da Gemini 10 (Smithsonian e Wikipédia: primeira pessoa a fazer duas saídas na mesma missão; Centro Espacial Kennedy: primeiro astronauta da NASA; Space.com: primeiro a ir até outra nave em órbita; Scientific American e NPR: quarta pessoa a sair de uma nave no espaço) e a Apollo 17 (Slayton e Collins, citados por Oard, Universidade de Maryland: recebeu a oferta e recusou; Scientific American: acreditava que receberia). Especulação: se teria pisado na Lua.
- Mapa (estático e mini mapa): só pontos, sem rotas: West Point, Washington, Base Edwards, Houston, Cabo Kennedy, Naples e a amerrissagem da Apollo 11 (24/7/1969); Roma e a França ficam fora, dito no texto do mapa. Projeção merc, bbox −172 a −34 / 8 a 48.
- Push às 22h37 (commit 437226a, deploy às 22h39) e às 22h45 (mini mapa v102 e backups, commit 3ecfa8e, deploy às 22h46). Rodapé do modelo de exploradores de v101 para v102 às 22h47, releitura igual ao arquivo (backup: backup-webflow/collins-v102-2026-12-16/rodape-exploradores-antes.html). Espelho publicado às 22h48 (publishTaskId b59a5191-f689-430c-a5b7-567bb125fc4d).
- Conferido às 22h49 no navegador da nuvem, só a página PT (?v=102): texto, retrato e foto do Eagle certos, temas claro e escuro legíveis; o site liga sozinho os nomes de Neil Armstrong e Buzz Aldrin aos perfis deles. Mapa interativo sem WebGL nesse navegador.
- Desfazer: isDraft true no item (4 línguas); rodapé de volta para v101; collins.py e os JSONs voltam pelo git.

## 21. Alexei Leonov (16/12, 22h55–23h35, conta que recebeu o dossiê)
- Item 6b234375865cf81cb30f2e25 (slug alexei-leonov), Grandes exploradores, categoria Espaço e estratosfera, país ru, ícone do cabeçalho perereca-globo (fileId 6b1edd8e60a1d8f8ab31908b, o mesmo de Collins, Gagarin, Aldrin e Armstrong). Item PT criado às 23h05 como rascunho (para hospedar o retrato); corpo PT e isDraft false às 23h07; EN, ES e FR entre 23h08 e 23h10. Releitura pela API: as 4 línguas iguais aos JSONs, foto e ícone iguais.
- Gerador: ferramentas/exploradores/perfis/leonov.py (fontes e versões no cabeçalho). Payloads: backup-webflow/exploradores-2026-12-13/alexei-leonov-{pt,en,es,fr}.json e alexei-leonov-foto.json (retrato no CDN, fileId 6b234375865cf81cb30f2e09). publicado-em e atualizado-em 2026-12-16T23:00.
- Pessoa morta: morreu em Moscou em 11/10/2019, aos 85 anos, depois de uma longa doença. Nasceu em 30/5/1934, em Listvyanka, na Sibéria.
- Fotos (licença lida na API do Commons): retrato de abril de 1974, NASA (S74-20824), domínio público ("Alexei Leonov.jpg", chave leonov-retrato-1974); a Soyuz 19 vista da Apollo, 19/7/1975, NASA (AST-01-053), domínio público ("Soviet Soyuz 19 spacecraft in orbit as seen from Apollo ASTP spacecraft (AST-01-053).jpg", chave leonov-soyuz19-1975). As duas inteiras na lista de recortes (commit eefe23e).
- Versões diferentes, no cartão "Não confirmado": o lugar do pouso da Voskhod 2 (coordenadas 59°34′N 55°28′E, a oeste de Solikamsk; cerca de 75 km de Perm; cerca de 30 km a sudoeste de Berezniki, segundo a equipe de um helicóptero; aldeia de Sorokovaya, distrito de Usolsky, segundo enciclopédias russas; o mapa usa as coordenadas); o frio na floresta (−5 °C a −30 °C) e a distância de esqui até o helicóptero ("alguns quilômetros" ou 9 km); os problemas da saída ao espaço, conhecidos sobretudo pelo relato posterior de Leonov (na época, a TASS só disse que ele se sentia bem); a data da aposentadoria (26/1/1982 no quadro-resumo da Wikipédia em inglês; 1991 e 1992 no texto do mesmo artigo). Especulação: se teria pisado na Lua.
- Fatos conferidos à parte: cabo de 5,35 m (Wikipédia, Voskhod 2, e fontes russas); a troca da tripulação da Soyuz 11 "poucos dias" antes do lançamento (3 ou 4, conforme a fonte) e o diagnóstico errado (NASA); a data da morte da tripulação da Soyuz 11 ficou como "junho de 1971" (o dia muda com o fuso). O ano do livro Two Sides of the Moon ficou fora. A história da pílula que ele contou ter levado a bordo ficou fora, de propósito.
- Mapa (estático e mini mapa): só pontos, sem rotas: Listvyanka, Kaliningrado, Kremenchuk, Chuhuiv, Baikonur, o pouso da Voskhod 2 (19/3/1965) e a Cidade das Estrelas com Moscou. Projeção merc, bbox 15 a 95 / 43 a 62. Rótulos conferidos nas 4 línguas, nenhum cortado.
- Push do perfil (commit 3a3a543), da lista de recortes (eefe23e) e do mini mapa v103 com o LEIA (2fa708f, deploy com sucesso). Rodapé do modelo de exploradores de v102 para v103 às 23h25, releitura igual ao arquivo (backup: backup-webflow/leonov-v103-2026-12-16/rodape-exploradores-antes.html). Espelho publicado às 23h26 (publishTaskId 9c113c5b-7446-41be-b546-0e5ac2b0d0b0, a mesma publicação da correção do Radar na home).
- Conferido às 23h34–23h35 no navegador da nuvem, só a página PT: texto, retrato e foto da Soyuz 19 certos, temas escuro e claro legíveis; o mapa estático mostra os 7 pontos sem rótulo cortado. Mapa interativo sem WebGL nesse navegador.
- Desfazer: isDraft true no item (4 línguas); rodapé de volta para v102; leonov.py e os JSONs voltam pelo git.

## 22. Nikolai Przhevalsky (17/12, 02h19–02h57, conta que recebeu o dossiê)
- Item 6b2374cbbb769bb8c5e573b6 (slug nikolai-przhevalsky), Grandes exploradores, categoria Desertos e grandes travessias (texto: "Desertos e grandes travessias, Ciência"), país ru, ícone do cabeçalho perereca-travessia (fileId 6b0c6be4a39f7805db18bf67, o mesmo de Pelliot, Stein e Marco Polo). Item PT criado às 02h36 como rascunho (para hospedar o retrato); corpo PT e isDraft false às 02h37; EN, ES e FR às 02h39, 02h40 e 02h42. Releitura pela API às 02h42: as 4 línguas iguais aos JSONs, nenhum campo diferente.
- Gerador: ferramentas/exploradores/perfis/przhevalsky.py (fontes, escolhas e o que ficou de fora no cabeçalho). Payloads: backup-webflow/exploradores-2026-12-13/nikolai-przhevalsky-{pt,en,es,fr}.json e nikolai-przhevalsky-foto.json (retrato no CDN, fileId 6b2374cbbb769bb8c5e573b0). publicado-em e atualizado-em 2026-12-17T02:30.
- Pessoa morta (1888). Sem suicídio. Nomes: Nikolai Przhevalsky (PT e EN), Nikolái Przhevalski (ES), Nikolaï Prjevalski (FR); o cavalo fica com a grafia corrente, Przewalski.
- Fontes: Wikipédia em inglês (Nikolai Przhevalsky, Przewalski's horse, Lop Nur) e em russo (Пржевальский, Николай Михайлович), lidas em 16 e 17/12. Distâncias em verstas (Wikipédia em russo) convertidas para km e arredondadas; os 260 km de Lhasa são da Wikipédia em inglês.
- Fotos (licença lida na API do Commons, imagens vistas): retrato publicado em 1888, de V. Klasen, domínio público ("Nikolay Przhevalsky photoportrait and signature.jpg", recorte 0,0,1,0.83 sem a assinatura, chave przhevalsky-retrato-1888); cavalos de Przewalski (takhi) no parque de Hustai, Mongólia, 12/6/2011, foto de Chinneeb, CC BY 4.0 ("Group of Takhi at Hustai.jpg", inteira, chave przhevalsky-takhi-hustai-2011). Recortes: commit 32bbd71.
- Cartão "Não confirmado": a doença da morte (febre tifoide na Wikipédia em russo e também na em inglês, que em outro trecho diz tifo) e se o takhi é mesmo selvagem (estudo de 2018 sobre Botai x contestação de Taylor e Barron-Ortiz em 2021). "Especulação": se chegaria a Lhasa na quinta expedição; a lenda de que seria pai de Stalin (lenda urbana, segundo a Wikipédia em inglês).
- Tema sensível, em tom suave, no legado: defendia a expansão russa, recomendou ocupar Kashgar (o governo não seguiu) e descreveu os chineses com desprezo; a arrogância com os moradores despertava hostilidade (Wikipédia em inglês). O ataque dos tangutes em 1884 ficou como na Wikipédia em russo (receberam a expedição com hostilidade e atiraram), sem números.
- Fora de propósito: o mês da saída de Zaysan em 1879 e o ano exato em que Przhevalsk voltou a ser Karakol pela primeira vez (fontes divergem; o texto diz "até o começo dos anos 1920").
- Mapa (estático e mini mapa): quatro rotas aproximadas, reconstruídas pelas cidades citadas nas fontes, e 12 pontos; Lhasa aparece só como referência ("não alcançada"). Projeção merc, bbox 76 a 135 / 28 a 54. Rótulos conferidos em PT e EN, nenhum cortado.
- Push do perfil, dos mapas e do mini mapa v104 (commit c8c790a, deploy com sucesso às 02h35). Rodapé do modelo de exploradores de v103 para v104 às 02h42, releitura igual ao arquivo (backup: backup-webflow/przhevalsky-v104-2026-12-17/). Espelho publicado às 02h43 (publishTaskId 8ba0d40f-8868-4bdd-9309-5f3fb0722bfe).
- Conferido às 02h56 no navegador da nuvem, só a página PT: texto, retrato e foto dos takhi certos, temas claro e escuro legíveis; o mapa estático mostra as 4 rotas e os 12 pontos sem rótulo cortado. Mapa interativo sem WebGL nesse navegador.
- Desfazer: isDraft true no item (4 línguas); rodapé de volta para v103; przhevalsky.py e os JSONs voltam pelo git.

## 23. Sven Hedin (17/12, 02h58–03h22 e conferência às 10h24, conta que recebeu o dossiê)
- Item 6b237e1283c74ce79e669251 (slug sven-hedin), Grandes exploradores, categoria Desertos e grandes travessias (texto: "Desertos e grandes travessias, Montanhas"), país se, ícone do cabeçalho perereca-travessia (fileId 6b0c6be4a39f7805db18bf67, o mesmo de Przhevalsky, Pelliot, Stein e Marco Polo). Item PT criado às 03h15 como rascunho (para hospedar o retrato); corpo PT e isDraft false às 03h17; EN, ES e FR às 03h18, 03h19 e 03h20. Releitura pela API às 03h21: PT, EN e ES iguais aos JSONs; no FR, o Webflow guarda espaços inseparáveis antes de « » e em 7 546 (o texto é o mesmo), e o hedin.py passou a escrever assim, para o backup ficar igual ao CMS; nova comparação: as 4 línguas iguais.
- Gerador: ferramentas/exploradores/perfis/hedin.py (fontes, escolhas e o que ficou de fora no cabeçalho). Payloads: backup-webflow/exploradores-2026-12-13/sven-hedin-{pt,en,es,fr}.json e sven-hedin-foto.json (retrato no CDN, fileId 6b237e1283c74ce79e669240). publicado-em e atualizado-em 2026-12-17T03:15.
- Pessoa morta (1952). Sem suicídio. Francês: nome curto "Sven Hedin", para não sair "d’Hedin".
- Fontes: Wikipédia em inglês (Sven Hedin, Lop Nur), Encyclopaedia Iranica ("Hedin, Sven"), coleções on-line dos Museus Estatais de Cultura Mundial da Suécia, Sveriges Radio (2012), Encyclopedia.com, Store norske leksikon e Wikidata, lidas em 17/12.
- Fotos (licença lida na API do Commons, imagens vistas): retrato de 1898, estúdio de Selma Jacobsson, Estocolmo, domínio público, da Biblioteca Nacional da França ("Sven Hedin - Selma Jacobsson - btv1b84535359 (1 of 2).jpg", recorte 0.06,0.045,0.94,0.79 sem a moldura e a assinatura, chave hedin-retrato-1898); Hedin num camelo-bactriano na expedição ao Tibete, c. 1900–1901, publicada em 1909, autor desconhecido, domínio público ("Hedin in Tibet.jpg", inteira, chave hedin-tibete-1901). Recortes: commit 23ed658.
- Tema sensível, em tom suave e com fonte: o apoio à Alemanha nas duas guerras, os encontros com Hitler, as intercessões (perdão de dez condenados à morte; mais de cem deportados, quase sempre sem sucesso) e a reputação destruída.
- Cartão "Não confirmado": o que aconteceu na travessia do Taklamakan em 1895 (relato dramatizado; Bruno Baumann, em 2000, achou um dos homens dados como mortos vivo; a versão do abandono da caravana). "Especulação": até que ponto concordava com as ideias nazistas.
- Fora de propósito: o disfarce na tentativa de Lhasa e a altura alcançada no Muztagh Ata (não estão nas fontes lidas); "primeiro europeu no Manasarovar" (sem como conferir).
- Link no texto para /explorers/nikolai-przhevalsky (o "lago errante" explica a diferença notada por ele em 1876–1877) e botões para Przhevalsky, Aurel Stein e a página dos grandes exploradores.
- Mapa (estático e mini mapa): só pontos, 10 (Estocolmo, Baku, Teerã, Kashgar, deserto de Taklamakan, Loulan, Leh, lago Manasarovar, Lhasa como "não alcançada", Pequim). Projeção merc, bbox 15 a 120 / 26 a 62. Rótulos conferidos em EN e FR, nenhum sobreposto.
- Push do perfil, dos mapas e do mini mapa v105 (commit 9c49c3c, deploy com sucesso). Rodapé do modelo de exploradores de v104 para v105 às 03h21, releitura igual ao arquivo (backup: backup-webflow/hedin-v105-2026-12-17/). Espelho publicado às 03h22 (publishTaskId 19fa6ed0-41a7-49d9-9a59-be43f2dc047b). Backups finais: commit 8a7c8cc.
- Conferido às 10h24 no navegador da nuvem (a sessão ficou parada entre 03h23 e 10h23), só a página PT: tema escuro no alto, em Loulan e no mapa; tema claro no mapa e no bloco de certezas; texto, retrato e foto do Tibete certos, legíveis nos dois temas; o mapa estático mostra os 10 pontos sem rótulo cortado. Mapa interativo sem WebGL nesse navegador.
- Desfazer: isDraft true no item (4 línguas); rodapé de volta para v104; hedin.py e os JSONs voltam pelo git.
