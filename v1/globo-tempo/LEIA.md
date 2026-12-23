# Globo do Tempo

Modo "Tempo" do Mapa da aventura (pedido do Alberto, 12/12/2026).

- O mapa vira globo e mostra as rotas e os fatos da Linha do tempo até o ano escolhido na régua.
- Só existe em globo: não há modo plano.
- O botão "Mapa" volta ao Mapa da aventura normal, na projeção em que a pessoa estava.

## Arquivos

| Arquivo | O que é |
|---|---|
| `globo-tempo-1.0.0.js` | Script do modo. Entra na página do mapa depois do `mapa-aventura-vNN.js` e usa `window.__wasmapa`. |
| `globo-tempo-dados.json` | Os 376 itens da Linha do tempo que têm lugar (292 rotas e 84 pontos), nas 4 línguas. |

O arquivo de dados é gerado por `ferramentas/globo_tempo.py`. Rode o gerador de novo sempre que a Linha do tempo ou as rotas mudarem.

## Entradas

- O botão "Tempo", acima do botão "Globo" do mapa.
- A URL `/mundo-was/mapa-da-aventura?modo=tempo`.
  - Com `&fato=<id>`, abre já no fato.
  - Com `&ano=<ano>`, abre já no ano.
- A Linha do tempo leva até ele a partir das fichas que têm rota ou lugar.

## Como desfazer

- Tire a tag `<script>` do Globo do Tempo da página do mapa no Webflow.
- O código do mapa não foi alterado.
- O backup anterior está no ramo `backup/pre-globo-tempo-2026-12-12` e no zip em `_BACKUPS CLAUDE AI` no Mac.

## 2026-12-12 — Linha do tempo 1.8.5
- Novo arquivo `v1/linha-do-tempo/linha-do-tempo-1.8.5.js` (o 1.8.4 não foi alterado).
- Única mudança: nas fichas dos 376 fatos que têm rota ou ponto no mapa, um link "Ver no Globo do Tempo" (PT/EN/ES/FR) que abre `/mundo-was/mapa-da-aventura?modo=tempo&fato=<id>`.
- Como desfazer: no Webflow, voltar a tag `<script>` da Linha do tempo para `linha-do-tempo-1.8.4.js`.

## 2026-12-12 — Globo do Tempo 1.0.1
- Esconde o tutorial do Mapa da aventura enquanto o modo Tempo está aberto (antes ele cobria o globo quando se chegava pela Linha do tempo). Ao sair do modo, o tutorial volta a valer normalmente.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.0.0.js`.

## 2026-12-12 — Globo do Tempo 1.1.0 (pedidos do Alberto às 02h09)
- Legenda no alto do globo com o fato mais importante do momento ("Agora no globo"); muda ao assistir e ao arrastar a régua; tocar nela abre a história.
- Rota desenhada do início ao fim, com um ponto branco na ponta, quando se escolhe um fato (e, ao assistir, a rota da legenda).
- Nomes dos fatos no globo (os da época escolhida; no celular, só os mais importantes para não poluir). Tocar no nome abre a história.
- Toque mais fácil: área de toque invisível larga em volta de cada rota e ponto; se o toque pega várias rotas, aparece uma lista "Qual destas histórias?".
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.0.1.js`.
- Ajustes da 1.1.0 feitos nos testes: no celular a ficha ocupa no máximo 34% da altura e o globo enquadra a rota acima dela; ao chegar pela Linha do tempo, o aviso "Carregando" aparece na hora e o tutorial do mapa fica fechado; as rotas do mapa normal continuam escondidas mesmo se o mapa as religar; o modo não abre duas vezes.
- No espelho desde 12/12/2026 ~03h (Brasília). Site oficial não foi tocado.

