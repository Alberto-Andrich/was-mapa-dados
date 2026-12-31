/* globo-tempo-1.8.9.js (31/12/2026) = globo-tempo-1.8.8.js + só o modo geográfico: sem o comutador Geográfico | Cronológico e sem abrir por ?modo=tempo (pedido do Alberto, 19h21; o modo cronológico será muito trabalhado). Desfazer: voltar para globo-tempo-1.8.8.js. */
/* WAS globo-tempo 1.8.8 (27/12/2026) = 1.8.7 + o resgate da expedicao do Tegetthoff no cabo Britvin (72,71 N 52,4 E), no carregamento: parada, linha e fracoes. Dados da rota iguais. Gerador e guia: ferramentas/mapa-tegetthoff-2026-12-27/resgate/. Desfazer: 1.8.7. Base: */
/* WAS globo-tempo 1.8.7 (27/12/2026) = 1.8.6 + a rota do Tegetthoff vira "A descoberta da Terra de Francisco José", 1872–1874, e o cabo Fligely fica a 81°51′ N, no carregamento (4 linguas). Dados iguais. Gerador e guia: ferramentas/mapa-tegetthoff-2026-12-27/mapa/. Desfazer: 1.8.6. Base: */
/* WAS globo-tempo 1.8.6 (26/12/2026) = 1.8.5 + texto da Rota Polar corrigido no carregamento (4 linguas): Beto e Igor navegaram pela Passagem Noroeste ate Arctic Bay. Dados iguais. Desfazer: 1.8.5. Base: */
/* WAS · Globo do Tempo 1.8.5 (23/12/2026, pedido do Alberto)
   1.8.5: ao abrir e ao soltar a régua, o globo gira até o fato daquele ano (antes ficava parado no Atlântico);
          os nomes de oceanos, continentes, países e regiões do mapa geográfico (camadas nom-*) aparecem também no cronológico;
          nomes de países e continentes (camadas wt-pa e wt-ct, arquivo nomes-paises-2.json, 4 línguas), que o mapa geográfico não tem;
          cada rota tem o nome escrito num ponto da linha (camada wt-rn): de longe, só as 12 rotas mais recentes até a data; de perto, todas.
          Enquanto a rota está sendo desenhada, o nome fica na caixinha; ao terminar, aparece na linha. Desfazer: voltar para 1.7.5.
   1.7.4: só o DV novo, para carregar os dados da 2ª passada da revisão das 300 rotas (com fontes web).
   1.7.3: só o DV novo, para carregar os dados da revisão rota a rota (Colombo 2ª e 3ª, Kon-Tiki, Lindbergh, partidas e chegadas corrigidas).
   1.7.2: mapa limpo: sem os títulos dos fatos no globo (o título está na caixinha) e sem os nomes de lugares do mapa geográfico (camadas nom-*);
          paradas da rota (campo st dos dados) aparecem uma a uma quando a ponta passa por elas (bolinha + nome curto), ficam enquanto a
          rota é a atual/escolhida e somem em fade quando vem o próximo fato. Dados DV=20261212-1745.
   1.7.1: camada nova "Tragédias" (#a0a7b4) depois de "Ciência e descobertas"; em telas baixas (até 820 px de altura) os botões de camada
          ficam mais compactos e o painel rola sozinho. Dados DV=20261212-1700.
   1.7.0 (ritmo): a bolinha desenha todas as rotas na mesma velocidade, ~8° de arco por segundo em 1× (antes as longas eram comprimidas em até 14 s); mínimo 4 s, máximo 60 s.
   1.7.0: camada nova "Ciência e descobertas" (#5fd3c6); os fatos entram também nas camadas dos temas secundários (campo th2 dos dados);
          a caixinha mostra o tema principal e o secundário; a ponta da linha até a caixinha fica exatamente sobre a bolinha da rota
          em desenho (a bolinha passa a ser desenhada junto com a linha, no mesmo quadro, depois do movimento da câmera). Dados DV=20261212-1500.
   (antes: Globo do Tempo 1.6.9)
   1.6.9: rota já desenhada = uma linha só, fina e semitransparente (sem contorno escuro e sem brilho); o contorno fica só na linha que está sendo desenhada, que some em fade 0,5 s depois de terminar.
   1.6.8: o tutorial (.was-tut) não fica mais escondido no modo cronológico: o tutorial cronológico (mapa-tutorial-2.0.0.js) aparece.
   1.6.7: todas as rotas em azul #8cc4e0 (o amarelo sumia sobre o gelo), com contorno escuro fino por baixo; botões Anterior/Próximo
          ao lado de Assistir (e setas ← →); ganchos do tutorial (window.wasTutorial) e botão "? Como usar este mapa" no painel;
          links da Linha do tempo apontam para a home (/#lt-<id> e /#linha-do-tempo), não para /sobre-a-was/linha-do-tempo.
   1.6.6: ao assistir, antes de cada fato o globo gira (suave) até deixá-lo no centro do globo visível, num só movimento com o zoom:
          pontos 1 nível acima do globo inteiro; rotas com "zoom na extensão" (a rota ocupa ~60% do globo visível, mínimo 6°); rotas que cabem no globo são desenhadas com a câmera parada,
          rotas longas (> ~60°) seguem a ponta mantendo-a no miolo do globo; sem a trava de ±55° de latitude (rotas polares centradas).
          A chave Geográfico | Cronológico se corrige sozinha se algo mudar o estado dela.
          Tempo mínimo na tela: pontos 3,5 s (com o giro); rotas: giro + desenho (4 a 14 s) + 0,6 s; tudo dividido pela velocidade.
   1.6.5: botão no painel para abrir a Linha do tempo da aventura; fronteiras políticas visíveis.
   1.6.5: a legenda virou uma caixinha no canto de baixo à esquerda (acima da linha do tempo, ao lado do painel de camadas), com data,
          título e a camada do fato (bolinha com a cor do painel); troca com fade curto; velocidades 0,25×, 0,5×, 1×, 2×, 3×; uma linha fina ("elástico") liga a caixinha ao
          lugar no globo (ponto do fato, ponta da rota em desenho ou fim da rota) e some quando o lugar fica do outro lado do globo.
   1.6.4: nomes novos dos dois modos do Mapa da aventura: "Geográfico" (o mapa) e "Cronológico" (este globo); o botão "Tempo" virou
          a chave "Geográfico | Cronológico" (segmento ativo em vermelho), visível nos dois modos; a legenda vai para baixo, como
          legenda de filme, logo acima da linha do tempo e centrada com o globo (os botões do mapa sobem se ela os encostaria; na folha
          do celular ela fica acima da ficha ou some enquanto a ficha está aberta); tecla Espaço assiste/pausa.
   1.6.3: ao assistir, abrir/fechar painéis move o globo junto (a margem é aplicada no próprio passo da animação); a legenda do alto
          nunca some (nem com a ficha aberta) e fica centrada com o globo; Assistir fecha a ficha; velocidade numa lista (0,25×, 0,5×, 1×, 2×, 4×); rota em desenho e rota escolhida
          mostram o título completo no globo; rotas polares passam por cima do polo (dados com arcos de círculo máximo).
   1.6.2: legenda do alto sempre centrada com o globo (a margem do mapa é vigiada e reposta se o mapa a mudar);
          zoom e Tempo acima do botão de créditos; velocidades 0,5×, 1×, 2× e 4×; a rota anterior some em fade quando a próxima começa.
   1.6.1: ao escolher uma camada, a régua do tempo é refeita só com o período em que a camada tem fatos (do primeiro ao último),
          com mais espaço onde há mais fatos; em "Tudo" volta a régua completa desde 1,8 milhão de anos.
   1.6.0: ao assistir, uma rota de cada vez; o globo gira suavemente acompanhando a bolinha que desenha a rota (sem trancos);
          a legenda do alto mostra a rota em desenho; esconde o desenho de rotas polares do Mapa da aventura (svg.was-pol).
          Linha do tempo de ponta a ponta no rodapé, mais baixa; painéis laterais vão dela até o menu; ficha com metade da largura;
          zoom, Tempo e créditos do mapa acima da linha do tempo.
   1.5.1: quando a barra fica estreita (dois painéis abertos), as datas da régua que se encostariam são escondidas.
   1.5.0: painel estreito à esquerda (como "Camadas e busca" do Mapa da aventura) com camadas, período, velocidade, giro e volta ao mapa;
          embaixo fica só a linha do tempo (ano, Assistir, régua, contador e instrução).
   1.4.1: enquadramento certo de rotas que cruzam o meridiano de 180° (Tasman, Cook, Earhart...).
   1.4.0: ao assistir, cada fato ganha o mesmo tempo na tela (não importa quantos anos separam um do outro); cada rota é desenhada do início ao fim,
          com a bolinha na ponta, num tempo proporcional ao tamanho; os fatos antigos esmaecem e ficam discretos; botão de velocidade (1×, 2×, 4×, 8×).
   1.3.1: rotas com o mesmo traçado do Mapa da aventura (mapa-rotas.json); dados pedidos com versão (?v=) para o navegador não usar cópia antiga.
   1.3.0: destaques em vermelho (como o Mapa da aventura); no computador e no tablet deitado a ficha vira um painel colado à direita,
          e o globo, a barra e os botões do mapa se centralizam no espaço que sobra. Rotas que cruzam o meridiano de 180° sem o falso "paralelo" (nos dados).
   1.2.0: fatos da Linha do tempo piscam no lugar ao passar a data (só no lado visível do globo; os do outro lado viram um aviso que gira o globo até eles),
          camadas exclusivas (Tudo, Rotas e os 7 temas), giro lento ao assistir, régua desde 1,8 milhão de anos, ritmo pelos fatos e período de ida e volta.
          Nascimentos e mortes ficam de fora por enquanto (virão como camada).
   1.1.1: rótulos das pontas da régua (1500 a.C. e 2000) alinhados para dentro do quadro.
   1.1.0: legenda "o que está acontecendo" no alto, rota desenhada do início ao fim ao escolher, nomes no globo, toque mais fácil (área maior + lista quando há várias rotas no ponto).
   Modo "Tempo" do Mapa da aventura: o mapa vira globo e mostra as rotas e os fatos da Linha do tempo
   conforme o ano escolhido na régua. Só existe em globo (sem modo plano). Volta ao mapa normal com um botão.
   Funciona por cima do mapa-aventura (usa window.__wasmapa, a instância MapLibre do mapa), sem alterar o código dele.
   Entradas: botão "Tempo" ao lado de "Globo"; ou a URL ?modo=tempo[&fato=<id da Linha do tempo>][&ano=<ano>].
   Dados: globo-tempo-dados.json, na mesma pasta (gerado por ferramentas/globo_tempo.py). */
