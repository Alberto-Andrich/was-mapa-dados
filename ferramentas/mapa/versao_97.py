# mapa-aventura-v97 (24/12/2026, 13h43, pedido do Alberto): roseta. De perto, o toque num círculo abre os pontos em volta do centro, como pétalas.
# Uso, na raiz do repositório: python3 ferramentas/mapa/versao_97.py  (a v96 precisa existir)
J=open('v1/mapa-aventura/mapa-aventura-v96.js',encoding='utf-8').read()
def t(a,b,n=1):
    global J
    assert J.count(a)==n,(J.count(a),a[:90]); J=J.replace(a,b)
J='/* mapa-aventura-v97 (24/12/2026, pedido do Alberto): roseta. De perto, o círculo se abre em pétalas (até 20 lugares; acima disso, lista). Componente genérico: rosAbre(xy, [{rotulo, sub, icone, retrato, cor, abrir}]). Base: v96. Gerado por ferramentas/mapa/versao_97.py */\n'+J
t("  if(zs>ZMX||agora>ZMX-.3){listaMk(x);return}\n",r"""  const vi=new Set(),pet=()=>x.u.filter(u=>!vi.has(u.lu)&&vi.add(u.lu)).map(u=>({rotulo:u.f.nome.split(' · ')[0],sub:CAT[u.f.k].l,icone:MKI[u.f.k]&&MKI[u.f.k].b,cor:u.f.k==='A'||u.f.k==='D'?'#ff5a4f':CAT[u.f.k].c,abrir:()=>u.f.abre(u.f.el)}));
  if(x.n>20?zs>ZMX||agora>ZMX-.3:!v&&agora>=ZLIV-.05){rosAbre(x.xy,pet());return}
  // mesmo ponto, mas ainda longe: aproxima e abre a roseta ao chegar
  if(zs>ZMX){voar0(x.xy,ZLIV+1);map.once('moveend',()=>{if(!VIS.on&&map.getZoom()>=ZLIV) rosAbre(x.xy,pet())});return}
""")
i=J.index("// lugares no mesmo ponto, que nenhum zoom separa"); f=J.index("function botLugar(x){",i)
J=J[:i]+r"""// v97: ROSETA, componente genérico. itens = [{rotulo, sub, icone (canvas ou endereço), retrato (endereço de foto redonda), cor, abrir}]
// até 8: uma volta; de 9 a 20: duas voltas; acima de 20: lista no card.
const ROS={el:null,off:null},ROSP=50;
(function(){const st=document.createElement('style');st.textContent=
 '.wasmapa .mk-ros{position:absolute;left:0;top:0;width:0;height:0;z-index:7}.wasmapa .mk-ros svg{position:absolute;left:0;top:0;overflow:visible;pointer-events:none}'+
 '.wasmapa .mk-ros button{position:absolute;left:0;top:0;margin:0;border:0;padding:0;background:none;color:#fff;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation}'+
 '.wasmapa .mk-ros .pe{width:74px;margin-left:-37px;margin-top:-25px;display:flex;flex-direction:column;align-items:center;transform:translate(var(--x),var(--y))}'+
 '.wasmapa .mk-ros .pe.so{width:50px;margin-left:-25px}'+
 '.wasmapa .mk-ros .di{flex:none;display:flex;align-items:center;justify-content:center;width:50px;height:50px;box-sizing:border-box;border-radius:50%;border:2.5px solid var(--c);background:#11161d;box-shadow:0 0 0 1px rgba(0,0,0,.55),0 3px 10px rgba(0,0,0,.6);overflow:hidden}'+
 '.wasmapa .mk-ros .di img{display:block;max-width:42px;max-height:42px}.wasmapa .mk-ros .di img.re{width:100%;height:100%;max-width:none;max-height:none;object-fit:cover;object-position:50% 20%}.wasmapa .mk-ros .di i{font:700 17px/1 var(--f-tit,system-ui);font-style:normal}'+
 '.wasmapa .mk-ros .ro{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;box-sizing:border-box;max-width:74px;margin-top:2px;padding:1px 4px;border-radius:4px;background:rgba(8,12,18,.88);font:600 11px/1.15 Lato,system-ui,sans-serif;text-align:center;overflow-wrap:anywhere}'+
 '.wasmapa .mk-ros .pe.so .ro{position:absolute;top:52px;left:50%;transform:translateX(-50%);width:max-content;max-width:150px;font-size:13px;padding:4px 8px;display:none;z-index:2}.wasmapa .mk-ros .pe.so:hover,.wasmapa .mk-ros .pe.so:focus{z-index:3}.wasmapa .mk-ros .pe.so:hover .ro,.wasmapa .mk-ros .pe.so:focus-visible .ro{display:block}'+
 '.wasmapa .mk-ros button:focus{outline:none}.wasmapa .mk-ros .pe:focus-visible .di,.wasmapa .mk-ros .fe:focus-visible{outline:3px solid #fff;outline-offset:2px}.wasmapa .mk-ros .pe:hover .di{border-color:#fff}'+
 '.wasmapa .mk-ros .fe{width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:#b90000;border:2px solid #fff;font:700 22px/1 system-ui,sans-serif;z-index:1}'+
 '@media (prefers-reduced-motion:no-preference){.wasmapa .mk-ros .pe{animation:mk-pet .22s cubic-bezier(.2,.8,.3,1.1) both}.wasmapa .mk-ros svg{animation:mk-lin .22s ease-out both}@keyframes mk-pet{from{transform:translate(0,0) scale(.3);opacity:0}}@keyframes mk-lin{from{opacity:0;transform:scale(.3)}}}';document.head.appendChild(st)})();
// posições das pétalas: menor tamanho em que nenhuma cobre outra nem o botão do meio. com = com nome embaixo
function rosPos(n,com,alto){const L=com?78:ROSP+6,A=com?84:ROSP+6,CA=com?30:0,um=n<=8,m=um?n:Math.max(3,Math.round(n*.33)),an=alto?1.22:1;
  for(let R=um?70:62;R<420;R+=4){const p=[],volta=(q,rx,ry,g)=>{for(let i=0;i<q;i++){const a=-Math.PI/2+g+i*2*Math.PI/q;p.push([rx*Math.cos(a),ry*Math.sin(a)-CA/4])}};
    volta(m,R,R*(um?an:1.05),0);if(!um) volta(n-m,R+(com?74:56),(R+(com?88:56))*(alto?an:1.06),Math.PI/(n-m));
    const bate=(a,b)=>com?Math.abs(a[0]-b[0])<L&&Math.abs(a[1]-b[1])<A:Math.hypot(a[0]-b[0],a[1]-b[1])<L;
    if(p.every((a,i)=>(com?Math.abs(a[0])>=62||a[1]>=50||a[1]<=-78:Math.hypot(a[0],a[1])>=52)&&p.every((b,j)=>j<=i||!bate(a,b)))) return {p,ex:Math.max(...p.map(a=>Math.abs(a[0])))+(com?39:27),ci:-Math.min(...p.map(a=>a[1]))+27,ba:Math.max(...p.map(a=>a[1]))+27+CA}}
  return null}
// área livre do mapa em volta de um ponto, sem o card, a gaveta e os botões de cima e de baixo
function rosArea(){const {a,L,Rr,T,B}=livre(),cel=innerWidth<700;return {x0:L-a.left+6,x1:Rr-a.left-(cel?6:70),y0:T-a.top+(cel?8:14),y1:B-a.top-(cel?14:20)}}
// espera o mapa assentar (o card que fecha também move o mapa) e tenta de novo
function rosDepois(xy,l,vez){clearTimeout(ROS.t);ROS.t=setTimeout(()=>{if(map.isMoving()) map.once('moveend',()=>rosDepois(xy,l,vez));else rosAbre(xy,l,(vez||0)+1)},90)}
function rosAbre(xy,l,vez){rosFecha();if(!l.length) return;if(l.length===1){l[0].abrir();return}if(l.length>20){listaItens(l);return}
  if(estreito()){if(fichaAberta()) fechar();if(APP) PALCO.classList.remove('gaveta')}
  const c=[xy[0],cLat(xy[1])],ar=rosArea(),lw=ar.x1-ar.x0,lh=ar.y1-ar.y0,cabe=g=>g&&2*g.ex<=lw&&g.ci+g.ba<=lh;
  let com=true,g=null;for(const [q,alto] of [[true,false],[true,true],[false,false],[false,true]]){const z=rosPos(l.length,q,alto);if(cabe(z)){g=z;com=q;break}}
  if(!g){listaItens(l);return}
  // longe da borda: se faltar espaço, o mapa anda antes de abrir
  const p=map.project(c),dx=Math.max(ar.x0+g.ex-p.x,Math.min(0,ar.x1-g.ex-p.x)),dy=Math.max(ar.y0+g.ci-p.y,Math.min(0,ar.y1-g.ba-p.y));
  if((Math.abs(dx)>1||Math.abs(dy)>1)&&(vez||0)<5){map.once('moveend',()=>rosDepois(xy,l,vez));const m=map.project(map.getCenter());map.easeTo({center:map.unproject([m.x-dx,m.y-dy]),duration:reduz?0:260,essential:true});return}
  const el=document.createElement('div'),f='http://www.w3.org/2000/svg',sv=document.createElementNS(f,'svg');el.className='mk-ros';el.setAttribute('role','group');el.setAttribute('aria-label',l.length+' '+TXP.aq);el.style.transform='translate('+Math.round(p.x)+'px,'+Math.round(p.y)+'px)';
  sv.setAttribute('width',1);sv.setAttribute('height',1);sv.setAttribute('aria-hidden','true');for(const [w,cor] of [[4,'rgba(4,7,11,.55)'],[1.6,'#fff']]) for(const q of g.p){const n=document.createElementNS(f,'line');n.setAttribute('x2',q[0]);n.setAttribute('y2',q[1]);n.setAttribute('stroke',cor);n.setAttribute('stroke-width',w);sv.appendChild(n)}el.appendChild(sv);
  l.forEach((o,i)=>{const b=document.createElement('button');b.type='button';b.className='pe'+(com?'':' so');b.style.setProperty('--x',g.p[i][0].toFixed(1)+'px');b.style.setProperty('--y',g.p[i][1].toFixed(1)+'px');b.style.setProperty('--c',o.cor||'#fff');b.setAttribute('aria-label',o.rotulo+(o.sub?' · '+o.sub:''));
    const d=document.createElement('span');d.className='di';d.appendChild(rosFig(o));const r=document.createElement('span');r.className='ro';r.textContent=o.rotulo;b.append(d,r);b.addEventListener('click',e=>{e.stopPropagation();rosFecha();o.abrir()});el.appendChild(b)});
  const x=document.createElement('button');x.type='button';x.className='fe';x.textContent='×';x.setAttribute('aria-label',{pt:'Fechar',en:'Close',es:'Cerrar',fr:'Fermer'}[LDAD]);x.addEventListener('click',e=>{e.stopPropagation();rosFecha(true)});el.appendChild(x);
  $('mapa').parentNode.appendChild(el);ROS.el=el;mkDica&&mkDica.remove();
  const bs=[...el.querySelectorAll('button')],tecla=e=>{if(e.key==='Escape'){e.preventDefault();e.stopImmediatePropagation();rosFecha(true);return}const i=bs.indexOf(document.activeElement),k={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(i<0||!k) return;e.preventDefault();e.stopImmediatePropagation();bs[(i+k+bs.length)%bs.length].focus({preventScroll:true})},
    // toque fora: fecha, e esse toque não abre o que estiver embaixo; se virar arrasto, o mapa anda
    fora=e=>{if(el.contains(e.target)) return;rosFecha();if(!e.target.closest||!e.target.closest('#mapa')) return;const px=e.clientX,py=e.clientY,come=v=>{removeEventListener('click',come,true);if(Math.hypot(v.clientX-px,v.clientY-py)<8&&v.target.closest&&v.target.closest('#mapa')) v.stopPropagation()};addEventListener('click',come,true);setTimeout(()=>removeEventListener('click',come,true),700)},anda=()=>rosFecha();
  addEventListener('keydown',tecla,true);addEventListener('pointerdown',fora,true);map.on('movestart',anda);addEventListener('resize',anda);
  ROS.off=()=>{removeEventListener('keydown',tecla,true);removeEventListener('pointerdown',fora,true);map.off('movestart',anda);removeEventListener('resize',anda)};
  bs[0].focus({preventScroll:true})}
function rosFig(o){if(o.icone&&o.icone.toDataURL){const m=new Image();m.alt='';m.src=o.icone.toDataURL();m.style.width=o.icone.width/PR*1.25+'px';return m}
  const letra=()=>{const i=document.createElement('i');i.textContent=(o.rotulo||'?').trim().charAt(0).toUpperCase();return i},u=o.retrato||o.icone;if(!u) return letra();const m=new Image();m.alt='';if(o.retrato) m.className='re';m.onerror=()=>m.replaceWith(letra());m.src=u;return m}
function rosFecha(foco){clearTimeout(ROS.t);if(!ROS.el) return;ROS.off();ROS.el.remove();ROS.el=null;if(foco){const b=telaEl&&telaEl.firstChild;if(b) b.focus({preventScroll:true});apagaTela()}}
window.__wasRoseta={abre:(xy,l)=>rosAbre(xy,l),fecha:rosFecha};
// mais de 20 no mesmo ponto (ou tela pequena demais): lista para escolher, no card
function listaItens(l){marcar(null);
  mostrar('<div class="corpo sem-foto"><p class="chapeu">'+l.length+' '+esc(TXP.aq)+'</p><h2 class="nome">'+esc(TXP.es)+'</h2><div class="lug-tb mk-lista"></div></div>');
  const d=document.querySelector('#fichaConteudo .mk-lista');l.forEach(o=>{const b=document.createElement('button');b.type='button';b.innerHTML=(o.sub?'<small>'+esc(o.sub)+'</small>':'')+'<span>'+esc(o.rotulo)+'</span>';b.addEventListener('click',()=>o.abrir());d.appendChild(b)})}
"""+J[f:]
open('v1/mapa-aventura/mapa-aventura-v97.js','w',encoding='utf-8').write(J)
