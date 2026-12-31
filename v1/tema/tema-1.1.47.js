/* tema-1.1.47 (30/12/2026): = 1.1.46 + ajustes-1.0.59. Só isso. Desfazer: tema-1.1.46.js. */
/* tema-1.1.46 (28/12/2026): = 1.1.45 + ajustes-1.0.58. Só isso. Desfazer: tema-1.1.45.js. */
/* tema-1.1.45 (27/12/2026): = 1.1.44 + ajustes-1.0.57. Só isso. Desfazer: tema-1.1.44.js. */
/* tema-1.1.44 (26/12/2026): = 1.1.43 + melhorar-1.0.7. Só isso. Desfazer: tema-1.1.43.js. */
/* tema-1.1.43 (26/12/2026): = 1.1.42 + ajustes-1.0.56. Só isso. Desfazer: tema-1.1.42.js. */
/* tema-1.1.42 (26/12/2026): = 1.1.41 + ajustes-1.0.55 (no lugar do 1.0.54). Só isso. Desfazer: tema-1.1.41.js. */
/* tema-1.1.41 (26/12/2026): = 1.1.40 + ajustes-1.0.54 (no lugar do 1.0.53). Só isso. Desfazer: tema-1.1.40.js. */
/* tema-1.1.40 (26/12/2026): = 1.1.39 + ajustes-1.0.53 (no lugar do 1.0.52). Só isso. Desfazer: tema-1.1.39.js. */
/* tema-1.1.39 (26/12/2026): = 1.1.38 + ajustes-1.0.52 (no lugar do 1.0.50). Só isso. Desfazer: tema-1.1.38.js. */
/* tema-1.1.38 (26/12/2026): = 1.1.37 + melhorar-1.0.6 (o aviso de IA sai das páginas de texto humano ou sem prova). Só isso. Desfazer: tema-1.1.37.js. */
/* tema-1.1.37 (23/12/2026, chat 73): = 1.1.36 + melhorar-1.0.5 (texto exato sobre a revisão do Conselho). Desfazer: tema-1.1.36.js. */
/* tema-1.1.36 (21/12/2026, chat 68): = 1.1.35 + (a) contraste do .dw-small no tema claro (legenda do semáforo e crédito da foto nos destinos: 4,46 -> ~5,5 sobre #e9e4d8; cor #4f5761); (b) traz para cá os 5 scripts pequenos do head (waslinkazul 1.0.5, wascards2e5col 1.1.7, wasrolagemmelhorar 1.0.59, wasradarabas 1.0.0, wasinuitcapa 1.0.0), com o mesmo texto e os mesmos ids de <style>, para tirar 5 pedidos bloqueantes. Desfazer: head do site de volta para tema-1.1.35.js e reaplicar os 5 registros (site: waslinkazul, wascards2e5col, wasrolagemmelhorar, no header; home: wasradarabas, wasinuitcapa, no header). ATENÇÃO: ajustes novos (antes no wasrolagemmelhorar) agora pedem versão nova do tema. */
/* tema-1.1.35 (20/12/2026, chat 59): = 1.1.34 + a ponte cobre as 69 páginas da leva 3 de endereços em inglês (/world e /content; ex.: /world/science-ships -> /mundo-was/navios-da-ciencia). Desfazer: voltar o head do site para tema-1.1.34.js. */
/* tema-1.1.34 (20/12/2026, chat 58): = 1.1.33 + a ponte também cobre as 18 páginas de About, Content, Contact e Membership que ganharam endereço em inglês (ex.: /content/film-library -> /conteudo/filmoteca). Desfazer: voltar o head do site para tema-1.1.33.js. */
/* tema-1.1.33 (20/12/2026, chat 56): = 1.1.32 + PONTE dos endereços em inglês. As pastas foram renomeadas no Designer (mundo-was->world, conteudo->content, sobre-a-was->about, contato->contact, membros->membership, contato/area-restrita->contact/members-area). Muitos scripts antigos reconhecem a página pelo endereço em português; a ponte troca o endereço mostrado para o antigo enquanto a página carrega (history.replaceState, sem recarregar) e devolve o endereço novo 2,5 s depois do load. Sai quando todos os scripts aceitarem os endereços novos. Desfazer: voltar o head do site para tema-1.1.32.js. */
(function(){try{var P=[['/world/science-ships','/mundo-was/navios-da-ciencia'],['/world/astrophotography','/mundo-was/astrofotografia'],['/world/highlight-of-the-day','/mundo-was/destaque-do-dia'],['/world/unsung-heroes','/mundo-was/herois-invisiveis'],['/world/continents','/mundo-was/continentes'],['/world/historic-expeditions','/mundo-was/expedicoes-historicas'],['/world/calculated-risk','/mundo-was/risco-calculado'],['/world/weather','/mundo-was/previsao-do-tempo'],['/world/adventure-in-education','/mundo-was/aventura-na-educacao'],['/world/partner-expeditions','/mundo-was/expedicoes-parceiras'],['/world/living-jewels-of-costa-rica','/mundo-was/joias-vivas-da-costa-rica'],['/world/bats','/mundo-was/morcegos'],['/world/routes-and-trails','/mundo-was/rotas-e-caminhos'],['/world/itineraries','/mundo-was/roteiros'],['/world/pantanal-fires-2020','/mundo-was/incendios-do-pantanal-2020'],['/world/the-leap','/mundo-was/o-salto'],['/world/sagarmatha-national-park','/mundo-was/parque-nacional-sagarmatha'],['/world/moremi-game-reserve','/mundo-was/reserva-de-caca-de-moremi'],['/world/great-explorers-space-and-stratosphere','/mundo-was/grandes-exploradores-espaco-e-estratosfera'],['/world/kilimanjaro-national-park','/mundo-was/parque-nacional-do-kilimanjaro'],['/world/great-explorers-caves-and-underground','/mundo-was/grandes-exploradores-cavernas-e-mundo-subterraneo'],['/world/etosha-national-park','/mundo-was/parque-nacional-de-etosha'],['/world/kruger-national-park','/mundo-was/parque-nacional-kruger'],['/world/great-explorers-rivers-and-great-descents','/mundo-was/grandes-exploradores-rios-e-grandes-descidas'],['/world/serengeti-national-park','/mundo-was/parque-nacional-do-serengeti'],['/world/great-explorers-jungles-and-rainforests','/mundo-was/grandes-exploradores-selvas-e-florestas-tropicais'],['/world/sarek-national-park','/mundo-was/parque-nacional-de-sarek'],['/world/plitvice-lakes-national-park','/mundo-was/parque-nacional-dos-lagos-de-plitvice'],['/world/polar-route','/mundo-was/rota-polar'],['/world/vatnajokull-national-park','/mundo-was/parque-nacional-vatnajokull'],['/world/world-by-land','/mundo-was/mundo-por-terra'],['/world/northeast-greenland-national-park','/mundo-was/parque-nacional-do-nordeste-da-groenlandia'],['/world/banff-national-park','/mundo-was/parque-nacional-banff'],['/world/denali-national-park-and-preserve','/mundo-was/parque-nacional-e-reserva-denali'],['/world/adventure-territories','/mundo-was/territorios-de-aventura'],['/world/grand-canyon-national-park','/mundo-was/parque-nacional-do-grand-canyon'],['/world/yosemite-national-park','/mundo-was/parque-nacional-de-yosemite'],['/world/yellowstone-national-park','/mundo-was/parque-nacional-de-yellowstone'],['/world/great-explorers-deserts-and-great-crossings','/mundo-was/grandes-exploradores-desertos-e-grandes-travessias'],['/world/corcovado-national-park','/mundo-was/parque-nacional-corcovado'],['/world/manu-national-park','/mundo-was/parque-nacional-del-manu'],['/world/canaima-national-park','/mundo-was/parque-nacional-canaima'],['/world/galapagos-national-park','/mundo-was/parque-nacional-galapagos'],['/world/los-glaciares-national-park','/mundo-was/parque-nacional-los-glaciares'],['/world/torres-del-paine-national-park','/mundo-was/parque-nacional-torres-del-paine'],['/world/itatiaia-national-park','/mundo-was/parque-nacional-do-itatiaia'],['/world/serra-da-capivara-national-park','/mundo-was/parque-nacional-da-serra-da-capivara'],['/world/pantanal-matogrossense-national-park','/mundo-was/parque-nacional-do-pantanal-matogrossense'],['/world/fernando-de-noronha-marine-national-park','/mundo-was/parque-nacional-marinho-de-fernando-de-noronha'],['/world/chapada-dos-veadeiros-national-park','/mundo-was/parque-nacional-da-chapada-dos-veadeiros'],['/world/chapada-diamantina-national-park','/mundo-was/parque-nacional-da-chapada-diamantina'],['/world/lencois-maranhenses-national-park','/mundo-was/parque-nacional-dos-lencois-maranhenses'],['/world/iguacu-national-park','/mundo-was/parque-nacional-do-iguacu'],['/world/adventure-map','/mundo-was/mapa-da-aventura'],['/world/portuguese-navigators','/mundo-was/a-saga-da-navegacao-portuguesa'],['/world/aeropostale','/mundo-was/a-saga-da-aeropostale'],['/world/great-explorers-science','/mundo-was/grandes-exploradores-ciencia'],['/world/great-explorers-backlands-and-indigenous-peoples','/mundo-was/grandes-exploradores-sertao-e-povos-indigenas'],['/world/great-explorers-mountains','/mundo-was/grandes-exploradores-montanhas'],['/world/great-explorers-aviation','/mundo-was/grandes-exploradores-aviacao'],['/world/great-explorers-oceans-and-navigation','/mundo-was/grandes-exploradores-oceanos-e-navegacao'],['/world/great-explorers-poles','/mundo-was/grandes-exploradores-polos'],['/world/great-explorers','/mundo-was/grandes-exploradores'],['/content/authors','/conteudo/autores'],['/content/interviews','/conteudo/entrevistas'],['/content/was-channel','/conteudo/canal-was'],['/world/expeditions','/mundo-was/expedicoes'],['/world/explorers-and-adventurers','/mundo-was/exploradores-e-aventureiros'],['/world/one-photo-one-story','/mundo-was/uma-foto-uma-historia'],['/content/newspapers-and-magazines','/conteudo/jornais-e-revistas'],['/content/audio','/conteudo/audios'],['/content/maps','/conteudo/mapas'],['/content/documents','/conteudo/documentos'],['/content/film-library','/conteudo/filmoteca'],['/contact/report-an-error','/contato/reportar-erro'],['/about/presidents-message','/sobre-a-was/palavra-do-presidente'],['/about/timeline','/sobre-a-was/linha-do-tempo'],['/about/activity-history','/sobre-a-was/historico-de-atividades'],['/content/library','/conteudo/literatura-recomendada'],['/about/who-we-are','/sobre-a-was/quem-somos'],['/about/where-we-are','/sobre-a-was/onde-estamos'],['/about/what-we-do','/sobre-a-was/o-que-fazemos'],['/about/meet-the-was','/sobre-a-was/conhecendo-a-was'],['/contact/mailing-list','/contato/cadastrar-mailing'],['/content/photo-galleries','/conteudo/galerias-de-fotos'],['/membership/plans','/membros/planos'],['/contact/send-a-message','/contato/enviar-mensagem'],['/world','/mundo-was'],['/content','/conteudo'],['/about','/sobre-a-was'],['/contact/members-area','/contato/area-restrita'],['/contact','/contato'],['/membership','/membros']];
var l=location,m=l.pathname.match(/^(\/(?:en|es|fr))?(\/.*)$/);if(!m)return;var pre=m[1]||'',p=m[2];
for(var i=0;i<P.length;i++){var a=P[i][0];if(p===a||p.indexOf(a+'/')===0){var novo=l.pathname,velho=pre+P[i][1]+p.slice(a.length);
history.replaceState(history.state,'',velho+l.search+l.hash);window.__wasPonte={novo:novo,velho:velho};
var volta=function(){if(location.pathname===velho)history.replaceState(history.state,'',novo+location.search+location.hash);};
window.addEventListener('load',function(){setTimeout(volta,2500);});break;}}}catch(e){}})();
/* WAS tema 1.1.32 (19/12/2026) = 1.1.31 + FUNDO NO TEMA CLARO ao trocar o tema: quando a pagina abria no escuro (ou automatico) e era trocada para o claro, o tema marcava a camada de fundo (#was-fundo-camada, do fundo-1.0.1.js) como "inh" e a regra [data-tc=inh] a deixava transparente; o fundo ficava preto com texto escuro (achado na busca /search, chat 48). Agora a camada sempre usa --was-fundo-cor no claro. Desfazer = voltar a tema-1.1.31.js no HEAD do site. */
/* WAS tema 1.1.31 (19/12/2026) = 1.1.30 + PAGINA 404 no tema claro (pergunta 28, Alberto 19/12 20h47): titulo "Pagina nao encontrada" e aviso saiam #e6e6e6 sobre o bege (contraste 1,15); agora texto #1a1d21 e link "clique aqui" #a3180f. E: ao trocar o tema pelo botao, o fundo.js lia a cor do body no meio da transicao e a camada de fundo ficava transparente (404 preta no claro); agora o tema relê a cor sem transicao 450 ms depois da troca. Desfazer = voltar a tema-1.1.30.js no HEAD do site. */
/* WAS tema 1.1.30 (19/12/2026) = 1.1.29 + SEMAFORO no "Quando ir" dos Destinos (pedido do Alberto 19/12 17h40/17h46): melhor epoca verde com sinal ✓, possivel amarelo com !, pior laranja com − (nao e proibicao: chuva, neve, vento, calor, frio, logistica); vermelho com ✕ reservado para impedimento real (classe nova ds-m-no / ds-key-no). Quadradinhos com fundo tingido, faixa superior de 5px e sinal; legenda vira mini quadradinho igual. Contraste conferido (WCAG) nos dois temas. Desfazer = voltar a tema-1.1.29.js no HEAD do site. */
/* WAS tema 1.1.28 (15/12/2026 00h15) = 1.1.27 + botao com 3 modos (claro: sol branco; escuro: lua azul-noite; auto: sol/lua + AUTO, segue o sistema). Primeira visita no automatico. Desfazer = voltar a tema-1.1.27.js. */
/* WAS tema claro/escuro 1.1.27 (13/12/2026)
   1.1.27 (Alberto 19h58): icone do botao "Sortear outros cinco" (.dsa-more) 2x maior; selos de idioma (.was-idi-c) sem pontilhado e com mais contraste no tema claro
   1.1.26 (Alberto 19h55): legenda abaixo dos mini mapas (.wmm-key) com texto escuro no tema claro; amostras claras ganham contorno
   1.1.25 (Alberto 18h50): Linha do tempo, a regua das eras fica mais alta (24px) com o nome de todas as eras visivel e divisoes marcadas, nos dois temas; a janela vermelha (.wlt-jan) vira contorno, para nao esconder os nomes
   1.1.24 (Alberto 18h48): Linha do tempo no tema claro, o palco (.wlt-palco) fica mais claro que o fundo da secao (#faf8f4) com contorno fino, para separar fundo de conteudo
   1.1.23 (Alberto 18h46): Linha do tempo no tema claro, as barras das Rotas (.wlt-bar) ficam mais saturadas e com contorno fino, para nao sumirem no fundo bege
   1.1.22 (Alberto 18h33, perfil Pelliot): padrao dos botoes vermelhos no hover = so fica um vermelho mais claro; sem deslocamento e sem sombra; igual em todos (antes uns escureciam e outros clareavam)
   1.1.21 (Alberto 18h24, perfil Paul Pelliot): a faixa lateral da 1.1.18 (box-shadow de 100vmax) vazava para cima e para baixo nas paginas sem clip-path, cobrindo secoes vizinhas e a linha vertical da Linha do tempo (.dw-tl); agora corta na altura da propria secao
   1.1.20 (Alberto 16h57/17h44): card do estorninho-de-socotra (reportagem Socotra) com a cabeca da ave inteira
   1.1.19 (Alberto 17h17): mini mapas (todas as paginas) com a ficha lateral em 2/3 da largura e o mapa com 75% da altura
   1.1.18 (Alberto 17h08, tela larga do Mac): em telas muito largas as secoes de largura limitada (perfis Exploradores WAS: .dw-section, .dw-alt, faixa .pg-avex-section) ficavam escuras no tema claro, porque a faixa lateral e pintada com box-shadow; agora entram na alternancia e a faixa lateral acompanha a cor clara
   1.1.17 (Alberto 16h52, perfil Roy Rudnick e Michelle Weiss): grades .dw-cards com 4 cards nao deixam mais 1 card sozinho
   (4 colunas >=1200px, 2 colunas de 600 a 1199px); no toque (celular/tablet) o botao sol/lua nao fica preso vermelho depois do toque. Resto = 1.1.16.
   1.1.16: igual a 1.1.15, so o carregador dos cards passa a v1/cards/cards-1.0.1.js (enquadramento dos retratos nos cards).
   1.1.15 (Alberto 15h41, iPhone): no claro, tira a faixa preta embaixo da imagem do Mapa da aventura na home (.wascapa-link
   tinha fundo preto); secoes vizinhas sempre com fundos alternados (home: #f7f5f0 / #e9e4d8 em ordem; outras paginas:
   faixas irmas com o mesmo fundo claro passam a alternar). Escuro ja alternava (preto / #11161d) e nao muda. Resto = 1.1.14.
   1.1.14: menu de compartilhar (.wl-m) claro e legivel no tema claro. Resto igual a 1.1.13.
   1.1.13: carrega v1/cards/cards-1.0.0.js no site todo (fotos dos cards e creditos em faixa). Resto igual a 1.1.12.
   1.1.12 (Alberto 14h57/14h58): Linha do tempo no claro redesenhada: palco em tom quente (#e6e2d8) em vez do branco puro,
   eras da regua e faixas no mesmo tom (sem a tira escura), cores dos temas escurecidas so no claro (Polos e gelo e as
   outras liam mal), intervalo "1380 — 2026" legivel, barras das rotas mais fortes com texto escuro, aneis dos pontos e
   contadores no tom do palco. Botao sol/lua com borda vermelha como "Apoie a WAS" e vermelho cheio no hover (2 temas).
   1.1.11: na gaveta do Mapa da aventura, no claro, os simbolos brancos da legenda ficavam apagados no fundo branco:
   Grandes cumes e Polos ganham cor (cinza-ardosia e azul), as bandeirinhas (Expedicoes da WAS e historicas) trocam o
   mastro branco por escuro, Mergulho ganha borda escura e o "Aa" dos nomes fica azul-escuro. So a legenda; o mapa nao muda.
   1.1.10: Linha do tempo no claro: fundo da secao (#linha-do-tempo) claro (o titulo ficava escuro sobre escuro);
   anos dos eventos um pouco mais escuros no claro (a cor de Polos e gelo quase sumia no branco);
   filtros de tema (chips) ligados ficam brancos com contorno (nao vermelhos), desligados ficam esmaecidos.
   1.1.9 (Alberto 14h29): no claro TUDO fica claro, menos a barra do menu e o rodape: entra a Linha do tempo da
   aventura (home e /sobre-a-was/linha-do-tempo, que deixa de mostrar o aviso "chega em breve"), por CSS proprio
   sobre as classes .wlt-* (o script da linha do tempo nao muda). Nada mais fica de fora do tema claro.
   1.1.8: o site abre no tema CLARO para quem ainda nao escolheu (escolha guardada e respeitada).
   1.1.8: no Mapa da aventura o passo automatico volta a NAO entrar (.wasmapa inteira fica de fora, como antes);
   os paineis e controles do mapa ficam claros por CSS proprio (gaveta, busca, abas, cartoes, botoes, zoom,
   chave Geografico/Cronologico, "Como usar o mapa", tutorial). A 1.1.7 escurecia textos sobre fundos que
   continuavam escuros.
   1.1.7: corrige a 1.1.6 no Mapa da aventura: os palcos (.wasmapa/.palco/.mapa-area) eram pulados junto com
   tudo dentro, e a gaveta ficava escura com texto escuro; agora so o proprio palco e pulado e os paineis clareiam.
   1.1.6 (Alberto 14h13), so no tema CLARO (o escuro nao muda):
   - faixas de titulo das paginas (.pg-avex-section, faixa preta com o quadrado vermelho e o H1) ficam claras
     (#efece5, titulo escuro, quadrado vermelho mantido); faixas com foto de fundo continuam como estao;
   - capa da home "Mapa da aventura": bloco do titulo em volta do mapa fica claro (o mapa continua igual);
   - pagina do Mapa da aventura: o botao sol/lua aparece e funciona; paineis, gaveta (busca/filtros), botoes,
     zoom, chave Geografico/Cronologico, cartoes e tutorial ficam claros; a imagem do mapa e os marcadores
     continuam iguais (o codigo do mapa nao tem um mapa-base claro pronto).
   - abas: um pouco mais de respiro a direita para o numero da contagem nao encostar.
   1.1.5 (Alberto 14h03): abas com contagem (Destinos da capa .dsa-tab, Radar .rdh-tab) ganham espaco lateral
   (~0,45em) em TODAS as abas, para nada pular ao trocar a selecao, e o numero nao encosta na borda; a aba
   selecionada fica preenchida de vermelho #a3180f com texto e numero brancos nos DOIS temas (no escuro tambem).
   Mesmo preenchimento no escuro para os filtros equivalentes: meses do Neste dia (.ndc-meses) e paises (#paises .gp-chip).
   1.1.4 (Alberto 13h54): janela "Ajude a melhorar este conteudo" (.wm-modal + formulario Reporte um erro no
   iframe), nos DOIS temas: uma cor so de fundo dentro da janela (claro #fff, escuro #0b0f14), sem painel
   cinza aninhado nem vao em cima; rotulos alinhados aos campos; tipografia padronizada (titulos de secao
   Montserrat 600 16px, rotulos Lato 14px, "(opcional)" pequeno); rolagem elastica com o mesmo fundo
   (overscroll-behavior: contain); por tras, um veu translucido (rgba(20,22,26,.45) + desfoque) deixa a pagina
   visivel tambem no claro. O passo automatico nao mexe mais na janela nem no formulario dentro dela.
   1.1.3: corrige a caixa "Ajude a melhorar" (e outros blocos com estilo proprio da fase 1) que ficava
   transparente quando a pagina abria escura e o tema era trocado para claro: a marca automatica "inh"
   (fundo igual ao do pai) agora perde para o CSS da fase 1; caixa com fundo #fff garantido.
   1.1.2 (Alberto 13h29): caixa "Ajude a melhorar este conteudo": no claro fundo branco puro e contorno fino
   nos 4 lados; no ESCURO tambem sem a faixa vermelha grossa a esquerda (contorno fino igual nos 4 lados,
   rgb(38,45,55)). E a unica mudanca deliberada no tema escuro.
   1.1.1: revisao tardia (no load, 2,5 s e 6 s) para estilos que chegam depois do primeiro passo: fundo
   que era transparente e ficou escuro e marcado de novo; texto marcado que agora esta sobre botao vermelho
   volta ao branco original (ex.: "Ver todo o Radar" na capa).
   1.1.0 (fase 2): tema claro no site todo, menos o Mapa da aventura e a pagina Linha do tempo. Alem do CSS
   por classe da fase 1, um passo automatico marca (data-tc*) fundos, textos, bordas e icones escuros a partir
   das cores originais; fotos, veus sobre fotos, mapas, cabecalho e rodape ficam como estao. No claro, todo
   botao (inclusive contorno, chip, aba, anterior/proximo) fica vermelho com texto branco no hover.
   1.0.2: "Gostou? Compartilhe..." legivel no claro; caixa "Ajude a melhorar este conteudo" clara no claro;
   botao Compartilhar fica vermelho com texto branco no hover (claro e escuro); todos os botoes vermelhos
   ganham hover (brilho, sombra, leve subida) e foco visivel; texto de botao nunca selecionavel (site todo).
   1.0.1: botao em todas as paginas (menos o Mapa da aventura); fora da fase 1 o botao guarda a escolha
   e mostra um aviso "chega em breve"; botao Compartilhar legivel no claro; barra do topo escura e solida no claro.
   Um so arquivo: estado do tema + CSS do tema claro + botao sol/lua no cabecalho.
   Colocar no HEAD do site (sincrono, sem defer/async) para nao piscar:
   <script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/tema/tema-1.1.12.js"></script>
   Desfazer: tirar essa linha do custom code do site. Detalhes em v1/tema/LEIA.md */