## 2026-12-12 — Globo do Tempo 1.1.1
- Régua: o rótulo "1500 a.C." (e o "2000", na outra ponta) ficava metade fora do quadro; agora as pontas se alinham para dentro.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.1.0.js`.

## 2026-12-12 — Globo do Tempo 1.2.0 (pedidos do Alberto às 09h48 e 09h57)
- Fatos da Linha do tempo no globo: 466 fatos ganharam lugar em `lugares-fatos.json` ([lon,lat,precisão]; e exato, c cidade/local, r região, a aproximado, s local de lançamento para fatos do espaço, g global = sem ponto). O gerador `ferramentas/globo_tempo.py` junta tudo em `globo-tempo-dados.json` (811 itens: 292 rotas + 519 pontos).
- Nascimentos e mortes ficam de fora por enquanto (lista FORA no gerador); depois entram como camada.
- Ao passar a data, o fato pisca no lugar (dois anéis), só no lado visível do globo, no máximo 6 ao mesmo tempo; os do outro lado viram o aviso "↻ N fatos do outro lado", que gira o globo até o mais importante. A câmera não segue mais os fatos sozinha.
- Pontos com a cor do tema; lugar aproximado ou regional aparece como mancha suave.
- Camadas, uma por vez: Tudo, Rotas e os 7 temas da Linha do tempo.
- Botão Girar (ligado de início): o globo gira devagar enquanto se assiste.
- Régua desde 1,8 milhão de anos (trecho de pré-história comprimido à esquerda).
- Ritmo pelos fatos: o Assistir desacelera onde há muitos fatos e acelera nos vazios (cerca de 2,5 min no total).
- Período: botão "Período" abre ida e volta (dois controles na régua ou os anos digitados); mostra só os fatos do período, e o Assistir anda dentro dele. URL: ?modo=tempo&de=1850&ate=1920&camada=polos
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.1.1.js` (os dados novos continuam compatíveis com as versões anteriores).

