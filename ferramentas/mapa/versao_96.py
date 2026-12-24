# mapa-aventura-v96 (24/12/2026, 13h08, pedido do Alberto): um só sistema de círculos com número para todas as camadas de fichas, e mapa mais leve.
# Uso, na raiz do repositório: python3 ferramentas/mapa/versao_96.py
import re
J=open('v1/mapa-aventura/mapa-aventura-v95.js',encoding='utf-8').read()
def t(a,b,n=1):
    global J
    assert J.count(a)==n,(J.count(a),a[:90]); J=J.replace(a,b)
def bloco(ini,fim,b):
    "troca do começo de `ini` até antes de `fim`"
    global J
    assert J.count(ini)==1,(J.count(ini),ini[:90]); i=J.index(ini); f=J.index(fim,i); J=J[:i]+b+J[f:]
J='/* mapa-aventura-v96 (24/12/2026, pedido do Alberto): de longe, todos os lugares de aventura viram círculos com o total da área; de perto, aparecem um a um. As áreas protegidas ficam como pontinhos, sem número. Mapa mundial mais leve ao arrastar e modo leve para aparelho fraco (?leve=1 liga, ?leve=0 desliga). Base: v95. Gerado por ferramentas/mapa/versao_96.py; LEIA: ferramentas/mapa/LEIA.md */\n'+J