(function(){
var D=document,H=D.documentElement,K='wasTema';
/* 1.1.4: formulario aberto dentro da janela "Ajude a melhorar" (iframe da mesma origem) */
var EMB=false;try{EMB=window!==window.top&&!!(window.frameElement&&window.frameElement.closest&&window.frameElement.closest('.wm-modal'))}catch(e){}
if(EMB)H.setAttribute('data-wm-emb','');
/* ---------- 1. estado (sincrono, antes do corpo da pagina) ---------- */
var path=location.pathname.replace(/^\/(en|es|fr)(?=\/|$)/,'').replace(/\/+$/,'')||'/';
var LG=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt';
/* Fase 1: paginas onde o tema claro vale. O resto do site continua escuro. */
var FORA=/(?!)/;/* 1.1.9: nenhuma pagina fica de fora *//* 1.1.6: o Mapa da aventura entra no tema claro (teste) */
var DENTRO=/^\/(mundo-was|destinations|explorers|historic-expeditions|aventureiros-e-exploradores|guias-de-destino|sobre-a-was)(\/|$)/;
var MAPA=/^\/mundo-was\/mapa-da-aventura(\/|$)/.test(path);
var pag=!FORA.test(path);/* 1.1.0: fase 2, site todo */
function guardado(){try{var v=localStorage.getItem(K);return v==='claro'||v==='escuro'||v==='auto'?v:null}catch(e){return null}}
var mq=window.matchMedia?matchMedia('(prefers-color-scheme: light)'):null;
/* 1.1.8 (Alberto 14h28): sem escolha guardada, o site abre no tema CLARO; escolha guardada (claro ou escuro) e respeitada */
/* 1.1.28 (Alberto 15/12 00h06): tres modos: claro, escuro e auto (segue o sistema). Primeira visita = auto. Sem informacao do sistema: so claro/escuro. */
var TEMSIS=!!(window.matchMedia&&matchMedia('(prefers-color-scheme: dark), (prefers-color-scheme: light)').matches);
function modo(){var g=guardado();if(g==='auto'&&!TEMSIS)g=null;return g||(TEMSIS?'auto':'claro')}
function preferido(){var m=modo();return m==='auto'?(mq&&mq.matches?'claro':'escuro'):m}
function aplicar(t){H.setAttribute('data-tema',t);H.setAttribute('data-tema-modo',modo())}
aplicar(preferido());
if(pag)H.setAttribute('data-tema-pag','1');

/* ---------- 1b. passo automatico (fase 2) ---------- */
var EXC='.wm-modal,header,footer,.footer-section,.menu-topbar,.menu-masterdiv,.menu-menutrigger,.menu-homelink,[class^="wn"],[class*=" wn-"],.wascapa,#linha-do-tempo,.wasmapa,[data-mm],.dw-fig-map,.ds-fig-map,.pg-avex-section,.tema-escuro,.was-tema-aviso,.was-tema-solto,.leaflet-container,.maplibregl-map,.mapboxgl-map,.cesium-viewer,iframe,video,canvas,script,style,noscript,template';
var MID=new WeakMap();/* elemento -> {L:lum original, a:alpha, cor:true se bg colorido/vermelho, url:true} */
function rgba(c){var m=c&&c.match(/[\d.]+/g);if(!m)return null;return [+m[0],+m[1],+m[2],m[3]===undefined?1:+m[3]]}
function lum(r){return (0.2126*r[0]+0.7152*r[1]+0.0722*r[2])/255}
function sat(r){var mx=Math.max(r[0],r[1],r[2]),mn=Math.min(r[0],r[1],r[2]);return mx-mn}
function excl(e){return !!(e.closest&&e.closest(EXC))}
function info(e){var i=MID.get(e);if(i)return i;var cs=getComputedStyle(e),c=rgba(cs.backgroundColor)||[0,0,0,0],bi=cs.backgroundImage||'';
 i={L:lum(c),a:c[3],cor:sat(c)>70,url:bi.indexOf('url(')>=0,grad:bi.indexOf('gradient')>=0,pos:cs.position,c:c};
 if(i.grad&&!i.url){var gs=bi.match(/rgba?\([^)]*\)/g)||[],sm=0,nn=0;gs.forEach(function(g){var q=rgba(g);if(q&&q[3]>0.3){sm+=lum(q);nn++}});i.gL=nn?sm/nn:1}
 /* foto colocada num ::before/::after (nao aparece no DOM) */
 if(!i.url&&e.nodeType===1&&e.tagName!=='HTML'&&e.tagName!=='BODY'&&e.offsetWidth>200){try{var b1=getComputedStyle(e,'::before').backgroundImage,b2=getComputedStyle(e,'::after').backgroundImage;if((b1&&b1.indexOf('url(')>=0)||(b2&&b2.indexOf('url(')>=0))i.url=true}catch(x){}}
 MID.set(e,i);return i}
function opaco(i){return i.a>=0.85||i.url}
/* fundo efetivo (ancestral mais proximo com cor opaca ou imagem) */
function fundo(e){for(var p=e;p&&p.nodeType===1;p=p.parentElement){var i=info(p);if(opaco(i))return p}return null}
function absAte(e,stop){for(var p=e;p&&p!==stop&&p.nodeType===1;p=p.parentElement){var q=getComputedStyle(p).position;if(q==='absolute'||q==='fixed')return true}return false}
function sobreUrl(p){for(;p&&p.nodeType===1;p=p.parentElement){var i=info(p);if(i.url)return true;if(i.a>=0.85)return false}return false}
var CF=new WeakMap();
/* camada de foto absoluta (img/video ou fundo url) cobrindo a maior parte de f: o texto por cima fica como esta */
function camadaFoto(f){if(!f||f===D.body)return null;if(CF.has(f))return CF.get(f);var R=f.getBoundingClientRect(),A=R.width*R.height,achou=null;
 if(A>0){var cand=f.querySelectorAll(':scope > *, :scope > * > *');for(var k=0;k<cand.length&&!achou;k++){var c=cand[k],q=getComputedStyle(c);if(q.position!=='absolute'&&q.position!=='fixed')continue;
  var foto=c.tagName==='IMG'||c.tagName==='VIDEO'||c.tagName==='PICTURE'||(q.backgroundImage||'').indexOf('url(')>=0;if(!foto)continue;
  var rr=c.getBoundingClientRect();if(corrRect(R,rr)>=A*0.6)achou=c}}
 CF.set(f,achou);return achou}
function corrRect(a,b){var x=Math.max(0,Math.min(a.right,b.right)-Math.max(a.left,b.left)),y=Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top));return x*y}
var VW=0;
var IMGS=null;
function lerImgs(){IMGS=[];[].forEach.call(D.querySelectorAll('img,picture,video,canvas,iframe,[style*="url("]'),function(e){var r=e.getBoundingClientRect();if(r.width>40&&r.height>40)IMGS.push([e,r])})}
function sobreImg(e,r,dentroDe){var A=r.width*r.height;if(!A)return false;if(!IMGS)lerImgs();for(var k=0;k<IMGS.length;k++){var im=IMGS[k];if(im[0]===e||e.contains(im[0])||im[0].contains(e))continue;if(dentroDe&&!dentroDe.contains(im[0]))continue;if(corrRect(r,im[1])>=A*0.4)return true}
 /* fundos com url() vindos de CSS (nao inline): procura nos ancestrais posicionados */
 return false}
