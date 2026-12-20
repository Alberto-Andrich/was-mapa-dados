// v131 (20/12/2026, Alberto, REGRA DE OURO dos mapas): no Plano, com o mapa afastado, o mundo aparece achatado nos polos, como no Mapa da aventura
// (projeção cilíndrica de Patterson, imagem pré-projetada do Worker); Groenlândia e Antártica no tamanho certo. Ao aproximar, entra o plano detalhado.
const VPAT=f=>{const f2=f*f;return f*(1.0148+f2*f2*(0.23185+f2*(-0.14499+f2*0.02406)))},
  VdPAT=f=>{const f2=f*f;return 1.0148+f2*f2*(1.15925+f2*(-1.01493+f2*0.21654))},
  ViPAT=y=>{let f=y/1.0148;for(let i=0;i<12;i++)f-=(VPAT(f)-y)/VdPAT(f);return Math.max(-Math.PI/2,Math.min(Math.PI/2,f))},
  VYM=VPAT(Math.PI/2),VR=Math.PI/180,VT=2*Math.PI;
const VURL=['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-visao-mundial-v1-2048.jpg','https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-visao-mundial-v1-4096.jpg'];
const s2zV=s=>Math.log2(s*VT/512),z2sV=z=>512*Math.pow(2,z)/VT;
function visSmin(M){const w=M.cont.clientWidth||600,h=M.cont.clientHeight||400;return Math.max(h/(2*VYM),w/VT)}
function visZmin(M){return s2zV(visSmin(M))}
function visZT(M){return Math.max(3,visZmin(M)+0.6)}
const VIMG=[null,null];function visImg(i,cb){if(VIMG[i]){if(VIMG[i].complete) cb();else VIMG[i].addEventListener('load',cb);return VIMG[i]}const a=new Image();a.decoding='async';a.addEventListener('load',cb);a.src=VURL[i];return VIMG[i]=a}
TX['Mapa plano do mundo, do Polo Norte à Antártica']=['Flat world map, from the North Pole to Antarctica','Mapa plano del mundo, del Polo Norte a la Antártida','Carte plane du monde, du pôle Nord à l’Antarctique'];
let VCSS=0;
function visao(M){const {map,cont,box,S}=M,cfg=S.cfg;
  if(!VCSS){VCSS=1;const st=document.createElement('style');st.textContent='.wmm .wmm-vis{position:absolute;inset:0;z-index:1;background:#0a1622;touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none;-webkit-tap-highlight-color:transparent}.wmm .wmm-vis[hidden]{display:none}.wmm .wmm-vis.arrasta{cursor:grabbing}.wmm .wmm-vis canvas{position:absolute;left:0;top:0;width:100%;height:100%;display:block}.wmm.wmm-vis-on .wmm-av{display:none}';document.head.appendChild(st)}
  const V=M.vis={on:false,l0:0,yc:0,s:1,w:1,h:1,raf:0,eu:0};
  const el=document.createElement('div');el.className='wmm-vis';el.hidden=true;
  const cv=document.createElement('canvas');cv.setAttribute('role','img');cv.setAttribute('aria-label',t('Mapa plano do mundo, do Polo Norte à Antártica'));el.appendChild(cv);cont.appendChild(el);const x=cv.getContext('2d');
  const IC={};const ico=nm=>{if(IC[nm]) return IC[nm];const d=nm==='mk'?icone(cfg.k,false):nm==='mk-g'?icone(cfg.k,true):marcaCitado(nm.slice(3));const c=document.createElement('canvas');c.width=d.width;c.height=d.height;c.getContext('2d').putImageData(d,0,0);return IC[nm]=c};
  const pre=ll=>({lx:ll[0]*VR,y:VPAT(Math.max(-90,Math.min(90,ll[1]))*VR)});
  const XY=c=>{let d=c.lx-V.l0;d-=VT*Math.round(d/VT);return [V.w/2+d*V.s,V.h/2-(c.y-V.yc)*V.s]};
  const cop=(x0,m)=>{const W=VT*V.s,r=[x0];for(let k=1;k<4;k++){if(x0+k*W<V.w+m) r.push(x0+k*W);if(x0-k*W>-m) r.push(x0-k*W)}return r};
  const limita=()=>{const sm=visSmin(M);if(V.s<sm) V.s=sm;const meio=V.h/2/V.s;V.yc=VYM-meio<=meio-VYM?0:Math.max(meio-VYM,Math.min(VYM-meio,V.yc));V.l0=((V.l0+Math.PI)%VT+VT)%VT-Math.PI};
  // linhas: longitudes contínuas (rotas que cruzam o antimeridiano não dão a volta ao mundo)
  const LN=()=>V.ln||(V.ln=(M.linhas||[]).map(f=>{const cs=f.geometry.coordinates;let px=null;const q=cs.map(p=>{let lo=p[0];if(px!=null){lo=px+(((lo-px)%360+540)%360-180)}px=lo;return [lo*VR,VPAT(Math.max(-90,Math.min(90,p[1]))*VR)]});return {f,q}}));
  const PTS=()=>V.pt||(V.pt=[].concat((S.pts||[]).map(p=>Object.assign({t:'mk',i:p.i,n:p.d&&p.d.n,eu:p.eu},pre(p.xy))),(S.cit||[]).map(c=>Object.assign({t:'ct',i:c.i,n:c.n,k:c.t},pre(c.xy)))));
  // v132: camadas de preenchimento da página (ex.: países pintados da Burocracia) também na visão, com clique
  const BASEF=new Set(['gelo','oceano','bati','lagos','calota']);let FX=[];
  const caminhos=d=>(d.features||[]).map(f=>{const g=f.geometry;if(!g) return null;const pl=g.type==='Polygon'?[g.coordinates]:g.type==='MultiPolygon'?g.coordinates:[];if(!pl.length) return null;const P2=new Path2D();
    pl.forEach(pg=>pg.forEach(r=>{r.forEach((q,i)=>{const X=q[0]*VR*1000,Y=-VPAT(Math.max(-90,Math.min(90,q[1]))*VR)*1000;i?P2.lineTo(X,Y):P2.moveTo(X,Y)});P2.closePath()}));return {P:P2,f}}).filter(Boolean);
  let FLc=null;const fills=()=>FLc||(FLc=fills0());
  const fills0=()=>{let ls;try{ls=(map.getLayersOrder?map.getLayersOrder():[]).map(id=>{const l=map.getLayer(id);return l&&{id,type:l.type,source:l.source,layout:{visibility:map.getLayoutProperty(id,'visibility')},paint:l.type==='fill'?{'fill-color':map.getPaintProperty(id,'fill-color'),'fill-opacity':map.getPaintProperty(id,'fill-opacity')}:{}}}).filter(Boolean)}catch(_){return []}
    return ls.filter(l=>l.type==='fill'&&!BASEF.has(l.id)&&!(l.layout&&l.layout.visibility==='none')).map(l=>{const so=map.getSource(l.source);if(!so||so.type!=='geojson') return null;
      let d=so._data&&so._data.geojson;if(!d){try{d=so.serialize().data}catch(_){}}if(!d||typeof d!=='object') return null;
      let o=FX.find(q=>q.id===l.id);if(!o||o.ref!==d){o={id:l.id,src:l.source,ref:d,f:caminhos(d)};FX=FX.filter(q=>q.id!==l.id).concat(o)}
      const pc=l.paint&&l.paint['fill-color'],po=l.paint&&l.paint['fill-opacity'];o.cor=pc;o.op=typeof po==='number'?po:0.6;return o}).filter(Boolean)};
  const corDe=(o,f)=>{const c=o.cor;if(typeof c==='string') return c;if(Array.isArray(c)&&c[0]==='get') return (f.properties||{})[c[1]]||'#888';return '#888'};
  const naArea=(px,py)=>{const FL=fills();if(!FL.length) return null;let lx=V.l0+(px-V.w/2)/V.s;lx=((lx+Math.PI)%VT+VT)%VT-Math.PI;const X=lx*1000,Y=-(V.yc-(py-V.h/2)/V.s)*1000;
    x.save();x.setTransform(1,0,0,1,0,0);let r=null;for(let i=FL.length-1;i>=0&&!r;i--){for(const q of FL[i].f){if(x.isPointInPath(q.P,X,Y,'evenodd')){r={o:FL[i],q,lx};break}}}x.restore();return r};
  const selF=l=>{try{const f=map.getLayer(l)&&map.getFilter(l);return f&&f[2]!=null?f[2]:-1}catch(_){return -1}};
  const desenha=()=>{V.raf=0;if(!V.on) return;const w=cont.clientWidth||600,h=cont.clientHeight||400,dpr=Math.min(devicePixelRatio||1,2),cw=Math.round(w*dpr),ch=Math.round(h*dpr);
    if(cv.width!==cw||cv.height!==ch){cv.width=cw;cv.height=ch}V.w=w;V.h=h;limita();
    const s=V.s,W=VT*s,Ht=2*VYM*s;x.setTransform(dpr,0,0,dpr,0,0);x.fillStyle='#0a1622';x.fillRect(0,0,w,h);
    const top=h/2-(VYM-V.yc)*s;let x0=w/2-(V.l0+Math.PI)*s;x0=((x0%W)+W)%W;if(x0>0) x0-=W;
    const im=(VIMG[1]&&VIMG[1].complete&&VIMG[1].naturalWidth)?VIMG[1]:VIMG[0];
    if(W*dpr>2300&&!VIMG[1]) visImg(1,pede);
    if(im&&im.complete&&im.naturalWidth){x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.save();x.filter='brightness(.86) saturate(1.1)';for(let X=x0;X<w;X+=W) x.drawImage(im,X,top,W+0.6,Ht);x.restore()}
    {const FL=fills();if(FL.length){const e0=w/2-V.l0*s;for(const o of FL){for(let k=-2;k<=2;k++){const ox=e0+k*W;if(ox+Math.PI*s<0||ox-Math.PI*s>w) continue;
      x.setTransform(dpr*s/1000,0,0,dpr*s/1000,dpr*ox,dpr*(h/2+V.yc*s));x.globalAlpha=o.op;for(const q of o.f){x.fillStyle=corDe(o,q.f);x.fill(q.P,'evenodd')}
      x.globalAlpha=1;x.strokeStyle='rgba(255,255,255,.45)';x.lineWidth=600/s;for(const q of o.f) x.stroke(q.P)}}x.globalAlpha=1;x.setTransform(dpr,0,0,dpr,0,0)}}
    // rotas
    const rs=selF('lin-sel'),Lz=LN();x.lineCap='round';x.lineJoin='round';
    const tr=(o,dx)=>{x.beginPath();o.q.forEach((p,i)=>{const X=w/2+(p[0]-V.l0)*s+dx,Y=h/2-(p[1]-V.yc)*s;i?x.lineTo(X,Y):x.moveTo(X,Y)})};
    for(const o of Lz){if(!o.q.length) continue;let a=o.q[0][0]-V.l0;const sh=-VT*Math.round(a/VT)*s;const P=o.f.properties||{};
      for(const k of [-1,0,1]){const dx=sh+k*W;
        if(P.r!=null&&P.r===rs){x.setLineDash([]);x.strokeStyle='rgba(255,255,255,.35)';x.lineWidth=8;tr(o,dx);x.stroke()}
        x.setLineDash([]);x.strokeStyle='rgba(5,8,12,.55)';x.lineWidth=4;tr(o,dx);x.stroke();
        x.setLineDash(P.d?[5,4]:[]);x.strokeStyle=P.c||'#ff5a4a';x.lineWidth=2.2;tr(o,dx);x.stroke()}}
    x.setLineDash([]);
    // pontos (camada do assunto e citados) e nomes
    const cs=selF('ct-sel'),ps=S.aberto!=null?S.aberto:-1,P=PTS(),nomes=P.filter(p=>p.t==='ct').length<=14;V.hit=[];
    x.font='600 12px "Open Sans",system-ui,sans-serif';x.textBaseline='middle';
    const ordem=P.slice().sort((a,b)=>(a.eu?1:0)-(b.eu?1:0));
    for(const p of ordem){const [X0,Y]=XY(p);if(Y<-20||Y>h+20) continue;const sel=p.t==='ct'?p.i===cs:p.i===ps;
      const c=ico(p.t==='mk'?(p.eu||sel?'mk-g':'mk'):'ct-'+(p.k==='cid'?'cid':'poi')),cw2=c.width/PR,ch2=c.height/PR;
      for(const X of cop(X0,30)){if(X<-30||X>w+30) continue;
        if(p.t==='ct'&&sel){x.beginPath();x.arc(X,Y,11,0,7);x.fillStyle='rgba(255,255,255,.18)';x.fill();x.lineWidth=2;x.strokeStyle='#fff';x.stroke()}
        x.drawImage(c,X-cw2/2,Y-ch2/2,cw2,ch2);V.hit.push([X,Y,p]);
        if(p.n&&(p.eu||sel||(p.t==='ct'&&nomes))){x.lineWidth=3;x.strokeStyle='rgba(4,7,11,.9)';x.strokeText(p.n,X+10,Y);x.fillStyle='#fff';x.fillText(p.n,X+10,Y)}}}
  };
  const pede=()=>{if(V.on&&!V.raf) V.raf=requestAnimationFrame(desenha)};
  let meu=0;
  const sincroniza=()=>{meu=1;try{map.jumpTo({center:[V.l0/VR,ViPAT(V.yc)/VR],zoom:Math.max(map.getMinZoom(),s2zV(V.s))})}catch(_){}meu=0};
  const entra=()=>{if(V.on||!M.plano) return;visImg(0,pede);const c=map.getCenter();V.l0=c.lng*VR;V.yc=VPAT(Math.max(-85.05,Math.min(85.05,c.lat))*VR);V.s=z2sV(map.getZoom());
    V.on=true;V.ln=null;V.pt=null;el.hidden=false;box.classList.add('wmm-vis-on');desenha()};
  const sai=()=>{if(!V.on) return;V.on=false;el.hidden=true;el.classList.remove('arrasta');box.classList.remove('wmm-vis-on')};
  const zoomEm=(px,py,f)=>{const s0=V.s,lx=V.l0+(px-V.w/2)/s0,y=V.yc-(py-V.h/2)/s0;V.s=Math.max(visSmin(M),s0*f);V.l0=lx-(px-V.w/2)/V.s;V.yc=y+(py-V.h/2)/V.s;limita();M.mexeu=1;
    if(V.s>=z2sV(visZT(M))){const z=s2zV(V.s);sai();meu=1;try{map.jumpTo({center:[V.l0/VR,ViPAT(V.yc)/VR],zoom:z})}catch(_){}meu=0;return}sincroniza();pede()};
  V.entra=entra;V.sai=sai;V.pede=pede;
  // o mapa do MapLibre manda: botões, barra de zoom, pinça, Ctrl+roda e "ver tudo" mexem nele; a visão acompanha
  map.on('move',()=>{if(meu) return;if(!M.plano){sai();return}const z=map.getZoom(),ZT=visZT(M);
    if(V.on){if(z>=ZT){sai();return}const c=map.getCenter();V.l0=c.lng*VR;V.yc=VPAT(Math.max(-85.05,Math.min(85.05,c.lat))*VR);V.s=z2sV(z);pede()}
    else if(z<ZT-0.15) entra()});
  map.on('resize',pede);map.on('sourcedata',e=>{if(e&&e.sourceDataType==='content'||e&&e.dataType==='source'&&!e.tile){FLc=null;if(V.on) pede()}});map.on('styledata',()=>{FLc=null;if(V.on) pede()});
  // gestos na visão: arrastar com um dedo ou o mouse, roda, duplo clique; a pinça de dois dedos fica com o gesto do mini mapa (zoom do MapLibre)
  const loc=e=>{const r=el.getBoundingClientRect();return [e.clientX-r.left,e.clientY-r.top]};
  const P=new Map();let ini=null,moveu=false;
  el.addEventListener('pointerdown',e=>{if(e.button>0) return;P.set(e.pointerId,[e.clientX,e.clientY]);if(P.size===1){ini=[e.clientX,e.clientY];moveu=false}else moveu=true});
  el.addEventListener('pointermove',e=>{if(!P.has(e.pointerId)){if(e.pointerType==='mouse'){const q=loc(e),h=acha(q[0],q[1]),a=h?null:naArea(q[0],q[1]);el.style.cursor=h||a?'pointer':'';el.title=h?(h.n||''):a?((a.q.f.properties||{}).n||''):''}return}
    const pv=P.get(e.pointerId);P.set(e.pointerId,[e.clientX,e.clientY]);if(P.size!==1) return;
    if(!moveu&&Math.hypot(e.clientX-ini[0],e.clientY-ini[1])>6){moveu=true;M.mexeu=1;try{el.setPointerCapture(e.pointerId)}catch(_){}el.classList.add('arrasta')}
    if(moveu){V.l0-=(e.clientX-pv[0])/V.s;V.yc+=(e.clientY-pv[1])/V.s;limita();sincroniza();pede()}});
  const acha=(px,py)=>{let b=null,bd=(matchMedia('(pointer:coarse)').matches?16:9);for(const [X,Y,p] of (V.hit||[])){const d=Math.hypot(X-px,Y-py);if(d<=bd){bd=d;b=p}}return b};
  const rota=(px,py)=>{const s=V.s,W=VT*s,tol=matchMedia('(pointer:coarse)').matches?12:6;let best=null,bd=tol;
    for(const o of LN()){const r=(o.f.properties||{}).r;if(r==null) continue;const sh=-VT*Math.round((o.q[0][0]-V.l0)/VT)*s;
      for(const k of [-1,0,1]){let a=null;for(const p of o.q){const b=[V.w/2+(p[0]-V.l0)*s+sh+k*W,V.h/2-(p[1]-V.yc)*s];if(a){const dx=b[0]-a[0],dy=b[1]-a[1],L2=dx*dx+dy*dy||1,u=Math.max(0,Math.min(1,((px-a[0])*dx+(py-a[1])*dy)/L2)),d=Math.hypot(a[0]+u*dx-px,a[1]+u*dy-py);if(d<bd){bd=d;best=r}}a=b}}}return best};
  const fim=e=>{if(!P.has(e.pointerId)) return;P.delete(e.pointerId);if(P.size) return;el.classList.remove('arrasta');
    if(e.type==='pointerup'&&!moveu&&V.on){const q=loc(e),p=acha(q[0],q[1]);M.clicou=0;
      if(p){if(p.t==='mk') abre(M,p.i,false);else abreC(M,p.i,false);pede();return}
      const r=rota(q[0],q[1]);if(r!=null){abreR(M,r,false);pede();return}
      const a=naArea(q[0],q[1]);if(a){const L=((map._delegatedListeners||{}).click||[]).filter(d=>d.layers&&d.layers.includes(a.o.id));
        if(L.length){const ev={type:'click',target:map,point:{x:q[0],y:q[1]},lngLat:{lng:a.lx/VR,lat:ViPAT(V.yc-(q[1]-V.h/2)/V.s)/VR},originalEvent:e,features:[{type:'Feature',properties:a.q.f.properties||{},geometry:a.q.f.geometry,layer:{id:a.o.id},source:a.o.src}],preventDefault(){}};
          L.forEach(d=>{try{d.listener.call(map,ev)}catch(_){}});pede();return}}
      fecha(M);pede()}};
  el.addEventListener('pointerup',fim);el.addEventListener('pointercancel',fim);
  el.addEventListener('wheel',e=>{if(e.ctrlKey) return;e.preventDefault();e.stopPropagation();const q=loc(e),dy=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?400:1);zoomEm(q[0],q[1],Math.pow(2,-dy/300))},{passive:false});
  el.addEventListener('dblclick',e=>{const q=loc(e);zoomEm(q[0],q[1],2)});
  // a ficha aberta pelo Anterior/Próximo muda o destaque
  const mo=new MutationObserver(pede);const obs=()=>{if(M.f) mo.observe(M.f,{childList:true,subtree:true,attributes:true,attributeFilter:['hidden']});else setTimeout(obs,800)};obs();
  if(M.plano&&map.getZoom()<visZT(M)-0.15) entra()}
