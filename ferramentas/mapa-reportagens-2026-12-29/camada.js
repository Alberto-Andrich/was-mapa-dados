// camada S, Grandes reportagens: um ponto por lugar, com uma frase e o link de cada reportagem que fala dele. Começa desligada.
// O arquivo só é pedido depois que o mapa apareceu; se falhar, a linha sai do painel e o resto segue igual.
let REP=null;const REPG={},TXS={pt:{ler:'Ler a reportagem',so:'Ver só as reportagens no mapa'},en:{ler:'Read the story',so:'Show only the stories on the map'},
 es:{ler:'Leer el reportaje',so:'Ver solo los reportajes en el mapa'},fr:{ler:'Lire le reportage',so:'Voir seulement les reportages sur la carte'}}[LDAD];
(function(){const st=document.createElement('style');st.textContent=
 '.wasmapa .ponto.av-S{width:14px;height:17px;box-sizing:border-box;border-radius:1px;border:1.5px solid #14181d;box-shadow:0 0 0 1px rgba(243,227,189,.55);background:linear-gradient(#b90000 0 0) 2px 2px/7px 3px no-repeat,linear-gradient(#4a3f2a 0 0) 2px 7px/7px 1px no-repeat,linear-gradient(#4a3f2a 0 0) 2px 10px/7px 1px no-repeat,#f3e3bd}'+
 '#fichaConteudo .corpo:has(>.rp) .chapeu{padding-right:84px}#fichaConteudo .rp{margin:0!important;padding:12px 14px;border:1px solid #4a5563;border-left:5px solid #f3e3bd;border-radius:5px;background:#1b222b}#fichaConteudo .rp small{display:block;margin:0 0 6px;color:#f3e3bd;font:600 13px/1.35 Montserrat,system-ui,sans-serif}#fichaConteudo .rp b{display:block;margin:0 0 4px;color:#fff;font:700 15px/1.3 Montserrat,system-ui,sans-serif}#fichaConteudo .rp p{margin:0 0 10px!important;color:#fff;font-size:16px;line-height:1.5}'+
 '#fichaConteudo .rp .btn{display:inline-flex;align-items:center;min-height:44px;padding:10px 16px;box-sizing:border-box;border-radius:5px;background:#b90000;color:#fff;font:600 15px/1.15 Montserrat,system-ui,sans-serif;text-decoration:none}#fichaConteudo .rp .btn:hover{background:#d40000}#fichaConteudo .rp .btn:focus-visible{outline:3px solid #fff;outline-offset:2px}'+
 '.wasmapa #painel .camadas #subf-S .rp-so{min-height:44px;width:100%;margin:2px 0 8px;padding:8px 12px;border:1px solid currentColor;border-radius:5px;background:none;color:inherit;font:600 13px/1.3 Montserrat,system-ui,sans-serif!important;text-align:left;cursor:pointer}.wasmapa #painel .camadas #subf-S .rp-so:hover{background:#b90000;color:#fff}.wasmapa #painel .camadas #subf-S .rp-so:focus-visible{outline:3px solid #64aaff;outline-offset:2px}';document.head.appendChild(st)})();
// folha de reportagem: papel creme, título vermelho, duas linhas de texto
function repForma(x,o){x.fillStyle='#14181d';x.fillRect(o,o,16,19);x.fillStyle='#f3e3bd';x.fillRect(o+1.5,o+1.5,13,16);x.fillStyle='#b90000';x.fillRect(o+3.5,o+4,9,3.5);x.fillStyle='#4a3f2a';x.fillRect(o+3.5,o+9.5,9,1.5);x.fillRect(o+3.5,o+12.7,6.5,1.5)}
function repPedir(nomes,marcador){const falha=()=>{const i=$('cam-S');if(i) i.closest('label').remove()};
  const vai=()=>pegaJ(GHB+'mapa-aventura/reportagens/reportagens-@@DADOS-'+LDAD+'.json').then(d=>{if(!d.p||!d.p.length||!d.r) throw 0;repMontar(d,nomes,marcador)}).catch(falha);
  window.requestIdleCallback?requestIdleCallback(vai,{timeout:3000}):setTimeout(vai,800)}