var fila=[],rodando=false,MC=null,ERR=0;
/* proximo lote sem esperar o relogio (setTimeout fica lento em aba de fundo) */
function depois(f){if(window.MessageChannel){if(!MC){MC=new MessageChannel();MC.port1.onmessage=function(){var g=MC.f;MC.f=null;g&&g()}}MC.f=f;MC.port2.postMessage(0)}else setTimeout(f,0)}
function processar(raiz){
 if(!raiz||raiz.nodeType!==1)return;
 if(!raiz.hasAttribute('data-tcok'))fila.push(raiz);
 [].push.apply(fila,[].slice.call(raiz.querySelectorAll('*:not([data-tcok])')));
 if(!rodando){rodando=true;IMGS=null;VW=Math.max(D.documentElement.clientWidth,320);lote()}}
function lote(){var t0=Date.now();while(fila.length&&Date.now()-t0<12){try{um(fila.shift())}catch(x){ERR++;if(ERR<4&&window.console)console.warn('WAS tema',x)}}
 if(fila.length)depois(lote);else{rodando=false;IMGS=null}}
function um(e){
  if(!e||e.nodeType!==1||e.hasAttribute('data-tcok')||!e.isConnected)return;
  var t=e.tagName;if(t==='SCRIPT'||t==='STYLE')return;
  if(excl(e)){e.setAttribute('data-tcok','x');if(!(e.matches&&e.matches('.wasmapa,.palco,.mapa-area')))[].forEach.call(e.querySelectorAll('*'),function(k){k.setAttribute('data-tcok','x')});return}
  var r=e.getBoundingClientRect();
  if(!r.width&&!r.height&&t!=='BODY')return;/* escondido agora: volta a ser olhado depois de um clique */
  e.setAttribute('data-tcok','1');
  var cs=getComputedStyle(e),i=info(e);
  /* 1. fundo */
  if(!i.url&&!i.cor&&t!=='HTML'&&((i.a>0.3&&i.L<0.25)||(i.grad&&i.gL<0.3))){
   var abs=(i.pos==='absolute'||i.pos==='fixed');
   if(((abs||i.a<0.95||i.grad)&&(sobreUrl(e.parentElement)||sobreImg(e,r,null)))||camadaFoto(e)){/* veu sobre foto: fica escuro */}
   else{
    var pai=e.parentElement?fundo(e.parentElement):null,pi=pai?info(pai):null;
    var tipo;
    if(t==='INPUT'||t==='TEXTAREA'||t==='SELECT')tipo='in';
    else if(pi&&!pi.url&&Math.abs(pi.L-i.L)<0.012&&pi.a>=0.85)tipo='inh';
    else if(t==='BODY'||r.width>=VW*0.85)tipo=(i.L<0.03?'bg':'alt');
    else tipo='card';
    e.setAttribute('data-tc',tipo);if(i.grad)e.setAttribute('data-tcg','1')}
  }
  /* 2. botoes (pilulas, chips, CTAs, abas, anterior/proximo) */
  if((t==='A'||t==='BUTTON'||e.getAttribute('role')==='button'||e.getAttribute('role')==='tab'||(t==='INPUT'&&/submit|button/.test(e.type)))&&r.height>=18&&r.height<=72&&r.width<=460&&r.width>=18){
   var bw=parseFloat(cs.borderTopWidth)+parseFloat(cs.borderBottomWidth)+parseFloat(cs.borderLeftWidth),bc=rgba(cs.borderTopColor)||[0,0,0,0];
   var txt=(e.innerText||e.value||'').trim();
   var temBorda=bw>=1&&bc[3]>0.12,temFundo=i.a>0.2;
   var fb=fundo(e.parentElement||e),cfb=fb&&camadaFoto(fb);
   if((temBorda||temFundo)&&txt.length<=60&&!(absAte(e,null)&&sobreImg(e,r,null))&&!(cfb&&!cfb.contains(e)&&(function(){var q=cfb.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;return x>=q.left&&x<=q.right&&y>=q.top&&y<=q.bottom})())){
    var vermelho=temFundo&&i.cor&&i.c[0]>i.c[1]+60;
    e.classList.add(vermelho?'tc-btnr':'tc-btn');if(temFundo&&!vermelho)e.setAttribute('data-tcbf','1');if(temBorda)e.setAttribute('data-tcbc','1')}
  }
  /* 3. texto */
  var temTexto=false;for(var n=e.firstChild;n;n=n.nextSibling){if(n.nodeType===3&&/\S/.test(n.nodeValue)){temTexto=true;break}}
  var ehSvg=(e instanceof SVGElement);
  if(temTexto||ehSvg){
   var f=fundo(e),fi=f?info(f):null;
   if(f&&!fi.url&&!(fi.cor&&f!==D.body)&&!(e.closest('.tc-btnr'))&&!(absAte(e,f)&&sobreImg(e,r,f))&&!(absAte(e,null)&&sobreUrl(e.parentElement)&&!f.hasAttribute('data-tc'))&&!((function(){var cf=camadaFoto(f);if(!cf||cf.contains(e))return false;var q=cf.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;return x>=q.left&&x<=q.right&&y>=q.top&&y<=q.bottom})())){
    var escuroFundo=fi.L<0.25||f.hasAttribute('data-tc')||(f.closest&&f.closest('[data-tc]'));
    if(escuroFundo||fi.L>0.6){
     if(temTexto){var c=rgba(cs.color);if(c){var L=lum(c),s=sat(c),k=null;
      if(s>80&&c[0]>c[1]+50)k=L>0.3?'v':null;
      else if(s>80)k=L>0.45?'sc':null;
      else if(L>0.8)k='tx';else if(L>0.55)k='sc';else if(L>0.32)k='mu';
      if(k)e.setAttribute('data-tct',k)}}
     if(ehSvg){var fc=rgba(cs.fill),sc=rgba(cs.stroke);
      if(fc&&fc[3]>0.3&&lum(fc)>0.75&&sat(fc)<40&&e.getAttribute('fill')!=='none')e.setAttribute('data-tcf','1');
      if(sc&&sc[3]>0.3&&lum(sc)>0.75&&sat(sc)<40)e.setAttribute('data-tcs','1')}
    }
   }
  }
  /* 4. bordas claras/translucidas ou escuras dentro de areas que clareiam */
  var bwa=parseFloat(cs.borderTopWidth)+parseFloat(cs.borderRightWidth)+parseFloat(cs.borderBottomWidth)+parseFloat(cs.borderLeftWidth);
  if(bwa>0&&(e.hasAttribute('data-tc')||e.closest('[data-tc]'))){var b=rgba(cs.borderBottomColor)||rgba(cs.borderTopColor);if(b&&b[3]>0&&sat(b)<60&&(lum(b)>0.45||lum(b)<0.25))e.setAttribute('data-tcb','1')}
}
var PA='html[data-tema="claro"][data-tema-pag]:not(#tc_a):not(#tc_b)',PB='html[data-tema="claro"][data-tema-pag]';
var CSSA=[
PA+' body{background-color:#f7f5f0!important}',
PA+' [data-tc="bg"]{background-color:#f7f5f0!important}',
PA+' [data-tc="alt"]{background-color:#efece5!important}',
PA+' [data-tc="card"]{background-color:#fff!important;box-shadow:0 0 0 1px #d9d4ca}',
PB+' [data-tc="inh"]{background-color:transparent!important}',
PA+' .wm-melhorar .in.in{background-color:#fff!important}',
PA+' [data-tc="in"]{background-color:#fff!important;color:#1a1d21!important;border-color:#c9c4b8!important}',
PA+' [data-tc="in"]::placeholder{color:#5f6873!important}',
PA+' [data-tcg]{background-image:none!important}',
PA+' [data-tct="tx"]{color:#1a1d21!important}',
PA+' [data-tct="sc"]{color:#4a5361!important}',
PA+' [data-tct="mu"]{color:#5f6873!important}',
PA+' [data-tct="v"]{color:#a3180f!important}',
PA+' [data-tcf]{fill:#1a1d21!important}',
PA+' [data-tcs]{stroke:#1a1d21!important}',
PB+' [data-tcb]{border-color:#d9d4ca}',
/* botoes no claro: base legivel; hover vermelho com texto branco */
PA+' .tc-btn.tc-btn{color:#1a1d21!important}',
PA+' .tc-btn.tc-btn[data-tcbc]{border-color:#c9c4b8!important}',
PA+' .tc-btn.tc-btn:is([aria-selected="true"],[aria-pressed="true"],[aria-current]:not([aria-current="false"]),.w--current,.is-active,.active,.on,.sel,.ativo){color:#a3180f!important;border-color:#a3180f!important}',
PA+' .tc-btn.tc-btn:is([data-tcbf],[data-tcbc]):is([aria-selected="true"],[aria-pressed="true"],[aria-current]:not([aria-current="false"]),.w--current,.is-active,.active,.on,.sel,.ativo){background-color:#a3180f!important;color:#fff!important}',
PA+' .tc-btn.tc-btn:is([data-tcbf],[data-tcbc]):is([aria-selected="true"],[aria-pressed="true"],[aria-current]:not([aria-current="false"]),.w--current,.is-active,.active,.on,.sel,.ativo) *{color:#fff!important}',
PA+' .tc-btn[data-tcbf]{background-color:#fff!important}',
PA+' .tc-btn.tc-btn *:not(svg):not(svg *){color:inherit!important}',
PA+' .tc-btn.tc-btn [data-tcs]{stroke:currentColor!important}',
PA+' .tc-btn.tc-btn [data-tcf]{fill:currentColor!important}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) .tc-btn.tc-btn{cursor:pointer;transition:background-color .15s ease,border-color .15s ease,color .15s ease}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) :is(.tc-btn.tc-btn,.tc-btnr.tc-btnr):is(:hover,:focus-visible){background-color:#a3180f!important;border-color:#a3180f!important;color:#fff!important;background-image:none!important}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) :is(.tc-btn.tc-btn,.tc-btnr.tc-btnr):is(:hover,:focus-visible) *{color:#fff!important}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) :is(.tc-btn.tc-btn,.tc-btnr.tc-btnr):is(:hover,:focus-visible) :is(svg,svg *):not([fill="none"]):not([stroke]){fill:#fff!important}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) :is(.tc-btn.tc-btn,.tc-btnr.tc-btnr):is(:hover,:focus-visible) :is(svg,svg *)[stroke]:not([stroke="none"]),html[data-tema="claro"] :is(.tc-btn.tc-btn,.tc-btnr.tc-btnr):is(:hover,:focus-visible) [data-tcs]{stroke:#fff!important}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) .tc-btnr.tc-btnr:hover{background-color:#8a140c!important;border-color:#8a140c!important}'
];