# 1) grupos: um sistema só
bloco("// v94: com o mapa longe, os guias vizinhos viram um grupo com o número.","const ICG={};",r"""// v96: um só sistema de grupos para todas as fichas. LUGAR (f.lu) = guia + fichas ligadas a ele + fichas de mesmo nome ali perto: conta uma vez.
// Os grupos dependem só do zoom e das camadas ligadas, nunca da posição da tela: ao arrastar, nada muda de lugar nem pisca.
const TXP={pt:{l:'lugares',z:'Aproximar para ver um a um',aq:'lugares neste ponto',es:'Escolha um lugar',te:'Lugares na tela do mapa. Use as setas para passar de um a outro.'},
 en:{l:'places',z:'Zoom in to see them one by one',aq:'places at this spot',es:'Choose a place',te:'Places on the map screen. Use the arrow keys to move between them.'},
 es:{l:'lugares',z:'Acercar para verlos uno a uno',aq:'lugares en este punto',es:'Elija un lugar',te:'Lugares en la pantalla del mapa. Use las flechas para pasar de uno a otro.'},
 fr:{l:'lieux',z:'Zoomer pour les voir un par un',aq:'lieux à cet endroit',es:'Choisissez un lieu',te:'Lieux à l’écran. Utilisez les flèches pour passer de l’un à l’autre.'}}[LDAD]||{};
let mkVer=0;const GRC={m:{},g:{},v:{}},ZLIV=8,ZMX=12,PUXA=38,rGr=(z,gl)=>z>=ZLIV?34:gl&&z<3?58:46;
function mkLugares(){const pai=MKF.map((_,i)=>i),raiz=i=>{while(pai[i]!==i)i=pai[i]=pai[pai[i]];return i},une=(a,b)=>{a=raiz(a);b=raiz(b);if(a!==b)pai[Math.max(a,b)]=Math.min(a,b)};
  for(const f of MKF) if(f.irm) f.irm.forEach(q=>une(f.i,q.i));
  const nm={};for(const f of MKF){const k=nucleo(f.nome.split(' · ')[0]).sort().join('-');if(k)(nm[k]=nm[k]||[]).push(f)}
  for(const k in nm){const l=nm[k];for(let a=1;a<l.length;a++)for(let b=0;b<a;b++)if(distKm(l[a].xy,l[b].xy)<60)une(l[a].i,l[b].i)}
  MKF.forEach(f=>f.lu=raiz(f.i))}
// pos: posição na tela (x, y; no globo, x, y, z); larg: largura do mundo, para juntar quem está dos dois lados da linha de data; r: distância mínima entre dois centros
function agrupa(pos,larg,r){
  const po=new Map();for(const f of MKF){if(!mkVis(f)) continue;const l=po.get(f.lu);l?l.push(f):po.set(f.lu,[f])}
  const dist=(a,b)=>{let dx=Math.abs(a[0]-b[0]);if(larg)dx=Math.min(dx,larg-dx);return Math.hypot(dx,a[1]-b[1],a[2]-b[2])};
  const us=[];for(const lu of [...po.keys()].sort((a,b)=>a-b)){const meus=[],l=po.get(lu);for(let i=l.length-1;i>=0;i--){const f=l[i],p=pos(f),u=meus.find(u=>dist(u.p,p)<r);u?u.fs.push(f):meus.push({f,lu,p,fs:[f]})}us.push(...meus)}
  const g=new Map(),C=v=>Math.floor(v/r),K=(a,b,c)=>a*4e6+b*2e3+c,lids=[];
  const melhor=p=>{let b=null,bd=r;for(const X of larg?[p[0],p[0]+larg,p[0]-larg]:[p[0]]){if(X!==p[0]&&(X<-r||X>larg+r)) continue;const cx=C(X),cy=C(p[1]),cz=C(p[2]);
      for(let i=-1;i<2;i++)for(let j=-1;j<2;j++)for(let k=larg?0:-1;k<(larg?1:2);k++)for(const l of g.get(K(cx+i,cy+j,cz+k))||[]){const d=dist(l.p,p);if(d<bd){bd=d;b=l}}}return b};
  const resto=[];for(const u of us){if(melhor(u.p)){resto.push(u);continue}const l={p:u.p,u:[u]},q=K(C(u.p[0]),C(u.p[1]),C(u.p[2]));g.has(q)?g.get(q).push(l):g.set(q,[l]);lids.push(l)}
  for(const u of resto) melhor(u.p).u.push(u);
  return lids}
const quantos=us=>new Set(us.map(u=>u.lu)).size;
// o lugar aberto sai do círculo e aparece com o próprio ícone; se o círculo ficar em cima dele, vai para o lado (d = direção, de 0 a 7)
function itensDe(c,ch,faz){if(c.ch!==ch){c.ch=ch;c.base=faz()}if(c.it&&c.itb===c.base&&c.at===ativo) return c.it;
  const it=[],at=ativo&&ativo.i!=null?MKF[ativo.i]:null;
  for(const g of c.base){const meu=at&&g.u.find(u=>u.fs.includes(at));
    if(!meu){const n=quantos(g.u);it.push({f:g.u[0].f,n,u:g.u,xy:g.u[0].f.xy});continue}
    it.push({f:at,n:1,u:[meu],xy:at.xy,at:1});const us=g.u.filter(u=>u!==meu);if(!us.length) continue;
    const n=quantos(us),l=g.u[0],perto=n>1&&Math.hypot(l.p[0]-meu.p[0],l.p[1]-meu.p[1],l.p[2]-meu.p[2])<PUXA;let d=null;
    if(perto){const o=us.reduce((a,u)=>{const dx=((u.f.xy[0]-at.xy[0]+540)%360)-180;return [a[0]+dx,a[1]-(u.f.xy[1]-at.xy[1])]},[0,0]);d=(o[0]||o[1])?(Math.round(Math.atan2(o[1],o[0])/(Math.PI/4))+8)%8:1}
    it.push({f:us[0].f,n,u:us,xy:perto?at.xy:n>1?l.f.xy:us[0].f.xy,d})}
  c.it=it;c.itb=c.base;c.at=ativo;c.por=new Map(it.map(x=>[x.f.i,x]));return it}
// degraus de meio zoom, com folga para não ficar trocando na divisa
const degrau=(c,x)=>{if(c.n==null||x<c.n-.04||x>c.n+.54) c.n=Math.floor(x*2)/2;return c.n};
const cLat=y=>Math.max(-85.05,Math.min(85.05,y));
function itMapa(){const gl=globo,c=gl?GRC.g:GRC.m,z=map.getZoom(),n=degrau(c,gl?z-Math.log2(Math.max(.05,Math.cos(map.getCenter().lat*RAD))):z),S=512*Math.pow(2,n),R=S/2/Math.PI;
  return itensDe(c,n+'|'+mkVer,()=>gl?agrupa(f=>{const a=f.xy[1]*RAD,b=f.xy[0]*RAD;return [R*Math.cos(a)*Math.cos(b),R*Math.sin(a),R*Math.cos(a)*Math.sin(b)]},0,rGr(n,true)):agrupa(f=>[(f.xy[0]+180)/360*S,mercY(cLat(f.xy[1]))*S,0],S,rGr(n)))}
function itVisao(){const n=degrau(GRC.v,Math.log2(VIS.s)),s=Math.pow(2,n);return itensDe(GRC.v,n+'|'+mkVer,()=>agrupa(f=>[(f.xy[0]+180)*RAD*s,-PAT(f.xy[1]*RAD)*s,0],2*Math.PI*s,rGr(0)))}
const itens=v=>v?itVisao():itMapa(),acha=(f,v)=>{if(!f) return null;itens(v);return (v?GRC.v:globo?GRC.g:GRC.m).por.get(f.i)};
window.__wasPontos=()=>itens(VIS.on).map(x=>({i:x.f.i,k:x.f.k,nome:x.f.nome,n:x.n,xy:x.xy,lus:x.u.map(u=>u.lu),d:x.d}));
const nomeMk=(f,v)=>{const x=acha(f,v);return x&&x.n>1?x.n+' '+TXP.l:f.nome};
function abreMk(f,v){const x=acha(f,v);if(!x||x.n<2){f.abre(f.el);return}
  const l=x.u.map(u=>u.f),x0=l[0].xy[0],xs=l.map(q=>x0+((q.xy[0]-x0+540)%360+360)%360-180),ys=l.map(q=>cLat(q.xy[1])),a=Math.min(...xs),b=Math.max(...xs),c=Math.min(...ys),d=Math.max(...ys),m=$('mapa'),w=(m.clientWidth||innerWidth)*.6,h=(m.clientHeight||innerHeight)*.6;
  // zs: zoom em que o grupo se separa; cabe: zoom em que o grupo inteiro cabe na tela
  const d0=Math.max(...xs.map((X,i)=>Math.hypot((X-xs[0])/360*512,(mercY(ys[i])-mercY(ys[0]))*512))),sep=r=>Math.ceil(Math.log2(r*1.05/Math.max(1e-9,d0))*2)/2;let zs=sep(46);if(zs>ZLIV)zs=Math.max(ZLIV,sep(34));
  const cabe=Math.min(Math.log2(w/Math.max(1e-4,b-a)*360/512),Math.log2(h/Math.max(1e-6,mercY(c)-mercY(d))/512)),agora=v?s2z(VIS.s):map.getZoom();
  if(zs>ZMX||agora>ZMX-.3){listaMk(x);return}
  voar0([(a+b)/2,(c+d)/2],Math.min(ZMX,Math.max(agora+1.2,3.2,zs,Math.min(cabe,ZLIV))))}
// lugares no mesmo ponto, que nenhum zoom separa: lista para escolher
function listaMk(x){marcar(null);const vi=new Set(),l=x.u.filter(u=>!vi.has(u.lu)&&vi.add(u.lu)).map(u=>u.f);
  mostrar('<div class="corpo sem-foto"><p class="chapeu">'+l.length+' '+esc(TXP.aq)+'</p><h2 class="nome">'+esc(TXP.es)+'</h2><div class="lug-tb mk-lista"></div></div>');
  const d=document.querySelector('#fichaConteudo .mk-lista');l.forEach(f=>d.appendChild(botLugar(f)))}
function botLugar(x){const b=document.createElement('button');b.type='button';b.innerHTML='<small>'+esc(CAT[x.k].l)+'</small><span>'+esc(x.nome.split(' · ')[0])+'</span>';b.addEventListener('click',()=>x.abre(x.el));return b}
const raioG=n=>n<10?15:n<25?16.5:n<50?18:n<100?20:n<250?22:23;
const dirG=d=>[Math.cos(d*Math.PI/4)*PUXA,Math.sin(d*Math.PI/4)*PUXA];
""")
t("const t=String(n),r=t.length<2?11:t.length<3?13:16,p=","const t=String(n),r=raioG(n),p=")
t("x.font='700 '+(t.length<3?12:11.5)+'px '","x.font='700 '+(n<25?14:n<100?15:14.5)+'px '")
bloco("function mkDados(){","function mkIds(){",r"""function mkDados(){return {type:'FeatureCollection',features:itMapa().filter(x=>!(globo&&x.n>1&&x.f.xy[1]>84)).map(x=>{const f=x.f,b=x.xy[1]>84?1:x.xy[1]<-84?-1:0,n=x.n>1;if(n){const id='mkg-'+x.n;if(!map.hasImage(id)) mkImg(id)}
  return {type:'Feature',id:f.i,properties:Object.assign({k:f.k,o:x.at?1e5+f.i:f.i,b},n?{n:x.n}:null,x.d!=null?{d:x.d}:null),geometry:{type:'Point',coordinates:b?[x.xy[0],b*85.0]:x.xy}}})}}
function mkImg(id){const c=icGrupo(parseInt(id.slice(4),10),/-g$/.test(id));map.addImage(id,c.getContext('2d').getImageData(0,0,c.width,c.height),{pixelRatio:PR})}
// o mapa detalhado só recebe pontos novos quando o conjunto muda de fato (camada, degrau de zoom, lugar aberto) e está à vista
let mkFeito=null;
function mkPoe(){if(VIS.on) return;const s=map.getSource('mk');if(!s) return;const it=itMapa();if(it===mkFeito) return;mkFeito=it;s.setData(mkDados());telaPedir()}
function mkPede(){if(mkRaf) return;mkRaf=requestAnimationFrame(()=>{mkRaf=0;mkPoe();visMover()})}
function mkAgenda(){mkVer++;mkPede()}
""")
t("['literal',[0,4]],-1,['literal',[0,-4]],['literal',[0,0]]]};","['literal',[0,4]],-1,['literal',[0,-4]],['match',['get','d'],"+"0,['literal',[38,0]],1,['literal',[27,27]],2,['literal',[0,38]],3,['literal',[-27,27]],4,['literal',[-38,0]],5,['literal',[-27,-27]],6,['literal',[0,-38]],7,['literal',[27,-27]],"+"['literal',[0,0]]]]};")
t("let zg=zGr();map.on('zoomend',()=>{const z=zGr();if(z!==zg){zg=z;mkAgenda()}});","map.on('zoom',()=>{if(!VIS.on) mkPoe()});map.on('zoomend',mkPoe);")
t("if(id.slice(0,4)==='mkg-'){if(!map.hasImage(id)){const c=icGrupo(parseInt(id.slice(4),10),/-g$/.test(id));map.addImage(id,c.getContext('2d').getImageData(0,0,c.width,c.height),{pixelRatio:PR})}return}","if(id.slice(0,4)==='mkg-'){if(!map.hasImage(id)) mkImg(id);return}")
t("function mkMontar(){\n","function mkMontar(){mkLugares();telaMontar();\n")
bloco("function mkVisao(x,w,h){","const map=window.__wasmapa=",r"""const visPt=x=>{const q=x.xy===x.f.xy?x.f:x,p=visXY(q._v||(q._v=visPre(q.xy)));if(x.d!=null){const o=dirG(x.d);p[0]+=o[0];p[1]+=o[1]}return p};
function mkVisao(x,w,h){if(!MKF.length) return;
  const pinta=(q,br)=>{const im=q.n>1?icGrupo(q.n,br):MKI[q.f.k]&&MKI[q.f.k][br?'g':'b'];if(!im) return;const p=visPt(q),iw=im.width/PR,ih=im.height/PR;if(p[1]<-ih||p[1]>h+ih) return;for(const X of visCop(p[0],w,iw)){if(X<-iw||X>w+iw) continue;x.drawImage(im,X-iw/2,p[1]-ih/2,iw,ih)}};
  const it=itVisao(),ac=new Set(mkIds());for(const q of it) if(!ac.has(q.f.i)) pinta(q,false);for(const q of it) if(ac.has(q.f.i)) pinta(q,true)}
// alvo de toque: nunca menor que 40 px, mesmo nos ícones pequenos
const meioAlvo=q=>{const t=window.__wasTol?__wasTol():5,d=q.n>1?[2*raioG(q.n),2*raioG(q.n)]:DIMS[q.f.k];return [Math.max(20,d[0]/2+t),Math.max(20,d[1]/2+t)]};
function visMkEm(px,py){let best=null,bd=1e9;const W=2*Math.PI*VIS.s;for(const q of itVisao()){const p=visPt(q),a=meioAlvo(q);let dx=p[0]-px;dx-=W*Math.round(dx/W);const dy=p[1]-py;if(Math.abs(dx)>a[0]||Math.abs(dy)>a[1]) continue;const d=Math.hypot(dx,dy);if(d<bd){bd=d;best=q.f}}return best}
function visDica(m,q){if(!visEl) return;if(!visDicaEl){visDicaEl=document.createElement('div');visDicaEl.setAttribute('aria-hidden','true');
    visDicaEl.style.cssText='position:absolute;left:0;top:0;pointer-events:none;z-index:2;background:#11161d;border:1px solid #262d37;color:#fff;font:600 13px/1.3 var(--f-tit,system-ui);padding:6px 10px;white-space:nowrap;box-shadow:0 4px 14px rgba(0,0,0,.5)';visEl.appendChild(visDicaEl)}
  const id=m?m.i:null;if(id!==mkH){mkH=id;mkBrilho()}const it=m&&acha(m,true);
  if(!it){visDicaEl.hidden=true;return}const p=visPt(it),W=2*Math.PI*VIS.s;if(q)p[0]+=W*Math.round((q[0]-p[0])/W);visDicaEl.textContent=nomeMk(m,true);visDicaEl.hidden=false;
  visDicaEl.style.transform='translate('+Math.round(p[0])+'px,'+Math.round(p[1]-(it.n>1?raioG(it.n):DIMS[m.k][1]/2)-8)+'px) translate(-50%,-100%)'}
// v96: o desenho do mapa não existe para leitor de tela nem para teclado. Lista invisível só do que está na tela, com uma parada de Tab e setas; o foco acende o ponto e mostra o nome.
let telaEl=null,telaT=0;
function telaMontar(){if(telaEl||!GUI&&!MKF.length) return;telaEl=document.createElement('div');telaEl.id='mk-tela';telaEl.setAttribute('role','group');telaEl.setAttribute('aria-label',TXP.te);
  telaEl.style.cssText='position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap';$('mapa').insertAdjacentElement('beforebegin',telaEl);
  const bs=()=>[...telaEl.children],de=e=>{const b=e.target.closest('button');return b&&MKF[+b.dataset.i]};
  telaEl.addEventListener('click',e=>{const f=de(e);if(f){apagaTela();abreMk(f,VIS.on)}});
  telaEl.addEventListener('focusin',e=>{const f=de(e);if(!f) return;if(VIS.on) visDica(f);else{const x=acha(f);mkH=f.i;mkBrilho();if(x) mkDica.setLngLat(x.xy).setHTML('<div class="dica">'+esc(nomeMk(f))+'</div>').addTo(map)}});
  telaEl.addEventListener('focusout',apagaTela);
  telaEl.addEventListener('keydown',e=>{const l=bs(),i=l.indexOf(e.target),k={ArrowRight:i+1,ArrowDown:i+1,ArrowLeft:i-1,ArrowUp:i-1,Home:0,End:l.length-1}[e.key];if(i<0||k===undefined) return;e.preventDefault();e.stopPropagation();const b=l[Math.max(0,Math.min(l.length-1,k))];l[i].tabIndex=-1;b.tabIndex=0;b.focus({preventScroll:true})});
  map.on('moveend',telaPedir)}
function apagaTela(){if(mkH==null) return;mkH=null;if(mkDica) mkDica.remove();if(visDicaEl) visDicaEl.hidden=true;mkBrilho()}
function telaPedir(){if(!telaEl) return;clearTimeout(telaT);telaT=setTimeout(telaFaz,500)}
function telaFaz(){if(!VIS.on&&map.isMoving()){telaPedir();return}const w=TAM.w,h=TAM.h,l=[],oc=globo&&map.transform.isLocationOccluded;
  for(const x of itens(VIS.on)){let p;if(VIS.on){p=visPt(x);const W=2*Math.PI*VIS.s;p[0]-=W*Math.floor(p[0]/W)}else{if(oc) try{if(map.transform.isLocationOccluded(new maplibregl.LngLat(x.xy[0],cLat(x.xy[1])))) continue}catch(_){}const q=map.project([x.xy[0],cLat(x.xy[1])]);p=[q.x,q.y]}
    if(p[0]>=0&&p[0]<=w&&p[1]>=0&&p[1]<=h) l.push([x,p])}
  l.sort((a,b)=>b[0].n-a[0].n||a[1][1]-b[1][1]);const tinha=telaEl.contains(document.activeElement),fr=document.createDocumentFragment();
  l.slice(0,80).forEach(([x],i)=>{const b=document.createElement('button');b.type='button';b.tabIndex=i?-1:0;b.dataset.i=x.f.i;b.textContent=x.n>1?x.n+' '+TXP.l+'. '+TXP.z:x.f.nome;fr.appendChild(b)});
  telaEl.replaceChildren(fr);if(tinha&&telaEl.firstChild) telaEl.firstChild.focus({preventScroll:true})}

""")
t("if(era!==ativo&&[era,ativo].some(e=>e&&e._s&&e._s.has('av-A')))mkAgenda()}","if(era!==ativo){[era,ativo].some(e=>e&&e._s&&e._s.has('av-A'))?mkAgenda():mkPede()}}")
# nome de lugar não passa por baixo de um círculo: o círculo reserva o espaço dele antes dos nomes
t("layout:{'icon-image':['case',['has','n'],'',['concat','nm-',['to-string',['id']]]],'icon-anchor':'left','icon-offset':['match',['get','b'],","layout:{'icon-image':['case',['has','n'],'mk-vazio',['concat','nm-',['to-string',['id']]]],'icon-anchor':'left','icon-offset':['case',['has','n'],['literal',[-19,0]],['match',['get','b'],")
t("-1,['literal',[13,-14]],['literal',[13,0]]],'icon-padding':3,'symbol-sort-key':['-',0,['get','o']]}}","-1,['literal',[13,-14]],['literal',[13,0]]]],'icon-padding':3,'symbol-sort-key':['case',['has','n'],-1e7,['-',0,['get','o']]]}}")
t("const poeNomes=()=>{if(map.getLayer('mk-n')) return;","const poeNomes=()=>{if(map.getLayer('mk-n')) return;if(!map.hasImage('mk-vazio')) map.addImage('mk-vazio',{width:76,height:76,data:new Uint8Array(76*76*4)},{pixelRatio:2});")
# polo norte no globo: grupo também na calota
t("const vis=MKF.filter(f=>f.xy[1]>LIM&&mkVis(f)),sig=vis.map(f=>f.i).join(',');","const vis=itMapa().filter(q=>q.xy[1]>LIM),sig=vis.map(q=>q.f.i+':'+q.n+':'+(q.d==null?'':q.d)).join(',');")
t("marcas=vis.map(f=>{const [w,h]=DIMS[f.k]||[18,18],e=document.createElementNS(NS,'image');e.setAttribute('href',ico(f.k));e.setAttribute('width',w);e.setAttribute('height',h);e.setAttribute('x',-w/2);e.setAttribute('y',-h/2);",
  "marcas=vis.map(q=>{const f=q.f,cg=q.n>1?icGrupo(q.n):null,[w,h]=cg?[cg.width/PR,cg.height/PR]:DIMS[f.k]||[18,18],of=q.d!=null?dirG(q.d):[0,0],e=document.createElementNS(NS,'image');e.setAttribute('href',cg?cg.toDataURL():ico(f.k));e.setAttribute('width',w);e.setAttribute('height',h);e.setAttribute('x',of[0]-w/2);e.setAttribute('y',of[1]-h/2);")