function repMontar(d,nomes,marcador){REP=d;const cb=$('cam-S'),lb=cb.closest('label'),gr={},cur=n=>n.split(/, | \(/)[0],outros=MKF.filter(f=>f.k!=='I');d.r.forEach((r,i)=>gr['r'+i]=r[1]);
  AV.S={nome:CAT.S.l,sing:CAT.S.l,dif:{},grupos:gr,pontos:d.p};
  for(const p of d.p){p.g=[...new Set(p.e.map(e=>'r'+e[0]))];const tt=p.g.map(g=>gr[g]).join(' · ');p.el=marcador('av av-S',p.n+' · '+tt,[p.x,p.y],()=>abrirRep(p));const f=MKF[MKF.length-1];f.sub=tt;
    // o mesmo lugar de outra camada conta uma vez só no círculo, e o cartão liga um ao outro
    let ir=null,bd=60,gu=null,gd=60;for(const o of outros){const k=distKm(o.xy,f.xy);if(k>=60) continue;const n=o.nome.split(' · ')[0];if(k<1.5||mesmoLugar(cur(p.n),n)||mesmoLugar(cur(n),p.n)){if(k<bd){bd=k;ir=o}if(o.k==='A'&&k<gd){gd=k;gu=o}}}
    f.lu=ir?ir.lu:f.i;if(gu) REPG[p.n]=AV.A.pontos.find(q=>q.mk===gu);
    MARC.S.push(p.el);if(!cb.checked) p.el._s.add('oculto');
    nomes.push({n:p.n,s:sem(p.n+' '+p.e.map(e=>(e[3]||'')+' '+d.r[e[0]][1]+' '+d.r[e[0]][2]).join(' ')+' '+CAT.S.l+' reportagem reportaje reportage story'),t:CAT.S.l+' · '+tt,av:['S',p],pr:1})}
  mkImagens('S');conta.S=d.p.length;lb.querySelector('.n').textContent=fmt.format(conta.S);subFiltro('S',lb);const sf=$('subf-S');sf.hidden=!cb.checked;
  const so=document.createElement('button');so.type='button';so.className='rp-so';so.textContent=TXS.so;so.onclick=()=>{try{const u=new URL(location.href);u.searchParams.set('f','reportagens');history.replaceState(history.state,'',u.pathname+u.search+u.hash)}catch(_){return}if(!FCHIP) FTOD=null;filtroLink();if(estreito()) PALCO.classList.remove('gaveta')};sf.querySelector('.sfc').after(so);
  // ?f=reportagens&cat=languages-in-contact: só os lugares de uma reportagem
  let c='';try{c=new URLSearchParams(location.search).get('cat')||(window.WAS_MAPA||{}).cat||''}catch(_){}
  const nm=[];if(cb.checked) c.split(',').forEach(q=>{const i=d.r.findIndex(r=>r[0]===q.trim()),b=i<0?null:sf.querySelector('button[data-g="r'+i+'"]');if(b){b.click();nm.push(d.r[i][1])}});
  if(nm.length&&FCHIP){const b=FCHIP.querySelector('b');if(b) b.textContent=nm.join(' · ')}
  mkAgenda();const b=$('busca');if(b.value.trim().length>1&&!$('resultados').hidden) b.dispatchEvent(new Event('input'))}
function abrirRep(p){p.el.classList.remove('oculto');marcar(p.el);const g=REPG[p.n],av=g&&g.a?avGuia(g):g&&(g._av||g._lv)||(p.cc&&GUI&&GUI.av[p.cc]?avFicha({cc:p.cc}):null);
  mostrar('<div class="corpo sem-foto"><p class="chapeu" data-ic="ponto av av-S">'+esc(CAT.S.l)+'</p><h2 class="nome">'+esc(p.n)+'</h2>'+
    p.e.map(e=>{const r=REP.r[e[0]];return '<div class="rp"><small>'+esc(r[2])+'</small>'+(e[3]?'<b>'+esc(e[3])+'</b>':'')+'<p>'+esc(e[1])+'</p><a class="btn" href="'+PRE+'/world/'+esc(r[0])+(e[2]?'#'+esc(e[2]):'')+'" aria-label="'+esc(TXS.ler+(LDAD==='fr'?' : ':': ')+r[2])+'">'+esc(TXS.ler)+'</a></div>'}).join('')+avHtml(av)+acoes(p)+'</div>');
  $('aproximar').onclick=()=>voar([p.x,p.y],7);centrar([p.x,p.y])}