function revisar(){
 [].forEach.call(D.querySelectorAll('[data-tcok="1"]:not([data-tc])'),function(e){var i=MID.get(e);if(!i||i.a>0.3||i.url)return;var cs=getComputedStyle(e),c=rgba(cs.backgroundColor);
  if(c&&c[3]>0.3&&lum(c)<0.25&&sat(c)<=70){MID.delete(e);e.removeAttribute('data-tcok');[].forEach.call(e.querySelectorAll('[data-tcok="1"]'),function(k){MID.delete(k);k.removeAttribute('data-tcok');k.removeAttribute('data-tct')})}});
 [].forEach.call(D.querySelectorAll('[data-tct]'),function(e){for(var p=e;p&&p!==D.body;p=p.parentElement){var c=rgba(getComputedStyle(p).backgroundColor);if(c&&c[3]>=0.85){if(sat(c)>70&&c[0]>c[1]+60&&!p.hasAttribute('data-tc')&&!p.closest('.tc-btn')){e.removeAttribute('data-tct');if(/^(A|BUTTON)$/.test(p.tagName))p.classList.add('tc-btnr')}break}}});
 processar(D.body)}
function autoClaro(){
 if(!pag||EMB)return;
 processar(D.body);
 var pend=[],tm=0;
 new MutationObserver(function(ms){for(var a=0;a<ms.length;a++){var ad=ms[a].addedNodes;for(var b=0;b<ad.length;b++)if(ad[b].nodeType===1)pend.push(ad[b])}
  clearTimeout(tm);tm=setTimeout(function(){var l=pend;pend=[];l.forEach(function(n){if(n.isConnected)processar(n)})},120)}).observe(D.body,{childList:true,subtree:true});
 /* elementos que estavam escondidos (abas, janelas, menus de filtro) */
 D.addEventListener('click',function(){setTimeout(function(){processar(D.body)},350)},true);
 window.addEventListener('load',function(){setTimeout(revisar,300)});
 setTimeout(revisar,2500);setTimeout(revisar,6000)}