t("t.textContent=f.nome||'';e.appendChild(t);","t.textContent=nomeMk(f)||'';e.appendChild(t);")
t("e.addEventListener('click',ev=>{ev.stopPropagation();f.abre(f.el)});gM.appendChild(e);return [f,e]})}","e.addEventListener('click',ev=>{ev.stopPropagation();abreMk(f)});gM.appendChild(e);return [{xy:q.xy},e]})}")
t("bp.setAttribute('aria-pressed',String(globo));if(!globo){visCarregar();if(longe) entrarVisao()}};","bp.setAttribute('aria-pressed',String(globo));if(!globo){visCarregar();if(longe) entrarVisao()}mkPede()};")
# card: "Neste lugar também" vale também para fichas sem guia
bloco("function irmas(g){","(function(){const st=document.createElement('style');st.textContent='.wasmapa .ficha .lug-tb button{",r"""function irmas(g){if(g&&g.a) return;const fc=$('fichaConteudo'),ac=fc.querySelector('.acoes'),eu=ativo&&ativo.i!=null?MKF[ativo.i]:g&&g.mk,l=eu?MKF.filter(x=>x.lu===eu.lu&&x.el!==ativo&&x.k!=='A'):[];if(!l.length||!ac||fc.querySelector('.lug-tb')) return;
  const d=document.createElement('div');d.className='lug-tb';d.innerHTML='<h3>'+esc(TBM)+'</h3>';l.forEach(x=>d.appendChild(botLugar(x)));ac.before(d)}
""")
t("if(!g) return;botGuia(g);irmas(g);","if(!g){irmas(null);return}botGuia(g);irmas(g);")