## 2026-12-12 — Globo do Tempo 1.3.0 (pedidos do Alberto às 10h13)
- Linhas falsas em forma de "paralelo": 26 rotas cruzam o meridiano de 180° (Mundo por Terra 1 e 2, Magalhães, Drake, Cook, Tasman, Amundsen, Belov e outras). No globo, o trecho que pula de +180 para −180 era ligado pelo caminho longo, dando a volta no planeta ao longo de um paralelo. O gerador agora corta a linha no 180° (função `corta` em ferramentas/globo_tempo.py).
- Destaques em vermelho (#c4372b; texto #f26b5e), como no Mapa da aventura, no lugar do amarelo.
- Computador e tablet deitado: a ficha vira um painel colado à direita, do fio vermelho do menu até o rodapé; o globo, a barra, a legenda e os botões do mapa (zoom, Tempo, ×) se deslocam e ficam centralizados no espaço que sobra. Celular e tablet em pé continuam com a ficha embaixo.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.2.0.js`.
- 1.3.0 (ajuste): celular e tablet em pé mostram a ficha logo acima da barra, na largura da tela; a barra não cobre mais os botões do mapa (zoom e Tempo).
- 1.3.0 (ajuste): perto dos polos o MapLibre aumenta o globo (iguala a escala de Mercator naquela latitude); por isso Amundsen, Scott e a Antártida abriam em close. O enquadramento agora compensa pela latitude e põe a rota no espaço livre (acima da ficha, ou à esquerda do painel). Durante o modo Tempo o zoom mínimo do mapa é liberado e volta ao normal ao sair. A gaveta "Camadas e busca" é fechada também quando abre depois (tablet em pé).

## 2026-12-12 — Globo do Tempo 1.3.1
- O iPad do Alberto ainda mostrava os "paralelos" e o globo sem deslocar: o navegador guardou cópias antigas do `globo-tempo-1.3.0.js` e do `globo-tempo-dados.json` (o 1.3.0 foi alterado várias vezes com o mesmo nome). Regra daqui em diante: toda mudança publicada ganha número novo; os dados são pedidos com `?v=` (constante DV no script, mudar a cada nova geração dos dados).
- Rotas: o gerador agora usa o traçado do próprio Mapa da aventura (`mapa-rotas.json`, 300 rotas), com a mesma regra dele para o meridiano de 180° (desenrola + corta). Antes usava o traçado resumido de `rotas-indice.json`.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.3.0.js`.

## 2026-12-12 — Globo do Tempo 1.4.0 (pedidos do Alberto às 11h07)
- Assistir anda por fatos, não por anos: cada ponto fica ~0,65 s e cada rota ~metade do tempo do seu desenho (mín. 0,9 s), qualquer que seja a distância em anos até o fato seguinte.
- Cada rota que entra é desenhada do início ao fim com a bolinha na ponta, em 1,6 a 6 s conforme o tamanho; várias podem estar sendo desenhadas ao mesmo tempo. Ao terminar, ela fica na camada normal.
- Esmaecimento: só os 10 fatos mais recentes ficam em destaque; os anteriores ficam bem transparentes (rotas 13%, pontos 16%, mais finos e menores). Não se acumulam mais em destaque.
- Botão de velocidade 1×, 2×, 4×, 8× ao lado do contador.
- "Tasman" e "Earhart" com traçado errado no iPad: era cópia antiga dos dados no navegador; resolvido pelo `?v=` desde a 1.3.1.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.3.1.js`.
- Regra: nenhuma alteração em arquivo .js já publicado; sempre um número novo.
- 1.4.1: a caixa de enquadramento das rotas que cruzam o 180° passa a ser medida em volta da longitude média (antes abrangia o mundo todo e o globo parava no lado errado, ex.: Tasman). Desfazer: voltar para 1.4.0.

## 2026-12-12 — Globo do Tempo 1.5.0 (pedido do Alberto às 11h34)
- Painel estreito à esquerda (200 px), do fio vermelho do menu até o rodapé, como o "Camadas e busca" do Mapa da aventura: camadas (Tudo, Rotas e os 7 temas), Período, Velocidade, Girar e "Voltar ao Mapa da aventura". Pode ser recolhido (‹) e reaberto pelo botão "☰ Camadas".
- Embaixo fica só a linha do tempo: ano, Assistir, régua, contador e instrução. A barra se centraliza entre os dois painéis; o globo também (margem do mapa à esquerda e à direita).
- No celular o painel abre por cima do globo e começa fechado.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.4.1.js`.
- 1.5.0 testado no espelho em 12/12 ~12h.
- 1.5.1: datas da régua que se encostariam (barra estreita) ficam escondidas. Desfazer: voltar para 1.5.0.
- 1.5.1 aguardando publicação do Worker.

## 2026-12-12 — Globo do Tempo 1.6.0 (pedido do Alberto às 12h13)
- Ao assistir, as rotas entram uma de cada vez: o tempo da rota = a câmera chegar ao ponto de partida (0,5 a 2,2 s) + o desenho inteiro (1,6 a 6 s) + 0,45 s de pausa. Os pontos continuam com 0,65 s.
- A câmera acompanha a bolinha que desenha a rota com suavização exponencial (constante ~1,1 s) e limite de 60°/s, sem trancos; a latitude do centro fica entre 55° S e 55° N para o globo não "inchar" perto dos polos. Sem rota em desenho, vale o giro lento (se ligado). Se a pessoa arrastar o globo, a câmera para de seguir até soltar.
- A legenda do alto mostra o fato da vez (a rota em desenho).
- Os desenhos fixos no Polo Norte eram o SVG de rotas polares do próprio Mapa da aventura (`svg.was-pol`), que o modo Tempo não escondia; agora fica escondido no modo Tempo e volta ao sair.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.5.1.js`.
- 1.6.0 enviado ao Worker.
- 1.6.0 também (pedido das 12h16): linha do tempo de ponta a ponta, colada no rodapé e mais baixa (uma linha: ano, Assistir e régua; embaixo contador e instrução); painel da esquerda e ficha da direita vão da linha do tempo até o menu; ficha com metade da largura (190–230 px); zoom, Tempo e créditos do mapa ficam acima da linha do tempo; o globo se centraliza no espaço acima dela.
- 1.6.0 final testado por injeção em 12/12 ~12h30.

## 2026-12-12 — Globo do Tempo 1.6.1 (pedido do Alberto às 12h24)
- Ao escolher uma camada, a régua é refeita só com o período em que ela tem fatos (do primeiro ao último, com 2% de folga). Cada ano com fato é um ponto de apoio da régua, espaçado 60% pela ordem dos fatos e 40% pelo tempo, para os períodos cheios terem mais espaço. As datas da régua são recalculadas (arredondadas a 1, 5, 10, 100... anos conforme o período). Em "Tudo" volta a régua completa.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.6.0.js`.

## 2026-12-12 — Globo do Tempo 1.6.2 (pedido do Alberto às 12h32)
- Legenda do alto descentrada: o próprio Mapa da aventura deixava a margem esquerda do mapa em 340 px (largura da gaveta dele) e sem a margem de baixo. Agora o globo guarda a margem desejada (painéis + linha do tempo) e, a cada 0,7 s, se o mapa a mudar, ela é reposta com um movimento curto. A legenda e o globo ficam centrados no mesmo espaço.
- Zoom e Tempo sobem 34 px para não cobrir o botão "i" dos créditos.
- Velocidades: 0,5×, 1×, 2×, 4× (sai o 8×).
- A rota anterior some em fade (1,1 s) assim que a próxima começa; depois fica só a versão discreta.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.6.1.js`.
- 1.6.2 testado por injeção: legenda e globo no mesmo centro (612 px), zoom/Tempo acima dos créditos.

## 2026-12-12 — Globo do Tempo 1.6.3 (pedidos do Alberto às 12h44)
- Ao assistir, abrir/fechar o painel de camadas ou a ficha move o globo junto com a legenda: a margem do mapa passa a ser aplicada dentro do próprio passo da animação (antes, o movimento da câmera cancelava o ajuste e só valia ao pausar).
- A legenda do alto não some mais com a ficha aberta; Assistir fecha a ficha.
- A rota em desenho e a rota escolhida mostram o título completo no globo.
- Rotas polares (Norge, Itália/Nobile, Peary, Byrd, Fuchs…): o traçado do mapa plano corta a latitude em 85° na passagem do meridiano de 180° e liga pontos distantes em linha de latitude; no globo isso virava uma volta em torno do polo. O gerador agora insere pontos pelo arco de círculo máximo a cada ~2° (função `densa`) e não corta mais em 85°. Norge e Itália passam por cima do polo. Dados com DV=20261212-1300.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.6.2.js` (os dados novos funcionam também nas versões anteriores).
- 1.6.3 também: velocidade numa lista de escolha (0,25×, 0,5×, 1×, 2×, 4×), sem precisar clicar em sequência.

## 2026-12-12 — Globo do Tempo 1.6.4 (pedidos do Alberto)
- Nomes novos dos dois modos do Mapa da aventura: "Geográfico" (o mapa) e "Cronológico" (este globo). EN Geographic/Chronological, ES Geográfico/Cronológico, FR Géographique/Chronologique.
- O botão "Tempo" (acima de "Globo") virou a chave "Geográfico | Cronológico": o segmento ativo fica em vermelho (#c4372b) e a chave aparece nos dois modos. Cronológico abre o globo; Geográfico volta ao mapa.
- Textos: título "Mapa cronológico"; "Ver o mapa geográfico" (sair); "Ver no mapa geográfico" (ficha); carregando/falha falam em "mapa cronológico" — nas 4 línguas.
- A legenda "o que está acontecendo" saiu do alto e foi para baixo, como legenda de filme: 12 px acima da linha do tempo, centrada com o globo, texto centrado, até 2 linhas. Se ela encostaria nos botões do mapa (zoom/chave) ou no botão "☰ Camadas", esses botões sobem acima dela. Na folha (celular/tablet em pé) com a ficha aberta, a legenda fica acima da ficha; no celular (até 600 px) ela some enquanto a ficha está aberta.
- Tecla Espaço assiste/pausa (como o botão Assistir) enquanto o modo cronológico está aberto; não age em campos de texto/listas nem com Ctrl/Alt/Shift/Cmd. A dica da linha do tempo avisa nas 4 línguas.
- Dados sem mudança (DV=20261212-1300).
- Desfazer: voltar a carregar globo-tempo-1.6.3.js no rodapé da página do mapa.

## 2026-12-12 — Globo do Tempo 1.6.5 (pedidos do Alberto)
- A legenda de baixo (estilo filme) virou uma caixinha no canto de baixo à esquerda: logo acima da linha do tempo e ao lado do painel de camadas (com o painel recolhido, encosta na margem esquerda). Até 300 px de largura, com a data em vermelho, o título (até 3 linhas) e a camada do fato com a bolinha da cor do painel (nas rotas: "Rota · <tema>").
- Mostra o que está sendo animado (rota em desenho ou ponto piscando); parada, mostra o fato escolhido ou o último fato importante. Clicar abre a ficha. A troca de conteúdo tem um fade curto.
- Linha fina vermelha ("elástico", SVG por cima do mapa e abaixo dos painéis) liga a caixinha ao lugar no globo: ponto do fato; na rota, a ponta que está desenhando, ou o fim da rota quando parada. A ponta se move suave e a linha some em fade quando o lugar vai para o outro lado do globo (mais de ~85° do centro), sai da tela ou a caixinha some.
- Celular/tablet em pé: a caixinha fica acima do botão "☰ Camadas" e deixa espaço para os botões do mapa à direita; com a ficha aberta, no celular a caixinha e a linha somem, no tablet a caixinha sobe acima da ficha.
- Velocidades: 0,25×, 0,5×, 1×, 2×, 3× (sai o 4×). Continua 1× ao abrir.
- Dados sem mudança (DV=20261212-1300).
- Desfazer: voltar a carregar globo-tempo-1.6.4.js no rodapé da página do mapa.
- (acréscimo 1.6.5) Fronteiras políticas visíveis no modo cronológico: a camada `fronteiras` do mapa fica branca a 55%, 0,9 px, tracejada; ao sair, volta ao estilo original.
- (acréscimo 1.6.5) Botão "↗ Abrir a Linha do tempo da aventura" no painel da esquerda (4 línguas).

## 2026-12-12 — Linha do tempo 1.8.6
- Botão "🌍 Ver estes anos no Mapa da aventura" ao lado dos temas: abre o mapa cronológico com o período que está na tela (?modo=tempo&de=…&ate=…).
- O link de cada fato passa a dizer "Ver no mapa cronológico" (PT/EN/ES/FR).
- Desfazer: voltar a carregar linha-do-tempo-1.8.5.js (embed da home e página da Linha do tempo).
- (12/12 13h4x) commit extra para acordar o build do Worker.

## 2026-12-12 — Globo do Tempo 1.6.6 (pedidos do Alberto: câmera e ritmo ao assistir)
- Antes de cada fato o globo gira suavemente até deixá-lo no centro do globo visível (o centro continua respeitando os painéis pela margem do mapa). O giro e o zoom são um só movimento: se precisa afastar, afasta no começo; se precisa aproximar, aproxima no fim; nunca afasta além do que o próximo fato pede.
- Pontos: zoom 1 nível acima do globo inteiro (com a compensação de latitude); o pulso acontece quando o giro termina.
- Rotas: centro pela média esférica dos pontos (funciona em rotas que passam pelo polo) e "zoom na extensão": a rota ocupa ~60% do globo visível (mínimo 6° de raio, zoom no máximo 5), para rotas curtas ficarem legíveis. Rotas que cabem no globo são desenhadas com a câmera parada; rotas longas (raio > 30°) seguem a ponta, mantendo-a a até ~20° do centro.
- Saiu a trava de ±55° de latitude da câmera (limite agora ±84°).
- Ritmo (a 1×, tudo dividido pela velocidade): giro de 0,9 a 2 s conforme a distância e a mudança de zoom; ponto fica 3,5 s na tela (com o giro); rota = giro + desenho (mínimo 4 s, proporcional ao tamanho, máximo 14 s) + 0,6 s.
- "Girar" só gira o globo antes do primeiro fato (depois a câmera centra cada fato).
- A chave Geográfico | Cronológico se corrige sozinha se algo mudar o estado dela, e é refeita se outra cópia do script tiver deixado um botão antigo.
- Desfazer: voltar a carregar globo-tempo-1.6.5.js no rodapé da página do mapa.
- (1.6.6, ajuste antes de publicar) aproximação mais suave nas rotas: a rota ocupa ~50% do globo visível, raio mínimo 8°, zoom no equador até 4 (era 60%, 3°, 5); no teste o Shackleton ficou perto demais.

## 2026-12-12 — Globo do Tempo 1.6.7 (pedidos do Alberto)
- Todas as rotas do modo cronológico no azul das rotas marítimas do mapa geográfico (#8cc4e0): linhas, rota em desenho e ponta, destaque da rota escolhida (azul-claro), bolinha da caixinha e bolinha "Rotas" do painel. O amarelo sumia sobre o gelo da Antártida e da Groenlândia. Contorno escuro fino (#04070b, 30–35%) por baixo das rotas para destacar também sobre o mar (camadas `wt-lc` e `wt-an-c`). O esmaecimento das rotas antigas continua igual.
- Botões Anterior (⏮) e Próximo (⏭) ao lado de Assistir, e setas ← → do teclado (mesmas regras do Espaço). Andam pela mesma sequência de fatos da reprodução (camada e período escolhidos), com a mesma câmera que centra o fato, desenho da rota ou pulso do ponto, e a caixinha. Assistindo, pulam e continuam assistindo dali; parado, mostram só aquele fato e continuam parados.
- Dica da linha do tempo: "Espaço: assistir/pausar · ← →: anterior/próximo" nas 4 línguas.
- Tutorial: ao abrir o modo cronológico, chama `wasTutorial.auto('cronologico')` (uma vez por carregamento da página), se o script do tutorial existir. Botão "? Como usar este mapa" no fim do painel da esquerda abre `wasTutorial.abrir('cronologico')` (fica escondido sem o script do tutorial).
- Classes novas para o tutorial apontar: `.wt-play` (Assistir), `.wt-pv`, `.wt-nx`, `.wt-perb` (botão Período), `.wt-giro` (botão Girar), `.wt-ajuda`.
- Links corrigidos: "Ler na Linha do tempo" da ficha agora vai para a home (`/#lt-<id>`, com /en, /es, /fr nas outras línguas) e o link do painel para `/#linha-do-tempo`. Antes apontavam para /sobre-a-was/linha-do-tempo, que é a história institucional da WAS.
- Desfazer: voltar para 1.6.6 (carregar globo-tempo-1.6.6.js no rodapé da página do mapa).

## 2026-12-12 — Globo do Tempo 1.6.8
- Só uma mudança: tira `.was-tut` da lista de coisas escondidas no modo cronológico (a 1.6.7 escondia o tutorial, inclusive o novo tutorial cronológico do mapa-tutorial-2.0.0.js). Continua escondendo o botão "?" do mapa geográfico e o tutorial durante a abertura (was-tempo-ini).
- Desfazer: voltar para globo-tempo-1.6.7.js.
- (12/12) commit extra para acordar o build do Worker (1.6.8).

## 2026-12-12 — Globo do Tempo 1.6.9 (pedido do Alberto)
- Rota que já terminou de ser desenhada: uma linha só, fina (0,9 a 1,6 px conforme o zoom) e semitransparente (55% nas recentes, 13% cinza nas antigas). Sem o contorno escuro (wt-lc) e sem o brilho (wt-brilho). O contorno continua só na linha em desenho; 0,5 s depois de terminar, a linha grossa some em fade e fica só a fina (vale também para a rota aberta pela ficha e para Anterior/Próximo).
- Desfazer: voltar para globo-tempo-1.6.8.js.
- (12/12) commit extra para acordar o build do Worker (1.6.9 final).

## 2026-12-12 — Globo do Tempo 1.7.0 (pedidos do Alberto)
- Camada nova "Ciência e descobertas" (EN Science and discovery, ES Ciencia y descubrimientos, FR Sciences et découvertes), cor #5fd3c6, depois de "Natureza e conservação".
- Temas secundários: um fato com `th2` (ex.: voos polares, th "polos" e th2 ["ceu"]) aparece também na camada do tema secundário — no globo, na régua da camada, na reprodução e no Anterior/Próximo. A cor do fato continua a do tema principal.
- A caixinha mostra o tema principal e os secundários (ex.: "Polos e gelo · Aviação e espaço").
- A ponta da linha da caixinha fica exatamente sobre a bolinha da rota em desenho: a bolinha do fato da caixinha passa a ser desenhada no mesmo SVG da linha, no mesmo quadro em que o mapa é desenhado (evento `render`, depois do movimento da câmera), sem suavização enquanto anda. As outras bolinhas continuam na camada do mapa.
- Dados: DV=20261212-1500 (arquivo de dados novo, com o tema ciencia e o campo th2).
- Desfazer: voltar para 1.6.9 (carregar globo-tempo-1.6.9.js no rodapé da página do mapa).

## 2026-12-12 — Linha do tempo 1.8.7
- Novo arquivo `v1/linha-do-tempo/linha-do-tempo-1.8.7.js` (o 1.8.6 não foi alterado).
- Tema novo "Ciência e descobertas" (#5fd3c6) nas 4 línguas (o francês vem de TEF), com botão de tema no fim da lista.
- Filtro dos temas: um fato aparece se o tema principal OU algum tema secundário (`th2`) estiver ligado. A cor do fato continua a do tema principal.
- Desfazer: voltar para 1.8.6 (no Webflow, a tag `<script>` da Linha do tempo de volta para `linha-do-tempo-1.8.6.js`).
- (1.7.0, ritmo, pedido do Alberto 14h47) Velocidade de desenho igual para todas as rotas: ~8° de arco por segundo em 1× (125 ms por grau), mínimo 4 s, máximo 60 s. Uma volta ao mundo leva cerca de 45–60 s em 1× (15–20 s em 3×). Antes: 1,4 s + 14 ms/grau, limitado a 14 s, o que deixava as rotas longas rápidas demais.
- (12/12) commit extra para acordar o build do Worker (dados das camadas).

## 2026-12-12 — Globo do Tempo 1.7.1
- Camada nova "Tragédias" (EN Tragedies, ES Tragedias, FR Tragédies), cor #a0a7b4, depois de "Ciência e descobertas". Vale também como tema secundário (th2).
- Telas baixas (até 820 px de altura, ex.: iPad deitado com o cabeçalho): botões de camada e do painel um pouco menores, para Período, Velocidade e os botões de baixo ficarem à vista. O painel já rolava; agora a rolagem não passa para a página.
- Dados: DV=20261212-1700.
- Desfazer: voltar para 1.7.0 (carregar globo-tempo-1.7.0.js no rodapé da página do mapa).

## 2026-12-12 — Linha do tempo 1.8.8
- Novo arquivo `v1/linha-do-tempo/linha-do-tempo-1.8.8.js` (o 1.8.7 não foi alterado). Tema novo "Tragédias" (#a0a7b4) nas 4 línguas (francês em TEF), com botão de tema no fim da lista; vale também como tema secundário (th2).
- Desfazer: voltar para 1.8.7 (no Webflow, a tag `<script>` da Linha do tempo de volta para `linha-do-tempo-1.8.7.js`).
- (1.7.1, antes de publicar) DV='20261212-1615' para pegar os dados com as rotas de mar corrigidas (o ?v=20261212-1700 chegou a ser pedido quando o Worker ainda servia os dados anteriores).
- (12/12) commit extra para acordar o build do Worker (1.7.1 DV).

## 2026-12-12 — Globo do Tempo 1.7.2 (pedidos do Alberto: mapa limpo e paradas das rotas)
- Sem os títulos dos fatos sobre o globo (camada `wt-nome` escondida; o título já está na caixinha). O clique em rotas e pontos continua pelas camadas invisíveis `wt-hit`/`wt-phit`.
- No modo cronológico os nomes de lugares do mapa geográfico (camadas `nom-*`) ficam escondidos e voltam ao sair. As fronteiras continuam.
- Paradas das rotas: quando a ponta da rota em desenho passa por uma parada, aparece uma bolinha branca com contorno escuro e o nome curto (11 px, sem sobreposição). Ficam enquanto a rota é a atual ou a escolhida (ficha, Anterior/Próximo) e somem em fade (1,1 s) quando começa o próximo fato. Camadas `wt-st-p` e `wt-st-n`.
- Dados: `ferramentas/globo_tempo.py` ganhou a função `paradas_rota` (uma linha no montador dos itens): copia as paradas de `rotas-paradas.json` para o campo `st` de cada rota: `[lon, lat, fração do caminho, nome]` (nome = texto se igual nas 4 línguas, senão `[pt, en, es, fr]`), no máximo 12 por rota (ficam início, fim e as do meio mais espaçadas). A fração é medida como no globo, no ponto mais próximo do traçado, andando para a frente. 280 rotas com paradas, 1196 paradas; o arquivo passou de ~980 KB para ~1058 KB. DV=20261212-1745.
- Desfazer: voltar para 1.7.1 (carregar globo-tempo-1.7.1.js no rodapé da página do mapa; os dados novos funcionam também na 1.7.1).
- (12/12) commit extra para acordar o build do Worker (1.7.2 + Bellingshausen).

## 2026-12-12 — Globo do Tempo 1.7.3
- Só troca o DV (20261212-1900) para os navegadores pegarem os dados novos da revisão rota a rota.
- Desfazer: voltar para globo-tempo-1.7.2.js.
- (12/12) commit extra para acordar o build do Worker (1.7.3).

## 2026-12-12 — Globo do Tempo 1.7.4
- Só troca o DV (20261212-2030) para os dados da 2ª passada da revisão das rotas.
- Desfazer: voltar para globo-tempo-1.7.3.js.
- (12/12) commit extra para acordar o build do Worker (1.7.4).

## 2026-12-15 — Globo do Tempo 1.7.5
- Só troca o DV (20261215-1120), para o globo pegar os 51 fatos novos da Linha do tempo (grupos A a D, ids lt-*), cada um com lugar em `lugares-fatos.json`.
- Desfazer: no rodapé da página do mapa, voltar para globo-tempo-1.7.4.js.

## 2026-12-23 — Globo do Tempo 1.8.3 (pedido do Alberto, 18h23)
- Nomes no modo cronológico: oceanos (de longe `wt-oc`, de perto `nom-agua`), continentes (`wt-ct`), 195 países (`wt-pa`), regiões (`nom-terra`) e rotas (`wt-rn`, clicáveis; de longe as 12 mais recentes até a data, de perto todas). 4 línguas.
- Dados: `nomes-paises-2.json`, feito por `ferramentas/globo-tempo/nomes-paises.js` (npm world-countries + Intl do Node). 1.8.0 a 1.8.2 foram só testes, nunca publicadas.
- Desfazer: no rodapé da página do mapa, voltar para globo-tempo-1.7.5.js.

- 1.8.4 (23/12, 18h55): ao abrir e ao soltar a régua, o globo gira até o fato daquele ano. Antes ficava parado no Atlântico (centro fixo -25, 20), e por isso o Pacífico e o Índico pareciam vazios.
- 1.8.5 (23/12, 18h58): o giro vai para o fato que está na caixinha (na 1.8.4 ia para o último fato da data). É a versão em uso.