/* ---------- 2. CSS do tema claro (so vale com data-tema=claro E data-tema-pag) ---------- */
var P='html[data-tema="claro"][data-tema-pag]';
var SEC=':is(.dw-section,.ds-sec-alt,.dw-alt)';
var ESC=':not(:where(.tema-escuro *,.wasmapa *,.dw-fig-map *,.ds-fig-map *,[data-mm] *,.wf-pn *,.we-lb *,.ds-lb *,iframe,video))';
var CSS=CSSA.concat([
/* paleta (para fases seguintes reaproveitarem) */
'html[data-tema-pag]{--tc-bg:#f7f5f0;--tc-card:#ffffff;--tc-alt:#efece5;--tc-tx:#1a1d21;--tc-sc:#4a5361;--tc-mu:#5f6873;--tc-ln:#d9d4ca;--tc-v:#a3180f}',
/* fundo da pagina onde ha conteudo do tema (entre secoes) */
P+' body:has(.dw-section,.ds-sec-alt){background-color:var(--tc-bg)}',
/* secoes */
P+' .dw-section{background-color:var(--tc-bg);color:var(--tc-tx)}',
P+' .ds-sec-alt,'+P+' .dw-alt,'+P+' .dw-section.dw-alt{background-color:var(--tc-alt);color:var(--tc-tx)}',
/* texto sem classe dentro das secoes (rich text, embeds): especificidade baixa de proposito */
P+' :where(.dw-section,.ds-sec-alt,.dw-alt) :where(h1,h2,h3,h4,h5,h6,p,li,blockquote,figcaption,dt,dd,td,th,strong,em,b)'+ESC+'{color:inherit}',
/* cartoes e blocos */
P+' :is(.dw-card,.ds-card,.dw-facts,.dw-stat,.ds-note){background-color:var(--tc-card);box-shadow:0 0 0 1px var(--tc-ln)}',
P+' :is(.dw-card,.ds-card,.dw-facts,.ds-note){border-top-color:var(--tc-v)}',
P+' .dw-stat{border-left-color:var(--tc-v)}',
P+' :is(.ds-m-hi,.ds-m-mid,.ds-m-lo){background-color:var(--tc-card);box-shadow:0 0 0 1px var(--tc-ln)}',
P+' .ds-m-hi{color:var(--tc-tx);border-top-color:var(--tc-v)}',
P+' .ds-m-mid{color:var(--tc-sc)}',
P+' .ds-m-lo{color:var(--tc-mu)}',
P+' .ds-key-hi{color:var(--tc-v)}',
/* titulos e texto principal */
P+' :is(.dw-h2,.dw-h3,.dw-lead,.dw-card-h,.dw-stat-n,.dw-fact-v,.dw-quote,.eq-h3,.eq-name,.eq-place,.eq-box-t,.eq-sub,.eq-item-t,.ds-more){color:var(--tc-tx)}',
P+' :is(.dw-h2,.dw-quote){border-left-color:var(--tc-v)}',
P+' :is(.dw-p,.dw-tl-t,.ds-note){color:var(--tc-tx)}',
P+' :is(.dw-card-p,.ds-list,.eq-names){color:var(--tc-sc)}',
P+' :is(.dw-kicker,.dw-cap,.dw-small,.dw-fact-l,.dw-quote-src,.dw-stat-t,.ds-meta,.eq-role){color:var(--tc-mu)}',
P+' .eq-item{border-top-color:var(--tc-ln)}',
/* linha do tempo dentro dos destinos/perfis */
P+' :is(.dw-tl,.ds-tl){border-left-color:var(--tc-v)}',
P+' .dw-tl-y{color:var(--tc-v)}',
P+' .dw-tl-dot{background-color:var(--tc-bg);border-color:var(--tc-v)}',
P+' :is(.ds-sec-alt,.dw-alt) .dw-tl-dot{background-color:var(--tc-alt)}',
/* links e botoes */
P+' .dw-link,'+P+' :is(.dw-p,.dw-lead,.dw-small,.dw-tl-t,.dw-card-p,.dw-fact-v,.dw-cap,.ds-list,.ds-note,.eq-names) a:not(.dw-btn),'+P+' :where(.dw-section,.ds-sec-alt,.dw-alt) .w-richtext a'+ESC+'{color:var(--tc-v)!important;text-decoration-color:rgba(163,24,15,.45)!important}',
P+' .dw-card-more{color:var(--tc-v);text-decoration-color:var(--tc-v)}',
P+' .dw-btn{background-color:var(--tc-v);color:#fff}',
P+' .dw-nav-a{color:var(--tc-tx);border-color:#cfc8bc;background-color:transparent}',
P+' .dw-nav-a:hover,'+P+' .dw-nav-a:focus-visible{border-color:var(--tc-v);color:var(--tc-v)}',
P+' :where(.dw-section,.ds-sec-alt,.dw-alt) :is(a,button):focus-visible{outline-color:var(--tc-tx)}',
/* Grandes exploradores: filtro por pais (CSS da propria pagina, no head dela) */
P+' #paises .gp-chip{background:var(--tc-card);color:var(--tc-tx);border-color:#cfc8bc}',
P+' #paises .gp-chip:hover{border-color:var(--tc-v)}',
P+' #paises .gp-chip[aria-pressed="true"]{background:var(--tc-v);border-color:var(--tc-v);color:#fff}',
P+' #paises .gp-card{background:var(--tc-card);color:var(--tc-tx);border-top-color:var(--tc-v);box-shadow:0 0 0 1px var(--tc-ln)}',
P+' #paises .gp-card i,'+P+' #paises .gp-hint{color:var(--tc-sc)}',
/* fotos de cartao sem foto carregada nao ficam pretas */
P+' :is(.ds-card-img,.dw-card-img){background-color:var(--tc-alt)}',
/* barra do topo: sempre escura e solida (sem o cinza translucido sobre o fundo claro) */
P+' .menu-topbar{background-color:#000!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}',
/* botao Compartilhar (wl-shb) legivel no claro */
P+' .wl-shb button'+ESC+'{color:var(--tc-tx)!important;border-color:#c9c4b8!important;background-color:transparent!important}',
P+' .wl-shb button'+ESC+' svg{stroke:currentColor!important;color:inherit!important}',
P+' .wl-shb button'+ESC+':hover,'+P+' .wl-shb button'+ESC+':focus-visible{background-color:var(--tc-v)!important;border-color:var(--tc-v)!important;color:#fff!important}',
/* 1.0.2: frase "Gostou? Compartilhe com quem ama aventura." mais escura no claro */
P+' .wl-shb p'+ESC+'{color:var(--tc-sc)!important}',
/* 1.0.2: caixa "Ajude a melhorar este conteudo" clara, acompanhando a pagina */
/* 1.1.1 (Alberto 13h20): no claro, a caixa tem o mesmo contorno fino nos 4 lados (sem a faixa vermelha a esquerda) */
P+' .wm-melhorar .in{background-color:#fff!important;border:1px solid var(--tc-ln)!important}',
/* 1.1.2: no escuro (e onde o claro nao vale) a caixa tambem fica com contorno fino igual nos 4 lados */
'.wm-melhorar .in{border-left-width:1px!important;border-left-color:rgb(38,45,55)!important}',
P+' .wm-melhorar h2{color:var(--tc-tx)!important}',
P+' .wm-melhorar p{color:var(--tc-sc)!important}',
P+' .wm-melhorar button{color:var(--tc-tx)!important;border-color:var(--tc-v)!important}',
P+' .wm-melhorar button:hover,'+P+' .wm-melhorar button:focus-visible{background-color:var(--tc-v)!important;color:#fff!important}',
P+' .wm-melhorar button:focus-visible{outline-color:var(--tc-tx)!important}',
/* areas que ficam escuras de proposito (mapas, video, lightbox): nada muda nelas */
P+' :is(.wasmapa,.dw-fig-map,.ds-fig-map,[data-mm],.tema-escuro){color:#e6e6e6}',
P+' :is(.dw-fig-map,.ds-fig-map) > figcaption,'+P+' :is(.dw-fig-map,.ds-fig-map) .dw-cap{color:var(--tc-mu)}',
/* transicao so na hora de trocar, e nunca com movimento reduzido */
'html.tema-anim[data-tema-pag] :is(body,.dw-section,.ds-sec-alt,.dw-alt,.dw-card,.ds-card,.dw-facts,.dw-stat){transition:background-color .25s ease,color .25s ease}',
'@media (prefers-reduced-motion:reduce){html.tema-anim *{transition:none!important}}',
/* 1.0.2 (site todo, claro e escuro): Compartilhar vira vermelho com texto branco no hover */
'.wl-shb button{transition:background-color .15s ease,border-color .15s ease,color .15s ease}',
'.wl-shb button:hover,.wl-shb button:focus-visible{background-color:#a3180f!important;border-color:#a3180f!important;color:#fff!important}',
'.wl-shb button:hover svg,.wl-shb button:focus-visible svg{stroke:#fff!important;color:#fff!important}',
/* 1.0.2: botoes vermelhos com hover claro e foco visivel */
'.dw-btn,.rdh-btn,.rx-btn,.pgh-btn,.dah-btn,.wn-bmap,.w-button{cursor:pointer;transition:filter .15s ease,box-shadow .15s ease,transform .15s ease,background-color .15s ease}',
':is(.dw-btn,.rdh-btn,.rx-btn,.pgh-btn,.dah-btn,.wn-bmap,.w-button):hover{filter:brightness(1.18);box-shadow:0 4px 14px rgba(163,24,15,.45);transform:translateY(-1px)}',
':is(.dw-btn,.rdh-btn,.rx-btn,.pgh-btn,.dah-btn,.wn-bmap,.w-button):active{filter:brightness(.92);box-shadow:none;transform:none}',
':is(.dw-btn,.rdh-btn,.rx-btn,.pgh-btn,.dah-btn,.wn-bmap,.w-button,.wn-apoie,.wl-shb button,.wm-melhorar button):focus-visible{outline:2px solid #fff;outline-offset:2px}',
P+' :where(.dw-section,.ds-sec-alt,.dw-alt,.wl-shb,.wm-melhorar) :is(.dw-btn,.rdh-btn,.rx-btn,.pgh-btn,.dah-btn,.w-button,button):focus-visible{outline-color:var(--tc-tx)}',
'@media (prefers-reduced-motion:reduce){:is(.dw-btn,.rdh-btn,.rx-btn,.pgh-btn,.dah-btn,.wn-bmap,.w-button):hover{transform:none}}',
/* 1.0.2: texto de botao nunca selecionavel (nao vale para links dentro de texto) */
':is(button,.w-button,[role=button],[role=tab],.w-tab-link,.dw-btn,.rdh-btn,.rx-btn,.pgh-btn,.dah-btn,.wn-bmap,.wn-apoie,.wn-ic,.dw-nav-a,.gp-chip,.hj,.was-tema-solto),:is(button,.w-button,[role=button],[role=tab],.dw-btn,.rdh-btn,.rx-btn,.pgh-btn,.dah-btn,.wn-bmap,.wn-apoie,.dw-nav-a) *{-webkit-user-select:none!important;user-select:none!important;-webkit-touch-callout:none}',
/* botao */
'.was-tema-solto{position:fixed;top:80px;right:12px;z-index:951;width:44px;height:44px;display:grid;place-items:center;border:0;border-radius:50%;background:rgba(11,15,20,.85);cursor:pointer;padding:0}',
'.was-tema-solto svg{width:22px;height:22px;stroke:#fff;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}',
'.was-tema-solto:focus-visible{outline:2px solid #fff;outline-offset:2px}',
/* aviso "chega em breve" (paginas fora da fase 1) */
'.was-tema-aviso{position:fixed;left:50%;bottom:24px;transform:translate(-50%,12px);z-index:9999;max-width:calc(100vw - 32px);padding:10px 16px;border-radius:8px;background:#1a1d21;color:#fff;font:500 14px/1.35 system-ui,-apple-system,Segoe UI,sans-serif;box-shadow:0 4px 18px rgba(0,0,0,.45);border:1px solid rgba(255,255,255,.18);opacity:0;pointer-events:none;transition:opacity .2s ease,transform .2s ease;text-align:center}',
'.was-tema-aviso.on{opacity:1;transform:translate(-50%,0)}',
'@media (prefers-reduced-motion:reduce){.was-tema-aviso{transition:none}}',
/* 1.1.4: janela "Ajude a melhorar" (pagina-mae) e formulario dentro dela (iframe), nos dois temas */
'.wm-modal.wm-modal{background:rgba(20,22,26,.45)!important;-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px);overscroll-behavior:contain}',
'.wm-modal .cx{--wm-bg:#0b0f14;--wm-tx:#fff;--wm-mu:#9aa3ad;--wm-ln:#262d37;background:var(--wm-bg)!important;border:1px solid rgba(255,255,255,.14)!important;box-shadow:0 24px 60px rgba(0,0,0,.45)!important;overflow:hidden}',
'html[data-tema="claro"] .wm-modal .cx{--wm-bg:#fff;--wm-tx:#1a1d21;--wm-mu:#5f6873;--wm-ln:#e4dfd5;border-color:#d9d4ca!important;box-shadow:0 24px 60px rgba(20,22,26,.28)!important}',
'.wm-modal .cab{background:var(--wm-bg)!important;border-bottom:1px solid var(--wm-ln)!important;padding:20px 64px 16px 28px!important}',
'.wm-modal .cab h2{color:var(--wm-tx)!important;font:700 20px/1.3 Montserrat,system-ui,sans-serif!important}',
'.wm-modal .cab p{color:var(--wm-mu)!important;font:400 14px/1.45 Lato,system-ui,sans-serif!important}',
'.wm-modal iframe{background:var(--wm-bg)!important}',
'.wm-modal .car{color:var(--wm-mu)!important}',
'.wm-modal .x{color:var(--wm-tx)!important;top:14px!important;right:14px!important}',
'html[data-tema="claro"] .wm-modal .x:hover{background:#efece5!important}',
'html[data-tema="claro"] .wm-modal .x:focus-visible{outline-color:#1a1d21!important}',
'html[data-wm-emb]{--e-bg:#0b0f14;--e-tx:#e9edf1;--e-sc:#c3cad2;--e-mu:#9aa3ad;--e-ln:#2e3642;--e-in:#11161d;--e-inl:#3a4350;--e-v:#b90000;--e-vh:#d8261a;--e-chk:#1b222c}',
'html[data-wm-emb][data-tema="claro"]{--e-bg:#fff;--e-tx:#1a1d21;--e-sc:#4a5361;--e-mu:#5f6873;--e-ln:#e4dfd5;--e-in:#fff;--e-inl:#cfc9bd;--e-v:#a3180f;--e-vh:#7f120b;--e-chk:#f7f5f0}',
'html[data-wm-emb],html[data-wm-emb] body{background:var(--e-bg)!important;overscroll-behavior:contain;color:var(--e-tx)}',
'html[data-wm-emb] body{padding:0!important;margin:0!important}',
'html[data-wm-emb] [data-wm-cam],html[data-wm-emb] [data-wm-blo],html[data-wm-emb] [data-wm-blo] form{background:var(--e-bg)!important;border:0!important;box-shadow:none!important;border-radius:0!important}',
'html[data-wm-emb] [data-wm-blo]{padding:24px 28px 32px!important;max-width:none!important}',
'html[data-wm-emb] [data-wm-blo] form{padding:0!important;margin:0!important;max-width:none!important;width:auto!important;align-items:stretch!important;text-align:left!important}',
'html[data-wm-emb] [data-wm-blo] form>div:first-child>.re-q:first-child{margin-top:0!important}',
/* titulos de secao: um so estilo */
'html[data-wm-emb] [data-wm-blo] :is(.re-q,.form-formlabel){font:600 16px/1.35 Montserrat,system-ui,sans-serif!important;color:var(--e-tx)!important;margin:24px 0 10px!important;padding:0!important;border:0!important;text-transform:none!important;letter-spacing:0!important;height:auto!important}',
'html[data-wm-emb] [data-wm-blo] .form-formlabel{margin-top:30px!important;padding-top:22px!important;border-top:1px solid var(--e-ln)!important}',
'html[data-wm-emb] [data-wm-blo] :is(.re-q,.form-formlabel) small{font:400 13px/1.3 Lato,system-ui,sans-serif!important;color:var(--e-mu)!important;margin-left:6px!important;text-transform:none!important}',
/* rotulos dos campos */
'html[data-wm-emb] [data-wm-blo] .form-fieldlabel{font:600 14px/1.35 Lato,system-ui,sans-serif!important;color:var(--e-sc)!important;text-transform:none!important;letter-spacing:0!important;margin:14px 0 6px!important;padding:0!important}',
/* campos: mesma margem esquerda dos rotulos, largura toda */
'html[data-wm-emb] [data-wm-blo] .form-txt-input{margin:0 0 4px!important;width:100%!important;max-width:none!important;box-sizing:border-box!important;font:400 16px/1.45 Lato,system-ui,sans-serif!important;color:var(--e-tx)!important;background:var(--e-in)!important;border:1px solid var(--e-inl)!important;border-radius:8px!important;padding:10px 12px!important;height:auto!important;min-height:44px!important;box-shadow:none!important}',
'html[data-wm-emb] [data-wm-blo] textarea.form-txt-input{min-height:110px!important;resize:vertical}',
'html[data-wm-emb] [data-wm-blo] .form-txt-input::placeholder{color:var(--e-mu)!important;opacity:1}',
'html[data-wm-emb] [data-wm-blo] .form-txt-input:focus{border-color:var(--e-v)!important;outline:2px solid color-mix(in srgb,var(--e-v) 25%,transparent)!important;outline-offset:0}',
/* chips */
'html[data-wm-emb] [data-wm-blo] .re-chips{gap:8px!important;margin:0 0 6px!important}',
'html[data-wm-emb] [data-wm-blo] .re-chips label{min-height:38px!important;padding:0 14px!important;border:1px solid var(--e-inl)!important;border-radius:999px!important;font:400 14px/1.2 Lato,system-ui,sans-serif!important;color:var(--e-tx)!important;background:transparent!important;margin:0!important}',
'html[data-wm-emb] [data-wm-blo] .re-chips label span{color:inherit!important}',
'html[data-wm-emb] [data-wm-blo] .re-chips label:hover{background:var(--e-v)!important;border-color:var(--e-v)!important;color:#fff!important}',
'html[data-wm-emb] [data-wm-blo] .re-chips label:has(input:checked){background:var(--e-v)!important;border-color:var(--e-v)!important;color:#fff!important}',
'html[data-wm-emb] [data-wm-blo] .re-chips label:has(input:focus-visible){outline:2px solid var(--e-tx);outline-offset:2px}',
'html[data-wm-emb] [data-wm-blo] .re-aviso{font:400 13px/1.4 Lato,system-ui,sans-serif!important;color:var(--e-v)!important;margin:6px 0 0!important}',
/* celular, aplicativos, avisos */
'html[data-wm-emb] [data-wm-blo] :is(.form-checkboxgroupdiv,.form-checkboxdiv,.fx-hint,.form-recaptcha,.fx-note){margin-left:0!important;margin-right:0!important}',
'html[data-wm-emb] [data-wm-blo] .form-checkboxgroupdiv{margin-top:6px!important;margin-bottom:4px!important}',
'html[data-wm-emb] [data-wm-blo] .form-checkboxdiv{font:400 14px Lato,system-ui,sans-serif!important;color:var(--e-tx)!important;padding:0!important}',
'html[data-wm-emb] [data-wm-blo] .form-checkboxtxt{font:400 14px Lato,system-ui,sans-serif!important;color:var(--e-tx)!important;margin:0!important}',
'html[data-wm-emb] [data-wm-blo] .w-checkbox-input{accent-color:var(--e-v);margin:0!important}',
'html[data-wm-emb] [data-wm-blo] .fx-hint{font:400 13px/1.5 Lato,system-ui,sans-serif!important;color:var(--e-mu)!important;margin:6px 0 0!important}',
'html[data-wm-emb] [data-wm-blo] .form-recaptcha{margin:22px 0 0!important;align-self:flex-start!important}',
/* botao enviar */
'html[data-wm-emb] [data-wm-blo] input[type=submit]{align-self:flex-start!important;margin:22px 0 0!important;width:auto!important;min-height:46px!important;padding:0 26px!important;border:0!important;border-radius:8px!important;background:var(--e-v)!important;color:#fff!important;font:600 15px/46px Montserrat,system-ui,sans-serif!important;cursor:pointer;user-select:none;-webkit-user-select:none;transition:background-color .15s,box-shadow .15s,transform .15s}',
'html[data-wm-emb] [data-wm-blo] input[type=submit]:hover{background:var(--e-vh)!important;box-shadow:0 6px 16px rgba(0,0,0,.22)!important;transform:translateY(-1px)}',
'html[data-wm-emb] [data-wm-blo] input[type=submit]:focus-visible{outline:2px solid var(--e-tx)!important;outline-offset:2px}',
'html[data-wm-emb] [data-wm-blo] .fx-note{font:400 13px/1.5 Lato,system-ui,sans-serif!important;color:var(--e-mu)!important;text-align:left!important;margin:14px 0 0!important}',
/* mensagens depois do envio */
'html[data-wm-emb] [data-wm-blo] .w-form-done{background:var(--e-chk)!important;border:1px solid var(--e-ln)!important;border-radius:10px!important;height:auto!important;min-height:0!important;margin:0!important;padding:28px!important}',
'html[data-wm-emb] [data-wm-blo] .w-form-done *{color:var(--e-tx)!important}',
'html[data-wm-emb] [data-wm-blo] .w-form-fail{border-radius:8px!important;margin:16px 0 0!important}',
/* 1.1.5: abas com contagem e filtros selecionados (nos dois temas) */
'.dsa-tab.dsa-tab,.rdh-tab.rdh-tab{padding:12px .45em 12px!important;border-radius:4px 4px 0 0!important;transition:background-color .15s,color .15s}',
':is(.dsa-tab,.rdh-tab) sup{margin-left:.2em!important;margin-right:0!important}',
'.dsa-tab.dsa-tab[aria-selected="true"],.rdh-tab.rdh-tab[aria-selected="true"]{background-color:#a3180f!important;color:#fff!important;border-bottom-color:#a3180f!important}',
':is(.dsa-tab,.rdh-tab)[aria-selected="true"] *{color:#fff!important}',
'.ndc-meses.ndc-meses button[aria-pressed="true"]{background-color:#a3180f!important;border-color:#a3180f!important;color:#fff!important;opacity:1!important}',
'#paises .gp-chip.gp-chip[aria-pressed="true"]{background-color:#a3180f!important;border-color:#a3180f!important;color:#fff!important}',
/* 1.1.6 (teste): faixas de titulo, capa do mapa na home e paineis do Mapa da aventura no claro */
P+' .pg-avex-section:not([data-tcfoto]){background-color:var(--tc-alt)!important;border-bottom:1px solid var(--tc-ln)}',
P+' .pg-avex-section:not([data-tcfoto]) :is(h1,h2,h3,.pg-avex-head-title){color:var(--tc-tx)!important}',
P+' .pg-avex-section:not([data-tcfoto]) p{color:var(--tc-sc)!important}',
P+' [data-tccapa]{background-color:var(--tc-alt)!important}',
P+' :is(.wascapa-chapeu,.wascapa-h,.wascapa-sub){color:var(--tc-tx)!important}',
P+' .wascapa-txt{color:var(--tc-sc)!important}',
P+' .wasmapa .col-esq{box-shadow:1px 0 0 var(--tc-ln)}',
P+' .wasmapa :is(.btn.sec,.was-zb,.wt-chave,.sair,.abrir-gaveta,.card){box-shadow:0 1px 4px rgba(20,22,26,.18),0 0 0 1px var(--tc-ln)}',
':is(.dsa-tab,.rdh-tab) sup{margin-right:.15em!important}',
/* 1.1.8 (teste): Mapa da aventura no claro, so paineis e controles (a imagem do mapa e os marcadores nao mudam) */
/* 1.1.11: legenda da gaveta do mapa no claro (simbolos brancos apagados no fundo branco) */
'html[data-tema="claro"] #painel .ponto.cume{background-color:#5f6873!important}',
'html[data-tema="claro"] #painel .ponto.av-P{background-color:#4f86b8!important}',
'html[data-tema="claro"] #painel .ponto.av-U{background-image:linear-gradient(90deg,#1a1d21 0,#1a1d21 3px,#ff3b3b 3px)!important}',
'html[data-tema="claro"] #painel .ponto.av-V{background-image:linear-gradient(90deg,#1a1d21 0,#1a1d21 3px,transparent 3px),linear-gradient(#7b8cff,#7b8cff)!important}',
'html[data-tema="claro"] #painel .ponto.merg{border-color:#1a1d21!important}',
'html[data-tema="claro"] #painel .ponto:not([class*=" "]){color:#2a6f97!important}',
'html[data-tema="claro"] .wasmapa{--mc-bg:#fff;--mc-tx:#1a1d21;--mc-sc:#4a5361;--mc-ln:#d9d4ca}',
'html[data-tema="claro"] .wasmapa :is(.col-esq,.abas){background-color:var(--mc-bg)!important;color:var(--mc-tx)!important;border-color:var(--mc-ln)!important}',
'html[data-tema="claro"] .wasmapa .col-esq{box-shadow:1px 0 0 var(--mc-ln)}',
'html[data-tema="claro"] .wasmapa .col-esq :is(label,p,h2,h3,h4,summary,li,a,button:not(.wt-seg),.nome,div){color:var(--mc-tx)}',
'html[data-tema="claro"] .wasmapa .col-esq :is(small,.num,.cont,.qtd,.titulo,.rot,legend){color:var(--mc-sc)}',
'html[data-tema="claro"] .wasmapa :is(input,select,textarea){background-color:#fff!important;color:var(--mc-tx)!important;border:1px solid #cfc9bd!important}',
'html[data-tema="claro"] .wasmapa :is(input,textarea)::placeholder{color:#5f6873!important}',
'html[data-tema="claro"] .wasmapa :is(.btn.sec,.was-zb,.wt-chave,.sair,.abrir-gaveta,.was-tut-ajuda){background-color:rgba(255,255,255,.96)!important;color:var(--mc-tx)!important;box-shadow:0 1px 4px rgba(20,22,26,.2),0 0 0 1px var(--mc-ln)!important}',
'html[data-tema="claro"] .wasmapa :is(.btn.sec,.sair,.abrir-gaveta,.was-tut-ajuda) :is(span:not(.ic),svg){color:var(--mc-tx)}',
'html[data-tema="claro"] .wasmapa .zb-trilho{background-color:var(--mc-ln)!important}',
'html[data-tema="claro"] .wasmapa .wt-seg:not(.on):not([aria-pressed="true"]):not([aria-selected="true"]){color:var(--mc-tx)!important;background-color:transparent!important}',
'html[data-tema="claro"] .wasmapa .card{background-color:var(--mc-bg)!important;color:var(--mc-tx)!important;box-shadow:0 0 0 1px var(--mc-ln)!important}',
'html[data-tema="claro"] .wasmapa .card *:not(img):not(svg):not(svg *){color:inherit}',
'html[data-tema="claro"] .was-tut .cx{background-color:#fff!important;color:var(--tc-tx,#1a1d21)!important;box-shadow:0 18px 50px rgba(20,22,26,.3),0 0 0 1px #d9d4ca!important}',
'html[data-tema="claro"] .was-tut .cx :is(h2,h3,p,label,span:not(.ic)){color:#1a1d21}',
'html[data-tema="claro"] .was-tut .cx p{color:#4a5361}',
/* 1.1.9: Linha do tempo da aventura no claro (so CSS; o script 1.8.9 nao muda) */
'html[data-tema="claro"] #linha-do-tempo .wlt-wrap{color:var(--lt-tx)!important}',
'html[data-tema="claro"] #linha-do-tempo :is(.wlt-h2,.wlt-ft,.wlt-fx,.wlt-era,.wlt-cin,.wlt-ficha){color:var(--lt-tx)!important}',
'html[data-tema="claro"] #linha-do-tempo :is(.wlt-btn,.wlt-ajuda,.wlt-ctl button,.wlt-chip){color:var(--lt-tx)!important;border-color:#cfc9bd!important;background-color:#fff!important}',
'html[data-tema="claro"] #linha-do-tempo :is(.wlt-btn,.wlt-ajuda,.wlt-ctl button,.wlt-chip):is(:hover,:focus-visible){background-color:var(--lt-v)!important;border-color:var(--lt-v)!important;color:#fff!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-btn:is([aria-pressed="true"],[aria-selected="true"],.on,.ativo,.sel){background-color:var(--lt-v)!important;border-color:var(--lt-v)!important;color:#fff!important}',
'html[data-tema="claro"] #linha-do-tempo.wlt{background-color:var(--lt-alt)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-lb b{filter:brightness(.72) saturate(1.3)}',
'html[data-tema="claro"] #linha-do-tempo .wlt-chip[aria-pressed="false"]{opacity:.55}',
'html[data-tema="claro"] #linha-do-tempo .wlt-chip:is(:hover,:focus-visible){opacity:1}',
'html[data-tema="claro"] #linha-do-tempo .wlt-irmapa{background-color:rgba(163,24,15,.08)!important;color:#7f120b!important;border-color:var(--lt-v)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-irmapa:is(:hover,:focus-visible){background-color:var(--lt-v)!important;color:#fff!important}',
'html[data-tema="claro"] #linha-do-tempo :is(.wlt-corpo,.wlt-barra,.wlt-cpe){border-color:var(--lt-ln)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-regua{background-color:var(--lt-alt)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-palco{background-color:#fff!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-faixa{background-color:var(--lt-bg)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-tk{background-color:var(--lt-ln)!important}',
'html[data-tema="claro"] #linha-do-tempo :is(.wlt-tkl,.wlt-band,.wlt-barra,.wlt-i1,.wlt-i2,.wlt-ctl,.wlt-fcr,.wlt-fk,.wlt-dica){color:var(--lt-mu)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-eixo{background-color:#cfc9bd!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-lb{background-color:#fff!important;color:var(--lt-tx)!important;box-shadow:0 0 0 1px var(--lt-ln)}',
'html[data-tema="claro"] #linha-do-tempo .wlt-lb span{color:var(--lt-tx)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-cl{background-color:#fff!important;color:var(--lt-sc)!important;border-color:#cfc9bd!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-pt.neg{background-color:#fff!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-bar{color:var(--lt-tx)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-card{background-color:#fff!important;color:var(--lt-tx)!important;box-shadow:0 0 0 1px var(--lt-ln)}',
'html[data-tema="claro"] #linha-do-tempo .wlt-ff{background-color:var(--lt-alt)!important}',
'html[data-tema="claro"] #linha-do-tempo :is(.wlt-fd,.wlt-fl,.wlt-fl li){color:var(--lt-sc)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-cpe{background-color:var(--lt-bg)!important;color:var(--lt-tx)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-card a:not([class]){color:var(--lt-v)!important}',
'html[data-tema="claro"] #linha-do-tempo{--lt-tx:#1a1d21;--lt-sc:#4a5361;--lt-mu:#5f6873;--lt-ln:#d9d4ca;--lt-alt:#efece5;--lt-bg:#f7f5f0;--lt-v:#a3180f}',
'/* 1.1.12: Linha do tempo no claro, redesenho */',
'html[data-tema="claro"] #linha-do-tempo{--lt-st:#e6e2d8}',
'html[data-tema="claro"] #linha-do-tempo .wlt-palco{background-color:var(--lt-st)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-faixa{background-color:var(--lt-st)!important;border-left-color:#d3cdc0!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-faixa[style*="#0d1218"]{background-color:#e0dbd0!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-faixa span{color:#4a5361!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-regua{background-color:#d9d4ca!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-era{background-color:#e0dbd0!important;border-right-color:#c9c2b4!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-era:nth-child(even){background-color:#d3cdc0!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-eixo{background-color:#b3ac9e!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-tk{background-color:#d3cdc0!important}',
'html[data-tema="claro"] #linha-do-tempo :is(.wlt-tkl,.wlt-band){color:#4a5361!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-pt{box-shadow:0 0 0 2px var(--lt-st)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-pt.neg{background-color:var(--lt-st)!important;box-shadow:inset 0 0 0 2px var(--c),0 0 0 2px var(--lt-st)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-cl{background-color:#fff!important;color:#1a1d21!important;border-color:#b3ac9e!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-cl:hover{border-color:#a3180f!important;color:#a3180f!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-lb b{filter:none!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-lb:is(:hover,:focus-visible){box-shadow:0 0 0 1px #b3ac9e,0 2px 6px rgba(26,29,33,.12)!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-lb.sel{background-color:#fbeceb!important;box-shadow:0 0 0 1px #a3180f!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-bar{background:color-mix(in srgb,var(--c) 22%,#fff)!important;color:#1a1d21!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-bar:is(:hover,:focus-visible){background:color-mix(in srgb,var(--c) 40%,#fff)!important;color:#1a1d21!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-bar.sel{background:#a3180f!important;color:#fff!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-ld{opacity:.6!important}',
'html[data-tema="claro"] #linha-do-tempo .wlt-barra b{color:#1a1d21!important}',
'html[data-tema="claro"] #linha-do-tempo :is(.wlt-i1,.wlt-i2){color:#4a5361!important}',
'html[data-tema="claro"] #linha-do-tempo [style*="--c:#b39ddb"]{--c:#6b4fb3!important}',
'html[data-tema="claro"] #linha-do-tempo [style*="--c:#dff2ff"]{--c:#3a7ca5!important}',
'html[data-tema="claro"] #linha-do-tempo [style*="--c:#4fb3f0"]{--c:#1667b8!important}',
'html[data-tema="claro"] #linha-do-tempo [style*="--c:#e0a96d"]{--c:#a3561a!important}',
'html[data-tema="claro"] #linha-do-tempo [style*="--c:#ff8fb1"]{--c:#c2185b!important}',
'html[data-tema="claro"] #linha-do-tempo [style*="--c:#ffcf6b"]{--c:#946200!important}',
'html[data-tema="claro"] #linha-do-tempo [style*="--c:#7cc68a"]{--c:#2c7d3a!important}',
'html[data-tema="claro"] #linha-do-tempo [style*="--c:#5fd3c6"]{--c:#0b7f74!important}',
'html[data-tema="claro"] #linha-do-tempo [style*="--c:#a0a7b4"]{--c:#5f6873!important}',
'/* 1.1.12: botao sol/lua com borda vermelha (2 temas) */',
'.wn-bar .wn-tema,.was-tema-solto{box-sizing:border-box;width:44px;height:44px;border:1.5px solid #b90000!important;border-radius:5px!important;transition:background-color .15s,color .15s}',
'.wn-bar .wn-tema:is(:hover,:focus-visible),.was-tema-solto:is(:hover,:focus-visible){background-color:#b90000!important;color:#fff!important}',
'.wn-bar .wn-tema:is(:hover,:focus-visible) svg,.was-tema-solto:is(:hover,:focus-visible) svg{color:#fff!important;stroke:currentColor}',
'@media (max-width:991px){.wn-bar .wn-tema{width:40px;height:40px}}',
'.wn-bar .wn-tema{flex:none;margin-right:6px}',
'.wn-bar .wn-tema[data-modo="claro"] svg,.was-tema-solto[data-modo="claro"] svg{stroke:#fff!important;color:#fff!important}',
'.wn-bar .wn-tema[data-modo="escuro"] svg,.was-tema-solto[data-modo="escuro"] svg{stroke:#7486ad!important;color:#7486ad!important}',
'.wn-bar .wn-tema[data-modo="auto"],.was-tema-solto[data-modo="auto"]{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:1px;padding:0!important}',
'.wn-bar .wn-tema[data-modo="auto"] svg,.was-tema-solto[data-modo="auto"] svg{width:20px!important;height:20px!important;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}',
'.wn-tema[data-modo="auto"] .tc-sol,.was-tema-solto[data-modo="auto"] .tc-sol{stroke:#fff!important}',
'.wn-tema[data-modo="auto"] .tc-lua,.was-tema-solto[data-modo="auto"] .tc-lua{stroke:#7486ad!important}',
'.tc-auto{display:block;font:700 8px/1 Lato,Arial,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#fff!important}',
'.wn-bar .wn-tema:is(:hover,:focus-visible) :is(svg,.tc-sol,.tc-lua),.was-tema-solto:is(:hover,:focus-visible) :is(svg,.tc-sol,.tc-lua){stroke:#fff!important;color:#fff!important}'
]).join('\n');
window.WAS_TEMA_CSS=CSS;
var st=D.createElement('style');st.id='was-tema-css';st.textContent=CSS;(D.head||H).appendChild(st);

