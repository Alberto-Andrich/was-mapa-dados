/* bloco "auto-claro" (fase 2). Marca elementos escuros com data-tc* a partir das cores originais;
   o CSS so vale com html[data-tema=claro][data-tema-pag]. Nao muda nada no tema escuro. */
(function(){
var D=document,H=D.documentElement;
var EXC='header,footer,.footer-section,.menu-topbar,.menu-masterdiv,.menu-menutrigger,.menu-homelink,[class^="wn"],[class*=" wn-"],.wascapa,#linha-do-tempo,.wasmapa,[data-mm],.dw-fig-map,.ds-fig-map,.pg-avex-section,.tema-escuro,.was-tema-aviso,.was-tema-solto,.leaflet-container,.maplibregl-map,.mapboxgl-map,.cesium-viewer,iframe,video,canvas,script,style,noscript,template';
var MID=new WeakMap();/* elemento -> {L:lum original, a:alpha, cor:true se bg colorido/vermelho, url:true} */
function rgba(c){var m=c&&c.match(/[\d.]+/g);if(!m)return null;return [+m[0],+m[1],+m[2],m[3]===undefined?1:+m[3]]}
function lum(r){return (0.2126*r[0]+0.7152*r[1]+0.0722*r[2])/255}
function sat(r){var mx=Math.max(r[0],r[1],r[2]),mn=Math.min(r[0],r[1],r[2]);return mx-mn}
function excl(e){return !!(e.closest&&e.closest(EXC))}
function info(e){var i=MID.get(e);if(i)return i;var cs=getComputedStyle(e),c=rgba(cs.backgroundColor)||[0,0,0,0],bi=cs.backgroundImage||'';
 i={L:lum(c),a:c[3],cor:sat(c)>70,url:bi.indexOf('url(')>=0,grad:bi.indexOf('gradient')>=0,pos:cs.position,c:c};MID.set(e,i);return i}
function opaco(i){return i.a>=0.85||i.url}
/* fundo efetivo (ancestral mais proximo com cor opaca ou imagem) */
function fundo(e){for(var p=e;p&&p.nodeType===1;p=p.parentElement){var i=info(p);if(opaco(i))return p}return null}
function absAte(e,stop){for(var p=e;p&&p!==stop&&p.nodeType===1;p=p.parentElement){var q=getComputedStyle(p).position;if(q==='absolute'||q==='fixed')return true}return false}
function corrRect(a,b){var x=Math.max(0,Math.min(a.right,b.right)-Math.max(a.left,b.left)),y=Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top));return x*y}
var VW=0;
function processar(raiz){
 VW=Math.max(D.documentElement.clientWidth,320);
 var todos=[raiz].concat([].slice.call(raiz.querySelectorAll('*')));
 var imgs=[];todos.forEach(function(e){if(e.nodeType!==1)return;var t=e.tagName;if(t==='IMG'||t==='PICTURE'||t==='VIDEO'||t==='CANVAS'||t==='IFRAME'||(info(e).url)){var r=e.getBoundingClientRect();if(r.width>40&&r.height>40)imgs.push([e,r])}});
 function sobreImg(e,r,dentroDe){var A=r.width*r.height;if(!A)return false;for(var k=0;k<imgs.length;k++){var im=imgs[k];if(im[0]===e||e.contains(im[0])||im[0].contains(e))continue;if(dentroDe&&!dentroDe.contains(im[0]))continue;if(corrRect(r,im[1])>=A*0.4)return true}return false}
 todos.forEach(function(e){
  if(e.nodeType!==1||e.hasAttribute('data-tcok'))return;
  var t=e.tagName;if(t==='SCRIPT'||t==='STYLE'||t==='svg'&&false)return;
  if(excl(e)){e.setAttribute('data-tcok','x');return}
  e.setAttribute('data-tcok','1');
  var cs=getComputedStyle(e),i=info(e),r=e.getBoundingClientRect();
  /* 1. fundo */
  if(!i.url&&i.a>0.3&&!i.cor&&i.L<0.25&&t!=='HTML'){
   var abs=(i.pos==='absolute'||i.pos==='fixed');
   if((abs||i.a<0.95||i.grad)&&sobreImg(e,r,null)){/* veu sobre foto: fica escuro */}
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
   if((temBorda||temFundo)&&txt.length<=60&&!(absAte(e,null)&&sobreImg(e,r,null))){
    var vermelho=temFundo&&i.cor&&i.c[0]>i.c[1]+60;
    e.classList.add(vermelho?'tc-btnr':'tc-btn');if(temFundo&&!vermelho)e.setAttribute('data-tcbf','1');if(temBorda)e.setAttribute('data-tcbc','1')}
  }
  /* 3. texto */
  var temTexto=false;for(var n=e.firstChild;n;n=n.nextSibling){if(n.nodeType===3&&/\S/.test(n.nodeValue)){temTexto=true;break}}
  var ehSvg=(e instanceof SVGElement);
  if(temTexto||ehSvg){
   var f=fundo(e),fi=f?info(f):null;
   if(f&&!fi.url&&!(fi.cor&&f!==D.body)&&!(e.closest('.tc-btnr'))&&!(absAte(e,f)&&sobreImg(e,r,f))){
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
 });
}
var P='html[data-tema="claro"][data-tema-pag]:not(#tc_a):not(#tc_b)';
var CSS=[
P+' body{background-color:#f7f5f0!important}',
P+' [data-tc="bg"]{background-color:#f7f5f0!important}',
P+' [data-tc="alt"]{background-color:#efece5!important}',
P+' [data-tc="card"]{background-color:#fff!important;box-shadow:0 0 0 1px #d9d4ca}',
P+' [data-tc="inh"]{background-color:transparent!important}',
P+' [data-tc="in"]{background-color:#fff!important;color:#1a1d21!important;border-color:#c9c4b8!important}',
P+' [data-tc="in"]::placeholder{color:#5f6873!important}',
P+' [data-tcg]{background-image:none!important}',
P+' [data-tct="tx"]{color:#1a1d21!important}',
P+' [data-tct="sc"]{color:#4a5361!important}',
P+' [data-tct="mu"]{color:#5f6873!important}',
P+' [data-tct="v"]{color:#a3180f!important}',
P+' [data-tcf]{fill:#1a1d21!important}',
P+' [data-tcs]{stroke:#1a1d21!important}',
P+' [data-tcb]{border-color:#d9d4ca!important}',
/* botoes no claro: base legivel; hover vermelho com texto branco */
P+' .tc-btn.tc-btn{color:#1a1d21!important}',
P+' .tc-btn.tc-btn[data-tcbc]{border-color:#c9c4b8!important}',
P+' .tc-btn.tc-btn:is([aria-selected="true"],[aria-pressed="true"],[aria-current]:not([aria-current="false"]),.w--current,.is-active,.active,.on,.sel,.ativo){color:#a3180f!important;border-color:#a3180f!important}',
P+' .tc-btn[data-tcbf]{background-color:#fff!important}',
P+' .tc-btn.tc-btn *:not(svg):not(svg *){color:inherit!important}',
P+' .tc-btn.tc-btn [data-tcs]{stroke:currentColor!important}',
P+' .tc-btn.tc-btn [data-tcf]{fill:currentColor!important}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) .tc-btn.tc-btn{cursor:pointer;transition:background-color .15s ease,border-color .15s ease,color .15s ease}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) :is(.tc-btn.tc-btn,.tc-btnr.tc-btnr):is(:hover,:focus-visible){background-color:#a3180f!important;border-color:#a3180f!important;color:#fff!important;background-image:none!important}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) :is(.tc-btn.tc-btn,.tc-btnr.tc-btnr):is(:hover,:focus-visible) *{color:#fff!important}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) :is(.tc-btn.tc-btn,.tc-btnr.tc-btnr):is(:hover,:focus-visible) :is(svg,svg *):not([fill="none"]):not([stroke]){fill:#fff!important}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) :is(.tc-btn.tc-btn,.tc-btnr.tc-btnr):is(:hover,:focus-visible) :is(svg,svg *)[stroke]:not([stroke="none"]),html[data-tema="claro"] :is(.tc-btn.tc-btn,.tc-btnr.tc-btnr):is(:hover,:focus-visible) [data-tcs]{stroke:#fff!important}',
'html[data-tema="claro"]:not(#tc_a):not(#tc_b) .tc-btnr.tc-btnr:hover{background-color:#8a140c!important;border-color:#8a140c!important}'
].join('\n');
window.WAS_TC={processar:processar,CSS:CSS,EXC:EXC};
})();
