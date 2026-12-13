/* WAS tema claro/escuro 1.0.2 (13/12/2026)
   1.0.2: "Gostou? Compartilhe..." legivel no claro; caixa "Ajude a melhorar este conteudo" clara no claro;
   botao Compartilhar fica vermelho com texto branco no hover (claro e escuro); todos os botoes vermelhos
   ganham hover (brilho, sombra, leve subida) e foco visivel; texto de botao nunca selecionavel (site todo).
   1.0.1: botao em todas as paginas (menos o Mapa da aventura); fora da fase 1 o botao guarda a escolha
   e mostra um aviso "chega em breve"; botao Compartilhar legivel no claro; barra do topo escura e solida no claro.
   Um so arquivo: estado do tema + CSS do tema claro + botao sol/lua no cabecalho.
   Colocar no HEAD do site (sincrono, sem defer/async) para nao piscar:
   <script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/tema/tema-1.0.2.js"></script>
   Desfazer: tirar essa linha do custom code do site. Detalhes em v1/tema/LEIA.md */
(function(){
var D=document,H=D.documentElement,K='wasTema';
/* ---------- 1. estado (sincrono, antes do corpo da pagina) ---------- */
var path=location.pathname.replace(/^\/(en|es|fr)(?=\/|$)/,'').replace(/\/+$/,'')||'/';
var LG=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt';
/* Fase 1: paginas onde o tema claro vale. O resto do site continua escuro. */
var FORA=/^\/mundo-was\/(mapa-da-aventura|joias-vivas-da-costa-rica|morcegos|castles|inuit|yellowstone|antarctica|northwest-passage|huni-kuin|pantanal|o-salto|northeast-greenland|cambridge-bay|incendios-do-pantanal-2020|risco-calculado|previsao-do-tempo|aventura-na-educacao|socotra|brejoes-connection|rota-polar|mundo-por-terra|a-saga-da-navegacao-portuguesa|a-saga-da-aeropostale|costa-rica|rotas-e-caminhos|roteiros|uma-foto-uma-historia|expedicoes|expedicoes-parceiras)(\/|$)|^\/sobre-a-was\/linha-do-tempo(\/|$)/;
var DENTRO=/^\/(mundo-was|destinations|explorers|historic-expeditions|aventureiros-e-exploradores|guias-de-destino|sobre-a-was)(\/|$)/;
var MAPA=/^\/mundo-was\/mapa-da-aventura(\/|$)/.test(path);
var pag=DENTRO.test(path)&&!FORA.test(path);
function guardado(){try{var v=localStorage.getItem(K);return v==='claro'||v==='escuro'?v:null}catch(e){return null}}
var mq=window.matchMedia?matchMedia('(prefers-color-scheme: light)'):null;
function preferido(){return guardado()||(mq&&mq.matches?'claro':'escuro')}
function aplicar(t){H.setAttribute('data-tema',t)}
aplicar(preferido());
if(pag)H.setAttribute('data-tema-pag','1');

/* ---------- 2. CSS do tema claro (so vale com data-tema=claro E data-tema-pag) ---------- */
var P='html[data-tema="claro"][data-tema-pag]';
var SEC=':is(.dw-section,.ds-sec-alt,.dw-alt)';
var ESC=':not(:where(.tema-escuro *,.wasmapa *,.dw-fig-map *,.ds-fig-map *,[data-mm] *,.wf-pn *,.we-lb *,.ds-lb *,iframe,video))';
var CSS=[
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
P+' .wm-melhorar .in{background-color:var(--tc-card)!important;border-color:var(--tc-ln)!important;border-left-color:var(--tc-v)!important}',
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
'@media (prefers-reduced-motion:reduce){.was-tema-aviso{transition:none}}'
].join('\n');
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
var SOL='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg>';
var LUA='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7z"/></svg>';
var btn=null;
function rotular(){if(!btn)return;var claro=H.getAttribute('data-tema')==='claro';
 /* no escuro mostra o sol (vai para o claro); no claro mostra a lua */
 btn.innerHTML=claro?LUA:SOL;btn.setAttribute('aria-label',claro?TX[3]:TX[2]);btn.title=claro?TX[1]:TX[0];btn.setAttribute('aria-pressed',claro?'true':'false')}
function trocar(){var t=H.getAttribute('data-tema')==='claro'?'escuro':'claro';
 H.classList.add('tema-anim');aplicar(t);try{localStorage.setItem(K,t)}catch(e){}rotular();
 setTimeout(function(){H.classList.remove('tema-anim')},400);
 /* fora da fase 1 a pagina continua escura: so guarda a escolha e avisa */
 if(t==='claro'&&!H.hasAttribute('data-tema-pag'))aviso()}
function criar(cls){var b=D.createElement('button');b.type='button';b.className=cls;b.addEventListener('click',trocar);btn=b;rotular();return b}
function noCabecalho(){var a=D.querySelector('.wn-bar a.wn-ic[href*="search"]');if(!a)return false;
 if(!D.querySelector('.wn-tema'))a.parentNode.insertBefore(criar('wn-ic wn-tema'),a.nextSibling);return true}
function temConteudo(){return !!D.querySelector('.dw-section,.ds-sec-alt,.dw-wrap,#gp-list')}
function montar(){
 if(MAPA)return;
 /* 1.0.1: o botao aparece em todas as paginas; o tema claro so vale onde ha conteudo da fase 1 */
 if(pag&&!temConteudo())H.removeAttribute('data-tema-pag');
 if(noCabecalho())return;
 var mo=new MutationObserver(function(){if(noCabecalho())mo.disconnect()});
 mo.observe(D.body,{childList:true,subtree:true});
 setTimeout(function(){mo.disconnect();if(!btn){var b=criar('was-tema-solto');D.body.appendChild(b)}},5000)}
if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',montar);else montar();

/* segue o sistema enquanto a pessoa nao escolheu; sincroniza abas */
if(mq){var f=function(){if(!guardado()){aplicar(preferido());rotular()}};if(mq.addEventListener)mq.addEventListener('change',f);else if(mq.addListener)mq.addListener(f)}
window.addEventListener('storage',function(e){if(e.key===K){aplicar(preferido());rotular()}});
window.WAS_TEMA={versao:'1.0.2',trocar:trocar,css:CSS};
})();
