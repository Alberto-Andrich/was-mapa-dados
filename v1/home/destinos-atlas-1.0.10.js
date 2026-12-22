/* destinos-atlas-1.0.7 (21/12/2026, chat 69): = 1.0.6 + foto do Worker para o Retezat (Romênia) o Monte Titano (San Marino) o Tara (Sérvia) o Triglav (Eslovênia) e o Parque Nacional Suíço, criados sem Foto principal no CMS. Desfazer: rodapé da Home de volta para destinos-atlas-1.0.6.js (ou 1.0.5). */
/* destinos-atlas-1.0.6 (21/12/2026, chat 68): = 1.0.5 + foto do Worker para o Larvotto (Mônaco) Durmitor (Montenegro) Jotunheimen (Noruega) Schiermonnikoog (Países Baixos) Białowieża (Polônia) Lake District (Reino Unido) e Suíça Boêmia (República Tcheca), criado sem Foto principal no CMS. Desfazer: rodapé da Home de volta para destinos-atlas-1.0.5.js. */
/* 1.0.5 (20/12/2026 19h05, Alberto 18h57: "WORKER"): fotos da Suica Saxonica e das Hautes Fagnes vem do Worker (tabela FOTOW), e nao do campo Foto principal do CMS (que foi esvaziado para nao deixar foto nova no CDN do Webflow). Destino do CMS sem foto e com entrada em FOTOW recebe a foto do Worker. Desfazer: voltar o src do rodape da Home para destinos-atlas-1.0.4.js e regravar o campo no CMS (backup-webflow/destinos-europa-2026-12-20/LEIA-fotos-worker.md). */
/* 1.0.10 (21/12/2026, chat 71): FOTOW com e83 a e91 (+ Kizhi e Putorana). Desfazer: voltar o rodape da Home para destinos-atlas-1.0.9.js. */
/* 1.0.4 (20/12/2026 16h50, Alberto 16h34): textos dos destinos com no maximo 3 linhas e reticencias, e o espaco das 3 linhas sempre reservado, para a secao nao mudar de altura a cada sorteio. O -webkit-line-clamp que ja existia (2 linhas) nao funciona no Chrome atual; agora o corte e por medida (funcao wasCorta). Lista: resumo 3 linhas (reservadas), nome 1 linha (2 no celular, reservadas). Palco: resumo 3 linhas e nome 2 linhas (reservadas), linha continente/categoria em 1 linha. Altura minima do item: 163 px (127 no celular) = espaco para credito da foto em 2 linhas (o credito nao e cortado: e exigencia da licenca). Texto inteiro fica no title. Desfazer: voltar o src do rodape da Home para destinos-atlas-1.0.3.js. */
(function(){try{if(document.getElementById('was-destinos-3l'))return;var st=document.createElement('style');st.id='was-destinos-3l';st.textContent='#destinos-home .dst-resumo,#destinos-home .dsa-stage-resumo{-webkit-line-clamp:unset;line-clamp:none;overflow:hidden}@media (min-width:701px){#destinos-home .dst-resumo{display:block;min-height:4.5em;max-height:4.6em}#destinos-home .dst-nome{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}@media (max-width:700px){#destinos-home .dst-nome{overflow:hidden;min-height:2.6em}}#destinos-home .dsa-stage-resumo{display:block;min-height:4.8em}#destinos-home .dsa-stage-meta{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}@media (min-width:701px){#destinos-home .dst-item{min-height:163px}}@media (max-width:700px){#destinos-home .dst-item{min-height:127px}}#destinos-home .dsa-stage-nome{overflow:hidden;min-height:2.4em}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
/* 1.0.3 (20/12/2026 16h40, Alberto 16h21: "Sortear outros cinco" nao carregava nenhuma foto). Causa: os destinos que vem do Worker (151) eram copiados do 1o item da lista do Webflow como molde; esse item (saxon-switzerland-national-park) esta sem foto no CMS e o Webflow marca a <img> com a classe w-dyn-bind-empty (display:none), que ia junto para todas as copias. Agora: o molde e um item COM foto, a copia perde w-dyn-bind-empty, e destino sem foto (high-fens, saxon-switzerland) aparece sem a <img> e sem trocar a foto do palco por um endereco vazio. Desfazer: voltar o src do rodape da Home para destinos-atlas-1.0.2.js. */
/* 1.0.2 (20/12/2026): a contagem parava em 100 quando a lista do Worker chegava depois de 2,5 s (a faixa já estava montada só com os 100 do Webflow). Agora os destinos que chegam depois entram no rodízio e as abas e o "N de M" são refeitos. Desfazer: voltar o src do rodapé da Home para destinos-atlas-1.0.1.js. */
/* 1.0.1 (17/12/2026 10h51, pedido do Alberto): as abas de regiao so rolam na horizontal no celular e no tablet.
   Com overflow-x:auto o navegador tambem deixava a faixa rolar na vertical (a aba ativa passava 1 px da caixa).
   Correcao: overflow-y hidden; a linha cinza vira sombra interna e a aba perde a margem negativa (mesmo desenho).
   Resto identico a 1.0.0. Desfazer: voltar o src do rodape da Home para destinos-atlas-1.0.0.js. */
(function(){try{if(document.getElementById('was-destinos-abas-h'))return;var st=document.createElement('style');st.id='was-destinos-abas-h';st.textContent='#destinos-home .dsa-tabs{overflow-y:hidden;overscroll-behavior-x:contain;border-bottom:0;box-shadow:inset 0 -1px 0 var(--dl)}#destinos-home .dsa-tab{margin-bottom:0}';(document.head||document.documentElement).appendChild(st)}catch(e){}})();
/* WAS · Destinos de Aventura na home (Atlas de campo) · 1.0.0 (13/12/2026, Alberto 18h02)
   Antes era um <script> dentro do rodape da Home (copia em backup-webflow/rodizio-destinos-2026-12-13/atlas-inline-antes.html).
   Novo: antes de montar a faixa, busca no Worker a lista de TODOS os destinos publicados (/v1/cms/destinos-home-1.json?l=<lingua>)
   e acrescenta os que a lista do Webflow nao trouxe (ela para em 100). Assim o sorteio e as abas usam todos.
   Se o Worker demorar mais de 2,5 s ou falhar, monta so com os itens da pagina, como antes.
   Desfazer: no rodape da Home, voltar o bloco antigo (arquivo acima) no lugar do <script src> deste arquivo. */
/* 26/11: Destinos na home (Atlas de campo): abas por continente, 5 por vez, palco. Link = /destinations/ + data-slug (campo slug do CMS). Textos em PT/EN/ES pela tabela T. */
(function(){
  var LGx=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt',feito=false;
  function montar(){if(feito)return;feito=true;

  var LG=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt';
  var T={pt:{all:'Todos',explore:'Explorar o destino',more:'Sortear outros cinco',of:'de',filter:'Filtrar destinos por continente'},
         en:{all:'All',explore:'Explore the destination',more:'Show five others',of:'of',filter:'Filter destinations by continent'},
         es:{all:'Todos',explore:'Explorar el destino',more:'Mostrar otros cinco',of:'de',filter:'Filtrar destinos por continente'},
         fr:{all:'Tous',explore:'Explorer la destination',more:'Tirer cinq autres',of:'sur',filter:'Filtrer les destinations par continent'}}[LG];
  /* 04/12 FR: continentes vêm do CMS em PT; traduz antes de montar as abas */
  /* 13/12 (Alberto): "América Central" passa a "América Central e Caribe" nas 4 línguas; EN e ES também traduzidos (antes saíam em PT); título da faixa = "Destinos de Aventura". Desfazer: backup-webflow/caribe-2026-12-13/LEIA.md */
  var CONT_FR={'Ásia':'Asie','América do Sul':'Amérique du Sud','Oceania':'Océanie','África':'Afrique','Europa':'Europe','América do Norte':'Amérique du Nord','Antártida':'Antarctique','Antártica':'Antarctique','América Central':'Amérique centrale et Caraïbes','Ártico':'Arctique'};
  var CONT={pt:{'América Central':'América Central e Caribe'},
    en:{'Ásia':'Asia','América do Sul':'South America','Oceania':'Oceania','África':'Africa','Europa':'Europe','América do Norte':'North America','Antártida':'Antarctica','Antártica':'Antarctica','América Central':'Central America & the Caribbean','Ártico':'Arctic'},
    es:{'Ásia':'Asia','América do Sul':'América del Sur','Oceania':'Oceanía','África':'África','Europa':'Europa','América do Norte':'América del Norte','Antártida':'Antártida','Antártica':'Antártida','América Central':'Centroamérica y el Caribe','Ártico':'Ártico'},
    fr:CONT_FR}[LG];
  [].forEach.call(document.querySelectorAll('#destinos-home .dst-cont'),function(e){var k=e.textContent.trim();if(CONT[k])e.textContent=CONT[k]});
  var hd=document.querySelector('#destinos-home .home-galeria-head'); if(hd) hd.textContent={pt:'Destinos de Aventura',en:'Adventure Destinations',es:'Destinos de Aventura',fr:'Destinations d’aventure'}[LG];
  var root=document.getElementById('destinos-home'); if(!root) return;
  function wasCorta(el,n){if(!el)return;var full=el.getAttribute('data-full');if(full===null){full=el.textContent;el.setAttribute('data-full',full)}el.textContent=full;if(!el.offsetParent&&getComputedStyle(el).position!=='fixed')return;el.style.minHeight='0';el.style.maxHeight='none';var lh=parseFloat(getComputedStyle(el).lineHeight)||parseFloat(getComputedStyle(el).fontSize)*1.4,mx=lh*n+2;if(el.scrollHeight<=mx){el.style.minHeight='';el.style.maxHeight='';return}var w=full.split(/\s+/),lo=0,hi=w.length;while(lo<hi){var mid=(lo+hi+1)>>1;el.textContent=w.slice(0,mid).join(' ')+'…';if(el.scrollHeight<=mx)lo=mid;else hi=mid-1}el.textContent=w.slice(0,lo).join(' ').replace(/[\s,;:.—–-]+$/,'')+'…';el.title=full;el.style.minHeight='';el.style.maxHeight=''}
  var MOB=window.matchMedia('(max-width:700px)');

  /* 13/12: o Webflow mostra no máximo 100 itens por Collection List. Para passar de 100, duplique a lista no Designer (mesma classe dst-list) e marque "começar no item 101" (e 201 numa terceira). Este bloco junta todas as listas, sem repetir slug; abas e contagens saem sempre de todos os itens. */
  var lists=[].slice.call(root.querySelectorAll('.dst-list')), list=lists[0]; if(!list) return;
  /* 13/12 18h10 (Alberto): itens que o Webflow nao trouxe (limite de 100) vem do Worker e entram no rodizio */
  function addExtra(D){var novos=[];if(!D||!D.length)return novos;var tpl=[].filter.call(root.querySelectorAll('.dst-item'),function(x){var f=x.querySelector('.dst-foto');return f&&f.getAttribute('src')&&!f.classList.contains('w-dyn-bind-empty')})[0]||root.querySelector('.dst-item');if(!tpl)return novos;var tem={};[].forEach.call(root.querySelectorAll('.dst-link'),function(a){tem[a.getAttribute('data-slug')]=1});
   D.forEach(function(d){if(tem[d.s])return;tem[d.s]=1;var it=tpl.cloneNode(true);[].forEach.call(it.querySelectorAll('.w-dyn-bind-empty'),function(e){e.classList.remove('w-dyn-bind-empty')});it.hidden=true;it.classList.remove('is-active');var a=it.querySelector('.dst-link');a.setAttribute('data-slug',d.s);a.setAttribute('href','/destinations/'+d.s);
    var im=it.querySelector('.dst-foto');if(im){im.removeAttribute('srcset');im.removeAttribute('data-orig');im.onerror=null;if(d.f){im.setAttribute('src',d.f)}else{im.removeAttribute('src');im.classList.add('w-dyn-bind-empty')}im.setAttribute('alt',d.alt||d.n);im.style.objectPosition=''}
    var cr=it.querySelector('.dst-foto ~ *:not(.dst-txt)');
    [['.dst-nome',d.n],['.dst-cont',d.c],['.dst-cat',d.cat],['.dst-resumo',d.r]].forEach(function(p){var e=it.querySelector(p[0]);if(e)e.textContent=p[1]});
    [].forEach.call(it.querySelectorAll('.dst-foto ~ div:not(.dst-txt), [class*=cred]'),function(e){if(!e.closest('.dst-txt'))e.parentNode.removeChild(e)});
    var ce=it.querySelector('.dst-cont');if(ce&&CONT[ce.textContent.trim()])ce.textContent=CONT[ce.textContent.trim()];
    list.appendChild(it);novos.push(it)});return novos}
  addExtra(window.WAS_DEST_EXTRA);
  [].forEach.call(root.querySelectorAll('.dst-cont'),function(e){var k=e.textContent.trim();if(CONT[k])e.textContent=CONT[k]});
  var seenS={}, items=[].slice.call(root.querySelectorAll('.dst-item')).filter(function(it){var a=it.querySelector('.dst-link'),s=a&&a.getAttribute('data-slug');if(!s)return true;if(seenS[s]){it.parentNode.removeChild(it);return false}seenS[s]=1;return true});
  lists.slice(1).forEach(function(l){items.forEach(function(it){if(it.parentNode===l)list.appendChild(it)});var w=l.closest('.w-dyn-list');(w&&w!==list.closest('.w-dyn-list')?w:l).style.display='none'});
  if(!items.length){ var f=document.getElementById('faixa-destinos'); (f||root).style.display='none'; return; }
  var POS={'bwindi-mountain-gorillas':'50% 72%','ss-thistlegorm':'70% 50%','moremi-game-reserve':'62% 50%','pantanal-matogrossense-national-park':'50% 40%'};
  var FOTOW={'putorana-plateau':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/___________________-883ad11c-1600.webp','O lago Dyupkun, com uma ilhota coberta de árvores, entre a floresta de lariços e montanhas de topo plano em degraus, com neve ao fundo'],'kizhi-island-karelia':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/__________________________________-b9a87a8c-1600.webp','As igrejas de madeira e a torre do sino de Kizhi, com dezenas de cúpulas em forma de bulbo, atrás de um muro de pedra e de um campo verde sob nuvens escuras'],'lena-pillars':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/_______________2015__121_-662ff1c5-1600.webp','Colunas de calcário douradas dos Pilares de Lena, entre árvores verdes, no alto da margem, com o rio Lena azul e bancos de areia lá embaixo'],'altai-mountains-belukha':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Sunset_at_Kucherla_lake-e78c961a-1600.webp','O lago Kucherla, verde-turquesa, com reflexos na margem de pedras, entre encostas escuras e um pico nevado iluminado pelo pôr do sol'],'kamchatka-volcanoes':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/_________________2018_-70d0aae9-1600.webp','Colunas de vapor sobem da encosta verde do Vale dos Gêiseres, em Kamchatka, com um rio de pedras no fundo e manchas de neve nas montanhas'],'st-peters-dome-vatican':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/St_Peter_s_Square__Vatican_City_-_April_2007-763489ae-1600.webp','Vista do alto da cúpula de São Pedro: a praça oval com o obelisco no centro, cercada pela colunata, e a avenida que segue até o rio Tibre entre os telhados de Roma'],'abisko-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Lapporten_over_Tornetr_sk__Norrbotten__Sweden__2015_April-62edf26a-1600.webp','O Lapporten, vale em forma de U entre duas montanhas nevadas, visto do outro lado do lago Torneträsk congelado, com bétulas sem folhas na margem'],'ordesa-y-monte-perdido-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/R_o_Arazas_and_Monte_Perdido-580d7a6b-1600.webp','O rio Arazas corre raso entre pedras no vale de Ordesa, com pinheiros e encostas verdes dos dois lados e o maciço do Monte Perdido ao fundo sob céu azul'],'carpathian-national-nature-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/_____________________-2ba274c0-1600.webp','Totem de pedras empilhadas num campo de capim dourado, com o cume arredondado do Hoverla ao fundo sob céu azul'],'swiss-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Alp_Trupchun-d04e9527-1600.webp','Val Trupchun no outono, com lariços dourados nas encostas íngremes, um leito de rio de pedras claras no fundo do vale e montanhas sob céu azul com nuvens'],'triglav-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Autumn_at_Bohinj_lake-87540c01-1600.webp','O lago Bohinj, liso como espelho, refletindo nuvens brancas e as encostas de floresta com cores de outono, entre montanhas dos dois lados'],'tara-national-park-serbia':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Banjska_stena_-_Tara_01-6d31732f-1600.webp','Do mirante Banjska stena, com grade de madeira e galhos de pinheiro, o lago Perućac, azul-turquesa, serpenteia no fundo do cânion do Drina entre montanhas'],'mount-titano-three-towers':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Torre_Guaita__San_Marino__large_view-692bb303-1600.webp','A torre da Guaita, com muralhas de pedra e ameias, na beira de um paredão de rocha coberto de árvores, com a planície e o mar Adriático ao fundo sob céu azul'],'retezat-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Muntii_Retezat_02-a85afc9f-1600.webp','Vale de montanha do Retezat coberto de pinheiros-anões, com uma crista de granito à direita e serras azuladas ao fundo sob nuvens de verão'],'bohemian-switzerland-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Brama_Prav_icka__Prav_ick__br_na__26_-42f8733c-1600.webp','A Porta de Pravčice, grande arco natural de arenito escuro, com o casarão de telhados vermelhos do Ninho do Falcão embaixo e um vale de floresta ao fundo'],'lake-district-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Wasdale_Head_and_Great_Gable-8d1b5bd4-1600.webp','O lago Wast Water, liso como espelho, refletindo o pico nevado do Great Gable e as encostas cor de cobre de Wasdale, com árvores de outono na margem'],'bialowieza-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Bialowieza_strikte_reservaat_-_Bielowieza_strict_reserve_-_d-33c06a24-1600.webp','Chão da floresta de Białowieża coberto de alho-silvestre em flor, branco, entre samambaias, com troncos altos e árvores ao fundo'],'schiermonnikoog-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Schiermonnikoog__51160859387_-2032dcb2-1600.webp','Praia imensa e plana de Schiermonnikoog, com a areia levada pelo vento em listras finas, duas pessoas ao longe e a linha das dunas no horizonte sob céu nublado'],'jotunheimen-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Besseggen_above_Gjende-1275b287-1600.webp','Caminhante na crista rochosa de Besseggen, com o lago Gjende, de água verde-clara, à direita, o Bessvatnet, azul-escuro, à esquerda e montanhas sob nuvens ao fundo'],'durmitor-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Durmitor_-_Mali_meded_and_Crno_jezero-406a6527-1600.webp','Lago Negro, em Durmitor, entre pinheiros, com um prado verde na frente e o pico rochoso do Mali Meded sob nuvens brancas'],'larvotto-marine-reserve':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Larvotto_Monaco_IMG_1127-f7864247-1600.webp','Praia do Larvotto, em Mônaco, com água verde-clara e transparente, uma linha de boias na água, banhistas na areia e prédios altos aos pés da montanha'],'saxon-switzerland-national-park':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Bastei__24613217232_-e84334f5-1600.webp','Ponte de pedra em arcos entre torres de arenito cinzento, cercada de pinheiros e árvores de outono, sob céu claro'],'high-fens':['https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Paysage_des_Hautes_Fagnes-76cd0505-1600.webp','Uma pessoa de costas, de mochila amarela, caminha por uma passarela estreita de madeira no meio de um capinzal verde e plano, sob céu azul']};
  var txt=function(el,sel){var n=el.querySelector(sel);return n?(n.getAttribute('data-full')||n.textContent).trim():''};
  function prep(it){
    var a=it.querySelector('.dst-link'), im=it.querySelector('.dst-foto'), s=a&&a.getAttribute('data-slug');
    if(im&&s&&FOTOW[s]&&(!im.getAttribute('src')||im.classList.contains('w-dyn-bind-empty'))){im.classList.remove('w-dyn-bind-empty');im.removeAttribute('srcset');im.setAttribute('src',FOTOW[s][0]);im.setAttribute('alt',FOTOW[s][1]);}
    if(a&&s) a.setAttribute('href','/destinations/'+s);
    if(im&&s&&POS[s]) im.style.objectPosition=POS[s];
    if(im&&im.getAttribute('src')){ im.removeAttribute('sizes'); if(window.WASLEVEIMG) WASLEVEIMG(im,480); } /* leves */
  }
  items.forEach(prep);
  var stage=root.querySelector('.dsa-stage');
  stage.setAttribute('aria-live','polite');
  stage.innerHTML='<figure class="dsa-stage-fig"><img alt="" src="data:image/gif;base64,R0lGODlhAQABAAAAACw="></figure><div class="dsa-stage-txt"><div class="dsa-stage-meta"></div><h3 class="dsa-stage-nome"></h3><p class="dsa-stage-resumo"></p><a class="dsa-stage-link" href="#">'+T.explore+' <span aria-hidden="true">→</span></a></div>';
  var stageImg=stage.querySelector('img'), sMeta=stage.querySelector('.dsa-stage-meta'), sNome=stage.querySelector('.dsa-stage-nome'), sRes=stage.querySelector('.dsa-stage-resumo'), sLink=stage.querySelector('.dsa-stage-link');
  var countEl=root.querySelector('.dsa-index-count'), tabsEl=root.querySelector('.dsa-tabs');
  tabsEl.setAttribute('role','tablist'); tabsEl.setAttribute('aria-label',T.filter);
  var moreBtn=document.createElement('button'); moreBtn.type='button'; moreBtn.className='dsa-more'; moreBtn.innerHTML=T.more+'<span aria-hidden="true">↻</span>';
  root.querySelector('.dsa-index').appendChild(moreBtn);
  var canHover=window.matchMedia('(hover:hover) and (pointer:fine)').matches;
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
  var counts={}; items.forEach(function(it){var c=txt(it,'.dst-cont'); if(c) counts[c]=(counts[c]||0)+1;});
  var conts=Object.keys(counts).sort(function(a,b){return counts[b]-counts[a]||a.localeCompare(b,LG)});
  function tab(label,val,n){var b=document.createElement('button');b.type='button';b.className='dsa-tab';b.setAttribute('role','tab');b.setAttribute('data-val',val);b.innerHTML=label+'<sup>'+n+'</sup>';tabsEl.appendChild(b);return b}
  tab(T.all,'',items.length); conts.forEach(function(c){tab(c,c,counts[c])});
  tabsEl.addEventListener('click',function(e){var b=e.target.closest('.dsa-tab'); if(b) select(b.getAttribute('data-val'),true);});
  var swapT;
  function setStage(it){
    items.forEach(function(x){x.classList.toggle('is-active',x===it)});
    var im=it.querySelector('.dst-foto'), orig=(im&&im.getAttribute('src'))?(im.getAttribute('data-orig')||im.currentSrc||im.src):'', src=window.WASLEVE?WASLEVE(orig,1600):orig; /* leves */
    var cat=txt(it,'.dst-cat'); sMeta.textContent=txt(it,'.dst-cont')+(cat?'  ·  '+cat:'');
    sNome.textContent=txt(it,'.dst-nome'); sRes.textContent=txt(it,'.dst-resumo');
    sLink.href=it.querySelector('.dst-link').getAttribute('href');
    sLink.setAttribute('aria-label',T.explore+': '+txt(it,'.dst-nome'));
    sNome.removeAttribute('data-full');sRes.removeAttribute('data-full');wasCorta(sNome,2);wasCorta(sRes,3);
    stageImg.style.visibility=src?'':'hidden';
    if(!src){stageImg.removeAttribute('data-src');return;}
    if(stageImg.getAttribute('data-src')===src) return;
    stageImg.setAttribute('data-src',src); clearTimeout(swapT); stageImg.classList.add('is-out');
    swapT=setTimeout(function(){var pre=new Image(); pre.onload=pre.onerror=function(ev){
      if(stageImg.getAttribute('data-src')!==src) return;
      stageImg.src=(ev&&ev.type==='error')?orig:src; stageImg.alt=im.alt||''; stageImg.style.objectPosition=im.style.objectPosition||''; stageImg.classList.remove('is-out');
    }; pre.src=src;},reduce?0:160);
  }
  var TOTAL=5, skip=1, PER=TOTAL-skip, pool=[]; /* 30/11 (Alberto): o destaque sai da lista: 1 no palco + 4 na lista, em qualquer tela. Antes: skip=canHover?0:1 */
  function render(){
    items.forEach(function(it){it.hidden=true});
    var shown=pool.slice(skip,skip+PER);
    if(skip&&pool[0]) setStage(pool[0]);
    shown.forEach(function(it){it.hidden=false; list.appendChild(it)});
    shown.forEach(function(it){wasCorta(it.querySelector('.dst-nome'),MOB.matches?2:1);if(!MOB.matches)wasCorta(it.querySelector('.dst-resumo'),3)});
    if(!skip&&shown[0]) setStage(shown[0]);
    countEl.textContent=Math.min(TOTAL,pool.length)+' '+T.of+' '+pool.length;
    moreBtn.hidden=pool.length<=TOTAL;
  }
  function select(val,user){
    [].forEach.call(tabsEl.children,function(b){var on=b.getAttribute('data-val')===val; b.setAttribute('aria-selected',String(on)); if(on&&user&&b.scrollIntoView) b.scrollIntoView({block:'nearest',inline:'nearest'})});
    pool=shuffle(items.filter(function(it){return !val||txt(it,'.dst-cont')===val}));
    render();
  }
  moreBtn.addEventListener('click',function(){pool=pool.slice(TOTAL).concat(shuffle(pool.slice(0,TOTAL))); render();});
  function preview(e){var it=e.target.closest('.dst-item'); if(it&&!it.hidden) setStage(it)}
  if(canHover){ list.addEventListener('mouseover',preview); list.addEventListener('mouseleave',function(){ if(pool[0]) setStage(pool[0]); }); }
  list.addEventListener('focusin',preview);
  select('',false);
  var rzT;window.addEventListener('resize',function(){clearTimeout(rzT);rzT=setTimeout(function(){items.forEach(function(it){if(!it.hidden){wasCorta(it.querySelector('.dst-nome'),MOB.matches?2:1);if(!MOB.matches)wasCorta(it.querySelector('.dst-resumo'),3)}});wasCorta(sNome,2);wasCorta(sRes,3)},200)});
  /* 1.0.2: se a lista do Worker chegar depois de montar (mais de 2,5 s), acrescenta os destinos e refaz abas e contagens */
  window.__wasDestTarde=function(D){var n=addExtra(D);if(!n.length)return;n.forEach(prep);items=items.concat(n);
    counts={};items.forEach(function(it){var c=txt(it,'.dst-cont');if(c)counts[c]=(counts[c]||0)+1});
    conts=Object.keys(counts).sort(function(a,b){return counts[b]-counts[a]||a.localeCompare(b,LG)});
    var sel=tabsEl.querySelector('[aria-selected="true"]'),cur=sel?sel.getAttribute('data-val'):'';
    [].slice.call(tabsEl.querySelectorAll('.dsa-tab')).forEach(function(b){b.parentNode.removeChild(b)});
    tab(T.all,'',items.length);conts.forEach(function(c){tab(c,c,counts[c])});select(cur||'',false)};
}
  var t=setTimeout(montar,2500);
  fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/destinos-home-1.json?l='+LGx).then(function(r){return r.ok?r.json():null}).then(function(j){if(j&&j.itens)window.WAS_DEST_EXTRA=j.itens;clearTimeout(t);if(feito&&j&&j.itens&&window.__wasDestTarde)window.__wasDestTarde(j.itens);else montar()}).catch(function(){clearTimeout(t);montar()});
})();