/* ---------- 3. botao sol/lua ---------- */
var TX={pt:['Tema claro','Tema escuro','Usar tema claro','Usar tema escuro'],
 en:['Light theme','Dark theme','Switch to light theme','Switch to dark theme'],
 es:['Tema claro','Tema oscuro','Usar tema claro','Usar tema oscuro'],
 fr:['Thème clair','Thème sombre','Passer au thème clair','Passer au thème sombre']}[LG];
var EMBREVE={pt:'Tema claro chega em breve nesta página',en:'Light theme coming soon to this page',es:'El tema claro llegará pronto a esta página',fr:'Le thème clair arrive bientôt sur cette page'}[LG];
var avisoEl=null,avisoT=0;
function aviso(){if(!avisoEl){avisoEl=D.createElement('div');avisoEl.className='was-tema-aviso';avisoEl.setAttribute('role','status');avisoEl.setAttribute('aria-live','polite');D.body.appendChild(avisoEl)}
 avisoEl.textContent=EMBREVE;void avisoEl.offsetWidth;avisoEl.classList.add('on');clearTimeout(avisoT);avisoT=setTimeout(function(){avisoEl.classList.remove('on')},3000)}
var TM={pt:{claro:'Tema claro (clique para trocar)',escuro:'Tema escuro (clique para trocar)',auto:'Tema automático, segue o sistema (clique para trocar)'},en:{claro:'Light theme (click to change)',escuro:'Dark theme (click to change)',auto:'Automatic theme, follows your system (click to change)'},es:{claro:'Tema claro (haz clic para cambiar)',escuro:'Tema oscuro (haz clic para cambiar)',auto:'Tema automático, sigue el sistema (haz clic para cambiar)'},fr:{claro:'Thème clair (cliquer pour changer)',escuro:'Thème sombre (cliquer pour changer)',auto:'Thème automatique, suit le système (cliquer pour changer)'}}[LG]||{};
var AUTO='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><g class="tc-sol"><circle cx="8" cy="8" r="3"/><path d="M8 1.8v1.4M8 12.8v1.4M1.8 8h1.4M12.8 8h1.4M3.6 3.6l1 1M11.4 11.4l1 1M3.6 12.4l1-1M11.4 4.6l1-1"/></g><path class="tc-lua" d="M21.5 17.2A5.6 5.6 0 0 1 14.4 10a5.6 5.6 0 1 0 7.1 7.2z"/></svg><span class="tc-auto">Auto</span>';
var SOL='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg>';
var LUA='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7z"/></svg>';
var btn=null;
function rotular(){if(!btn)return;var m=modo();btn.innerHTML=m==='auto'?AUTO:(m==='claro'?SOL:LUA);btn.setAttribute('data-modo',m);btn.setAttribute('aria-label',TM[m]);btn.title=TM[m];btn.removeAttribute('aria-pressed')}
function trocar(){var ord=TEMSIS?['claro','escuro','auto']:['claro','escuro'],m=ord[(ord.indexOf(modo())+1)%ord.length];
 try{localStorage.setItem(K,m)}catch(e){}var t=preferido();
 H.classList.add('tema-anim');aplicar(t);rotular();
 setTimeout(function(){H.classList.remove('tema-anim')},400);
 /* fora da fase 1 a pagina continua escura: so guarda a escolha e avisa */
 if(t==='claro'&&!H.hasAttribute('data-tema-pag'))aviso()}