# 2) áreas protegidas: pontinhos, sem número (o número vermelho é o único do mapa)
t("""      'circle-color':c,'circle-opacity':0.78,'circle-stroke-color':c,'circle-stroke-opacity':0.22,'circle-stroke-width':5,
      'circle-radius':['step',['get','point_count'],9,20,12,100,16,400,21]}});""","""      'circle-color':c,'circle-opacity':0.85,'circle-stroke-color':c,'circle-stroke-opacity':0.25,'circle-stroke-width':3,
      'circle-radius':['step',['get','point_count'],4,20,5,100,6,400,7]}});""")
bloco("  // contagem nos agrupamentos (HTML, sem servidor de fontes)","  // marcadores HTML: baleias","")
t("v?'visible':'none'); contar()}","v?'visible':'none')}")

# 3) desempenho
t("const reduz=matchMedia('(prefers-reduced-motion: reduce)').matches;",r"""const reduz=matchMedia('(prefers-reduced-motion: reduce)').matches;
// v96: modo leve. Liga só com sinal de aparelho fraco: pouca memória declarada (Chrome/Android) ou quadros lentos medidos enquanto a pessoa arrasta (mais de 50 ms em metade deles).
// Número de núcleos sozinho não serve: o iPhone declara poucos de propósito. O modo leve baixa a nitidez do desenho, tira a sombra das rotas e, na pinça, estica a imagem pronta em vez de redesenhar.
const FR={on:false,por:''};
function levLiga(por){if(FR.on||FR.nao) return;FR.on=true;FR.por=por;try{levMapa();visPedir()}catch(_){}}
function levMapa(){if(!FR.on||!map.getLayer('mk')) return;const d=Math.min(devicePixelRatio||1,1.25);if(map.getPixelRatio()>d) map.setPixelRatio(d);if(map.getLayer('rt-c')) map.setLayoutProperty('rt-c','visibility','none')}
(function(){const f=/[?&]leve=([01])/.exec(location.search),m=navigator.deviceMemory,n=navigator.hardwareConcurrency;
  if(f){if(f[1]==='1'){FR.on=true;FR.por='link'}else FR.nao=true}else if(m&&(m<=2||(m<=4&&n&&n<=4))){FR.on=true;FR.por='aparelho'}
  window.__wasLeve=FR;if(FR.on||FR.nao) return;
  const q=[];let u=0,raf=0,x=0,y=0,mexeu=false;const quadro=t=>{if(u&&mexeu&&t-u<1500) q.push(t-u);u=t;raf=requestAnimationFrame(quadro)};
  const fim=()=>{cancelAnimationFrame(raf);raf=0;u=0;mexeu=false;if(q.length<30) return;const s=q.slice(-60).sort((a,b)=>a-b);q.length=0;if(s[s.length>>1]>50){levLiga('quadros');removeEventListener('pointerdown',ini,true)}};
  const ini=e=>{if(raf||document.hidden||performance.now()<5000||!e.target.closest||!e.target.closest('.wasmapa .mapa-area')) return;x=e.clientX;y=e.clientY;raf=requestAnimationFrame(quadro)};
  addEventListener('pointerdown',ini,true);addEventListener('pointermove',e=>{if(raf&&Math.hypot(e.clientX-x,e.clientY-y)>8) mexeu=true},{capture:true,passive:true});addEventListener('pointerup',fim,true);addEventListener('pointercancel',fim,true)})();""")
