/* WAS · Calendário do "Neste dia na aventura" (/on-this-day) · 1.2.0 · 07/12/2026: igual ao código que ficava no rodapé da página (v1.1), mais fotos leves de v1/leves-c (WebP 480/960) quando existem. */
(function(){var st=document.createElement('style');st.textContent=".ndc{--l:#262d37;--m:#9aa3ad;--t:#e6e6e6;--w:#fff;--r:#b90000;--b:#11161d;--k:#64aaff;background:#0b0f14;color:var(--t);padding:0 0 clamp(56px,6vw,96px)}.ndc-bar{margin-top:0!important}\n.ndc-wrap{max-width:1440px;width:calc(100% - 8vw);margin:0 auto}\n.ndc-lead{max-width:760px;margin:0;font:300 clamp(18px,1.4vw,22px)/1.5 Lato,sans-serif;color:var(--t)}\n.ndc-bar{position:sticky;top:70px;z-index:5;display:flex;align-items:center;gap:10px;margin-top:clamp(24px,3vw,40px);padding:12px 0;background:rgba(11,15,20,.92);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border-bottom:1px solid var(--l)}\n.ndc-meses{display:flex;gap:6px;overflow-x:auto;scrollbar-width:thin;flex:1;padding:2px}\n.ndc-meses button{flex:0 0 auto;min-width:56px;height:40px;padding:0 12px;border:1px solid #3a434e;border-radius:2px;background:none;color:#c9d1d9;font:600 13px/1 Montserrat,sans-serif;letter-spacing:.08em;text-transform:uppercase;cursor:pointer}\n.ndc-meses button:hover{color:#fff;border-color:#c9d1d9}.ndc-meses button[aria-pressed=true]{background:var(--r);border-color:var(--r);color:#fff}\n.ndc-seta{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border:1px solid #3a434e;border-radius:2px;background:none;color:#fff;cursor:pointer}\n.ndc-seta svg{width:18px;height:18px;stroke:currentColor;fill:none;stroke-width:2}\n.ndc-hoje{flex:0 0 auto;height:40px;padding:0 16px;border:0;border-radius:2px;background:var(--r);color:#fff;font:600 14px/1 Montserrat,sans-serif;cursor:pointer}\n.ndc-mt{display:flex;align-items:baseline;gap:16px;flex-wrap:wrap;margin:clamp(28px,3vw,44px) 0 clamp(18px,2vw,26px)}\n.ndc-mt h2{margin:0;font:700 clamp(30px,3vw,48px)/1.1 Montserrat,sans-serif;color:var(--w);text-transform:none}\n.ndc-mt span{font:400 14px/1 Lato,sans-serif;color:var(--m);letter-spacing:.06em;text-transform:uppercase}\n.ndc-grade{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:16px}\n.ndc-dia{display:flex;flex-direction:column;width:100%;padding:0;border:1px solid var(--l);border-radius:2px;background:var(--b);color:var(--t);text-align:left;cursor:pointer;overflow:hidden;transition:border-color .2s,transform .2s}\n.ndc-dia:hover{border-color:#5a6573;transform:translateY(-2px)}.ndc-dia.hj{border-color:var(--r);box-shadow:inset 0 3px 0 var(--r)}\n.ndc-ft{position:relative;display:block;aspect-ratio:16/10;background:#0b0f14;overflow:hidden}\n.ndc-ft img{display:block;width:100%;height:100%;object-fit:cover;opacity:.85;transition:opacity .2s}.ndc-dia:hover .ndc-ft img{opacity:1}\n.ndc-ft svg{position:absolute;inset:0;margin:auto;width:40px;height:40px;stroke:#3a434e}\n.ndc-n{position:absolute;left:0;top:0;min-width:44px;padding:8px 10px;background:rgba(11,15,20,.85);color:#fff;font:700 20px/1 Montserrat,sans-serif;text-align:center}\n.ndc-dia.hj .ndc-n{background:var(--r)}\n.ndc-c{display:block;padding:12px 14px 14px}\n.ndc-a{display:flex;align-items:baseline;justify-content:space-between;gap:8px}\n.ndc-a b{font:700 18px/1.2 Montserrat,sans-serif;color:var(--w)}\n.ndc-a small{font:600 11px/1.2 Montserrat,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--m)}\n.ndc-x{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;margin-top:6px;font:400 15px/1.45 Lato,sans-serif;color:#c9d1d9}\n.ndc-mais{display:inline-block;margin-top:8px;font:600 12px/1 Montserrat,sans-serif;color:var(--k)}\n.ndc-nota{margin:20px 0 0;font:400 13px/1.5 Lato,sans-serif;color:#7d8793}\n.ndc-erro{color:var(--m);font:400 16px/1.5 Lato,sans-serif;text-align:center;padding:40px 0}\n.ndc-dia:focus-visible,.ndc-meses button:focus-visible,.ndc-seta:focus-visible,.ndc-hoje:focus-visible,.ndc-dl a:focus-visible,.ndc-dl button:focus-visible{outline:2px solid #fff;outline-offset:2px}\n.ndc-dl{width:min(920px,calc(100% - 32px));max-height:calc(100% - 48px);padding:0;border:0;border-top:4px solid #b90000;border-radius:2px;background:#11161d;color:#e6e6e6;overscroll-behavior:contain}\n.ndc-dl::backdrop{background:rgba(0,0,0,.72);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}\n.ndc-dh{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:10px;padding:14px 18px;background:#11161d;border-bottom:1px solid #262d37}\n.ndc-dh h3{flex:1;margin:0;font:700 clamp(20px,2vw,26px)/1.2 Montserrat,sans-serif;color:#fff}\n.ndc-dh h3 small{margin-left:10px;font:400 13px/1 Lato,sans-serif;color:#9aa3ad;letter-spacing:.06em;text-transform:uppercase}\n.ndc-fe{width:40px;height:40px;border:0;background:none;color:#fff;font:400 28px/1 Lato,sans-serif;cursor:pointer}\n.ndc-fato{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:24px;padding:22px 18px;border-top:1px solid #262d37}\n.ndc-fato:first-of-type{border-top:0}\n.ndc-fato figure{margin:0}.ndc-ph{display:block;aspect-ratio:4/3;background:#0b0f14}.ndc-ph img{display:block;width:100%;height:100%;object-fit:contain}\n.ndc-cr{display:block;margin-top:6px;font:400 11px/1.4 Lato,sans-serif;color:#7d8793}.ndc-cr a{color:inherit}\n.ndc-fa{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:0}.ndc-fa b{font:700 clamp(32px,3vw,44px)/1 Montserrat,sans-serif;color:#fff}\n.ndc-fa span{font:600 12px/1.2 Montserrat,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#9aa3ad}\n.ndc-ft2{margin:12px 0 0;font:300 clamp(17px,1.4vw,20px)/1.5 Lato,sans-serif;color:#e6e6e6}\n.ndc-lk{display:flex;flex-wrap:wrap;gap:6px 18px;margin:14px 0 0;padding:0;list-style:none;font:400 14px/1.4 Lato,sans-serif;color:#9aa3ad}\n.ndc-lk a{color:#64aaff;text-decoration:none;border-bottom:1px solid rgba(100,170,255,.35)}\n@media (max-width:767px){.ndc-hoje{padding:0 12px}.ndc-bar{gap:6px}.ndc-grade{grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}.ndc-x{-webkit-line-clamp:4;font-size:14px}.ndc-fato{grid-template-columns:1fr;gap:14px}}\n@media (prefers-reduced-motion:reduce){.ndc-dia{transition:none}.ndc-dia:hover{transform:none}}\n";document.head.appendChild(st)})();
(function(){
if(window.__wasNdCal)return;window.__wasNdCal=1;
var P='/v1/neste-dia/',W='https://was-mapa-dados.albertoandrich.workers.dev'+P,J='https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@87f5a6e077e7afb0dabf0a2337841a707af56b7f'+P;
var DADOS=[W+'neste-dia-dados.json',J+'neste-dia-dados.json'],FRU=W+'neste-dia-fr.json';
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0,PRE=['','/en','/es','/fr'][L];
var N=' ';
var T={
hoje:['Hoje','Today','Hoy','Aujourd’hui'],mesAnt:['Mês anterior','Previous month','Mes anterior','Mois précédent'],mesProx:['Próximo mês','Next month','Mes siguiente','Mois suivant'],
diaAnt:['Dia anterior','Previous day','Día anterior','Jour précédent'],diaProx:['Próximo dia','Next day','Día siguiente','Jour suivant'],fechar:['Fechar','Close','Cerrar','Fermer'],
fatos:[['fato','fatos'],['event','events'],['hecho','hechos'],['fait','faits']],mais:[['mais 1 fato','mais {n} fatos'],['1 more event','{n} more events'],['1 hecho más','{n} hechos más'],['1 autre fait','{n} autres faits']],
foto:['Foto','Photo','Foto','Photo'+N],perfil:['Perfil','Profile','Perfil','Profil'+N],destino:['Destino','Destination','Destino','Destination'+N],rep:['Reportagem','Feature','Reportaje','Reportage'+N],
erro:['Não foi possível carregar os dados agora.','The data could not be loaded right now.','No se pudieron cargar los datos ahora.','Impossible de charger les données pour le moment.'],
hojeE:['hoje','today','hoy','aujourd’hui']};
var K={nasc:['Nascimento','Birth','Nacimiento','Naissance'],morte:['Morte','Death','Muerte','Décès'],exped:['Expedição','Expedition','Expedición','Expédition'],cume:['Cume','Summit','Cumbre','Sommet'],descob:['Descoberta','Discovery','Descubrimiento','Découverte'],parque:['Área protegida','Protected area','Área protegida','Aire protégée'],vulcao:['Vulcão','Volcano','Volcán','Volcan'],voo:['Aviação','Aviation','Aviación','Aviation'],espaco:['Espaço','Space','Espacio','Espace'],naufragio:['Naufrágio','Shipwreck','Naufragio','Naufrage'],marco:['Marco','Milestone','Hito','Jalon'],natureza:['Natureza','Nature','Naturaleza','Nature']};
var MES=[['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'],['January','February','March','April','May','June','July','August','September','October','November','December'],['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']];
var MESC=[['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'],['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'],['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.']];
var LIC={'Public domain':['Domínio público','Public domain','Dominio público','Domaine public'],'No restrictions':['Sem restrições conhecidas','No known restrictions','Sin restricciones conocidas','Aucune restriction connue']};
var ND=[31,29,31,30,31,30,31,31,30,31,30,31];
var ICO='<svg viewBox="0 0 24 24" fill="none" stroke-width="1.4" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="1"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>';
var SE=['<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>','<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'];
function t(k){return T[k][L]}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function pad(n){return(n<10?'0':'')+n}function ch(m,d){return pad(m)+'-'+pad(d)}
function cap(s){return s.charAt(0).toUpperCase()+s.slice(1)}
function dataTxt(k){var m=+k.slice(0,2),d=+k.slice(3);return L==1?MES[1][m-1]+' '+d:L==3?(d==1?'1er':d)+' '+MES[3][m-1]:d+' de '+MES[L][m-1]}
function anoTxt(y){return y<0?(-y)+(L==1?' BC':L==3?N+'av.'+N+'J.-C.':' a.C.'):String(y)}
var LVC_B='https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-c/',LVC=null;
function lvcK(f){try{f=decodeURIComponent(f)}catch(e){}f=f.replace(/ /g,'_');var h=5381;for(var i=0;i<f.length;i++)h=((h*33)^f.charCodeAt(i))>>>0;return f.replace(/\.[A-Za-z0-9]+$/,'').replace(/[^A-Za-z0-9_-]/g,'_').slice(0,60)+'-'+h.toString(16)}
var LVC_P=fetch(LVC_B+'indice.json').then(function(r){return r.ok?r.json():[]}).then(function(a){LVC={};a.forEach(function(k){LVC[k]=1})}).catch(function(){LVC={}});
function lvcEspera(){return Promise.race([LVC_P,new Promise(function(r){setTimeout(r,1500)})])}
function img(f,w){if(LVC){var k=lvcK(f);if(LVC[k])return LVC_B+k+'-'+(w>480?960:480)+'.webp'}return 'https://commons.wikimedia.org/wiki/Special:FilePath/'+encodeURIComponent(f)+'?width='+w}
function lic(c){return LIC[c]?LIC[c][L]:c}
function tipo(u){return /^\/explorers\//.test(u)?t('perfil'):/^\/destinations\//.test(u)?t('destino'):t('rep')}
function fnv(s){var x=0x811c9dc5;for(var i=0;i<s.length;i++){x^=s.charCodeAt(i);x=Math.imul(x,0x01000193)>>>0}return('0000000'+x.toString(16)).slice(-8)}
var now=new Date(),HK=ch(now.getMonth()+1,now.getDate());
function mover(k,d){var m=+k.slice(0,2),x=+k.slice(3)+d;if(x<1){m=m==1?12:m-1;x=ND[m-1]}else if(x>ND[m-1]){m=m==12?1:m+1;x=1}return ch(m,x)}
function valida(k){if(!/^\d\d-\d\d$/.test(k||''))return null;var m=+k.slice(0,2),d=+k.slice(3);return m>=1&&m<=12&&d>=1&&d<=ND[m-1]?k:null}

var hd=document.getElementById('inicio')||document.querySelector('header.pg-avex-section')||document.querySelector('header');
var sec=document.createElement('section');sec.className='ndc';sec.id='calendario';
sec.innerHTML='<div class="ndc-wrap"><div class="ndc-bar"><button type="button" class="ndc-seta" data-m="-1" aria-label="'+t('mesAnt')+'" title="'+t('mesAnt')+'">'+SE[0]+'</button><div class="ndc-meses" role="group">'+MESC[L].map(function(m,i){return '<button type="button" data-mes="'+(i+1)+'" aria-pressed="false" aria-label="'+esc(cap(MES[L][i]))+'">'+esc(m)+'</button>'}).join('')+'</div><button type="button" class="ndc-seta" data-m="1" aria-label="'+t('mesProx')+'" title="'+t('mesProx')+'">'+SE[1]+'</button><button type="button" class="ndc-hoje">'+t('hoje')+'</button></div><div class="ndc-mt"><h2></h2><span></span></div><div class="ndc-grade" aria-live="polite"></div></div>';
if(hd&&hd.parentNode)hd.parentNode.insertBefore(sec,hd.nextSibling);else document.body.appendChild(sec);
var dl=document.createElement('dialog');dl.className='ndc-dl';dl.setAttribute('aria-labelledby','ndc-dt');
dl.innerHTML='<div class="ndc-dh"><button type="button" class="ndc-seta" data-d="-1" aria-label="'+t('diaAnt')+'" title="'+t('diaAnt')+'">'+SE[0]+'</button><h3 id="ndc-dt"></h3><button type="button" class="ndc-seta" data-d="1" aria-label="'+t('diaProx')+'" title="'+t('diaProx')+'">'+SE[1]+'</button><button type="button" class="ndc-fe" aria-label="'+t('fechar')+'" title="'+t('fechar')+'">×</button></div><div class="ndc-db"></div>';
document.body.appendChild(dl);
var grade=sec.querySelector('.ndc-grade'),h2=sec.querySelector('.ndc-mt h2'),cont=sec.querySelector('.ndc-mt span'),M={},mesV=+HK.slice(0,2),diaV=null;

function principal(l){for(var i=0;i<l.length;i++)if(l[i].p)return l[i];return l[0]}
function desenha(){
  sec.querySelectorAll('[data-mes]').forEach(function(b){b.setAttribute('aria-pressed',+b.getAttribute('data-mes')==mesV?'true':'false')});
  var at=sec.querySelector('[data-mes="'+mesV+'"]');if(at&&at.scrollIntoView&&at.parentNode.scrollWidth>at.parentNode.clientWidth)at.parentNode.scrollLeft=at.offsetLeft-at.parentNode.clientWidth/2;
  h2.textContent=cap(MES[L][mesV-1]);var tot=0,s='';
  for(var d=1;d<=ND[mesV-1];d++){var k=ch(mesV,d),l=M[k]||[];tot+=l.length;if(!l.length)continue;var f=principal(l),n=l.length-1;
    s+='<button type="button" class="ndc-dia'+(k==HK?' hj':'')+'" data-k="'+k+'" aria-label="'+esc(dataTxt(k)+(k==HK?' ('+t('hojeE')+')':'')+(L==3?N:'')+': '+anoTxt(f.y)+'. '+f.t[L])+'"><span class="ndc-ft">'+(f.p?'<img loading="lazy" decoding="async" src="'+img(f.p.f,360)+'" alt="">':ICO)+'<span class="ndc-n">'+d+'</span></span><span class="ndc-c"><span class="ndc-a"><b>'+anoTxt(f.y)+'</b><small>'+esc((K[f.k]||K.marco)[L])+'</small></span><span class="ndc-x">'+esc(f.t[L])+'</span>'+(n>0?'<span class="ndc-mais">+ '+esc(T.mais[L][n==1?0:1].replace('{n}',n))+'</span>':'')+'</span></button>'}
  grade.innerHTML=s||'<p class="ndc-erro">'+t('erro')+'</p>';cont.textContent=tot+' '+T.fatos[L][tot==1?0:1];
}
function fato(f){
  var ph=f.p?'<span class="ndc-ph"><img loading="lazy" decoding="async" src="'+img(f.p.f,800)+'" alt="'+esc(f.t[L].slice(0,140))+'"></span><span class="ndc-cr">'+t('foto')+': '+(f.p.a?esc(f.p.a)+', ':'')+'<a href="https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(f.p.f)+'" target="_blank" rel="noopener">'+esc(lic(f.p.c))+', Wikimedia Commons</a></span>':'<span class="ndc-ph" style="display:flex;align-items:center;justify-content:center">'+ICO.replace('<svg','<svg style="width:56px;height:56px;stroke:#3a434e"')+'</span>';
  var li=(f.l||[]).map(function(x){return '<li>'+tipo(x.u)+': <a href="'+PRE+x.u+'">'+esc(x.n[L])+'</a></li>'}).join('');
  return '<article class="ndc-fato"><figure>'+ph+'</figure><div><p class="ndc-fa"><b>'+anoTxt(f.y)+'</b><span>'+esc((K[f.k]||K.marco)[L])+'</span></p><p class="ndc-ft2">'+esc(f.t[L])+'</p>'+(li?'<ul class="ndc-lk">'+li+'</ul>':'')+'</div></article>';
}
function abre(k,push){
  k=valida(k);if(!k)return;diaV=k;var l=M[k]||[];
  dl.querySelector('h3').innerHTML=esc(dataTxt(k))+'<small>'+(k==HK?t('hojeE')+' · ':'')+l.length+' '+T.fatos[L][l.length==1?0:1]+'</small>';
  dl.querySelector('.ndc-db').innerHTML=l.length?l.map(fato).join(''):'<p class="ndc-erro">'+t('erro')+'</p>';dl.querySelector('.ndc-db').scrollTop=0;dl.scrollTop=0;
  if(!dl.open){if(dl.showModal)dl.showModal();else dl.setAttribute('open','')}
  if(push!==false&&location.hash!=='#'+k)history.replaceState(null,'','#'+k);
  var m=+k.slice(0,2);if(m!==mesV){mesV=m;desenha()}
}
function fecha(){if(dl.open){if(dl.close)dl.close();else dl.removeAttribute('open')}}
dl.addEventListener('close',function(){if(diaV){history.replaceState(null,'','#'+pad(mesV));var b=grade.querySelector('[data-k="'+diaV+'"]');diaV=null;if(b)b.focus()}});
dl.addEventListener('click',function(e){if(e.target===dl){fecha();return}var b=e.target.closest('[data-d]');if(b){abre(mover(diaV,+b.getAttribute('data-d')));return}if(e.target.closest('.ndc-fe'))fecha()});
sec.addEventListener('click',function(e){
  var c=e.target.closest('[data-k]');if(c){abre(c.getAttribute('data-k'));return}
  var b=e.target.closest('[data-mes]');if(b){mesV=+b.getAttribute('data-mes');desenha();history.replaceState(null,'','#'+pad(mesV));return}
  var m=e.target.closest('[data-m]');if(m){mesV=(mesV+11+(+m.getAttribute('data-m')))%12+1;desenha();history.replaceState(null,'','#'+pad(mesV));return}
  if(e.target.closest('.ndc-hoje')){mesV=+HK.slice(0,2);desenha();abre(HK)}
});
/* 1.2.1 (22/12/2026): #MM-DD-ANO abre o dia e para no fato daquele ano */
function hashFato(h){return(h.match(/^(\d\d-\d\d)-(-?\d+)$/)||[])}
function vaiFato(k,ano){var l=M[k]||[],i=-1;for(var j=0;j<l.length;j++)if(String(l[j].y)==ano){i=j;break}if(i<0)return;
  var vivo=true,n=0,ev=['wheel','touchstart','pointerdown','keydown'];function fim(){vivo=false;ev.forEach(function(x){removeEventListener(x,fim,true)})}
  ev.forEach(function(x){addEventListener(x,fim,{capture:true,passive:true})});
  (function vai(){if(!vivo||!dl.open)return;var a=dl.querySelector('.ndc-db').children[i];if(a){a.classList.add('ndc-alvo');a.scrollIntoView({block:'start',behavior:'instant'})}if(++n<16)setTimeout(vai,250);else fim()})()}
function lerHash(){var h=location.hash.slice(1),hf=hashFato(h);if(hf[1]&&valida(hf[1])){mesV=+hf[1].slice(0,2);desenha();abre(hf[1],false);vaiFato(hf[1],hf[2]);return}if(valida(h)){mesV=+h.slice(0,2);desenha();abre(h,false)}else if(/^\d\d$/.test(h)&&+h>=1&&+h<=12){mesV=+h;fecha();desenha()}}
window.addEventListener('hashchange',lerHash);
grade.innerHTML='<p class="ndc-erro" style="opacity:.6">…</p>';
function busca(i){return fetch(DADOS[i]).then(function(r){if(!r.ok)throw 0;return r.json()}).catch(function(e){if(i+1<DADOS.length)return busca(i+1);throw e})}
function frD(){if(L!=3)return Promise.resolve(null);if(window.WAS_ND_FR)return Promise.resolve(window.WAS_ND_FR);return fetch(FRU).then(function(r){return r.ok?r.json():null}).catch(function(){return null})}
Promise.all([busca(0),frD(),lvcEspera()]).then(function(A){var j=A[0],F=A[1];
  if(L==3){var TT=(F&&F.t)||{},LL=(F&&F.l)||{};j.fatos.forEach(function(f){if(f.t.length<4)f.t[3]=TT[fnv(f.t[0])]||f.t[1];(f.l||[]).forEach(function(x){if(x.n.length<4)x.n[3]=LL[x.u]||x.n[1]})})}
  j.fatos.forEach(function(f){(M[f.d]=M[f.d]||[]).push(f)});
  var h=location.hash.slice(1);if(valida(h)||hashFato(h)[1]||/^\d\d$/.test(h))lerHash();else desenha();
}).catch(function(){grade.innerHTML='<p class="ndc-erro">'+t('erro')+'</p>'});
})();