function criar(cls){var b=D.createElement('button');b.type='button';b.className=cls;b.addEventListener('click',trocar);btn=b;rotular();return b}
/* 1.1.4 (Alberto 13h58): o botao e o PRIMEIRO item da barra, a esquerda: no computador antes de "Destinos e mapas";
   no tablet/celular logo depois do menu (hamburguer). Antes ficava a direita, depois da lupa. */
function noCabecalho(){var n=D.querySelector('.wn-bar .wn-g .wn-n'),a=D.querySelector('.wn-bar a.wn-ic[href*="search"]');if(!n&&!a)return false;
 if(!D.querySelector('.wn-tema')){var b=criar('wn-ic wn-tema');if(n)n.parentNode.insertBefore(b,n.nextSibling);else a.parentNode.insertBefore(b,a.nextSibling)}return true}
function temConteudo(){return !!D.querySelector('.dw-section,.ds-sec-alt,.dw-wrap,#gp-list')}
function montar(){
 /* 1.1.6: marca faixas de titulo com foto de fundo (ficam como estao) e o fundo da capa do mapa na home */
 try{[].forEach.call(D.querySelectorAll('.pg-avex-section'),function(h){var bi=getComputedStyle(h).backgroundImage||'';if(bi.indexOf('url(')>=0)h.setAttribute('data-tcfoto','1')});
  var t=D.querySelector('.wascapa-titulo');if(t){for(var p=t.parentElement;p&&p!==D.body;p=p.parentElement){var c=rgba(getComputedStyle(p).backgroundColor);if(c&&c[3]>=0.85){p.setAttribute('data-tccapa','1');break}}}}catch(x){}
 /* 1.0.1: o botao aparece em todas as paginas; o tema claro so vale onde ha conteudo da fase 1 */
 /* 1.1.0: data-tema-pag fica em todas as paginas da fase 2 */
 autoClaro();
 if(noCabecalho())return;
 var mo=new MutationObserver(function(){if(noCabecalho())mo.disconnect()});
 mo.observe(D.body,{childList:true,subtree:true});
 setTimeout(function(){mo.disconnect();if(!btn){var b=criar('was-tema-solto');D.body.appendChild(b)}},5000)}
if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',montar);else montar();

/* segue o sistema enquanto a pessoa nao escolheu; sincroniza abas */
if(mq){var f=function(){if(modo()==='auto'){aplicar(preferido());rotular()}};if(mq.addEventListener)mq.addEventListener('change',f);else if(mq.addListener)mq.addListener(f)}
window.addEventListener('storage',function(e){if(e.key===K){aplicar(preferido());rotular()}});
window.WAS_TEMA={versao:'1.1.28',trocar:trocar,css:CSS};
})();

/* 1.1.13 (13/12/2026): carrega no site todo o conserto dos cards (fotos /v1/leves/ com volta ao original e creditos em faixa). O script tem trava contra carga dupla. */
(function(){try{if(window.__wasCardsLoader)return;window.__wasCardsLoader=1;var s=document.createElement('script');s.src='https://was-mapa-dados.albertoandrich.workers.dev/v1/cards/cards-1.0.1.js';s.async=true;(document.head||document.documentElement).appendChild(s)}catch(e){}})();