(function(){
'use strict';
if(window.__wasGloboTempo)return;window.__wasGloboTempo=1;
var DV='20261215-1120';var VEL=1,PL=null,EVS=null;// versão dos dados: mudar sempre que o globo-tempo-dados.json mudar
var SC=document.currentScript&&document.currentScript.src||'';
var BASE=SC?SC.replace(/[^\/]*$/,''):'https://was-mapa-dados.albertoandrich.workers.dev/v1/globo-tempo/';
var path=location.pathname,L=/^\/en(\/|$)/.test(path)?1:/^\/es(\/|$)/.test(path)?2:/^\/fr(\/|$)/.test(path)?3:0;
var PRE=['','/en','/es','/fr'][L];
var S={
  tempo:['Tempo','Time','Tiempo','Temps'],
  geo:['Geográfico','Geographic','Geográfico','Géographique'],crono:['Cronológico','Chronological','Cronológico','Chronologique'],
  modos:['Modo do Mapa da aventura','Adventure Map mode','Modo del Mapa de la aventura','Mode de la Carte de l’aventure'],
  titulo:['Mapa cronológico','Chronological map','Mapa cronológico','Carte chronologique'],
  sair:['Ver o mapa geográfico','See the geographic map','Ver el mapa geográfico','Voir la carte géographique'],
  sairC:['Mapa','Map','Mapa','Carte'],
  play:['Assistir','Play','Reproducir','Lecture'],
  pausa:['Pausar','Pause','Pausa','Pause'],
  ate:['até','up to','hasta','jusqu’en'],
  n:[['viagem e fato','viagens e fatos'],['journey or event','journeys and events'],['viaje o hecho','viajes y hechos'],['voyage ou fait','voyages et faits']],
  irLinha:['Abrir a Linha do tempo da aventura','Open the Adventure Timeline','Abrir la Línea del tiempo de la aventura','Ouvrir la chronologie de l’aventure'],
  linha:['Ler na Linha do tempo','Read on the Timeline','Leer en la Línea del tiempo','Lire dans la chronologie'],
  verMapa:['Ver no mapa geográfico','See on the geographic map','Ver en el mapa geográfico','Voir sur la carte géographique'],
  fechar:['Fechar','Close','Cerrar','Fermer'],
  carregando:['Carregando o mapa cronológico…','Loading the chronological map…','Cargando el mapa cronológico…','Chargement de la carte chronologique…'],
  falha:['Não foi possível carregar o mapa cronológico.','The chronological map could not be loaded.','No se pudo cargar el mapa cronológico.','Impossible de charger la carte chronologique.'],
  ac:['a.C.','BC','a. C.','av. J.-C.'],
  regua:['Ano na régua do tempo','Year on the time bar','Año en la barra del tiempo','Année sur la barre du temps'],
  dica:['Espaço: assistir/pausar · ← →: anterior/próximo. Arraste a régua para viajar no tempo. Toque numa rota ou num nome para ler a história.','Space: play/pause · ← →: previous/next. Drag the bar to travel through time. Tap a route or a name to read its story.','Espacio: reproducir/pausar · ← →: anterior/siguiente. Arrastra la barra para viajar en el tiempo. Toca una ruta o un nombre para leer su historia.','Espace : lecture/pause · ← → : précédent/suivant. Faites glisser la barre pour voyager dans le temps. Touchez une route ou un nom pour lire son histoire.'],
  qual:['Qual destas histórias?','Which of these stories?','¿Cuál de estas historias?','Laquelle de ces histoires ?'],
  rotaDe:['Rota','Route','Ruta','Route'],
  ant:['Anterior','Previous','Anterior','Précédent'],prox:['Próximo','Next','Siguiente','Suivant'],
  ajuda:['Como usar este mapa','How to use this map','Cómo usar este mapa','Comment utiliser cette carte'],
  agora:['Agora no globo','Now on the globe','Ahora en el globo','En ce moment sur le globe'],
  tudo:['Tudo','All','Todo','Tout'],rotas:['Rotas','Routes','Rutas','Routes'],camada:['Camadas do globo','Globe layers','Capas del globo','Couches du globe'],
  per:['Período','Period','Período','Période'],de:['De','From','Desde','Du'],ate2:['até','to','hasta','au'],aplicar:['Mostrar','Show','Mostrar','Afficher'],limpar:['Limpar','Clear','Borrar','Effacer'],
  perDica:['Escolha o ano de ida e o de volta. Use número negativo para antes de Cristo.','Choose the start and end years. Use a negative number for BC.','Elige el año de ida y el de vuelta. Usa un número negativo para antes de Cristo.','Choisissez l’année de départ et celle de retour. Nombre négatif pour av. J.-C.'],
  girar:['Girar','Spin','Girar','Tourner'],vel:['Velocidade','Speed','Velocidad','Vitesse'],opcoes:['Opções','Options','Opciones','Options'],abrirP:['Camadas','Layers','Capas','Couches'],fecharP:['Recolher o painel','Collapse the panel','Plegar el panel','Replier le panneau'],girarT:['Girar o globo devagar ao assistir','Slowly spin the globe while playing','Girar el globo despacio al reproducir','Faire tourner le globe lentement pendant la lecture'],
  lado:[['fato do outro lado','fatos do outro lado'],['event on the other side','events on the other side'],['hecho del otro lado','hechos del otro lado'],['fait de l’autre côté','faits de l’autre côté']],
  mi:[' mi',' M',' M',' M'],mil:[' mil','k',' mil',' k']
};
function s(k){return S[k][L]}
var CROTA='#8cc4e0';// 1.6.7: todas as rotas no azul das rotas marítimas do mapa geográfico
var CORES={RM:CROTA,RT:CROTA,RA:CROTA,RH:CROTA},CORP='#f2c14e';
var reduz=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

// régua não linear: antiguidade comprimida, era das navegações e século XX com mais espaço
var SEG0=[[0,60,-1900000,-100000],[60,120,-100000,-3000],[120,250,-3000,1400],[250,700,1400,1900],[700,1000,1900,2026]],SEG=SEG0,MARCAS0=[-1800000,0,1500,1700,1800,1900,1950,2000],MARCAS=MARCAS0;
// régua da camada: do primeiro ao último fato; cada ano com fato é um ponto de apoio, espaçado 60% pela ordem dos fatos e 40% pelo tempo
function reguaCamada(){if(CAM==='tudo'||!DATA){SEG=SEG0;MARCAS=MARCAS0;return}
  var Y=[];DATA.itens.forEach(function(it){if(passa(it)){Y.push(it.y);Y.push(Math.max(it.y,it.y2))}});if(Y.length<2){SEG=SEG0;MARCAS=MARCAS0;return}
  Y.sort(function(a,b){return a-b});var u=[];Y.forEach(function(y){y=Math.round(y*100)/100;if(!u.length||y>u[u.length-1])u.push(y)});
  var a=u[0],b=u[u.length-1],pd=Math.max(1,(b-a)*0.02);a-=pd;b=Math.min(2026,b+pd);if(b<=u[u.length-1])b=u[u.length-1]+0.5;
  var n=u.length,K=[[0,a]];u.forEach(function(y,i){var r=n>1?i/(n-1):0.5,l=(y-a)/(b-a);K.push([1000*(0.03+0.94*(0.6*r+0.4*l)),y])});K.push([1000,b]);
  var S=[];for(var i=1;i<K.length;i++){if(K[i][0]>K[i-1][0]&&K[i][1]>K[i-1][1])S.push([K[i-1][0],K[i][0],K[i-1][1],K[i][1]])}SEG=S.length?S:SEG0;
  var span=b-a,st=span>200000?100000:span>20000?10000:span>5000?1000:span>800?100:span>150?10:span>40?5:1,M=[];
  [0,0.12,0.25,0.37,0.5,0.62,0.75,0.87,1].forEach(function(f){var y=f===0?Math.ceil(p2y(15)/st)*st:f===1?Math.floor(p2y(985)/st)*st:Math.round(p2y(f*1000)/st)*st;if(!M.length||y>M[M.length-1])M.push(y)});MARCAS=M}
function p2y(p){for(var i=0;i<SEG.length;i++){var g=SEG[i];if(p<=g[1]||i==SEG.length-1){return g[2]+(Math.max(g[0],Math.min(g[1],p))-g[0])/(g[1]-g[0])*(g[3]-g[2])}}}
function y2p(y){for(var i=0;i<SEG.length;i++){var g=SEG[i];if(y<=g[3]||i==SEG.length-1){return g[0]+(Math.max(g[2],Math.min(g[3],y))-g[2])/(g[3]-g[2])*(g[1]-g[0])}}}
function anoTxt(y){y=Math.round(y);if(y<=-10000){var n=-y,m=n>=1e6,t=m?(n/1e6).toFixed(1).replace(/\.0$/,''):String(Math.round(n/1000));if(L!=1)t=t.replace('.',',');return t+(m?s('mi'):s('mil'))+' '+s('ac')}return y<0?(-y)+' '+s('ac'):String(y)}
function janela(p){if(PER&&!tocando)return 1e9;return Math.max(8,p2y(Math.min(1000,p+1))-p2y(Math.max(0,p-45)))}

// ---------- estilo ----------
var css=document.createElement('style');css.textContent=[
'html.was-tempo .wasmapa .abrir-gaveta,html.was-tempo .wasmapa #projecao,html.was-tempo .was-tut-ajuda,html.was-tempo svg.was-pol,html.was-tempo-ini .was-tut{display:none!important}',
'.wt-bar{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);width:min(760px,calc(100% - 24px));z-index:30;background:rgba(10,14,22,.94);color:#eef2f7;border:1px solid rgba(255,255,255,.12);border-radius:10px;padding:10px 14px 8px;font:14px/1.35 Montserrat,system-ui,sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.45)}',
'.wt-top{display:flex;align-items:center;gap:10px;flex-wrap:wrap}',
'.wt-tit{font-size:12px;font-weight:600;color:#f26b5e;margin-right:auto;display:flex;align-items:center;gap:6px}',
'.wt-tit::before{content:"";width:9px;height:9px;border-radius:50%;background:#c4372b;box-shadow:0 0 10px #c4372b}',
'.wt-ano{font-size:28px;font-weight:700;line-height:1;letter-spacing:.5px;min-width:4.2em}',
'.wt-cnt{font-size:12px;color:#aab6c6}',
'.wt-b{min-height:40px;padding:6px 14px;border-radius:7px;border:1px solid rgba(255,255,255,.18);background:#1b2433;color:#fff;font:600 13px Montserrat,system-ui,sans-serif;cursor:pointer}',
'.wt-b.on{background:#c4372b;border-color:#c4372b}',
'.wt-b:focus-visible,.wt-r:focus-visible{outline:2px solid #c4372b;outline-offset:2px}',
'.wt-r{width:100%;margin:10px 0 2px;accent-color:#c4372b;height:28px;cursor:pointer}',
'.wt-esc{position:relative;height:16px;font-size:11px;color:#8d9aac}',
'.wt-esc span{position:absolute;transform:translateX(-50%);white-space:nowrap}',
'.wt-dica{font-size:12px;color:#aab6c6;margin-top:4px}',
'.wt-card{position:absolute;right:14px;top:14px;z-index:31;width:min(360px,calc(100% - 28px));max-height:calc(100% - 200px);overflow:auto;background:rgba(10,14,22,.96);color:#eef2f7;border:1px solid rgba(255,255,255,.14);border-left:4px solid #c4372b;border-radius:10px;padding:14px 16px;font:14px/1.5 Montserrat,system-ui,sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.45)}',
'.wt-card h3{margin:0 26px 4px 0;font-size:17px;line-height:1.3;color:#fff}',
'.wt-card .wt-per{color:#f26b5e;font-size:12px;font-weight:600;margin-bottom:8px}',
'.wt-card p{margin:0 0 10px}',
'.wt-card a{display:block;color:#9fd0ff;font-weight:600;margin-top:6px;text-decoration:none}',
'.wt-card a:hover{text-decoration:underline}',
'.wt-x{position:absolute;right:8px;top:6px;width:36px;height:36px;border:0;background:none;color:#cfd8e3;font-size:22px;cursor:pointer}',
'.wt-load{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:32;background:rgba(10,14,22,.94);color:#fff;padding:12px 18px;border-radius:8px;font:600 14px Montserrat,system-ui,sans-serif}',
'.wt-agora{position:absolute;left:calc(var(--wtlx,0px) + 12px);right:auto;top:auto;bottom:calc(var(--wtb,80px) + var(--wtab,12px));margin:0;z-index:30;width:max-content;min-width:0;max-width:max(180px,min(300px,calc(100% - var(--wtlx,0px) - 24px - var(--wtcr,0px))));box-sizing:border-box;display:flex;flex-direction:column;align-items:flex-start;gap:3px;background:rgba(10,14,22,.92);color:#fff;border:1px solid rgba(255,255,255,.14);border-left:4px solid #c4372b;border-radius:8px;padding:8px 12px 7px;font:600 13.5px/1.3 Montserrat,system-ui,sans-serif;text-align:left;cursor:pointer;box-shadow:0 6px 24px rgba(0,0,0,.4);transition:left .3s ease,bottom .25s ease}',
'.wt-agora[hidden]{display:none}.wt-agora>*{transition:opacity .16s ease}.wt-agora.troca>*{opacity:0}.wt-agora b{color:#f26b5e;font-weight:700;font-size:12px}.wt-agora span{overflow:hidden;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical}.wt-agora i{font:600 11px/1.2 Montserrat,system-ui,sans-serif;font-style:normal;color:#aab6c6;display:flex;align-items:center;gap:6px}.wt-agora i u{flex:0 0 auto;width:8px;height:8px;border-radius:50%;display:inline-block}',
'.wt-agora:focus-visible{outline:2px solid #c4372b;outline-offset:2px}',
'.wt-card ul{list-style:none;margin:6px 0 0;padding:0}.wt-card li button{display:block;width:100%;text-align:left;min-height:44px;margin:0 0 6px;padding:8px 10px;border-radius:7px;border:1px solid rgba(255,255,255,.14);background:#1b2433;color:#fff;font:600 14px/1.3 Montserrat,system-ui,sans-serif;cursor:pointer}.wt-card li button small{display:block;color:#f26b5e;font-weight:600;font-size:12px;margin-top:2px}.wt-card li button:focus-visible{outline:2px solid #c4372b}',
'@media(max-width:600px){.wt-bar{bottom:8px;padding:8px 10px 6px}.wt-ano{font-size:22px}.wt-dica{display:none}.wt-card{top:auto;bottom:150px;right:12px;max-height:34vh;padding:12px 14px}.wt-card h3{font-size:16px}.wt-card p{font-size:13.5px}.wt-b{padding:6px 10px}.wt-agora{font-size:13px;padding:6px 10px 6px}.wt-tit{display:none}.wt-top{flex-wrap:nowrap}.wt-ano{margin-right:auto}}',
'.wt-cams{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;margin:8px 0 2px;padding-bottom:2px}.wt-cams::-webkit-scrollbar{display:none}',
'.wt-cam{flex:0 0 auto;display:flex;align-items:center;gap:6px;min-height:32px;padding:4px 11px;border-radius:16px;border:1px solid rgba(255,255,255,.16);background:#141b27;color:#cfd8e3;font:600 12px Montserrat,system-ui,sans-serif;cursor:pointer;white-space:nowrap}',
'.wt-cam i{width:9px;height:9px;border-radius:50%;display:inline-block}.wt-cam[aria-pressed=true]{background:#c4372b;border-color:#c4372b;color:#fff}.wt-cam:focus-visible{outline:2px solid #c4372b;outline-offset:2px}',
'.wt-b.sm{min-height:36px;padding:4px 10px;font-size:12px}.wt-b[aria-pressed=true]{background:#2b3a52;border-color:#c4372b}',
'.wt-perp{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:8px 0 2px;font-size:13px}.wt-perp[hidden]{display:none}.wt-perp input[type=number]{width:96px;min-height:36px;padding:4px 8px;border-radius:6px;border:1px solid rgba(255,255,255,.22);background:#0f1520;color:#fff;font:600 14px Montserrat,system-ui,sans-serif}',
'.wt-perp small{flex-basis:100%;color:#8d9aac;font-size:11.5px}',
'.wt-dual{position:relative;flex:1 0 100%;height:28px;margin:6px 0 0}.wt-dual input{position:absolute;left:0;top:0;width:100%;margin:0;height:28px;pointer-events:none;background:none;-webkit-appearance:none;appearance:none;accent-color:#c4372b}',
'.wt-dual input::-webkit-slider-thumb{pointer-events:auto;-webkit-appearance:none;width:22px;height:22px;border-radius:50%;background:#c4372b;border:2px solid #10141c;cursor:pointer}.wt-dual input::-moz-range-thumb{pointer-events:auto;width:20px;height:20px;border-radius:50%;background:#c4372b;border:2px solid #10141c;cursor:pointer}',
'.wt-dual::before{content:"";position:absolute;left:0;right:0;top:12px;height:4px;border-radius:2px;background:#2b3546}.wt-dual b{position:absolute;top:12px;height:4px;background:#c4372b;border-radius:2px}',
'.wt-velL{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 6px;font-size:12.5px;font-weight:600}.wt-vel{min-height:34px;padding:4px 8px;border-radius:7px;border:1px solid rgba(255,255,255,.18);background:#1b2433;color:#fff;font:600 13px Montserrat,system-ui,sans-serif}.wt-velb{margin-left:auto;min-height:30px;padding:2px 10px}.wt-lado{border:0;background:none;color:#9fd0ff;font:600 12px Montserrat,system-ui,sans-serif;cursor:pointer;padding:2px 0 2px 10px}.wt-lado[hidden]{display:none}.wt-rod{display:flex;align-items:center;flex-wrap:wrap}',
'html.wt-pn .wt-card{top:0;right:0;bottom:var(--wtb,80px);width:var(--wtp);max-height:none;border-radius:0;border:0;border-left:4px solid #c4372b;padding:16px 14px 20px;box-shadow:-8px 0 30px rgba(0,0,0,.45)}',
'html.wt-pn .wt-card h3{font-size:16px}html.wt-pn .wt-card p{font-size:13.5px;line-height:1.55}html.wt-pn .wt-card a{font-size:13px}',
'html.wt-pn{--wtpx:var(--wtp)}html.wt-lp{--wtlx:var(--wtl)}',
'html.wt-agoff .wt-agora,html.wt-agoff .wt-fio{display:none}',
'.wt-fio{position:absolute;left:0;top:0;width:100%;height:100%;z-index:29;pointer-events:none;overflow:visible}',
'html.was-tempo .wt-bar{left:0;right:0;bottom:0;width:auto;max-width:none;margin:0;transform:none;border-radius:0;border:0;border-top:1px solid rgba(255,255,255,.14);padding:6px 14px 5px;box-shadow:0 -6px 24px rgba(0,0,0,.35);z-index:33}',
'.wt-linha{display:flex;align-items:center;gap:14px}.wt-linha .wt-top{flex:0 0 auto;gap:10px}.wt-col{flex:1 1 auto;min-width:0}.wt-bar .wt-r{margin:0;height:24px}.wt-bar .wt-ano{font-size:22px;min-width:4.6em}.wt-bar .wt-b{min-height:34px;padding:4px 12px}',
'.wt-base{display:flex;align-items:baseline;gap:14px;margin-top:1px}.wt-base .wt-rod{flex:0 0 auto}.wt-base .wt-dica{margin:0;font-size:11.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}.wt-bar .wt-cnt{font-size:11.5px}',
'html.was-tempo .wasmapa .ctrl{bottom:calc(var(--wtb,80px) + var(--wtcb,46px))!important;transition:right .3s ease,left .3s ease,bottom .25s ease}html.was-tempo .wasmapa .maplibregl-ctrl-bottom-right,html.was-tempo .wasmapa .maplibregl-ctrl-bottom-left{bottom:var(--wtb,80px)!important}',
'.wt-top{flex-wrap:nowrap}.wt-ano{margin-right:auto;min-width:0}.wt-bar .wt-top .wt-b{flex:0 0 auto;width:auto}',
'.wt-lp{position:absolute;left:0;top:0;bottom:var(--wtb,80px);width:var(--wtl);z-index:32;background:rgba(10,14,22,.97);color:#eef2f7;border-right:1px solid rgba(255,255,255,.12);overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;padding:12px 12px 20px;box-sizing:border-box;font:13px/1.35 Montserrat,system-ui,sans-serif}',
'@media(max-height:820px){.wt-lp{padding:8px 10px 14px}.wt-lp h3{margin-bottom:6px}.wt-lp h4{margin:9px 0 4px}.wt-lp .wt-cams{gap:3px}.wt-lp .wt-cam{min-height:27px;padding:2px 8px;font-size:11.5px;line-height:1.2}.wt-lp .wt-b{min-height:32px;padding:4px 10px;margin-bottom:4px}.wt-lp .wt-b.sm{min-height:30px}.wt-lp .wt-vel{min-height:30px}}',
'.wt-lp[hidden]{display:none}.wt-lp h3{margin:0 28px 10px 0;font-size:14px;color:#f26b5e;display:flex;align-items:center;gap:6px}.wt-lp h4{margin:14px 0 6px;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#8d9aac}',
'.wt-lp .wt-x{right:4px;top:4px}.wt-lp .wt-cams{flex-direction:column;overflow:visible;gap:5px;margin:0}.wt-lp .wt-cam{width:100%;justify-content:flex-start;white-space:normal;text-align:left;border-radius:8px;min-height:34px;padding:5px 9px}',
'.wt-lp a.wt-irl{text-decoration:none;box-sizing:border-box;color:#f26b5e}',
'.wt-lp .wt-ajuda{margin-top:10px;color:#9fd0ff}.wt-lp .wt-ajuda[hidden]{display:none}',
'.wt-bar .wt-top .wt-pv,.wt-bar .wt-top .wt-nx{min-width:34px;padding:4px 8px;font-size:13px;line-height:1}',
'.wt-lp .wt-b{display:block;width:100%;margin:0 0 6px;text-align:left}.wt-lp .wt-perp{margin:0 0 8px;gap:6px}.wt-lp .wt-perp input[type=number]{width:100%;box-sizing:border-box}.wt-lp .wt-perp span{flex-basis:100%;font-size:12px;color:#aab6c6}',
'.wt-lpb{position:absolute;left:12px;top:12px;z-index:31;min-height:40px;padding:6px 14px;border-radius:20px;border:1px solid rgba(255,255,255,.18);background:rgba(10,14,22,.94);color:#fff;font:600 13px Montserrat,system-ui,sans-serif;cursor:pointer}.wt-lpb[hidden]{display:none}',
'html.wt-folha .wt-card{left:calc(var(--wtlx,0px) + 12px)!important}',
'html.wt-pn .wasmapa .ctrl{right:calc(var(--wtp) + 16px)!important}html.wt-pn .wasmapa .mapa-area > a.sair{right:calc(var(--wtp) + 14px)!important}html.wt-pn .wasmapa .maplibregl-ctrl-bottom-right{right:var(--wtp)!important}',
'.wasmapa .ctrl,.wt-bar,.wasmapa .mapa-area > a.sair{transition:right .3s ease,left .3s ease}',
'html.wt-folha .wt-card{top:auto;left:12px;right:12px;width:auto;bottom:calc(var(--wtb,80px) + 10px);max-height:36vh}',

'@media(max-width:600px){.wt-base .wt-dica{display:none}.wt-bar .wt-ano{font-size:18px;min-width:0}.wt-linha{gap:8px}.wt-lpb{top:auto;bottom:calc(var(--wtb,150px) + 16px)}.wt-lp{box-shadow:8px 0 30px rgba(0,0,0,.5)}html.was-tempo .wasmapa .ctrl{bottom:calc(var(--wtb,150px) + var(--wtcb,16px))!important}}',
'@media(max-width:600px){.wt-cams{margin-top:6px}.wt-perp input[type=number]{width:84px}}'
].join('\n');document.head.appendChild(css);

// ---------- estado ----------
var map=null,DATA=null,FEAT=null,ativo=false,ano=1500,pos=y2p(1500),tocando=false,raf=0,ultimoVoo=0,antesGlobo=false,visAntes={},ui={},sel=null,mexendo=false,ultimoAnoUrl=null,ROT=null,agoraI=-1,AN={raf:0,L:[]},TOQUE=!!(window.matchMedia&&matchMedia('(pointer:coarse)').matches);
var FOCO=null,CAM='tudo',PER=null,GIRO=true,anoAnt=null,PU=[],puRaf=0,LADO=[],RIT=null;EVS=null;
var TEMA={origens:['#b39ddb',['Primeiras jornadas','First journeys','Primeros viajes','Premiers voyages']],polos:['#dff2ff',['Polos e gelo','Poles and ice','Polos y hielo','Pôles et glaces']],oceanos:['#4fb3f0',['Oceanos e navegação','Oceans and sailing','Océanos y navegación','Océans et navigation']],montanhas:['#e0a96d',['Montanhas e vulcões','Mountains and volcanoes','Montañas y volcanes','Montagnes et volcans']],ceu:['#ff8fb1',['Aviação e espaço','Flight and space','Aviación y espacio','Aviation et espace']],terras:['#ffcf6b',['Terras, rios e caminhos','Lands, rivers and trails','Tierras, ríos y caminos','Terres, fleuves et chemins']],natureza:['#7cc68a',['Natureza e conservação','Nature and conservation','Naturaleza y conservación','Nature et conservation']]};
TEMA.ciencia=['#5fd3c6',['Ciência e descobertas','Science and discovery','Ciencia y descubrimientos','Sciences et découvertes']];
TEMA.tragedias=['#a0a7b4',['Tragédias','Tragedies','Tragedias','Tragédies']];
var ORDT=['origens','polos','oceanos','montanhas','ceu','terras','natureza','ciencia','tragedias'];
function temSec(it,k){return !!(it.th2&&it.th2.indexOf(k)>=0)}// tema secundário (th2)
function t2s(it){return it.th2&&it.th2.length?','+it.th2.join(',')+',':''}// th2 como texto, para os filtros do mapa
var CONTEUDO=/^(cl|pt|nm)[A-Z]$|^mk|^rt-/;// 1.8.0: nom-* (nomes de lugares) voltam a aparecer

function esperaMapa(cb){var n=0;(function t(){var m=window.__wasmapa;if(m&&m.getLayer&&(m.getLayer('fundo')||m.isStyleLoaded())&&document.getElementById('projecao')){map=m;cb()}else if(n++<600)setTimeout(t,100)})()}
/* 1.8.6: texto da Rota Polar */
function corrige(j){var P={};(j.itens||[]).forEach(function(i){P[i.id]=i});var C=[["x-rotapolar","x",0,"atravessaram a Passagem Noroeste a vela no","navegaram a vela pela Passagem Noroeste no"],["x-rotapolar","x",1,"sailed through the Northwest Passage on","sailed in the Northwest Passage on"],["x-rotapolar","x",2,"cruzaron el Paso del Noroeste a vela en","navegaron a vela por el Paso del Noroeste en"],["x-rotapolar","x",3,"ont traversé le passage du Nord-Ouest à la voile sur","ont navigué à la voile dans le passage du Nord-Ouest sur"]];C.forEach(function(c){try{var o=P[c[0]],t=o&&o[c[1]];if(t&&typeof t[c[2]]=='string')t[c[2]]=t[c[2]].replace(c[3],c[4])}catch(e){}})}
/* 1.8.7: a descoberta da Terra de Francisco José (viagem do Tegetthoff) */
function tegetthoff(j){var N={"x-payer-tegetthoff":{"t":["A descoberta da Terra de Francisco José","The discovery of Franz Josef Land","El descubrimiento de la Tierra de Francisco José","La découverte de la Terre François-Joseph"],"per":["1872–1874","1872–1874","1872–1874","1872–1874"],"y2":1874.999,"x":["A viagem do Tegetthoff, o navio da expedição austro-húngara de Karl Weyprecht e Julius Payer, começou em Tromsø em julho de 1872, em busca da Passagem Nordeste. No fim de agosto o gelo prendeu o navio perto de Nova Zembla, e ele passou um ano à deriva, levado para o norte. Em 30 de agosto de 1873 a tripulação avistou uma terra que não estava nos mapas e deu a ela o nome do imperador da Áustria, Francisco José. Em 20 de maio de 1874 os homens abandonaram o navio, ainda preso, e seguiram para o sul, arrastando os botes pelo gelo e depois remando, até serem resgatados por pescadores russos em agosto de 1874.","The voyage of the Tegetthoff, the ship of the Austro-Hungarian expedition led by Karl Weyprecht and Julius Payer, began in Tromsø in July 1872, in search of the Northeast Passage. At the end of August the ice trapped the ship near Novaya Zemlya, and it spent a year adrift, carried north. On 30 August 1873 the crew sighted a land that was on no map and named it after the Emperor of Austria, Franz Joseph. On 20 May 1874 the men abandoned the ship, still trapped, and headed south, hauling the boats over the ice and then rowing, until Russian fishermen rescued them in August 1874.","El viaje del Tegetthoff, el barco de la expedición austrohúngara de Karl Weyprecht y Julius Payer, empezó en Tromsø en julio de 1872, en busca del Paso del Noreste. A finales de agosto el hielo atrapó el barco cerca de Nueva Zembla, y pasó un año a la deriva, llevado hacia el norte. El 30 de agosto de 1873 la tripulación avistó una tierra que no estaba en los mapas y le dio el nombre del emperador de Austria, Francisco José. El 20 de mayo de 1874 los hombres abandonaron el barco, todavía atrapado, y fueron hacia el sur, arrastrando los botes por el hielo y luego remando, hasta que los rescataron pescadores rusos en agosto de 1874.","Le voyage du Tegetthoff, le navire de l’expédition austro-hongroise de Karl Weyprecht et Julius Payer, commence à Tromsø en juillet 1872, à la recherche du passage du Nord-Est. Fin août, la glace emprisonne le navire près de la Nouvelle-Zemble, et il passe un an à la dérive, emporté vers le nord. Le 30 août 1873, l’équipage aperçoit une terre qui ne figure sur aucune carte et lui donne le nom de l’empereur d’Autriche, François-Joseph. Le 20 mai 1874, les hommes abandonnent le navire, toujours prisonnier, et partent vers le sud en traînant les canots sur la glace, puis à la rame, jusqu’à ce que des pêcheurs russes les secourent en août 1874."]},"x-payer-treno":{"x":["Na primavera de 1874 Payer explorou de trenó a Terra de Francisco José até o cabo Fligely, a 81°51′ N, e desenhou o primeiro mapa do arquipélago.","In spring 1874 Payer explored Franz Josef Land by sledge as far as Cape Fligely, at 81°51′ N, and drew the first map of the archipelago.","En la primavera de 1874 Payer exploró en trineo la Tierra de Francisco José hasta el cabo Fligely, a 81°51′ N, y dibujó el primer mapa del archipiélago.","Au printemps 1874, Payer explore en traîneau la Terre François-Joseph jusqu’au cap Fligely, à 81°51′ N, et dessine la première carte de l’archipel."]}};(j.itens||[]).forEach(function(i){var n=N[i.id];if(!n)return;for(var k in n)i[k]=n[k];if(n.t&&i.st&&i.st[2]&&i.st[2][3]=='Tegetthoff'){i.st[2][3]=["Terra de Francisco José","Franz Josef Land","Tierra de Francisco José","Terre François-Joseph"];i.g[1].unshift([62.5,76.4]);i.g[2].forEach(function(p,k){if(p[0]==52.56&&p[1]==73.28)i.g[2].splice(k,1,[52.6,73.3],[52.5,73.0],[52.4,72.71])});i.st[3][0]=52.4;i.st[3][1]=72.71;[0.0,0.443,0.5546,0.7805,1.0].forEach(function(f,k){i.st[k][2]=f})}})}
function carrega(){if(DATA)return Promise.resolve(DATA);return fetch(BASE+'globo-tempo-dados.json?v='+DV).then(function(r){if(!r.ok)throw new Error(r.status);return r.json()}).then(function(j){DATA=j;corrige(j);tegetthoff(j);monta();return j})}

function centro(it){if(it.p)return it.p;var l=it.g[Math.floor(it.g.length/2)];return l[Math.floor(l.length/2)]}
function caixa(it){var ps=it.p?[it.p]:[].concat.apply([],it.g),sx=0,cx=0;ps.forEach(function(p){var a=p[0]*Math.PI/180;sx+=Math.sin(a);cx+=Math.cos(a)});
  // rotas que cruzam o meridiano de 180°: mede a caixa em volta da longitude média, para não abranger o mundo inteiro
  var m=Math.atan2(sx,cx)*180/Math.PI,a=[1e9,90,-1e9,-90];ps.forEach(function(p){var x=p[0];while(x-m>180)x-=360;while(x-m<-180)x+=360;a[0]=Math.min(a[0],x);a[1]=Math.min(a[1],p[1]);a[2]=Math.max(a[2],x);a[3]=Math.max(a[3],p[1])});return a}
function cor(it){return it.p?((TEMA[it.th]||[CORP])[0]):CROTA}
function monta(){
  FEAT={type:'FeatureCollection',features:DATA.itens.map(function(it,i){
    var g=it.p?{type:'Point',coordinates:it.p}:{type:'MultiLineString',coordinates:it.g};
    return {type:'Feature',id:i,geometry:g,properties:{ln:it.p?0:1,i:i,y:it.y,y2:it.y2,imp:it.imp,th:it.th,t2:t2s(it),fz:(it.pr==='r'||it.pr==='a')?1:0,c:cor(it)}}})};
}

// ---------- camadas ----------
// nome curto da rota: o título até a primeira vírgula
function curtoR(t){t=t.replace(/\s*\([^)]*\)\s*$/,'');var v=t.search(/[,:;]/);if(v>=11)t=t.slice(0,v);if(t.length<=64)return t;var c=t.slice(0,64),k=c.lastIndexOf(' ');return (k>24?c.slice(0,k):c).replace(/[\s,;:–—-]+$/,'')+'…'}
// ponto do nome: no meio da linha ou, se ali já houver nome de outra rota próxima no tempo, mais adiante ou mais atrás
function pontosNome(){var U=[],P={};DATA.itens.forEach(function(it,i){if(it.p)return;var e=geoRota(it),best=null,bd=-1;
  [.5,.38,.62,.27,.73,.17,.83].some(function(f){var acc=0,al=e.tot*f,c=null;for(var j=0;j<e.seg.length;j++){var g=e.seg[j];if(acc+g[2]>=al){var l=e.ps[g[0]],a=l[g[1]-1],b=l[g[1]],r=g[2]?(al-acc)/g[2]:0;c=[a[0]+(b[0]-a[0])*r,a[1]+(b[1]-a[1])*r];break}acc+=g[2]}
    if(!c)c=centro(it);var d=1e9;U.slice(-24).forEach(function(u){var dx=Math.abs(c[0]-u[0])%360;if(dx>180)dx=360-dx;d=Math.min(d,Math.hypot(dx*Math.cos(c[1]*Math.PI/180)*.6,c[1]-u[1]))});if(d>bd){bd=d;best=c}return d>9});
  P[i]=best;U.push(best)});return P}
function curto(t){if(t.length<=34)return t;var c=t.slice(0,34),k=c.lastIndexOf(' ');return (k>18?c.slice(0,k):c).replace(/[\s,;:–—-]+$/,'')+'…'}
function montaRot(){var PN=pontosNome();ROT={type:'FeatureCollection',features:DATA.itens.map(function(it,i){return {type:'Feature',id:i,geometry:{type:'Point',coordinates:PN[i]||centro(it)},properties:{i:i,rn:it.p?'':curtoR(it.t[L]),y:it.y,y2:it.y2,imp:it.imp,th:it.th,t2:t2s(it),ln:it.p?0:1,n:curto(it.t[L]),nf:it.t[L],c:cor(it)}}})}}
function poeCamadas(){
  if(!ROT)montaRot();
  if(!map.getSource('wt'))map.addSource('wt',{type:'geojson',data:FEAT});
  if(!map.getSource('wt-an-s'))map.addSource('wt-an-s',{type:'geojson',data:vazioAn()});
  if(!map.getLayer('wt-brilho'))map.addLayer({id:'wt-brilho',type:'line',source:'wt',filter:['==',['get','ln'],1],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':['get','c'],'line-width':['interpolate',['linear'],['zoom'],1,6,6,12],'line-blur':6,'line-opacity':0}});
  if(!map.getLayer('wt-lc'))map.addLayer({id:'wt-lc',type:'line',source:'wt',filter:['==',['get','ln'],1],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#04070b','line-width':['interpolate',['linear'],['zoom'],1,3,6,7],'line-opacity':0.3}});
  if(!map.getLayer('wt-l'))map.addLayer({id:'wt-l',type:'line',source:'wt',filter:['==',['get','ln'],1],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':['get','c'],'line-width':['interpolate',['linear'],['zoom'],1,['+',0.8,['*',0.25,['get','imp']]],6,['+',2,['*',0.5,['get','imp']]]],'line-opacity':0.3}});
  if(!map.getLayer('wt-sel'))map.addLayer({id:'wt-sel',type:'line',source:'wt',filter:['==',['get','i'],-1],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#cfe8f5','line-width':['interpolate',['linear'],['zoom'],1,3,6,6],'line-opacity':0.4}});
  if(!map.getLayer('wt-an-c'))map.addLayer({id:'wt-an-c',type:'line',source:'wt-an-s',filter:['==',['get','k'],'l'],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#04070b','line-width':['interpolate',['linear'],['zoom'],1,6.5,6,11],'line-opacity':['*',0.35,['get','o']]}});
  if(!map.getLayer('wt-an'))map.addLayer({id:'wt-an',type:'line',source:'wt-an-s',filter:['==',['get','k'],'l'],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':['get','c'],'line-width':['interpolate',['linear'],['zoom'],1,4,6,8],'line-opacity':['get','o']}});
  if(!map.getLayer('wt-an-h'))map.addLayer({id:'wt-an-h',type:'circle',source:'wt-an-s',filter:['==',['get','k'],'h'],paint:{'circle-color':'#ffffff','circle-radius':6,'circle-stroke-color':['get','c'],'circle-stroke-width':3,'circle-blur':0.1,'circle-opacity':['get','o'],'circle-stroke-opacity':['get','o']}});
  if(!map.getLayer('wt-p'))map.addLayer({id:'wt-p',type:'circle',source:'wt',filter:['==',['get','ln'],0],paint:{'circle-color':['get','c'],'circle-radius':['+',['*',['get','fz'],6],2,['*',0.8,['get','imp']]],'circle-blur':['*',['get','fz'],0.7],'circle-stroke-color':'#0a0e16','circle-stroke-width':['-',1,['get','fz']],'circle-opacity':0.4,'circle-stroke-opacity':0.4}});
  if(!map.getSource('wt-pu'))map.addSource('wt-pu',{type:'geojson',data:vazioAn()});
  if(!map.getLayer('wt-pu'))map.addLayer({id:'wt-pu',type:'circle',source:'wt-pu',paint:{'circle-color':['get','c'],'circle-opacity':['*',0.18,['-',1,['get','r']]],'circle-radius':['+',5,['*',30,['get','r']]],'circle-stroke-color':['get','c'],'circle-stroke-width':2.5,'circle-stroke-opacity':['-',1,['get','r']],'circle-pitch-alignment':'map'}});
  var hw=TOQUE?26:14;
  if(!map.getLayer('wt-hit'))map.addLayer({id:'wt-hit',type:'line',source:'wt',filter:['==',['get','ln'],1],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#000','line-width':hw,'line-opacity':0.01}});
  if(!map.getLayer('wt-phit'))map.addLayer({id:'wt-phit',type:'circle',source:'wt',filter:['==',['get','ln'],0],paint:{'circle-color':'#000','circle-radius':hw/2+4,'circle-opacity':0.01}});
  if(!map.getSource('wt-rot'))map.addSource('wt-rot',{type:'geojson',data:ROT});
  if(!map.getLayer('wt-nome'))map.addLayer({id:'wt-nome',type:'symbol',source:'wt-rot',filter:['==',['get','i'],-1],layout:{visibility:'none','text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':['interpolate',['linear'],['zoom'],1,11,4,13,7,15],'text-max-width':9,'text-variable-anchor':['top','bottom','left','right'],'text-radial-offset':0.7,'text-justify':'auto','symbol-sort-key':['-',10,['get','imp']],'text-padding':4},paint:{'text-color':'#ffffff','text-halo-color':'rgba(8,11,15,.92)','text-halo-width':1.6}});
  if(!map.getSource('wt-pais'))map.addSource('wt-pais',{type:'geojson',data:vazioAn()});
  var esc=['>=',['+',['zoom'],1.1],['get','z']];
  if(!map.getLayer('wt-pa'))map.addLayer({id:'wt-pa',type:'symbol',source:'wt-pais',filter:['all',['==',['get','k'],'p'],esc],layout:{'text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':['interpolate',['linear'],['zoom'],1,['case',['<',['get','s'],20],11.5,10.5],6,['case',['<',['get','s'],20],17,14]],'text-max-width':7,'text-padding':3,'symbol-sort-key':['get','s']},paint:{'text-color':'#ffffff','text-halo-color':'rgba(8,11,15,.88)','text-halo-width':1.4}});
  if(!map.getLayer('wt-oc'))map.addLayer({id:'wt-oc',type:'symbol',source:'wt-pais',maxzoom:2,filter:['==',['get','k'],'o'],layout:{'text-field':['get','n'],'text-font':['Open Sans Italic'],'text-letter-spacing':0.16,'text-size':13,'text-max-width':7,'text-padding':2},paint:{'text-color':'#a9cfe9','text-halo-color':'rgba(6,12,20,.85)','text-halo-width':1.3}},map.getLayer('wt-pa')?'wt-pa':undefined);
  poePaises();
  if(!map.getLayer('wt-rn'))map.addLayer({id:'wt-rn',type:'symbol',source:'wt-rot',filter:['==',['get','i'],-1],layout:{'text-field':['get','rn'],'text-font':['Open Sans Semibold'],'text-size':['interpolate',['linear'],['zoom'],1,11,4,12.5,7,14],'text-max-width':10,'text-variable-anchor':['top','bottom','left','right'],'text-radial-offset':0.5,'text-justify':'auto','text-padding':5,'symbol-sort-key':['-',0,['get','y']]},paint:{'text-color':'#9fdcff','text-halo-color':'rgba(8,11,15,.94)','text-halo-width':1.6}});
  if(!map.getLayer('wt-ct'))map.addLayer({id:'wt-ct',type:'symbol',source:'wt-pais',maxzoom:2.8,filter:['==',['get','k'],'c'],layout:{'text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-transform':'uppercase','text-letter-spacing':0.22,'text-size':['interpolate',['linear'],['zoom'],0,11,2.8,17],'text-max-width':8,'text-padding':4},paint:{'text-color':'#ffd9a0','text-halo-color':'rgba(8,11,15,.9)','text-halo-width':1.5}});
  if(!map.getSource('wt-st'))map.addSource('wt-st',{type:'geojson',data:vazioAn()});
  if(!map.getLayer('wt-st-p'))map.addLayer({id:'wt-st-p',type:'circle',source:'wt-st',paint:{'circle-color':'#ffffff','circle-radius':3.5,'circle-stroke-color':'#0a0e16','circle-stroke-width':1.5,'circle-opacity':['get','o'],'circle-stroke-opacity':['get','o']}});
  if(!map.getLayer('wt-st-n'))map.addLayer({id:'wt-st-n',type:'symbol',source:'wt-st',layout:{'text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':11,'text-max-width':8,'text-variable-anchor':['right','left','top','bottom'],'text-radial-offset':0.6,'text-justify':'auto','symbol-sort-key':['get','k'],'text-padding':2},paint:{'text-color':'#ffffff','text-halo-color':'rgba(8,11,15,.92)','text-halo-width':1.4,'text-opacity':['get','o']}});
}
var PAIS=null;// 1.8.0: nomes de países e continentes
function poePaises(){if(PAIS){var q=map.getSource('wt-pais');if(q)q.setData(PAIS);return}
  fetch(BASE+'nomes-paises-2.json').then(function(r){if(!r.ok)throw new Error(r.status);return r.json()}).then(function(j){PAIS={type:'FeatureCollection',features:j.map(function(o){return {type:'Feature',geometry:{type:'Point',coordinates:o.p},properties:{k:o.k,z:o.z,s:o.s,n:o.n[L]}}})};var q=map.getSource('wt-pais');if(q)q.setData(PAIS)}).catch(function(){})}
function vazioAn(){return {type:'FeatureCollection',features:[]}}
function partes(it){return it.p?[]:it.g}
function geoRota(it){var ps=it.g,seg=[],tot=0;ps.forEach(function(l,pi){for(var k=1;k<l.length;k++){var a=l[k-1],b=l[k],dx=(b[0]-a[0])*Math.cos((a[1]+b[1])*Math.PI/360),dy=b[1]-a[1],d=Math.sqrt(dx*dx+dy*dy);seg.push([pi,k,d]);tot+=d}});return {ps:ps,seg:seg,tot:tot}}
function durRota(it){if(!it.g)return 0;if(it._d==null)it._d=Math.max(4000,Math.min(60000,geoRota(it).tot*125));return it._d}
function corteRota(e,f){var alvo=e.tot*f,acc=0,out=[],cab=null,ps=e.ps;
  for(var pi=0;pi<ps.length;pi++)out.push([ps[pi][0]]);
  for(var j=0;j<e.seg.length;j++){var g=e.seg[j],l=ps[g[0]],a=l[g[1]-1],b=l[g[1]];
    if(acc+g[2]<=alvo){out[g[0]].push(b);acc+=g[2];cab=b}
    else{var r=g[2]?(alvo-acc)/g[2]:0;if(r>0){cab=[a[0]+(b[0]-a[0])*r,a[1]+(b[1]-a[1])*r];out[g[0]].push(cab)}break}}
  out=out.filter(function(l){return l.length>1});var fs=[];
  if(out.length)fs.push({type:'Feature',geometry:{type:'MultiLineString',coordinates:out},properties:{k:'l',c:e.c,o:e.o==null?1:e.o}});
  if(f<=0)cab=ps[0][0];e.cab=cab;e.f=f;
  if(cab&&f<1)fs.push({type:'Feature',geometry:{type:'Point',coordinates:cab},properties:{k:'h',i:e.i,c:e.c,o:e.o==null?1:e.o}});return fs}
// desenha a rota i do começo ao fim; solo = rota escolhida pela pessoa (apaga as outras e fica desenhada)
function animaRota(i,dur,solo,atraso){var it=DATA.itens[i];if(!it||it.p||!map.getSource('wt-an-s'))return;
  if(solo)AN.L=[];AN.L=AN.L.filter(function(e){return e.i!==i});
  var e=geoRota(it);e.i=i;e.c=CROTA;e.t0=performance.now()+(atraso||0);e.dur=reduz?1:(dur||durRota(it));e.solo=!!solo;AN.L.push(e);anIds();
  if(!AN.raf)AN.raf=requestAnimationFrame(quadroAn)}
var FADE=1100;
// ---------- paradas da rota (1.7.2) ----------
var ST={i:-1,k:0,tr:[],vai:[],raf:0};// i = rota atual; k = paradas já mostradas; tr = hora em que cada uma apareceu; vai = paradas em fade
function stNome(v){return typeof v==='string'?v:(v[L]||v[0])}
function stAtual(i){if(ST.i===i)return;var ag=performance.now(),it=ST.i>=0&&DATA.itens[ST.i];
  if(it&&it.st&&ST.k)ST.vai.push({st:it.st.slice(0,ST.k),t0:ag});ST.i=i;ST.k=0;ST.tr=[];stDesenha()}
function stAvanca(f,t){var it=DATA.itens[ST.i];if(!it||!it.st)return;var n=ST.k;while(n<it.st.length&&it.st[n][2]<=f+1e-4){ST.tr[n]=t;n++}if(n!==ST.k){ST.k=n;stDesenha()}}
function stDesenha(){if(!ST.raf)ST.raf=requestAnimationFrame(stQuadro)}
function stQuadro(t){ST.raf=0;var src=map&&map.getSource('wt-st');if(!src)return;var fs=[],mais=false,it=ST.i>=0&&DATA.itens[ST.i];
  ST.vai=ST.vai.filter(function(v){var o=1-(performance.now()-v.t0)/FADE;if(o<=0)return false;mais=true;v.st.forEach(function(s,k){fs.push(stF(s,k,o))});return true});
  if(it&&it.st)for(var k=0;k<ST.k;k++){var o=reduz?1:Math.min(1,(performance.now()-(ST.tr[k]||0))/300);if(o<1)mais=true;fs.push(stF(it.st[k],k,Math.max(0,o)))}
  src.setData({type:'FeatureCollection',features:fs});if(mais)ST.raf=requestAnimationFrame(stQuadro)}
function stF(s,k,o){return {type:'Feature',geometry:{type:'Point',coordinates:[s[0],s[1]]},properties:{n:stNome(s[3]),k:k,o:Math.round(o*100)/100}}}
function quadroAn(t){AN.raf=0;var src=map&&map.getSource('wt-an-s');if(!src){AN.L=[];return}var fs=[],acabou=false;
  AN.L=AN.L.filter(function(e){var x=Math.max(0,Math.min(1,(t-e.t0)/e.dur)),f=x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;
    if(!e.fade0&&t>=e.t0+e.dur+500)e.fade0=t;// 1.6.9: terminou de desenhar → a linha grossa some e fica só a linha fina
    e.o=e.fade0?Math.max(0,1-(t-e.fade0)/FADE):1;if(e.fade0&&e.o<=0){acabou=true;return false}
    if(e.i===ST.i&&!e.fade0)stAvanca(f,t);fs=fs.concat(corteRota(e,f));return true});
  src.setData({type:'FeatureCollection',features:fs});if(acabou){anIds();if(DATA&&ui.r)aplicaAno()}
  if(AN.L.some(function(e){return !e.fade0||t-e.fade0<FADE}))AN.raf=requestAnimationFrame(quadroAn)}
function anIds(){AN.ids=AN.L.filter(function(e){return !e.solo}).map(function(e){return e.i})}
function paraAn(){cancelAnimationFrame(AN.raf);AN.raf=0;AN.L=[];AN.ids=[];var src=map&&map.getSource('wt-an-s');if(src)src.setData(vazioAn())}
function tiraCamadas(){cancelAnimationFrame(ST.raf);ST={i:-1,k:0,tr:[],vai:[],raf:0};cancelAnimationFrame(AN.raf);AN.raf=0;AN.L=[];AN.ids=[];cancelAnimationFrame(puRaf);PU=[];['wt-st-n','wt-st-p','wt-rn','wt-oc','wt-ct','wt-pa','wt-nome','wt-phit','wt-hit','wt-pu','wt-p','wt-an-h','wt-an','wt-an-c','wt-sel','wt-l','wt-lc','wt-brilho'].forEach(function(id){if(map.getLayer(id))map.removeLayer(id)});['wt','wt-an-s','wt-rot','wt-pu','wt-st','wt-pais'].forEach(function(id){if(map.getSource(id))map.removeSource(id)})}
function mantemOculto(){if(!ativo||mantemOculto.em)return;mantemOculto.em=true;try{map.getStyle().layers.forEach(function(l){if(CONTEUDO.test(l.id)){var v=map.getLayoutProperty(l.id,'visibility')||'visible';if(v!=='none'){visAntes[l.id]=v;map.setLayoutProperty(l.id,'visibility','none')}}})}catch(e){}mantemOculto.em=false}
function escondeConteudo(){visAntes={};map.getStyle().layers.forEach(function(l){if(CONTEUDO.test(l.id)){visAntes[l.id]=map.getLayoutProperty(l.id,'visibility')||'visible';map.setLayoutProperty(l.id,'visibility','none')}})}
function mostraConteudo(){Object.keys(visAntes).forEach(function(id){if(map.getLayer(id))map.setLayoutProperty(id,'visibility',visAntes[id])});visAntes={}}

function camF(){return CAM==='tudo'?null:CAM==='rotas'?['==',['get','ln'],1]:['any',['==',['get','th'],CAM],['in',','+CAM+',',['get','t2']]]}
function passa(it){return CAM==='tudo'||(CAM==='rotas'?!it.p:(it.th===CAM||temSec(it,CAM)))}
function com(){var a=['all'].concat([].slice.call(arguments)),f=camF();if(f)a.push(f);return a}
function loPer(){return PER?PER.a:-1e9}
function seqEv(){if(EVS)return EVS;var S=[];for(var i=0;i<DATA.itens.length;i++){var it=DATA.itens[i];if(!passa(it))continue;if(PER&&(it.y2<PER.a||it.y>PER.b))continue;S.push(i)}EVS={S:S,y:S.map(function(i){return DATA.itens[i].y})};return EVS}
function ultimoAte(y){var Y=seqEv().y,lo=0,hi=Y.length-1,r=-1;while(lo<=hi){var m=(lo+hi)>>1;if(Y[m]<=y){r=m;lo=m+1}else hi=m-1}return r}
var RECENTES=10;
function yRotas(n){for(var i=ultimoIdx();i>=0;i--){var it=DATA.itens[i];if(it.g&&passa(it)&&--n<=0)return it.y-0.001}return -1e9}// ano da n-ésima rota mais recente
function ultimoIdx(){var i=0;while(i<DATA.itens.length&&DATA.itens[i].y<=ano)i++;return i-1}
function y0Ev(){var k=ultimoAte(ano);if(k<0)return ano;var Y=seqEv().y;return Y[Math.max(0,k-RECENTES+1)]}
function aplicaAno(){
  if(!(tocando&&PL))ano=p2y(pos);var w=janela(pos),lo=loPer(),y0=PER&&!tocando?lo-0.001:Math.max(y0Ev(),lo)-0.001;
  var ate=['<=',['get','y'],ano],dep=['>=',['get','y2'],lo],rec=['>=',['get','y2'],y0];
  var nAn=['!',['in',['get','i'],['literal',AN.ids||[]]]];
  map.setFilter('wt-l',com(['==',['get','ln'],1],ate,dep,nAn));if(map.getLayer('wt-lc'))map.setFilter('wt-lc',['==',['get','i'],-1]);
  var recL=tocando?['==',['get','i'],-1]:rec;
  map.setFilter('wt-brilho',['==',['get','i'],-1]);
  map.setFilter('wt-p',com(['==',['get','ln'],0],ate,dep));
  map.setPaintProperty('wt-l','line-opacity',['case',recL,0.55,0.13]);
  map.setPaintProperty('wt-l','line-color',['case',recL,['get','c'],'#93a4b8']);
  map.setPaintProperty('wt-l','line-width',['interpolate',['linear'],['zoom'],1,['case',recL,0.9,0.6],6,['case',recL,1.6,1.1]]);
  map.setPaintProperty('wt-brilho','line-opacity',0.6);
  map.setPaintProperty('wt-p','circle-opacity',['case',rec,['-',1,['*',0.45,['get','fz']]],0.16]);
  map.setPaintProperty('wt-p','circle-stroke-opacity',['case',rec,1,0.12]);
  map.setPaintProperty('wt-p','circle-radius',['case',rec,['+',['*',['get','fz'],6],2,['*',0.8,['get','imp']]],['+',['*',['get','fz'],3],1.5]]);
  var n=0;for(var i=0;i<DATA.itens.length;i++){var it=DATA.itens[i];if(it.y>ano)break;if(it.y2>=lo&&passa(it))n++}
  ui.ano.textContent=PER&&!tocando?anoTxt(PER.a)+' – '+anoTxt(PER.b):anoTxt(ano);ui.r.value=String(Math.round(pos));ui.r.setAttribute('aria-valuetext',anoTxt(ano));
  map.setFilter('wt-hit',com(['==',['get','ln'],1],ate,dep));map.setFilter('wt-phit',com(['==',['get','ln'],0],ate,dep));
  var cheios=(AN.L||[]).filter(function(e){return !e.fade0}).map(function(e){return e.i});if(sel!=null)cheios.push(sel);
  map.setFilter('wt-nome',['any',['in',['get','i'],['literal',cheios]],com(ate,rec,['>=',['get','imp'],innerWidth<600?4:3])]);
  map.setLayoutProperty('wt-nome','text-field',['case',['in',['get','i'],['literal',cheios]],['get','nf'],['get','n']]);
  if(map.getLayer('wt-rn'))map.setFilter('wt-rn',['any',['==',['get','i'],sel!=null?sel:-1],com(['==',['get','ln'],1],ate,dep,nAn,['any',['>=',['get','y'],yRotas(12)],['>=',['zoom'],3]])]);
  ui.cnt.textContent=(PER&&!tocando?anoTxt(PER.a)+' – '+anoTxt(PER.b):s('ate')+' '+anoTxt(ano))+': '+n+' '+S.n[L][n==1?0:1];
  pulsa();legenda(w);
  if(ultimoAnoUrl!==Math.round(ano)){ultimoAnoUrl=Math.round(ano);clearTimeout(aplicaAno.t);aplicaAno.t=setTimeout(urlPoe,400)}
}
// ---------- pulsos: o fato pisca no lugar quando a régua passa pela data ----------
function ponto(it){return it.p||it.g[0][0]}
function visivel(c){var m=map.getCenter(),r=Math.PI/180,a=c[1]*r,b=m.lat*r,d=(c[0]-m.lng)*r;return Math.sin(a)*Math.sin(b)+Math.cos(a)*Math.cos(b)*Math.cos(d)>0.3}
function pulsa(){
  var a=anoAnt;anoAnt=ano;if(a==null||ano<=a||!tocando&&!PER&&y2p(ano)-y2p(a)>60)return;
  var novos=[];for(var i=0;i<DATA.itens.length;i++){var it=DATA.itens[i];if(it.y>ano)break;if(it.y>a&&it.y>=loPer()&&passa(it)&&!(tocando&&PL&&PL.cam&&PL.cam.i===i))novos.push(i)}
  if(!novos.length)return;novos.sort(function(x,y){return DATA.itens[y].imp-DATA.itens[x].imp});
  var agora=performance.now(),vagas=Math.max(0,6-PU.length),mudou=false;
  novos.forEach(function(i){var c=ponto(DATA.itens[i]);if(visivel(c)){if(vagas>0&&!reduz){PU.push({i:i,c:c,cor:cor(DATA.itens[i]),t0:agora});vagas--;mudou=true}}else{LADO.push({i:i,t:Date.now()})}});
  ladoUI();if(mudou&&!puRaf)puRaf=requestAnimationFrame(quadroPu)}
function quadroPu(t){puRaf=0;var src=map.getSource('wt-pu');if(!src){PU=[];return}var fs=[];
  PU=PU.filter(function(p){return t-p.t0<2200});
  PU.forEach(function(p){[0,0.4].forEach(function(o){var r=(t-p.t0)/1800-o;if(r>=0&&r<=1)fs.push({type:'Feature',geometry:{type:'Point',coordinates:p.c},properties:{r:r,c:p.cor}})})});
  src.setData({type:'FeatureCollection',features:fs});if(PU.length)puRaf=requestAnimationFrame(quadroPu)}
function ladoUI(){if(!ui.lado)return;var t=Date.now();LADO=LADO.filter(function(x){return t-x.t<12000&&!visivel(ponto(DATA.itens[x.i]))});
  var n=LADO.length;ui.lado.hidden=!n;if(n)ui.lado.textContent='↻ '+n+' '+S.lado[L][n==1?0:1]}
function vaiLado(){if(!LADO.length)return;var m=LADO.slice().sort(function(a,b){return DATA.itens[b.i].imp-DATA.itens[a.i].imp||b.t-a.t})[0];
  map.easeTo({center:ponto(DATA.itens[m.i]),duration:reduz?0:1600});LADO=[];ladoUI()}
function camTxt(it){var tm=TEMA[it.th],t2=(it.th2||[]).filter(function(k){return TEMA[k]&&k!==it.th}).map(function(k){return ' · '+TEMA[k][1][L]}).join('');return {n:(it.p?'':s('rotaDe')+' · ')+(tm?tm[1][L]:s('rotas'))+t2,c:it.p?(tm?tm[0]:CORP):CROTA}}
function poeAgora(i){if(ui.agora.hidden){ui.agora.hidden=false;evitaJa()}if(i===agoraI)return;var novo=agoraI<0;agoraI=i;FIO.troca=true;var it=DATA.itens[i];
  var poe=function(){if(agoraI!==i||!ui.agora)return;var ct=camTxt(it);ui.agoraA.textContent=it.per?it.per[L]:anoTxt(it.y);ui.agoraT.textContent=it.t[L];ui.agoraC.lastChild.textContent=ct.n;ui.agoraC.firstChild.style.background=ct.c;
    ui.agora.setAttribute('aria-label',s('agora')+': '+ui.agoraA.textContent+', '+it.t[L]+' ('+ct.n+')');ui.agora.classList.remove('troca');evitaJa()};
  clearTimeout(poeAgora.t);if(novo||reduz)poe();else{ui.agora.classList.add('troca');poeAgora.t=setTimeout(poe,160)}}
function tiraAgora(){if(!ui.agora.hidden){ui.agora.hidden=true;evitaJa()}agoraI=-1}
function legenda(w){if(!ui.agora)return;if(tocando&&PL&&PL.k>0){poeAgora(PL.S[PL.k-1]);return}
  if(sel!=null){poeAgora(sel);return}
  if(FOCO!=null){poeAgora(FOCO);return}
  var y0=Math.max(y0Ev(),loPer()),best=-1,bi=null;
  for(var i=0;i<DATA.itens.length;i++){var it=DATA.itens[i];if(it.y>ano)break;if(it.y2>=y0&&passa(it)){var sc=it.imp*1e7+it.y;if(sc>best){best=sc;bi=i}}}
  if(bi==null){tiraAgora();return}poeAgora(bi)}
// ---------- linha ("elástico") da caixinha até o lugar no globo ----------
var FIO={raf:0,x:null,y:null,op:0,t:0,troca:false,hi:-2};
// rota em desenho do fato da caixinha: devolve a entrada da animação enquanto a ponta anda
function cabeca(i){for(var k=0;k<(AN.L||[]).length;k++){var e=AN.L[k];if(e.i===i&&e.cab&&!e.fade0&&e.f<1)return e}return null}
function ancora(i){var it=DATA.itens[i];if(!it)return null;if(it.p)return it.p;
  for(var k=0;k<(AN.L||[]).length;k++){var e=AN.L[k];if(e.i===i&&e.cab&&!e.fade0)return e.cab}
  var l=it.g[it.g.length-1];return l[l.length-1]}
function longe(c){var m=map.getCenter(),r=Math.PI/180,a=c[1]*r,b=m.lat*r,d=(c[0]-m.lng)*r;return Math.sin(a)*Math.sin(b)+Math.cos(a)*Math.cos(b)*Math.cos(d)<0.087}// > ~85° do centro
// a bolinha da ponta do fato da caixinha sai da camada wt-an-h e é desenhada no SVG, no mesmo ponto da linha (sem atraso do mapa)
function cabecaSvg(i){if(FIO.hi===i)return;FIO.hi=i;try{map.setFilter('wt-an-h',i>=0?['all',['==',['get','k'],'h'],['!=',['get','i'],i]]:['==',['get','k'],'h'])}catch(e){}}
function fio(t){FIO.raf=0;if(!ativo||!ui.fio)return;FIO.raf=requestAnimationFrame(fio);if(performance.now()-(FIO.rt||0)<60)return;fioQuadro(t)}// com o mapa parado, o próprio laço desenha
function fioRender(){if(ativo&&ui.fio){FIO.rt=performance.now();fioQuadro(FIO.rt)}}// chamado no 'render' do mapa: mesma câmera do quadro desenhado
function fioQuadro(t){
  var dt=FIO.t?Math.max(0,Math.min(100,t-FIO.t)):16;FIO.t=t;var svg=ui.fio,sr=svg.getBoundingClientRect(),vis=false,E=null,S=null,cb=null,H=null;
  if(agoraI>=0&&sr.width){cb=cabeca(agoraI);var c=cb?cb.cab:ancora(agoraI);
    if(c&&!longe(c)){var mr=map.getContainer().getBoundingClientRect(),q=map.project(c),x=q.x+mr.left-sr.left,y=q.y+mr.top-sr.top;
      if(x>=0&&y>=0&&x<=sr.width&&y<=sr.height){if(cb)H=[x,y];
        if(ui.agora&&!ui.agora.hidden&&!document.documentElement.classList.contains('wt-agoff')){var br=ui.agora.getBoundingClientRect(),bx0=br.left-sr.left,bx1=br.right-sr.left,by0=br.top-sr.top,by1=br.bottom-sr.top;
          if(!(x>bx0-6&&x<bx1+6&&y>by0-6&&y<by1+6)){E=[x,y];vis=true;S=y<by0?[Math.max(bx0+10,Math.min(bx1-4,x)),by0]:[bx1,Math.max(by0+8,Math.min(by1-8,y))]}}}}}
  // bolinha da ponta: no SVG quando a ponta está à vista; senão volta para a camada do mapa
  if(H){cabecaSvg(agoraI);ui.fioH.setAttribute('cx',H[0].toFixed(1));ui.fioH.setAttribute('cy',H[1].toFixed(1));ui.fioH.setAttribute('stroke',cb.c||CROTA);ui.fioH.style.display=''}
  else{cabecaSvg(-1);ui.fioH.style.display='none'}
  var k=1-Math.exp(-dt/90);
  if(FIO.troca||FIO.x==null||H){if(E){FIO.x=E[0];FIO.y=E[1]}if(FIO.troca){FIO.op=0;FIO.troca=false}}// ponta andando: sem suavizar
  else if(E){FIO.x+=(E[0]-FIO.x)*k;FIO.y+=(E[1]-FIO.y)*k}
  FIO.op+=((vis?1:0)-FIO.op)*(1-Math.exp(-dt/140));if(FIO.op<0.02&&!vis){ui.fioG.style.opacity='0';return}
  ui.fioG.style.opacity=String(Math.round(FIO.op*100)/100);if(!S)return;
  var ex=FIO.x,ey=FIO.y,dx=ex-S[0],dy=ey-S[1],cx=S[0]+dx*0.5+dy*0.18,cy=S[1]+dy*0.5-dx*0.18;// curva suave
  ui.fioP.setAttribute('d','M'+S[0].toFixed(1)+' '+S[1].toFixed(1)+'Q'+cx.toFixed(1)+' '+cy.toFixed(1)+' '+ex.toFixed(1)+' '+ey.toFixed(1));
  ui.fioA.setAttribute('cx',S[0].toFixed(1));ui.fioA.setAttribute('cy',S[1].toFixed(1));ui.fioB.setAttribute('cx',ex.toFixed(1));ui.fioB.setAttribute('cy',ey.toFixed(1))}
function fioMexe(){if(ativo&&ui.fio&&!FIO.raf)FIO.raf=requestAnimationFrame(fio)}
function urlPoe(){try{var u=new URL(location.href);u.searchParams.set('modo','tempo');u.searchParams.set('ano',String(Math.round(ano)));if(CAM!=='tudo')u.searchParams.set('camada',CAM);else u.searchParams.delete('camada');if(PER){u.searchParams.set('de',String(PER.a));u.searchParams.set('ate',String(PER.b))}else{u.searchParams.delete('de');u.searchParams.delete('ate')}if(sel!=null)u.searchParams.set('fato',DATA.itens[sel].id);else u.searchParams.delete('fato');history.replaceState(history.state,'',u.pathname+u.search+u.hash)}catch(e){}}
function urlTira(){try{var u=new URL(location.href);['modo','ano','fato','camada','de','ate'].forEach(function(k){u.searchParams.delete(k)});history.replaceState(history.state,'',u.pathname+u.search+u.hash)}catch(e){}}

// ---------- interface ----------
function el(t,c,txt){var e=document.createElement(t);if(c)e.className=c;if(txt!=null)e.textContent=txt;return e}
function montaUI(){
  var alvo=document.querySelector('.wasmapa .mapa-area')||document.querySelector('.wasmapa .palco')||map.getContainer().parentElement;
  var bar=el('div','wt-bar');bar.setAttribute('role','region');bar.setAttribute('aria-label',s('titulo'));
  var top=el('div','wt-top');
  var tit=el('div','wt-tit',s('titulo'));
  ui.ano=el('div','wt-ano');ui.ano.setAttribute('aria-live','polite');
  ui.play=el('button','wt-b wt-play',s('play'));ui.play.type='button';ui.play.onclick=function(){tocando?para():toca()};
  var sair=el('button','wt-b',s('sairC'));sair.type='button';sair.title=s('sair');sair.setAttribute('aria-label',s('sair'));sair.onclick=function(){desliga()};
  ui.per=el('button','wt-b sm wt-perb',s('per'));ui.per.type='button';ui.per.setAttribute('aria-pressed','false');ui.per.onclick=function(){abrePer(ui.perp.hidden)};
  ui.giro=el('button','wt-b sm wt-giro',innerWidth<600?'↻':s('girar'));ui.giro.setAttribute('aria-label',s('girarT'));ui.giro.type='button';ui.giro.title=s('girarT');ui.giro.setAttribute('aria-pressed',String(GIRO));ui.giro.onclick=function(){GIRO=!GIRO;ui.giro.setAttribute('aria-pressed',String(GIRO))};
  ui.vel=el('select','wt-vel');ui.vel.setAttribute('aria-label',s('vel'));[0.25,0.5,1,2,3].forEach(function(v){var o=el('option',null,(L==1?String(v):String(v).replace('.',','))+'×');o.value=String(v);if(v===VEL)o.selected=true;ui.vel.appendChild(o)});
  ui.vel.onchange=function(){VEL=+ui.vel.value};ui.velL=el('label','wt-velL');ui.velL.append(el('span',null,s('vel')),ui.vel);
  var pv=el('button','wt-b wt-pv','⏮\uFE0E'),nx=el('button','wt-b wt-nx','⏭\uFE0E');pv.type=nx.type='button';pv.setAttribute('aria-label',s('ant'));pv.title=s('ant')+' (←)';nx.setAttribute('aria-label',s('prox'));nx.title=s('prox')+' (→)';
  pv.onclick=function(){passo(-1)};nx.onclick=function(){passo(1)};ui.pv=pv;ui.nx=nx;
  top.append(ui.ano,pv,ui.play,nx);rotPlay(false);
  ui.r=el('input','wt-r');ui.r.type='range';ui.r.min='0';ui.r.max='1000';ui.r.step='1';ui.r.setAttribute('aria-label',s('regua'));
  ui.r.addEventListener('input',function(){para();FOCO=null;pos=+ui.r.value;if(PER){pos=Math.max(y2p(PER.a),Math.min(y2p(PER.b),pos));ui.r.value=String(Math.round(pos))}aplicaAno()});
  ui.r.addEventListener('change',function(){if(tocando)return;clearTimeout(giraFato.t);giraFato.t=setTimeout(giraFato,250)});// 1.8.4: ao soltar a régua, o globo gira até o fato do ano
  var esc=el('div','wt-esc');ui.esc=esc;ui.marcas=function(){esc.innerHTML='';MARCAS.forEach(function(y){var sp=el('span',null,anoTxt(y));var pc=y2p(y)/10;sp.style.left=pc+'%';if(pc<5)sp.style.transform='none';else if(pc>95)sp.style.transform='translateX(-100%)';esc.appendChild(sp)});
  };ui.marcas();
  ui.cnt=el('div','wt-cnt');ui.lado=el('button','wt-lado');ui.lado.type='button';ui.lado.hidden=true;ui.lado.onclick=vaiLado;
  var rod=el('div','wt-rod');rod.append(ui.cnt,ui.lado);
  var dica=el('div','wt-dica',s('dica'));
  // camadas: uma por vez
  var cams=el('div','wt-cams');cams.setAttribute('role','group');cams.setAttribute('aria-label',s('camada'));ui.cams=[];
  [['tudo',s('tudo'),null],['rotas',s('rotas'),CROTA]].concat(ORDT.map(function(k){return [k,TEMA[k][1][L],TEMA[k][0]]})).forEach(function(c){
    var b=el('button','wt-cam');b.type='button';if(c[2]){var bo=el('i');bo.style.background=c[2];b.appendChild(bo)}b.appendChild(document.createTextNode(c[1]));
    b.setAttribute('aria-pressed',String(c[0]===CAM));b.dataset.c=c[0];b.onclick=function(){poeCam(c[0])};cams.appendChild(b);ui.cams.push(b)});
  // período de ida e volta
  var pp=el('div','wt-perp');pp.hidden=true;ui.perp=pp;
  ui.pa=el('input');ui.pa.type='number';ui.pa.step='1';ui.pa.setAttribute('aria-label',s('de'));
  ui.pb=el('input');ui.pb.type='number';ui.pb.step='1';ui.pb.setAttribute('aria-label',s('ate2'));
  var ok=el('button','wt-b sm',s('aplicar'));ok.type='button';ok.onclick=function(){poePer(+ui.pa.value,+ui.pb.value);abrePer(false)};
  var lp=el('button','wt-b sm',s('limpar'));lp.type='button';lp.onclick=function(){poePer(null);abrePer(false)};
  var dual=el('div','wt-dual');ui.da=el('input');ui.db=el('input');[ui.da,ui.db].forEach(function(r,k){r.type='range';r.min='0';r.max='1000';r.step='1';r.setAttribute('aria-label',k?s('ate2'):s('de'));dual.appendChild(r)});ui.dfx=el('b');dual.appendChild(ui.dfx);
  function sincDual(){var a=+ui.da.value,b=+ui.db.value;if(a>b){var t=a;a=b;b=t}ui.pa.value=String(Math.round(p2y(a)));ui.pb.value=String(Math.round(p2y(b)));ui.dfx.style.left=(a/10)+'%';ui.dfx.style.width=((b-a)/10)+'%'}
  ui.da.oninput=ui.db.oninput=sincDual;ui.da.onchange=ui.db.onchange=function(){poePer(+ui.pa.value,+ui.pb.value)};ui.sincDual=sincDual;
  [ui.pa,ui.pb].forEach(function(x){x.onkeydown=function(e){if(e.key==='Enter'){poePer(+ui.pa.value,+ui.pb.value);abrePer(false)}}});
  pp.append(el('span',null,s('de')),ui.pa,el('span',null,s('ate2')),ui.pb,ok,lp,dual,el('small',null,s('perDica')));
  var col=el('div','wt-col');col.append(ui.r,esc);var linha=el('div','wt-linha');linha.append(top,col);var base=el('div','wt-base');base.append(rod,dica);
  bar.append(linha,base);
  // painel da esquerda: camadas, período e opções
  ui.ajuda=el('button','wt-b wt-ajuda','? '+s('ajuda'));ui.ajuda.type='button';ui.ajuda.hidden=!window.wasTutorial;ui.ajuda.onclick=function(){if(window.wasTutorial&&wasTutorial.abrir){para();wasTutorial.abrir('cronologico')}};
  var irL=el('a','wt-b wt-irl','↗ '+s('irLinha'));irL.href=PRE+'/#linha-do-tempo';
  var lp=el('aside','wt-lp');lp.setAttribute('aria-label',s('camada'));ui.lp=lp;
  var hx=el('button','wt-x','‹');hx.type='button';hx.setAttribute('aria-label',s('fecharP'));hx.title=s('fecharP');hx.onclick=function(){abreLP(false)};
  lp.append(hx,el('h3',null,s('titulo')),el('h4',null,s('camada')),cams,el('h4',null,s('per')),ui.per,pp,el('h4',null,s('opcoes')),ui.velL,ui.giro,sair,irL,ui.ajuda);
  ui.per.textContent=s('per')+'…';ui.giro.textContent=s('girar');
  
  sair.textContent=s('sair');
  ui.lpb=el('button','wt-lpb','☰ '+s('abrirP'));ui.lpb.type='button';ui.lpb.onclick=function(){abreLP(true)};
  alvo.appendChild(lp);alvo.appendChild(ui.lpb);
  ui.agora=el('button','wt-agora');ui.agora.type='button';ui.agora.hidden=true;ui.agoraA=el('b');ui.agoraT=el('span');ui.agoraC=el('i');ui.agoraC.append(el('u'),document.createTextNode(''));ui.agora.append(ui.agoraA,ui.agoraT,ui.agoraC);
  var NS='http://www.w3.org/2000/svg',fv=document.createElementNS(NS,'svg');fv.setAttribute('class','wt-fio');fv.setAttribute('aria-hidden','true');fv.style.opacity='0';
  ui.fioP=document.createElementNS(NS,'path');ui.fioP.setAttribute('fill','none');ui.fioP.setAttribute('stroke','#c4372b');ui.fioP.setAttribute('stroke-width','1.5');ui.fioP.setAttribute('stroke-linecap','round');
  ui.fioA=document.createElementNS(NS,'circle');ui.fioA.setAttribute('r','2.5');ui.fioA.setAttribute('fill','#c4372b');ui.fioB=document.createElementNS(NS,'circle');ui.fioB.setAttribute('r','3.5');ui.fioB.setAttribute('fill','#c4372b');ui.fioB.setAttribute('stroke','#fff');ui.fioB.setAttribute('stroke-width','1.2');
  ui.fioG=document.createElementNS(NS,'g');ui.fioG.style.opacity='0';ui.fioG.append(ui.fioP,ui.fioA,ui.fioB);
  ui.fioH=document.createElementNS(NS,'circle');ui.fioH.setAttribute('r','6');ui.fioH.setAttribute('fill','#fff');ui.fioH.setAttribute('stroke-width','3');ui.fioH.style.display='none';
  fv.style.opacity='';fv.append(ui.fioG,ui.fioH);ui.fio=fv;FIO.x=null;FIO.op=0;FIO.t=0;FIO.hi=-2;
  ui.agora.onclick=function(){if(agoraI>=0){para();card(agoraI,true)}};
  alvo.appendChild(fv);alvo.appendChild(ui.agora);fioMexe();
  alvo.appendChild(bar);ui.bar=bar;ui.alvo=alvo;abreLP(lpDoca());
  var mede=ui.mede=function(){document.documentElement.style.setProperty('--wtb',bar.offsetHeight+'px');var sp=[].slice.call(esc.children),ult=-1e9;sp.forEach(function(x){x.style.visibility='visible'});sp.forEach(function(x,k){var r=x.getBoundingClientRect();if(!r.width)return;if(k&&k<sp.length-1&&r.left<ult+6){x.style.visibility='hidden';return}if(k===sp.length-1&&r.left<ult+6){var pv=sp[k-1];if(pv)pv.style.visibility='hidden'}ult=r.right});evita()};mede();if(window.ResizeObserver)new ResizeObserver(function(){evita()}).observe(ui.agora);if(window.ResizeObserver)new ResizeObserver(mede).observe(bar);else window.addEventListener('resize',mede);document.documentElement.classList.toggle('wt-folha',!ehPainel());
}
// legenda embaixo (1.6.4): sobe acima da ficha em folha (ou some no celular) e empurra para cima os botões que ela encostaria
function evita(){var h=document.documentElement;if(!ativo||!ui.agora)return;var m=innerWidth<=600,ab=12,off=false,ar=ui.alvo.getBoundingClientRect();
  if(ui.card&&h.classList.contains('wt-folha')){if(m)off=true;else ab=Math.round(ui.card.offsetHeight+10+10)}
  else if(ui.lpb&&!ui.lpb.hidden){var lr=ui.lpb.getBoundingClientRect();if(lr.width&&lr.bottom>ar.bottom-hb()-ab-60)ab=Math.max(ab,Math.round(ar.bottom-hb()-lr.top+8))}// no celular o ☰ fica embaixo: a caixinha sobe acima dele
  h.style.setProperty('--wtab',ab+'px');h.classList.toggle('wt-agoff',off);
  var ct=document.querySelector('.wasmapa .ctrl'),cr=0,cb=m?16:46;if(ct){var r=ct.getBoundingClientRect();if(r.width)cr=Math.max(0,Math.round(ar.right-r.left+8))}
  h.style.setProperty('--wtcr',cr+'px');
  var a=(!off&&!ui.agora.hidden)?ui.agora.getBoundingClientRect():null;// se mesmo assim a caixinha encostar nos botões do mapa, eles sobem
  if(a&&a.width&&ct){var rr=ct.getBoundingClientRect();if(rr.width&&rr.left<a.right+8)cb=Math.max(cb,ab+Math.round(a.height)+10)}
  h.style.setProperty('--wtcb',cb+'px')}
function evitaJa(){requestAnimationFrame(evita)}
function poeCam(c){FOCO=null;CAM=c;para();reguaCamada();if(ui.marcas){ui.marcas();var lo=p2y(0),hi=p2y(1000);if(ano<lo||ano>hi)ano=hi;pos=y2p(ano);anoAnt=ano;if(ui.mede)setTimeout(ui.mede,30)}(ui.cams||[]).forEach(function(b){var on=b.dataset.c===c;b.setAttribute('aria-pressed',String(on));if(on){var w=b.parentNode;w.scrollLeft=Math.max(0,b.offsetLeft-(w.clientWidth-b.offsetWidth)/2)}});RIT=null;EVS=null;anoAnt=ano;LADO=[];ladoUI();agoraI=-1;
  if(sel!=null&&!passa(DATA.itens[sel]))fechaCard();aplicaAno();urlPoe()}
function abrePer(abrir){ui.perp.hidden=!abrir;ui.per.setAttribute('aria-pressed',String(abrir||!!PER));
  if(abrir){var a=PER?PER.a:Math.round(Math.max(-1800000,ano-50)),b=PER?PER.b:Math.round(ano);ui.da.value=String(Math.round(y2p(a)));ui.db.value=String(Math.round(y2p(b)));ui.sincDual();ui.pa.value=String(a);ui.pb.value=String(b);ui.pa.focus()}}
function poePer(a,b){para();FOCO=null;RIT=null;EVS=null;LADO=[];
  if(a==null||isNaN(a)||isNaN(b)){PER=null}else{if(a>b){var t=a;a=b;b=t}a=Math.max(-1900000,Math.min(2026,a));b=Math.max(-1900000,Math.min(2026,b));PER={a:a,b:b};pos=y2p(b);anoAnt=a-0.01}
  ui.per.setAttribute('aria-pressed',String(!!PER||!ui.perp.hidden));agoraI=-1;aplicaAno();urlPoe()}
function lpDoca(){return innerWidth>=700}
function lw(){return ui.lp&&!ui.lp.hidden&&lpDoca()?LPW:0}
var LPW=200;
function abreLP(on){if(!ui.lp)return;if(ui.ajuda)ui.ajuda.hidden=!window.wasTutorial;ui.lp.hidden=!on;ui.lpb.hidden=on;var h=document.documentElement;h.style.setProperty('--wtl',LPW+'px');h.classList.toggle('wt-lp',on&&lpDoca());evitaJa();
  if(map&&ativo)quer({top:0,bottom:hb(),left:lw(),right:painel.r||0},400);if(on&&!lpDoca()){var b=ui.lp.querySelector('button');if(b)b.focus()}}
function ehPainel(){return innerWidth>=900||(innerWidth>=700&&innerWidth>innerHeight)}
var PADW=null;
function quer(pd,ms){PADW=pd;if(!ms||reduz)map.setPadding(pd);else map.easeTo({padding:pd,duration:ms})}
function padPasso(real){if(!PADW)return null;var p=map.getPadding(),a=1-Math.exp(-real/220),o={},muda=false;['top','bottom','left','right'].forEach(function(k){var v=p[k]||0,w=PADW[k]||0;if(Math.abs(w-v)>0.5){o[k]=v+(w-v)*a;muda=true}else o[k]=w});return muda?o:null}
function vigiaPad(){if(!ativo||!map||!PADW||tocando||map.isMoving())return;var p=map.getPadding();if(['top','bottom','left','right'].some(function(k){return Math.abs((p[k]||0)-(PADW[k]||0))>2}))map.easeTo({padding:PADW,duration:reduz?0:450})}
function hb(){return ui.bar?ui.bar.offsetHeight:80}
function largPainel(){return Math.round(Math.min(230,Math.max(190,innerWidth*0.17)))}
function fechaGaveta(){var pl=document.querySelector('.wasmapa section.palco');if(pl&&pl.classList.contains('gaveta')){var fg=document.querySelector('.wasmapa .fechar-gaveta');if(fg)fg.click()}}
function painel(on,ja){var h=document.documentElement,w=largPainel();h.classList.toggle('wt-folha',!ehPainel());on=!!on&&ehPainel();
  if(on){h.style.setProperty('--wtp',w+'px');h.classList.add('wt-pn')}else h.classList.remove('wt-pn');
  if(map&&painel.r!==(on?w:0)){painel.r=on?w:0;var pd={top:0,bottom:hb(),left:lw(),right:painel.r};quer(pd,ja?0:500)}}
function fechaCard(){if(ui.card){ui.card.remove();ui.card=null;evitaJa();setTimeout(function(){if(!ui.card){painel(false);if(voaPara.pad){voaPara.pad=false;painel.r=0;quer({top:0,bottom:hb(),left:lw(),right:0},500)}}},0)}var tinha=sel!=null;if(tinha&&ST.i===sel&&!tocando)stAtual(-1);sel=null;if(map.getLayer('wt-sel'))map.setFilter('wt-sel',['==',['get','i'],-1]);if(tinha)paraAn();if(ui.agora&&agoraI>=0)ui.agora.hidden=false;if(DATA&&ui.r)aplicaAno();urlPoe()}
function giraFato(){if(!ativo||tocando||mexendo||sel!=null)return;var i=agoraI;if(i<0)return;var c=centro(DATA.itens[i]);if(!visivel(c)||Math.abs(((c[0]-map.getCenter().lng+540)%360)-180)>25)map.easeTo({center:[c[0],Math.max(-35,Math.min(35,c[1]))],duration:reduz?0:1400})}
function voaPara(bx){var c=null;try{c=map.cameraForBounds([[bx[0],bx[1]],[bx[2],bx[3]]],{padding:pad(),maxZoom:2.5})}catch(e){}
  if(!c){c={center:[(bx[0]+bx[2])/2,(bx[1]+bx[3])/2],zoom:0}}
  // No globo, o MapLibre amplia o planeta perto dos polos (zoom igual ao da escala de Mercator naquela latitude).
  // Por isso trabalhamos com o "zoom equivalente no equador" e compensamos pela latitude do centro.
  var lat=Math.max(-85,Math.min(85,c.center.lat!=null?c.center.lat:c.center[1])),k=Math.log2(Math.cos(lat*Math.PI/180)),zeq=(c.zoom||0)-k;
  zeq=Math.max(zMinEq(),Math.min(2.5,zeq));var pd=pad();pd.top=Math.max(20,pd.top-40);pd.bottom=Math.max(hb()+20,pd.bottom-40);pd.left=lw();pd.right=ehPainel()?largPainel():0;voaPara.pad=true;
  map.easeTo({center:c.center,zoom:zeq+k,bearing:0,padding:(PADW=pd),duration:reduz?0:1400})}
function zMinEq(){return (liga.minZ!=null?liga.minZ:2)-0.25}
function pad(){if(ehPainel())return {top:70,bottom:hb()+60,left:40,right:40};var b=hb()+10;return {top:96,bottom:Math.round(b+innerHeight*0.36+16),left:24,right:innerWidth<600?24:130}}
function card(i,voa){
  fechaCard();sel=i;var it=DATA.itens[i];
  map.setFilter('wt-sel',['==',['get','i'],i]);stAtual(it.p?-1:i);animaRota(i,null,true);aplicaAno();
  var c=el('div','wt-card');c.setAttribute('role','dialog');c.setAttribute('aria-label',it.t[L]);
  var x=el('button','wt-x','×');x.type='button';x.setAttribute('aria-label',s('fechar'));x.onclick=fechaCard;
  c.append(x,el('h3',null,it.t[L]));
  var per=it.per?it.per[L]:it.d?it.d.split('-').reverse().join('/'):anoTxt(it.y);
  c.appendChild(el('div','wt-per',per));
  if(it.x&&it.x[L]&&it.x[L]!==it.t[L])c.appendChild(el('p',null,it.x[L]));
  var a1=el('a',null,s('linha'));a1.href=PRE+'/#lt-'+encodeURIComponent(it.id);c.appendChild(a1);
  var a2=el('a',null,s('verMapa'));a2.href='#';a2.onclick=function(e){e.preventDefault();var b=caixa(it);desliga(function(){map.fitBounds([[b[0],b[1]],[b[2],b[3]]],{padding:80,maxZoom:6,duration:reduz?0:1400})})};c.appendChild(a2);
  ui.alvo.appendChild(c);ui.card=c;painel(true,!!voa);urlPoe();evitaJa();
  if(voa)voaPara(caixa(it));
}
function clique(e){var b=TOQUE?18:8,f=map.queryRenderedFeatures([[e.point.x-b,e.point.y-b],[e.point.x+b,e.point.y+b]],{layers:['wt-nome','wt-rn','wt-phit','wt-hit']});
  if(!f.length)return;var vis={},lista=[],y0=ano-janela(pos);
  f.forEach(function(x){var i=x.properties.i;if(vis[i])return;vis[i]=1;var it=DATA.itens[i];lista.push({i:i,r:(it.y2>=y0?100:0)+it.imp*10+(x.layer.id==='wt-nome'||x.layer.id==='wt-rn'?50:0),y:it.y})});
  lista.sort(function(a,b){return b.r-a.r||b.y-a.y});para();
  var top=lista.filter(function(x){return x.r>=lista[0].r-60}).slice(0,6);
  if(top.length<2||lista[0].r-(top[1]?top[1].r:0)>=50){card(lista[0].i,true);return}
  escolhe(top.map(function(x){return x.i}))}
function escolhe(ids){fechaCard();var c=el('div','wt-card');c.setAttribute('role','dialog');c.setAttribute('aria-label',s('qual'));
  var x=el('button','wt-x','×');x.type='button';x.setAttribute('aria-label',s('fechar'));x.onclick=fechaCard;
  c.append(x,el('h3',null,s('qual')));var ul=el('ul');
  ids.forEach(function(i){var it=DATA.itens[i],li=el('li'),bt=el('button');bt.type='button';bt.textContent=it.t[L];var sm=el('small',null,it.per?it.per[L]:anoTxt(it.y));bt.appendChild(sm);bt.onclick=function(){card(i,true)};li.appendChild(bt);ul.appendChild(li)});
  c.appendChild(ul);ui.alvo.appendChild(c);ui.card=c;painel(true);evitaJa();var p=c.querySelector('li button');if(p)p.focus()}
function cursorOn(){map.getCanvas().style.cursor='pointer'}function cursorOff(){map.getCanvas().style.cursor=''}

// ---------- reprodução ----------
function ritmo(){EVS=null;seqEv();RIT=1}
function slot(it){return it.p?3500:Math.max(900,durRota(it)*0.5)}
function distAng(a,b){var r=Math.PI/180,x=Math.sin(a[1]*r)*Math.sin(b[1]*r)+Math.cos(a[1]*r)*Math.cos(b[1]*r)*Math.cos((a[0]-b[0])*r);return Math.acos(Math.max(-1,Math.min(1,x)))/r}
// ---------- câmera da reprodução (1.6.6): centra cada fato no globo visível ----------
function v3(c){var r=Math.PI/180,a=c[1]*r,b=c[0]*r;return [Math.cos(a)*Math.cos(b),Math.cos(a)*Math.sin(b),Math.sin(a)]}
function ll(v){var n=Math.sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2])||1;return [Math.atan2(v[1],v[0])*180/Math.PI,Math.max(-84,Math.min(84,Math.asin(Math.max(-1,Math.min(1,v[2]/n)))*180/Math.PI))]}
function slerp(a,b,f){var A=v3(a),B=v3(b),d=Math.acos(Math.max(-1,Math.min(1,A[0]*B[0]+A[1]*B[1]+A[2]*B[2]))),sn=Math.sin(d);
  if(d<1e-6)return [b[0],Math.max(-84,Math.min(84,b[1]))];if(sn<1e-3){var dl=((b[0]-a[0]+540)%360)-180;return [a[0]+dl*f,a[1]+(b[1]-a[1])*f]}
  var p=Math.sin((1-f)*d)/sn,q=Math.sin(f*d)/sn;return ll([A[0]*p+B[0]*q,A[1]*p+B[1]*q,A[2]*p+B[2]*q])}
function kLat(lat){return Math.log2(Math.cos(Math.max(-84,Math.min(84,lat))*Math.PI/180))}
function zEqAgora(){return map.getZoom()-kLat(map.getCenter().lat)}
// alvo da câmera: centro (média esférica dos pontos da rota) e "zoom no equador" que mostra a rota inteira
function camAlvo(it){var z0=zMinEq(),zb=liga.minZ!=null?liga.minZ:z0+0.25;if(it.p)return {c:it.p,zeq:zb+1,follow:false};// ponto: 1 nível acima do globo inteiro
  var ps=[].concat.apply([],it.g),s=[0,0,0];ps.forEach(function(q){var v=v3(q);s[0]+=v[0];s[1]+=v[1];s[2]+=v[2]});
  var c=ll(s),mr=0;ps.forEach(function(q){mr=Math.max(mr,distAng(c,q))});
  var cn=map.getContainer(),pd=PADW||map.getPadding(),av=0.5*Math.min(cn.clientWidth-(pd.left||0)-(pd.right||0),cn.clientHeight-(pd.top||0)-(pd.bottom||0))/2,th=Math.max(8,mr);
  var zeq=th>=88?z0:Math.log2(2*Math.PI*Math.max(60,av)/(512*Math.sin(th*Math.PI/180)));
  return {c:c,zeq:Math.max(z0,Math.min(4,zeq)),follow:mr>30}}
// devolve o tempo do fato (em ms de reprodução): pontos = giro + pulso (3,5 s no total); rotas = giro + desenho inteiro + pausa curta
function dispara(i){var it=DATA.itens[i];if(sel!=null)return slot(it);
  var c=map.getCenter(),a=[c.lng,c.lat],A=camAlvo(it),z0=zEqAgora(),dist=distAng(a,A.c),g=reduz?0:Math.min(2000,900+Math.min(700,dist*7)+150*Math.abs(A.zeq-z0));
  stAtual(it.p?-1:i);PL.cam={i:i,a:a,za:z0,b:A.c,zb:A.zeq,g:g,dist:dist,follow:A.follow,pt:!!it.p,fim:false,pulsou:false};
  if(it.p)return Math.max(3500,g+2600);
  var d=durRota(it),ag=performance.now();AN.L.forEach(function(e){if(!e.solo&&!e.fade0&&e.i!==i)e.fade0=ag});
  animaRota(i,d/VEL,false,g/VEL);return g+d+600}
function pulsoJa(i){var it=DATA.itens[i];if(reduz||!it||!it.p)return;PU.push({i:i,c:it.p,cor:cor(it),t0:performance.now()});if(!puRaf)puRaf=requestAnimationFrame(quadroPu)}
// ---------- Anterior / Próximo (1.6.7) ----------
function passo(d){if(!DATA||!ativo)return;
  if(tocando&&PL){var k=d>0?PL.k:PL.k-2;k=Math.max(0,Math.min(PL.S.length-1,k));PL.k=k;PL.tk=PL.dur;return}// a reprodução dispara esse fato no próximo quadro
  if(ui.card)fechaCard();EVS=null;var S=seqEv().S;if(!S.length)return;
  var cur=FOCO!=null?S.indexOf(FOCO):agoraI>=0?S.indexOf(agoraI):-1,k;
  if(cur>=0)k=cur+d;else{var u=ultimoAte(ano);k=d>0?u+1:Math.max(0,u)}
  k=Math.max(0,Math.min(S.length-1,k));mostraUm(S[k])}
// mostra um fato só, parado: centra (mesma câmera da reprodução), desenha a rota ou pisca o ponto
function mostraUm(i){var it=DATA.itens[i];FOCO=i;stAtual(it.p?-1:i);pos=y2p(Math.min(2026,it.y+0.01));ano=p2y(pos);anoAnt=ano;
  var ag=performance.now();AN.L.forEach(function(e){if(!e.solo&&!e.fade0&&e.i!==i)e.fade0=ag});
  var c=map.getCenter(),A=camAlvo(it),z0=zEqAgora(),dist=distAng([c.lng,c.lat],A.c),g=reduz?0:Math.min(2000,900+Math.min(700,dist*7)+150*Math.abs(A.zeq-z0));
  clearTimeout(mostraUm.t);
  if(it.p){mostraUm.t=setTimeout(function(){if(ativo&&FOCO===i)pulsoJa(i)},g/VEL)}else animaRota(i,durRota(it)/VEL,false,g/VEL);
  aplicaAno();urlPoe();
  map.easeTo({center:A.c,zoom:A.zeq+kLat(A.c[1]),padding:PADW||map.getPadding(),duration:g/VEL,easing:function(x){return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2}})}
function toca(){FOCO=null;if(ui.card)fechaCard();EVS=null;var S=seqEv().S;if(!S.length)return;var k=ultimoAte(ano)+1;if(k>=S.length||k<0)k=0;
  var y0=k?DATA.itens[S[k-1]].y:Math.min(DATA.itens[S[0]].y-1,PER?PER.a:-1900000);
  PL={S:S,k:k,ya:y0,tk:0,dur:600};ano=y0;anoAnt=y0;tocando=true;rotPlay(true);var t0=performance.now();
  (function f(t){if(!tocando)return;var dt=Math.min(100,t-t0)*VEL;t0=t;PL.tk+=dt;
    while(PL.tk>=PL.dur){PL.tk-=PL.dur;if(PL.k>=PL.S.length){ano=PL.yb!=null?PL.yb:ano;pos=y2p(ano);aplicaAno();para();return}
      var i=PL.S[PL.k],it=DATA.itens[i];PL.ya=it.y;PL.k++;PL.dur=dispara(i);
      PL.yb=PL.k<PL.S.length?DATA.itens[PL.S[PL.k]].y:(PER?PER.b:Math.max(it.y2,it.y));
      ano=it.y;pos=y2p(ano);aplicaAno()}
    var yb=PL.k<PL.S.length?DATA.itens[PL.S[PL.k]].y:PL.yb,fr=Math.min(1,PL.tk/PL.dur);ano=PL.ya+(yb-PL.ya)*fr*fr;pos=y2p(ano);aplicaAno();
    if(!mexendo){var c=map.getCenter(),real=dt/VEL,nc=null,nz=null,pd=padPasso(real),C=PL&&PL.cam;
      if(C){if(!reduz&&PL.tk<C.g){var x=PL.tk/C.g,e=x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;nc=slerp(C.a,C.b,e);var ez=C.zb<C.za?1-Math.pow(1-x,3):x*x*x;nz=C.za+(C.zb-C.za)*ez+kLat(nc[1])}
        else{if(!C.fim){C.fim=true;nc=[C.b[0],Math.max(-84,Math.min(84,C.b[1]))];nz=C.zb+kLat(nc[1])}
          if(C.pt&&!C.pulsou){C.pulsou=true;pulsoJa(C.i)}
          if(C.follow&&!reduz){var rt=null;for(var q=AN.L.length-1;q>=0;q--)if(AN.L[q].i===C.i&&!AN.L[q].fade0&&AN.L[q].cab){rt=AN.L[q];break}
            if(rt){var cc=nc||[c.lng,c.lat],dd=distAng(cc,rt.cab);if(dd>20){var mv=Math.min((dd-20)*(1-Math.exp(-real/450)),40*real/1000+0.02);nc=slerp(cc,rt.cab,mv/dd)}}}}}
      else if(GIRO&&!reduz)nc=[c.lng+real*0.006,c.lat];
      if(nc||pd){var o={};if(nc)o.center=nc;if(nz!=null)o.zoom=nz;if(pd)o.padding=pd;map.jumpTo(o)}}
    raf=requestAnimationFrame(f)})(t0)}
function rotPlay(on){if(!ui.play)return;var m=innerWidth<600;ui.play.textContent=m?(on?'❚❚':'▶'):s(on?'pausa':'play');ui.play.setAttribute('aria-label',s(on?'pausa':'play'));ui.play.classList.toggle('on',on)}
function para(){tocando=false;PL=null;cancelAnimationFrame(raf);if(ui.play){rotPlay(false)}}

// ---------- liga / desliga ----------
function liga(opc){
  if(ativo||liga.em)return;liga.em=true;opc=opc||{};document.documentElement.classList.add('was-tempo-ini');
  var ld=el('div','wt-load',s('carregando'));(document.querySelector('.wasmapa .mapa-area')||document.body).appendChild(ld);
  esperaMapa(function(){
    carrega().then(function(){
      ld.remove();liga.em=false;document.documentElement.classList.remove('was-tempo-ini');ativo=true;document.documentElement.classList.add('was-tempo');document.removeEventListener('keydown',espaco);document.addEventListener('keydown',espaco);
      var bp=document.getElementById('projecao');antesGlobo=bp.getAttribute('aria-pressed')==='true';if(!antesGlobo)bp.click();
      fechaGaveta();var nG=0,tG=setInterval(function(){if(!ativo||++nG>30){clearInterval(tG);return}fechaGaveta()},500);
      var pu=document.querySelector('.was-tut .pular');if(pu)try{pu.click()}catch(e){}
      clearInterval(liga.vp);liga.vp=setInterval(vigiaPad,700);
      liga.minZ=map.getMinZoom();map.setMinZoom(-1);
      fronteiras(true);
      escondeConteudo();poeCamadas();montaUI();map.on('styledata',mantemOculto);
      map.on('click',clique);
      ['wt-hit','wt-phit','wt-nome','wt-rn'].forEach(function(id){map.on('mouseenter',id,cursorOn);map.on('mouseleave',id,cursorOff)});
      map.on('dragstart',mexe);map.on('dragend',solta);map.on('moveend',ladoUI);map.on('render',fioRender);
      if(opc.camada&&(opc.camada==='rotas'||TEMA[opc.camada]))poeCam(opc.camada);
      chave(true);setTimeout(function(){chave(ativo)},400);
      if(!liga.tut){liga.tut=true;try{if(window.wasTutorial&&wasTutorial.auto)wasTutorial.auto('cronologico')}catch(e){}}
      var idx=-1;if(opc.fato){for(var i=0;i<DATA.itens.length;i++)if(DATA.itens[i].id===opc.fato){idx=i;break}}
      if(idx>=0){var it=DATA.itens[idx],bx=caixa(it);pos=y2p(it.y+0.5);aplicaAno();card(idx,true)}
      else if(opc.de!=null&&opc.ate!=null&&!isNaN(opc.de)&&!isNaN(opc.ate)){poePer(opc.de,opc.ate);map.easeTo({center:[-25,20],zoom:(liga.minZ!=null?liga.minZ:map.getMinZoom()),duration:reduz?0:1500})}
      else{pos=opc.ano!=null&&!isNaN(opc.ano)?y2p(opc.ano):(CAM==='tudo'?y2p(1500):1000);anoAnt=null;aplicaAno();var kI=agoraI>=0?agoraI:ultimoIdx(),cI=kI>=0?centro(DATA.itens[kI]):null;map.easeTo({center:cI?[cI[0],Math.max(-35,Math.min(35,cI[1]))]:[-25,20],zoom:(liga.minZ!=null?liga.minZ:map.getMinZoom()),duration:reduz?0:1500})}
    }).catch(function(){liga.em=false;document.documentElement.classList.remove('was-tempo-ini');ld.textContent=s('falha');setTimeout(function(){ld.remove()},4000)});
  });
}
// fronteiras políticas visíveis sobre o satélite (1.6.5); devolve o estilo original ao sair
var FR=null;function fronteiras(on){try{if(!map.getLayer('fronteiras'))return;var P=['line-color','line-width','line-dasharray','line-opacity'];
  if(on){if(!FR){FR={};P.forEach(function(k){FR[k]=map.getPaintProperty('fronteiras',k)});FR.vis=map.getLayoutProperty('fronteiras','visibility')}
    map.setPaintProperty('fronteiras','line-color','rgba(255,255,255,0.55)');map.setPaintProperty('fronteiras','line-width',0.9);map.setPaintProperty('fronteiras','line-dasharray',[4,2]);map.setLayoutProperty('fronteiras','visibility','visible')}
  else if(FR){P.forEach(function(k){map.setPaintProperty('fronteiras',k,FR[k]===undefined?null:FR[k])});map.setLayoutProperty('fronteiras','visibility',FR.vis||'visible');FR=null}}catch(e){}}
function mexe(){mexendo=true}function solta(){mexendo=false;ultimoVoo=Date.now()}
function desliga(depois){
  if(!ativo)return;para();fechaCard();FOCO=null;
  map.off('styledata',mantemOculto);map.off('click',clique);['wt-hit','wt-phit','wt-nome','wt-rn'].forEach(function(id){map.off('mouseenter',id,cursorOn);map.off('mouseleave',id,cursorOff)});map.off('dragstart',mexe);map.off('dragend',solta);map.off('moveend',ladoUI);map.off('render',fioRender);PER=null;CAM='tudo';RIT=null;EVS=null;LADO=[];anoAnt=null;
  document.documentElement.classList.remove('wt-pn','wt-folha');if(painel.r){painel.r=0;map.setPadding({top:0,bottom:0,left:0,right:0})}else map.setPadding({top:0,bottom:0,left:0,right:0});
  clearInterval(liga.vp);PADW=null;
  if(liga.minZ!=null){map.setMinZoom(liga.minZ)}
  fronteiras(false);
  tiraCamadas();mostraConteudo();if(ui.bar)ui.bar.remove();if(ui.lp){ui.lp.remove();ui.lpb.remove();ui.lp=null}document.documentElement.classList.remove('wt-lp');if(ui.agora){ui.agora.remove();ui.agora=null}agoraI=-1;cursorOff();
  document.documentElement.classList.remove('was-tempo','wt-agoff');cancelAnimationFrame(FIO.raf);FIO.raf=0;if(ui.fio){ui.fio.remove();ui.fio=null}clearTimeout(poeAgora.t);['--wtab','--wtcb','--wtcr'].forEach(function(k){document.documentElement.style.removeProperty(k)});ativo=false;document.removeEventListener('keydown',espaco);
  var bp=document.getElementById('projecao');if(!antesGlobo&&bp&&bp.getAttribute('aria-pressed')==='true')bp.click();
  chave(false,true);
  urlTira();if(typeof depois==='function')setTimeout(depois,60);
}
window.addEventListener('resize',function(){if(!ativo)return;if(ui.lp)document.documentElement.classList.toggle('wt-lp',!ui.lp.hidden&&lpDoca());if(ui.card)painel(true);evitaJa()});
document.addEventListener('keydown',function(e){if(!ativo)return;if(e.key==='Escape'){if(ui.card)fechaCard();else desliga()}});

// ---------- Espaço: assistir/pausar (1.6.4) ----------
function espaco(e){if(!ativo||e.defaultPrevented)return;var sp=e.key===' '||e.code==='Space',dir=e.key==='ArrowLeft'?-1:e.key==='ArrowRight'?1:0;if(!sp&&!dir)return;if(e.ctrlKey||e.metaKey||e.altKey||e.shiftKey)return;
  var a=document.activeElement,tg=a&&a.tagName;if(a&&(tg==='INPUT'||tg==='TEXTAREA'||tg==='SELECT'||a.isContentEditable))return;
  if(dir){e.preventDefault();passo(dir);return}// setas: anterior/próximo
  if(a&&a===ui.play)return;// o próprio botão Assistir já responde ao Espaço
  e.preventDefault();if(e.repeat)return;tocando?para():toca()}

// ---------- chave "Geográfico | Cronológico" no lugar do botão "Tempo", ao lado de "Globo" ----------
function chave(on,foco){if(!ui.bt)botao();if(!ui.bt)return;ui.bt.classList.toggle('on',on);ui.btG.setAttribute('aria-pressed',String(!on));ui.btC.setAttribute('aria-pressed',String(on));
  if(foco)(on?ui.btC:ui.btG).focus()}
function botao(){var bp=document.getElementById('projecao');if(!bp)return;var velho=document.getElementById('wt-botao');if(velho){if(velho===ui.bt)return;velho.remove()}// troca botão deixado por outra cópia do script
  var b=el('div','wt-chave');b.id='wt-botao';b.setAttribute('role','group');b.setAttribute('aria-label',s('modos'));b.title=s('modos');
  var g=el('button','wt-seg',s('geo'));g.type='button';g.setAttribute('aria-pressed','true');g.onclick=function(){if(ativo)desliga()};
  var c=el('button','wt-seg',s('crono'));c.type='button';c.setAttribute('aria-pressed','false');c.title=s('titulo');c.onclick=function(){if(!ativo)liga({})};
  b.append(g,c);bp.parentNode.insertBefore(b,bp);ui.bt=b;ui.btG=g;ui.btC=c;
  var st=document.createElement('style');st.textContent='#wt-botao{display:flex;align-self:flex-end;width:max-content;max-width:none;margin:0 0 6px auto;padding:2px;gap:2px;border-radius:9px;background:rgba(10,14,22,.92);border:1px solid rgba(255,255,255,.18);box-shadow:0 2px 10px rgba(0,0,0,.35);box-sizing:border-box}'+
    '#wt-botao .wt-seg{min-height:30px;padding:3px 9px;border:0;border-radius:7px;background:none;color:#cfd8e3;font:600 12px/1.1 Montserrat,system-ui,sans-serif;cursor:pointer;white-space:nowrap}'+
    '#wt-botao .wt-seg:hover{color:#fff;background:rgba(255,255,255,.08)}#wt-botao .wt-seg[aria-pressed=true]{background:#c4372b;color:#fff;cursor:default}'+
    '#wt-botao .wt-seg:focus-visible{outline:2px solid #fff;outline-offset:1px}'+
    '@media(max-width:600px){#wt-botao .wt-seg{min-height:30px;padding:3px 7px;font-size:11px}}';document.head.appendChild(st);
  if(window.MutationObserver)new MutationObserver(function(){if(ui.btC.getAttribute('aria-pressed')!==String(ativo)||ui.btG.getAttribute('aria-pressed')!==String(!ativo)||b.classList.contains('on')!==ativo)chave(ativo)}).observe(b,{attributes:true,subtree:true,attributeFilter:['aria-pressed','class']});
  chave(ativo)}

(function(){var q=new URLSearchParams(location.search);
  if(false&&q.get('modo')==='tempo'){var go=function(){liga({fato:q.get('fato'),ano:q.has('ano')?parseFloat(q.get('ano')):null,camada:q.get('camada'),de:q.has('de')?parseFloat(q.get('de')):null,ate:q.has('ate')?parseFloat(q.get('ate')):null})};if(document.querySelector('.wasmapa'))go();else document.addEventListener('DOMContentLoaded',go)}})();
/* reserva: esperaMapa(function(){botao()}); */
window.wasGloboTempo={liga:liga,desliga:desliga};
})();