t("const pais=cc=>{if(!cc) return '';try{return paises?paises.of(cc):cc}catch(e){return cc}};","const PAISC={},pais=cc=>{if(!cc) return '';if(PAISC[cc]) return PAISC[cc];try{return PAISC[cc]=paises?paises.of(cc):cc}catch(e){return cc}};")
t("nomes.push({n:f.properties.n,s:sem(f.properties.n),","nomes.push({n:f.properties.n,s:'',")
t("nomes.filter(o=>o.s.includes(q))","nomes.filter(o=>(o.s||(o.s=sem(o.n))).includes(q))")
t("    const b=new Image();b.onload=()=>{VIS.img=b;visPedir()};","    if(FR.on) return;const b=new Image();b.onload=()=>{VIS.img=b;visPedir()};")
bloco("function visPedir(){","function visLimitar(){",r"""// v96: visMover = só mudou a posição ou um ícone; visPedir = mudou o conteúdo (camada, rota, tamanho). Ao arrastar, o fundo (imagem, pontinhos, rotas, nomes) é desenhado uma vez com margem e só desliza.
let visSuja=true,visQuer=false,visGd=null,visNit=0;
function visAg(){if(VIS.on&&!visRaf) visRaf=requestAnimationFrame(visDesenhar)}
function visPedir(){visSuja=true;visAg()}
function visMover(){visQuer=true;visAg()}
""")
bloco("function visDesenhar(){visRaf=0;","  const x=visCx,s=VIS.s,W=2*Math.PI*s,Ht=2*YM*s;",r"""function visDesenhar(){visRaf=0;if(!VIS.on) return;const w=TAM.w||innerWidth,h=TAM.h||innerHeight,dpr=Math.min(devicePixelRatio||1,FR.on?1.25:2);
  const cw=Math.round(w*dpr),ch=Math.round(h*dpr);if(visCv.width!==cw||visCv.height!==ch){visCv.width=cw;visCv.height=ch}
  VIS.w=w;VIS.h=h;visLimitar();const x=visCx,quer=visQuer;visQuer=false;
  if(visSuja&&visGd){visGd.ok=false}visSuja=false;
  let r=visCabe(w,h,dpr);if(!r&&quer){visGuarda(w,h,dpr);r=visCabe(w,h,dpr)}
  if(r){x.setTransform(1,0,0,1,0,0);x.drawImage(visGd.cv,Math.round(r[0]*dpr),Math.round(r[1]*dpr),Math.round(visGd.w*r[2]*dpr),Math.round(visGd.h*r[2]*dpr));x.setTransform(dpr,0,0,dpr,0,0);
    clearTimeout(visNit);if(r[2]!==1) visNit=setTimeout(visPedir,180)}
  else visFundo(x,w,h,dpr);
  x.globalAlpha=RISO?.25:1;mkVisao(x,w,h);x.globalAlpha=1;telaPedir()}
// o fundo guardado cobre a tela inteira? devolve [x, y, escala]
function visCabe(w,h,dpr){const g=visGd;if(!g||!g.ok||g.dpr!==dpr) return null;const k=VIS.s/g.s;if(k!==1&&!(FR.on&&k>.7&&k<1.7)) return null;
  let d=g.l0-VIS.l0;d-=2*Math.PI*Math.round(d/(2*Math.PI));const X=w/2+d*VIS.s-g.w*k/2,Y=h/2-(g.yc-VIS.yc)*VIS.s-g.h*k/2;
  return X<=0&&Y<=0&&X+g.w*k>=w&&Y+g.h*k>=h?[X,Y,k]:null}
function visGuarda(w,h,dpr){const mx=Math.round(w*(w<700?.35:.2)),my=Math.round(h*.15),W=w+2*mx,H=h+2*my;if(!visGd) visGd={cv:document.createElement('canvas')};const g=visGd,cw=Math.round(W*dpr),ch=Math.round(H*dpr);
  if(g.cv.width!==cw||g.cv.height!==ch){g.cv.width=cw;g.cv.height=ch;g.x=g.cv.getContext('2d')}
  VIS.w=W;VIS.h=H;try{visFundo(g.x,W,H,dpr)}finally{VIS.w=w;VIS.h=h}
  Object.assign(g,{ok:true,s:VIS.s,l0:VIS.l0,yc:VIS.yc,w:W,h:H,dpr})}
const BOLA={};function bola(g,rr,dpr){const q=g+rr.toFixed(1)+'|'+dpr;if(BOLA[q]) return BOLA[q];const o=rr+1,c=document.createElement('canvas');c.width=c.height=Math.ceil(2*o*dpr);const x=c.getContext('2d');x.scale(dpr,dpr);x.fillStyle=CAT[g].c;x.strokeStyle='rgba(4,7,11,.55)';x.lineWidth=.8;x.beginPath();x.arc(o,o,rr,0,7);x.fill();x.stroke();return BOLA[q]={c,o,l:c.width/dpr}}
function visFundo(x,w,h,dpr){
""")
t("  const x=visCx,s=VIS.s,W=2*Math.PI*s,Ht=2*YM*s;x.setTransform","  const s=VIS.s,W=2*Math.PI*s,Ht=2*YM*s;x.setTransform")
bloco("  if(FC) for(const g of ['F','E','M','N']){if(!visivel(g)) continue;x.fillStyle=CAT[g].c;","  window.__wasNomes.visao(x,w,h);rtVisao(x,w,h);",r"""  // pontinhos das áreas: um carimbo por camada; os que cairiam no mesmo lugar da tela são desenhados uma vez
  if(FC){const c0=Math.max(1.5,rr*.8),cols=Math.ceil((w+12)/c0)+1,lin=Math.ceil((h+12)/c0)+1;
    for(const g of ['F','E','M','N']){if(!visivel(g)) continue;const b=bola(g,rr,dpr),ja=new Uint8Array(cols*lin);
      for(const f of FC[g]){const v=f._v||(f._v=visPre(f.geometry.coordinates));let d=v.lx-VIS.l0;d-=2*Math.PI*Math.round(d/(2*Math.PI));const Y=v.pn?visXY(v)[1]:h/2-(v.y-VIS.yc)*s;if(Y<-6||Y>h+6) continue;
        let X=w/2+d*s;X-=W*Math.floor((X+6)/W);for(;X<=w+6;X+=W){const q=((Y+6)/c0|0)*cols+((X+6)/c0|0);if(ja[q]) continue;ja[q]=1;x.drawImage(b.c,X-b.o,Y-b.o,b.l,b.l)}}}}
""")
bloco("  window.__wasNomes.visao(x,w,h);rtVisao(x,w,h);","function visZoomEm(px,py,f){","  window.__wasNomes.visao(x,w,h);rtVisao(x,w,h)}\n")
t("  if(VIS.s>=z2s(ZT())){visLimitar();sairVisao();return}\n  visPedir()}","  if(VIS.s>=z2s(ZT())){visLimitar();sairVisao();return}\n  FR.on?visMover():visAg()}")
t("VIS.yc+=(e.clientY-prev[1])/VIS.s;visPedir()}}","VIS.yc+=(e.clientY-prev[1])/VIS.s;visMover()}}")
t("else{pd=d;visPedir()}}});","else{pd=d;visMover()}}});")
t("['literal',mkIds()]]);visPedir()}","['literal',mkIds()]]);visMover()}")
t("setTimeout(()=>{if(!VIS.on)visEl.hidden=true},200)}","mkPoe();setTimeout(()=>{if(!VIS.on){visEl.hidden=true;if(visGd){visGd.cv.width=visGd.cv.height=0;visGd=null}}},200)}")
t("visEl.style.pointerEvents='';visDesenhar();","visEl.style.pointerEvents='';visSuja=true;visDesenhar();")
# no toque, o navegador inventa um clique de mouse logo depois do dedo sair; ele caía no mapa detalhado, recém-aberto, e parava o voo do círculo (já acontecia na v94)
t("  addEventListener('resize',visPedir)}","  visEl.addEventListener('touchend',e=>{if(!VIS.on&&e.cancelable) e.preventDefault()},{passive:false});\n  addEventListener('resize',visPedir)}")
# rotas na visão mundial: posição separada do desenho (o desenho guardado tem margem; o clique usa a tela)
t("function rtVisao0(x,w,h){if(!ROT) return;const s=VIS.s,W=2*Math.PI*s;",r"""function rtPos(r,w){const s=VIS.s,W=2*Math.PI*s,p0=visXY(r.v[0]);r.x0=p0[0];const ext=[(r.bb[0]-r.u[0][0])*RAD*s,(r.bb[2]-r.u[0][0])*RAD*s];r.vis=[];for(let k=-3;k<=3;k++){const dx=k*W;if(r.x0+dx+ext[1]<-10||r.x0+dx+ext[0]>w+10) continue;r.vis.push(dx)}}
function rtVisao0(x,w,h){if(!ROT) return;const s=VIS.s;""")
t("const p0=visXY(r.v[0]);r.x0=p0[0];const ext=[(r.bb[0]-r.u[0][0])*RAD*s,(r.bb[2]-r.u[0][0])*RAD*s];r.vis=[];\n    for(let k=-3;k<=3;k++){const dx=k*W;if(r.x0+dx+ext[1]<-10||r.x0+dx+ext[0]>w+10) continue;r.vis.push(dx);","rtPos(r,w);\n    for(const dx of r.vis){")
t("for(const [m,a,b] of r.pr){if(!m){caminho","for(const [m,a,b] of r.pr){if(!m&&!FR.on){caminho")
t("for(const r of ROT){if(!r.vis) continue;for(const dx of r.vis)","for(const r of ROT){if(!r.vis) continue;rtPos(r,VIS.w);for(const dx of r.vis)")
t("window.__wasNomes.rotas(antes,cor);rtFiltro();","window.__wasNomes.rotas(antes,cor);rtFiltro();levMapa();")
t("  mkMontar();\n","  mkMontar();levMapa();\n")
open('v1/mapa-aventura/mapa-aventura-v96.js','w',encoding='utf-8').write(J)