/* 1.1.14 (13/12/2026): menu de compartilhar claro no tema claro; tamanho fixo de 18px para os icones de compartilhar (trava contra icone gigante). */
(function(){try{if(document.getElementById('was-tema-114'))return;var st=document.createElement('style');st.id='was-tema-114';st.textContent='html[data-tema="claro"]:not(#tc_a):not(#tc_b) .wl-m.wl-m{background:#fff!important;border:1px solid #d9d4ca!important;box-shadow:0 10px 28px rgba(26,29,33,.16)!important}html[data-tema="claro"]:not(#tc_a):not(#tc_b) .wl-m.wl-m a,html[data-tema="claro"]:not(#tc_a):not(#tc_b) .wl-m.wl-m button{color:#1a1d21!important;background:transparent!important}html[data-tema="claro"]:not(#tc_a):not(#tc_b) .wl-m.wl-m a:hover,html[data-tema="claro"]:not(#tc_a):not(#tc_b) .wl-m.wl-m a:focus-visible,html[data-tema="claro"]:not(#tc_a):not(#tc_b) .wl-m.wl-m button:hover,html[data-tema="claro"]:not(#tc_a):not(#tc_b) .wl-m.wl-m button:focus-visible{background:#a3180f!important;color:#fff!important}.wl-shb svg,.wl-m svg{width:18px;height:18px;flex:0 0 18px;max-width:18px}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();

/* 1.1.15 (13/12/2026, Alberto 15h41): faixa preta sob o mapa da home (claro) + secoes alternadas no claro. */
(function(){try{if(window.__wasTema115)return;window.__wasTema115=1;var D=document,A='#f7f5f0',B='#e9e4d8';
var st=D.createElement('style');st.id='was-tema-115';st.textContent='html[data-tema="claro"]:not(#tc_a):not(#tc_b) .wascapa-link.wascapa-link{background-color:transparent!important}html[data-tema="claro"]:not(#tc_a):not(#tc_b) [data-tcalt="a"][data-tcalt]{background-color:'+A+'!important}html[data-tema="claro"]:not(#tc_a):not(#tc_b) [data-tcalt="b"][data-tcalt]{background-color:'+B+'!important}';(D.head||D.documentElement).appendChild(st);
function rgb(c){var m=String(c).match(/\d+(\.\d+)?/g);return m?m.map(Number):null}
function claro(c){var v=rgb(c);if(!v)return false;if(v.length>3&&v[3]<0.5)return 'transp';return (v[0]+v[1]+v[2])/3>215}
function home(){var L=[D.getElementById('mapa-da-aventura')].concat([].slice.call(D.querySelectorAll('#materias-home > *')),[D.getElementById('linha-do-tempo')]).filter(function(e){return e&&e.getBoundingClientRect().height>60});if(L.length<3)return false;for(var i=0;i<L.length;i++)L[i].setAttribute('data-tcalt',i%2?'b':'a');return true}
function geral(){var W=innerWidth,els=D.querySelectorAll('section,[class*="section"],[class*="faixa"],[class*="secao"]'),grupos=new Map();for(var i=0;i<els.length;i++){var e=els[i];if(e.closest('header,footer,nav,.w-nav,#linha-do-tempo,.wlt-wrap'))continue;var r=e.getBoundingClientRect();if(r.height<150||r.width<Math.min(W*0.9,900))continue;var p=e.parentElement;if(!p)continue;if(!grupos.has(p))grupos.set(p,[]);grupos.get(p).push(e)}
grupos.forEach(function(L){if(L.length<2)return;var k=0;for(var j=0;j<L.length;j++){var e=L[j];var c=claro(getComputedStyle(e).backgroundColor);if(e.getAttribute('data-tcalt-auto')==='1')c=true;if(!c){k=0;continue}e.setAttribute('data-tcalt',k%2?'b':'a');e.setAttribute('data-tcalt-auto','1');k++}})}
function rodar(){if(D.documentElement.getAttribute('data-tema')!=='claro')return;try{if(!home())geral()}catch(e){}}
if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',rodar);else rodar();addEventListener('load',function(){rodar();setTimeout(rodar,2500);setTimeout(rodar,6500)});
new MutationObserver(function(){setTimeout(rodar,50)}).observe(D.documentElement,{attributes:true,attributeFilter:['data-tema']});
}catch(e){}})();



/* 1.1.17 (13/12/2026): grade de 4 cards sem orfao + sol/lua sem vermelho preso no toque. */
(function(){try{if(document.getElementById('was-tema-117'))return
var st=document.createElement('style')
st.id='was-tema-117'
st.textContent='@media (min-width:1200px){.dw-cards:not(.was-ca-ex):has(>:nth-child(4):last-child){grid-template-columns:repeat(4,minmax(0,1fr))!important}}'
+'@media (min-width:600px) and (max-width:1199px){.dw-cards:not(.was-ca-ex):has(>:nth-child(4):last-child){grid-template-columns:repeat(2,minmax(0,1fr))!important}}'
+'@media (hover:none){.wn-bar .wn-tema:hover:not(:focus-visible),.was-tema-solto:hover:not(:focus-visible){background-color:transparent!important;color:#fff!important}.wn-bar .wn-tema:hover:not(:focus-visible) svg,.was-tema-solto:hover:not(:focus-visible) svg{color:#fff!important}}'
;(document.head||document.documentElement).appendChild(st)}catch(e){}})();

;(function(){try{var st=document.createElement('style');st.id='was-tema-118';st.textContent='html[data-tema="claro"] .pg-avex-section{box-shadow:0 0 0 100vmax #efece5!important}html[data-tema="claro"] .dw-section:not([data-tcalt]),html[data-tema="claro"] .dw-section[data-tcalt="a"],html[data-tema="claro"] .dw-alt[data-tcalt="a"]{background-color:#f7f5f0!important;box-shadow:0 0 0 100vmax #f7f5f0!important}html[data-tema="claro"] .dw-alt:not([data-tcalt]),html[data-tema="claro"] .dw-section[data-tcalt="b"],html[data-tema="claro"] .dw-alt[data-tcalt="b"]{background-color:#e9e4d8!important;box-shadow:0 0 0 100vmax #e9e4d8!important}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-119-mm';st.textContent='html .wmm{--wf:clamp(200px,21.5%,254px)}html .wmm:not(.estreito){aspect-ratio:2/1;max-height:61.5vh;min-height:225px}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-120-foco';st.textContent='img[src*="6b07573e96e59e3473c39d89"]{object-position:50% 14%!important}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-121-clip';st.textContent='html[data-tema="claro"] .dw-section,html[data-tema="claro"] .dw-alt,html[data-tema="claro"] .pg-avex-section{clip-path:inset(0 -100vmax)!important}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-122-btn';st.textContent='html:not(#w1):not(#w2):not(#w3) :is(.dw-btn,.rdh-btn,.rx-btn,.pgh-btn,.dah-btn,.wn-bmap,.w-button,.tc-btnr):is(:hover,:focus-visible){transform:none!important;box-shadow:none!important}html:not(#w1):not(#w2):not(#w3) :is(.dw-btn,.tc-btnr):is(:hover,:focus-visible){filter:brightness(1.18)!important}html[data-tema="claro"]:not(#w1):not(#w2):not(#w3) .tc-btnr.tc-btnr:is(:hover,:focus-visible){background-color:#a3180f!important;border-color:#a3180f!important}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-123-rotas';st.textContent='html[data-tema="claro"] .wlt-bar{filter:saturate(2.2) brightness(.8)!important;box-shadow:inset 0 0 0 1px rgba(26,29,33,.22)!important}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-124-palco';st.textContent='html[data-tema="claro"]:not(#w1):not(#w2):not(#w3) .wlt-palco.wlt-palco{background-color:#faf8f4!important;box-shadow:inset 0 0 0 1px #d9d4ca!important}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-125-regua';st.textContent='.wlt-regua.wlt-regua{height:24px!important}.wlt-regua .wlt-era.wlt-era{font:600 11px/24px Montserrat,sans-serif!important;letter-spacing:.04em;padding:0 8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#e6e6e6;border-right:2px solid #0a0e13!important}html[data-tema="claro"] .wlt-regua .wlt-era.wlt-era{color:#1a1d21!important;border-right:2px solid #b5ad9c!important}.wlt-regua .wlt-jan.wlt-jan{background:rgba(185,0,0,.12)!important;box-shadow:inset 0 0 0 2px #b90000!important}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-126-legenda';st.textContent="html[data-tema=\"claro\"] figure:not(.wmm-cheia)>.wmm-key,html[data-tema=\"claro\"] figure:not(.wmm-cheia)>.wmm-key span{color:#3a424d!important}html[data-tema=\"claro\"] figure:not(.wmm-cheia)>.wmm-key i.sq{box-shadow:0 0 0 1px #8a8f96}";(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-127-sortear';st.textContent='.dsa-more span{font-size:28px!important;line-height:1!important;vertical-align:middle!important;margin-left:6px!important;display:inline-block}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-127-idiomas';st.textContent='.was-idi-c{border-bottom:0!important;text-decoration:none!important;cursor:help}html[data-tema="claro"] .was-idi-c{background-color:#fff!important;box-shadow:inset 0 0 0 1px #b9b2a4!important;color:#1a1d21!important}html[data-tema="claro"] .was-idi-c.o{background-color:#e3dccd!important;box-shadow:inset 0 0 0 1px #8f8676!important}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-129-abas';/* 17/12 (Alberto 18h24): no claro, abas nao selecionadas do Radar e dos Destinos da capa com a mesma cor; o passo automatico pintava cada aba conforme a cor que ela tinha ao ser lida (a selecionada no carregamento ficava escura e sublinhada) */
var P='html[data-tema="claro"]:not(#tc_a):not(#tc_b):not(#tc_c) ';
st.textContent=P+':is(.rdh-tab,.dsa-tab):is(.rdh-tab,.dsa-tab):not([aria-selected="true"]){color:#4a5361!important;border-bottom-color:transparent!important;background-color:transparent!important}'+P+':is(.rdh-tab,.dsa-tab):is(.rdh-tab,.dsa-tab):not([aria-selected="true"]) sup{color:#5f6873!important}'+P+':is(.rdh-tab,.dsa-tab):is(.rdh-tab,.dsa-tab):not([aria-selected="true"]):hover{color:#1a1d21!important}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
;(function(){try{var st=document.createElement('style');st.id='was-tema-130-semaforo';st.textContent="html:not(#w1):not(#w2):not(#w3) .ds-months>:is(.ds-m-hi,.ds-m-mid,.ds-m-lo,.ds-m-no){border-top-width:5px!important;border-top-style:solid!important}html:not(#w1):not(#w2):not(#w3) .ds-months>:is(.ds-m-hi,.ds-m-mid,.ds-m-lo,.ds-m-no)::before{display:block;font-size:16px;line-height:1;font-weight:800;margin:0 0 5px;font-family:Arial,Helvetica,sans-serif}html:not(#w1):not(#w2):not(#w3) :is(.ds-key-hi,.ds-key-mid,.ds-key-lo,.ds-key-no){display:inline-block;box-sizing:border-box;width:22px;height:19px;line-height:15px;vertical-align:-4px;text-align:center;font-size:0!important;border-top:4px solid currentColor;border-radius:2px;margin-right:2px}html:not(#w1):not(#w2):not(#w3) :is(.ds-key-hi,.ds-key-mid,.ds-key-lo,.ds-key-no)::after{font-size:12px;font-weight:800;font-family:Arial,Helvetica,sans-serif}html:not(#w1):not(#w2):not(#w3) .ds-m-hi{background-color:#12301c!important;border-top-color:#3fb950!important;color:#fff!important}html:not(#w1):not(#w2):not(#w3) .ds-m-hi::before{content:\"\\2713\";color:#3fb950}html:not(#w1):not(#w2):not(#w3) .ds-key-hi{color:#3fb950!important;background-color:#12301c!important}html:not(#w1):not(#w2):not(#w3) .ds-key-hi::after{content:\"\\2713\"}html:not(#w1):not(#w2):not(#w3) .ds-m-mid{background-color:#352a0c!important;border-top-color:#e3b341!important;color:#fff!important}html:not(#w1):not(#w2):not(#w3) .ds-m-mid::before{content:\"!\";color:#e3b341}html:not(#w1):not(#w2):not(#w3) .ds-key-mid{color:#e3b341!important;background-color:#352a0c!important}html:not(#w1):not(#w2):not(#w3) .ds-key-mid::after{content:\"!\"}html:not(#w1):not(#w2):not(#w3) .ds-m-lo{background-color:#3a2212!important;border-top-color:#f0883e!important;color:#fff!important}html:not(#w1):not(#w2):not(#w3) .ds-m-lo::before{content:\"\\2212\";color:#f0883e}html:not(#w1):not(#w2):not(#w3) .ds-key-lo{color:#f0883e!important;background-color:#3a2212!important}html:not(#w1):not(#w2):not(#w3) .ds-key-lo::after{content:\"\\2212\"}html:not(#w1):not(#w2):not(#w3) .ds-m-no{background-color:#3b1513!important;border-top-color:#ff6b61!important;color:#fff!important}html:not(#w1):not(#w2):not(#w3) .ds-m-no::before{content:\"\\2715\";color:#ff6b61}html:not(#w1):not(#w2):not(#w3) .ds-key-no{color:#ff6b61!important;background-color:#3b1513!important}html:not(#w1):not(#w2):not(#w3) .ds-key-no::after{content:\"\\2715\"}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-m-hi{background-color:#dcf3e1!important;border-top-color:#156f30!important;color:#1a1d21!important}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-m-hi::before{color:#156f30}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-key-hi{color:#156f30!important;background-color:#dcf3e1!important}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-m-mid{background-color:#fff0b3!important;border-top-color:#8a6100!important;color:#1a1d21!important}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-m-mid::before{color:#8a6100}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-key-mid{color:#8a6100!important;background-color:#fff0b3!important}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-m-lo{background-color:#ffe1cc!important;border-top-color:#a03e00!important;color:#1a1d21!important}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-m-lo::before{color:#a03e00}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-key-lo{color:#a03e00!important;background-color:#ffe1cc!important}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-m-no{background-color:#fde0de!important;border-top-color:#b3261e!important;color:#1a1d21!important}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-m-no::before{color:#b3261e}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4) .ds-key-no{color:#b3261e!important;background-color:#fde0de!important}";(document.head||document.documentElement).appendChild(st)}catch(e){}})();

(function(){try{if(document.getElementById("was-tema-131-404"))return;var st=document.createElement("style");st.id="was-tema-131-404";st.textContent="html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4):not(#w5):not(#w6):not(#w7):not(#w8) .service-pages-head{color:#1a1d21!important}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4):not(#w5):not(#w6):not(#w7):not(#w8) .service-pages---info{color:#1a1d21!important}html[data-tema=\"claro\"]:not(#w1):not(#w2):not(#w3):not(#w4):not(#w5):not(#w6):not(#w7):not(#w8) .service-pages---info a{color:#a3180f!important;text-decoration:underline!important}";(document.head||document.documentElement).appendChild(st);var h=document.documentElement,t;function rel(){var b=document.body;if(!b||!h.classList.contains("was-fundo"))return;var tr=b.style.transition;b.style.transition="none";h.classList.remove("was-fundo");var c=getComputedStyle(b).backgroundColor;h.classList.add("was-fundo");b.style.transition=tr;if(c&&!/rgba\(0, 0, 0, 0\)|transparent/.test(c))h.style.setProperty("--was-fundo-cor",c)}new MutationObserver(function(){clearTimeout(t);t=setTimeout(rel,450)}).observe(h,{attributes:true,attributeFilter:["data-tema"]})}catch(e){}})();
(function(){try{if(document.getElementById("was-tema-132-camada"))return;var st=document.createElement("style");st.id="was-tema-132-camada";st.textContent='html[data-tema="claro"]:not(#w1):not(#w2):not(#w3):not(#w4):not(#w5):not(#w6):not(#w7):not(#w8) #was-fundo-camada{background-color:var(--was-fundo-cor,transparent)!important}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();

/* 1.1.36 (a): contraste do .dw-small no claro */
(function(){try{if(document.getElementById("was-tema-136-small"))return;var st=document.createElement("style");st.id="was-tema-136-small";st.textContent='html[data-tema="claro"]:not(#w1):not(#w2):not(#w3):not(#w4):not(#w5):not(#w6):not(#w7):not(#w8) .dw-small{color:#4f5761!important}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
/* 1.1.36 (b): waslinkazul 1.0.5 */
(function(){var s=document.createElement('style');s.id='was-link-azul';s.textContent='p a:not([class]):not(.wn *):not(nav *):not(footer *),.w-richtext li a:not([class]):not(.wn *),.w-richtext a.dw-link,.ds-lb-cap a.dw-link{color:var(--azul-link-1,#64aaff)!important;text-decoration:underline;text-decoration-color:rgba(100,170,255,.55);text-underline-offset:2px}p a:not([class]):not(.wn *):not(nav *):not(footer *):hover,.w-richtext li a:not([class]):not(.wn *):hover{color:#fff!important;text-decoration-color:#64aaff}';document.head.appendChild(s)})();
(function(){var s=document.createElement('style');s.id='was-foto-vertical';s.textContent='.dw-wrap>figure.dw-fig:not(.rd-abertura) img,.dw-wrap>figure.dw-fig-sm img,.w-richtext>figure.w-richtext-figure-type-image img{max-height:calc(100vh - 94px);max-height:calc(100svh - 94px);object-fit:contain}';document.head.appendChild(s)})();
(function(){var s=document.createElement('style');s.id='was-idi-cursor';s.textContent='abbr.was-idi-c,.was-idi-c{cursor:inherit!important}';document.head.appendChild(s)})();
(function(){var s=document.createElement('style');s.id='wascreditolink';s.textContent='figcaption a,[class$="-cap"] a,[class*="-cap "] a,[class*="cred"] a,[id*="cred"] a,[class*="legenda"] a,[class*="caption"] a,.dw-small a,.ds-lb-cap a{font-size:inherit!important;font-weight:inherit!important;line-height:inherit!important;letter-spacing:inherit!important;font-family:inherit!important;text-transform:inherit!important}p a,li a,.dw-lead a,.w-richtext a,.dw-fact-v a,.dw-tl-t a,.dw-stat-t a{font-size:inherit}';(document.head||document.documentElement).appendChild(s);})();
/* 1.1.36 (b): wascards2e5col 1.1.7 */
(function(){if(!document.getElementById('was-cards-2col')){var x='[id^="exploradores"] .dw-cards:not(.gx-poucos)',c='@media (max-width:767px){'+x+'{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:12px!important;justify-content:stretch!important}}@media (max-width:479px){'+x+' .dw-card{padding:14px;min-width:0}'+x+' .dw-card-img{width:calc(100% + 28px);margin:-14px -14px 10px}'+x+' .dw-card-h{font-size:15px;line-height:1.25em;margin-bottom:6px;overflow-wrap:anywhere}'+x+' .dw-card-p{font-size:13.5px;line-height:1.45em}'+x+' .dw-card-more{font-size:13px;margin-top:8px}}',s=document.createElement('style');s.id='was-cards-2col';s.textContent=c;document.head.appendChild(s)}if(!document.getElementById('was-cards-5col')){var s2=document.createElement('style');s2.id='was-cards-5col';s2.textContent='@media (min-width:992px){[id^="exploradores"] .dw-cards:not(.gx-poucos){grid-template-columns:repeat(auto-fit,calc((100% - 80px)/4))!important;column-gap:20px!important;justify-content:center!important}}@media (min-width:1280px){[id^="exploradores"] .dw-cards:not(.gx-poucos){grid-template-columns:repeat(auto-fit,calc((100% - 80px)/5))!important}}';document.head.appendChild(s2)}if(!document.getElementById('was-livros-centro')){var B='[data-bib-lista] .dw-cards',G='{grid-template-columns:repeat(auto-fit,calc((100% - ',s3=document.createElement('style');s3.id='was-livros-centro';s3.textContent='@media (max-width:767px){'+B+'{grid-template-columns:1fr!important}}@media (min-width:768px){'+B+'{justify-content:center!important}}@media (min-width:768px) and (max-width:991px){'+B+G+'20px)/2))!important}}@media (min-width:992px) and (max-width:1279px){'+B+G+'40px)/3))!important}}@media (min-width:1280px){'+B+G+'60px)/4))!important}}';document.head.appendChild(s3)}var j=document.createElement('script');j.src='https://was-mapa-dados.albertoandrich.workers.dev/v1/livros/livros-1.3.0.js';document.head.appendChild(j);})();
/* 1.1.36 (b): wasrolagemmelhorar 1.0.59 */
(function(){var s=document.createElement('style');s.id='was-rolagem-iphone';s.textContent='@media (max-width:767px){html:not(#was-x),body:not(#was-x){overflow-x:clip}}';document.head.appendChild(s);})();
(function(){['fundo/fundo-1.0.1.js','melhorar/melhorar-1.0.7.js','idioma/manter-posicao-1.0.0.js','ajustes/ajustes-1.0.59.js'].forEach(function(f){var s=document.createElement('script');s.src='https://was-mapa-dados.albertoandrich.workers.dev/v1/'+f;s.defer=true;document.head.appendChild(s)});})();
/* 1.1.36 (b): wasradarabas 1.0.0 e wasinuitcapa 1.0.0 (eram só da home; seletores só existem lá) */
(function(){var s=document.createElement('style');s.id='was-radar-abas';s.textContent='.rdh-tabs{overflow-y:hidden!important;touch-action:pan-x pinch-zoom!important;overscroll-behavior:contain!important}';document.head.appendChild(s);})();
(function(){var s=document.createElement('style');s.id='was-inuit-capa';s.textContent='#capa-inuit .capa-img.capa-unica{object-position:100% 15%!important}#capa-reportagem-sorteada[data-reportagem="inuit"] .capa-img{object-position:60% 40%!important}';document.head.appendChild(s)})();
