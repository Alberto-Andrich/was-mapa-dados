# mapa-aventura-v98 (24/12/2026, pedido do Alberto): camada "Exploradores", cada pessoa na cidade em que nasceu.
# Uso, na raiz do repositório: python3 ferramentas/mapa/versao_98.py  (a v97 precisa existir)
# Dados: v1/mapa-aventura/exploradores/exploradores-1-{pt,en,es,fr}.json, de ferramentas/mapa-exploradores/gerar_exploradores.py
J=open('v1/mapa-aventura/mapa-aventura-v97.js',encoding='utf-8').read()
def t(a,b,n=1):
    global J
    assert J.count(a)==n,(J.count(a),a[:90]); J=J.replace(a,b)
J='/* mapa-aventura-v98 (24/12/2026, pedido do Alberto): camada "Exploradores", cada pessoa na cidade em que nasceu (letra I). Os dados chegam depois do mapa pronto. ?f=exploradores abre só a camada; ?f=exploradores&cat=polos, só uma categoria (ou window.WAS_MAPA={f:"exploradores",cat:"polos"} antes deste script). Base: v97. Gerado por ferramentas/mapa/versao_98.py */\n'+J

# 1) cadastro da camada
t("Object.assign(D,{\"Guias de destino\":","Object.assign(D,{\"Exploradores\":{en:\"Explorers\",es:\"Exploradores\",fr:\"Explorateurs\"},\"exploradores\":{en:\"explorers\",es:\"exploradores\",fr:\"explorateurs\"},\"Guias de destino\":")
t("  D:{l:'Destaques WAS',c:'#b90000'},","  I:{l:'Exploradores',c:'#dfe6ee'},\n  D:{l:'Destaques WAS',c:'#b90000'},")
t("AVSET='ADBCGTLPXKOVZWQHYJU', SUBF={A:1,","AVSET='AIDBCGTLPXKOVZWQHYJU', SUBF={A:1,I:1,")
t("const DIMS={A:[16,21],","const DIMS={I:[22,22],A:[16,21],")
t("const FCH={guias:{c:['A'],l:'Guias de destino'},","const FCH={guias:{c:['A'],l:'Guias de destino'},exploradores:{c:['I'],l:'Exploradores'},")
t("const FAL={'guides':'guias',","const FAL={'explorers':'exploradores','explorateurs':'exploradores','guides':'guias',")
t("try{q=new URLSearchParams(location.search).get('f')||''}catch(e){}if(!q)return;","try{q=new URLSearchParams(location.search).get('f')||(window.WAS_MAPA||{}).f||''}catch(e){}if(!q)return;")

# 2) textos
t("let mkVer=0;const GRC=",r"""// v98: exploradores. f.ic = ícone do explorador (categoria e tipo de anel); f.sub = nome da categoria, sempre escrito
const TXE={pt:{p1:'explorador',ps:'exploradores',e:' e ',aq:'exploradores nascidos aqui',mi:'pontos neste local',es:'Escolha um explorador',em:'Escolha um ponto',ver:'Ver o perfil completo',a:'Ponto aproximado no mapa.',r:'Ponto aproximado: só se conhece a região.',d:'Lugar de nascimento disputado.',ou:'Também nasceram aqui',alt:'Imagem do perfil de '},
 en:{p1:'explorer',ps:'explorers',e:' and ',aq:'explorers born here',mi:'points at this spot',es:'Choose an explorer',em:'Choose a point',ver:'See the full profile',a:'Approximate point on the map.',r:'Approximate point: only the region is known.',d:'Disputed birthplace.',ou:'Also born here',alt:'Image from the profile of '},
 es:{p1:'explorador',ps:'exploradores',e:' y ',aq:'exploradores nacidos aquí',mi:'puntos en este lugar',es:'Elija un explorador',em:'Elija un punto',ver:'Ver el perfil completo',a:'Punto aproximado en el mapa.',r:'Punto aproximado: solo se conoce la región.',d:'Lugar de nacimiento disputado.',ou:'También nacieron aquí',alt:'Imagen del perfil de '},
 fr:{p1:'explorateur',ps:'explorateurs',e:' et ',aq:'explorateurs nés ici',mi:'points à cet endroit',es:'Choisissez un explorateur',em:'Choisissez un point',ver:'Voir le profil complet',a:'Point approximatif sur la carte.',r:'Point approximatif : seule la région est connue.',d:'Lieu de naissance disputé.',ou:'Nés ici aussi',alt:'Image du profil de '}}[LDAD];
const ik=f=>f.ic||f.k,subDe=f=>f.sub||CAT[f.k].l;
// nome de um círculo: "12 lugares", "7 exploradores" ou "5 lugares e 7 exploradores"
function nomeN(x){const p=x.u.filter(u=>u.f.k==='I').length,l=x.n-p,um=w=>w===1?TXP.l1:TXP.l;return p?(l?l+' '+um(l)+TXE.e:'')+p+' '+(p===1?TXE.p1:TXE.ps):x.n+' '+TXP.l}
const aqui=l=>l.every(o=>o.pessoa)?[TXE.aq,TXE.es]:l.some(o=>o.pessoa)?[TXE.mi,TXE.em]:[TXP.aq,TXP.es];
let mkVer=0;const GRC=""")
for a,b in (("pt:{l:'lugares',","pt:{l1:'lugar',l:'lugares',"),("en:{l:'places',","en:{l1:'place',l:'places',"),("es:{l:'lugares',","es:{l1:'lugar',l:'lugares',"),("fr:{l:'lieux',","fr:{l1:'lieu',l:'lieux',")): t(a,b)
t("return x&&x.n>1?x.n+' '+TXP.l:f.nome}","return x&&x.n>1?nomeN(x):f.nome}")
t("b.textContent=x.n>1?x.n+' '+TXP.l+'. '+TXP.z:x.f.nome","b.textContent=x.n>1?nomeN(x)+'. '+TXP.z:x.f.nome")

t("function filtroTudo(){RSUBS=null;","function filtroTudo(){RSUBS=null;const sfI=$('subf-I'),tI=sfI&&sfI.querySelector('button[data-todos]');if(tI) tI.click();")

# 3) desenho: círculo com a cor da categoria, pessoa branca, anel branco (tracejado quando o lugar é região ou disputado)
t("MKI[q.f.k]&&MKI[q.f.k][br?'g':'b']","MKI[ik(q.f)]&&MKI[ik(q.f)][br?'g':'b']")
t("properties:Object.assign({k:f.k,o:x.at?1e5+f.i:f.i,b}","properties:Object.assign({k:ik(f),o:x.at?1e5+f.i:f.k==='I'?f.i-1e4:f.i,b}")
t("cg?cg.toDataURL():ico(f.k)","cg?cg.toDataURL():ico(ik(f))")
t("function forma(k,x,o){const [w,h]=DIMS[k],E='#14181d';",r"""function forma(k,x,o){if(k[0]==='I'){expForma(k,x,o);return}const [w,h]=DIMS[k],E='#14181d';""")
t("function icone(k,brilho){const [w,h]=DIMS[k],","function icone(k,brilho){const [w,h]=DIMS[k]||DIMS[k[0]],")
t("function mkMontar(){mkLugares();",r"""function expForma(k,x,o){const c=EXP.cats[parseInt(k.slice(1),10)],r=11,m=o+r,tr=k.slice(-1)==='~';x.fillStyle='#04070b';x.beginPath();x.arc(m,m,r+1,0,7);x.fill();
  x.fillStyle=tr?c[2]:'#fff';x.beginPath();x.arc(m,m,r,0,7);x.fill();if(tr){x.strokeStyle='#fff';x.lineWidth=2;x.setLineDash([3.93,2.35]);x.beginPath();x.arc(m,m,r-1,0,7);x.stroke();x.setLineDash([])}else{x.fillStyle=c[2];x.beginPath();x.arc(m,m,r-2,0,7);x.fill()}
  // a mesma pessoa de ferramentas/mapa-exploradores/icone-pessoa.svg
  x.fillStyle='#fff';x.beginPath();x.arc(m,m-2.7,2.7,0,7);x.fill();x.beginPath();x.moveTo(m-5.1,m+5.6);x.bezierCurveTo(m-5.1,m+2.7,m-2.9,m+.9,m,m+.9);x.bezierCurveTo(m+2.9,m+.9,m+5.1,m+2.7,m+5.1,m+5.6);x.closePath();x.fill()}
function mkImagens(k){if(MKI[k]) return;const b=icone(k,false),g=icone(k,true);MKI[k]={b,g};
  map.addImage('mk-'+k,b.getContext('2d').getImageData(0,0,b.width,b.height),{pixelRatio:PR});map.addImage('mk-'+k+'-g',g.getContext('2d').getImageData(0,0,g.width,g.height),{pixelRatio:PR})}
function mkMontar(){mkLugares();""")
t("""  [...new Set(MKF.map(f=>f.k))].forEach(k=>{const b=icone(k,false),g=icone(k,true);MKI[k]={b,g};
    map.addImage('mk-'+k,b.getContext('2d').getImageData(0,0,b.width,b.height),{pixelRatio:PR});map.addImage('mk-'+k+'-g',g.getContext('2d').getImageData(0,0,g.width,g.height),{pixelRatio:PR})});
""","  [...new Set(MKF.map(ik))].forEach(mkImagens);\n")

# 4) flor e listas
t("sub:CAT[u.f.k].l,icone:MKI[u.f.k]&&MKI[u.f.k].b,cor:u.f.k==='A'||u.f.k==='D'?'#ff5a4f':CAT[u.f.k].c,","sub:subDe(u.f),pessoa:u.f.k==='I',icone:MKI[ik(u.f)]&&MKI[ik(u.f)].b,cor:u.f.k==='A'||u.f.k==='D'?'#ff5a4f':CAT[u.f.k].c,")
t("el.setAttribute('aria-label',l.length+' '+TXP.aq);","el.setAttribute('aria-label',l.length+' '+aqui(l)[0]);")
t("'<div class=\"corpo sem-foto\"><p class=\"chapeu\">'+l.length+' '+esc(TXP.aq)+'</p><h2 class=\"nome\">'+esc(TXP.es)+'</h2>","'<div class=\"corpo sem-foto\"><p class=\"chapeu\">'+l.length+' '+esc(aqui(l)[0])+'</p><h2 class=\"nome\">'+esc(aqui(l)[1])+'</h2>")
t("b.innerHTML='<small>'+esc(CAT[x.k].l)+'</small><span>'","b.innerHTML='<small>'+esc(subDe(x))+'</small><span>'")

# fundo escuro suave atrás da flor: os nomes e ícones vizinhos não se misturam com as pétalas
t("el.className='mk-ros';","el.className='mk-ros';el.style.setProperty('--ro',Math.round(Math.max(g.ex,g.ci,g.ba)+26)+'px');")

# 5) painel, busca e chegada dos dados
t("  AVORD.forEach(k=>{if(AV[k])conta[k]=AV[k].pontos.length});\n","  AVORD.forEach(k=>{if(AV[k])conta[k]=AV[k].pontos.length});\n  MARC.I=[];conta.I=0;\n")
t("for(const g of (AV.A?['A']:[]).concat(['D','C','G','T'],","for(const g of (AV.A?['A']:[]).concat(['I','D','C','G','T'],")
t("g==='A'||AVORD.includes(g)?'ponto av av-'+g","g==='A'||g==='I'||AVORD.includes(g)?'ponto av av-'+g")
t("</span><span class=\"n\">'+fmt.format(conta[g])+'</span>';\n    $(AVSET","</span><span class=\"n\">'+(g==='I'?'…':fmt.format(conta[g]))+'</span>';\n    $(AVSET")
t("window.__wasF=filtroLink;filtroLink();\n","window.__wasF=filtroLink;filtroLink();expPedir(nomes,marcador);\n")
t("rot=k==='A'?'Filtrar por categoria'","rot=k==='A'||k==='I'?'Filtrar por categoria'")
# na busca, quem tem a palavra no nome vem antes de quem só nasceu naquele lugar
t(".sort((a,b)=>(b.pr||0)-(a.pr||0)||a.n.length-b.n.length)).slice(0,8);",".sort((a,b)=>prB(b,q)-prB(a,q)||a.n.length-b.n.length)).slice(0,8);")
t("function umPorLugar(l){if(!GUI||!AV.A) return l;","const prB=(o,q)=>o.av&&o.av[0]==='I'&&!sem(o.n).includes(q)?.5:o.pr||0;\nfunction umPorLugar(l){if(!GUI||!AV.A) return l;")
t("let g=null;\n    if(k&&k[0]==='A') g=k[1];","let g=null;\n    if(k&&k[0]==='I'){out.push(o);continue}\n    if(k&&k[0]==='A') g=k[1];")
t("function abrirAv(k,c){if(k==='A'){abrirGuia(c);return}","function abrirAv(k,c){if(k==='A'){abrirGuia(c);return}if(k==='I'){abrirExp(c);return}")
t("const f=ativo&&MKF.find(x=>x.el===ativo);\n","const f=ativo&&MKF.find(x=>x.el===ativo);if(f&&f.k==='I') return;\n")
t("'<div class=\"numeros\">'+(AV.A&&visivel('A')?","'<div class=\"numeros\">'+(AV.I&&visivel('I')?'<div><b>'+fmt.format(conta.I)+'</b><span>exploradores</span></div>':'')+(AV.A&&visivel('A')?")
# quem vem do perfil de um explorador cai no ponto dele, quando os dados chegam
t("function acharAlvo(a){if(!a) return null;","function acharAlvo(a){if(!a||a.url&&/\\/explorers\\//.test(a.url)) return null;")
t("function botGuia(g){",r"""// v98: camada Exploradores. O arquivo só é pedido depois que o mapa apareceu; se falhar, a linha sai do painel e o resto segue igual.
let EXP=null;
(function(){const P="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%23fff'%3E%3Ccircle cx='12' cy='7.6' r='4.1'/%3E%3Cpath d='M4 20.6c0-4.5 3.5-7.4 8-7.4s8 2.9 8 7.4c0 .5-.4.9-.9.9H4.9c-.5 0-.9-.4-.9-.9z'/%3E%3C/svg%3E";const st=document.createElement('style'),IMG='#fichaConteudo#fichaConteudo#fichaConteudo#fichaConteudo figure.ex-fo img';// quatro vezes: vence as regras por foto do ajustes do site
 st.textContent=
 '.wasmapa .ponto.av-I{width:16px;height:16px;box-sizing:border-box;border-radius:50%;border:1.5px solid #fff;box-shadow:0 0 0 1px #14181d;background:var(--ce,#3d4a5a) url("'+P+'") center/11px no-repeat}'+
 '.wasmapa #subf-I button i{display:inline-block;flex:none;width:10px;height:10px;margin-right:6px;border-radius:50%;border:1.5px solid #fff;box-shadow:0 0 0 1px #14181d;vertical-align:-1px}'+
 '.wasmapa .ficha .ex-nasc{margin:4px 0 12px;padding:12px 14px;border:1px solid #4a5563;border-left:5px solid #fff;border-radius:5px;background:#1b222b}.wasmapa .ficha .ex-nasc b{display:block;color:#fff;font:700 16px/1.35 Montserrat,system-ui,sans-serif}.wasmapa .ficha .ex-nasc small{display:block;margin-top:6px;color:#d3dae1;font-size:13.5px;line-height:1.45}'+
 ''+IMG+'{aspect-ratio:3/2!important;object-fit:cover!important;object-position:50% 30%!important}'+IMG+'.pe{object-position:50% 14%!important}.wasmapa .ficha .ex-ver{margin:0 0 12px!important}.wasmapa .ficha .ex-ver .btn{display:inline-flex;align-items:center;min-height:44px;padding:12px 18px;box-sizing:border-box;border-radius:5px;background:#b90000;color:#fff;font:600 15px/1.15 Montserrat,system-ui,sans-serif;text-decoration:none}.wasmapa .ficha .ex-ver .btn:hover{background:#d40000}.wasmapa .ficha .ex-ver .btn:focus-visible{outline:3px solid #fff;outline-offset:2px}'+
 // celular em pé: nome, anos e lugar de nascimento cabem na ficha sem rolar
 '@media (max-width:699px) and (orientation:portrait){'+IMG+'{aspect-ratio:auto!important;height:150px!important}'+IMG+'.pe{object-fit:contain!important;object-position:50% 50%!important;background:#0b1119}.wasmapa .ficha .corpo.ex{gap:6px;padding-top:10px}.wasmapa .ficha .corpo.ex .ex-nasc{margin:2px 0 6px;padding:9px 12px}}'+
 '.wasmapa .mk-ros::before{content:"";position:absolute;left:calc(-1*var(--ro,0px));top:calc(-1*var(--ro,0px));width:calc(2*var(--ro,0px));height:calc(2*var(--ro,0px));border-radius:50%;background:radial-gradient(closest-side,rgba(6,10,16,.8) 72%,rgba(6,10,16,0));pointer-events:none}';document.head.appendChild(st)})();
function expPedir(nomes,marcador){const falha=()=>{const i=$('cam-I');if(i) i.closest('label').remove()};
  const vai=()=>pegaJ(GHB+'mapa-aventura/exploradores/exploradores-1-'+LDAD+'.json').then(d=>{if(!d.e||!d.e.length||!d.cats) throw 0;expMontar(d,nomes,marcador)}).catch(falha);
  window.requestIdleCallback?requestIdleCallback(vai,{timeout:2000}):setTimeout(vai,500)}
function expMontar(d,nomes,marcador){EXP=d;const cb=$('cam-I'),lb=cb.closest('label'),gr={};d.cats.forEach((c,i)=>{if(d.e.some(p=>p.c===i)) gr['c'+i]=c[1]});
  AV.I={nome:CAT.I.l,sing:CAT.I.l,dif:{},grupos:gr,pontos:d.e};
  for(const p of d.e){const cat=d.cats[p.c][1];p.g=['c'+p.c];p.el=marcador('av av-I',p.n+' · '+cat,[p.x,p.y],()=>abrirExp(p));const f=MKF[MKF.length-1];f.ic='I'+p.c+(p.p==='r'||p.p==='d'?'~':'');f.sub=cat;f.lu=f.i;f.ex=p;MARC.I.push(p.el);if(!cb.checked) p.el._s.add('oculto');
    nomes.push({n:p.n,s:sem(p.n+' '+p.l+' '+cat+' '+p.s.replace(/-/g,' ')+' explorador exploradora explorer explorateur'),t:CAT.I.l+' · '+cat+' · '+p.l,av:['I',p],pr:3})}
  [...new Set(MKF.filter(f=>f.k==='I').map(ik))].forEach(mkImagens);
  conta.I=d.e.length;lb.querySelector('.n').textContent=fmt.format(conta.I);subFiltro('I',lb);const sf=$('subf-I');sf.hidden=!cb.checked;
  sf.querySelectorAll('button[data-g]').forEach(b=>{const i=document.createElement('i');i.setAttribute('aria-hidden','true');i.style.background=d.cats[+b.dataset.g.slice(1)][2];b.prepend(i)});
  // só uma ou mais categorias: ?cat=polos ou window.WAS_MAPA.cat; vale o código (pol) ou o nome, em qualquer das línguas da página
  const so=[];let c='';try{c=new URLSearchParams(location.search).get('cat')||(window.WAS_MAPA||{}).cat||''}catch(_){}
  c.split(',').map(slug).filter(Boolean).forEach(q=>{const i=d.cats.findIndex(k=>k[0]===q||slug(k[1])===q||k[3]===q),b=i<0?null:sf.querySelector('button[data-g="c'+i+'"]');if(b&&!(b.getAttribute('aria-pressed')==='true'&&/ de /.test(sf.querySelector('summary').textContent))){b.click();so.push(d.cats[i][1])}});
  if(so.length){FCH.exploradores.l='Exploradores · '+so.join(' · ');const b=FCHIP&&FCHIP.querySelector('b');if(b&&/f=[^&]*explor/.test('f='+(new URLSearchParams(location.search).get('f')||(window.WAS_MAPA||{}).f||''))) b.textContent=FCH.exploradores.l}
  mkAgenda();const nu=geralEl.querySelector('.numeros');if(nu&&cb.checked){const n=document.createElement('div');n.innerHTML='<b>'+fmt.format(conta.I)+'</b><span>exploradores</span>';nu.prepend(n)}
  const a=alvoPedido();if(a&&(a.url?/\/explorers\//.test(a.url):!alvoMk&&!indo)){const p=d.e.find(q=>q.s===a.sl);if(p&&cb.checked){if(estreito()&&innerWidth<700) PALCO.classList.remove('gaveta');focar({xy:[p.x,p.y],n:p.n,el:p.el})}}
  const b=$('busca');if(b.value.trim().length>1&&!$('resultados').hidden) b.dispatchEvent(new Event('input'))}
function abrirExp(p){marcar(p.el);const c=EXP.cats[p.c],nt=[p.p?TXE[p.p]:'',p.nt||''].filter(Boolean).join(' ');
  mostrar((p.f?'<figure class="ex-fo"><img src="'+GHB+p.f+'" alt="'+esc(TXE.alt+p.n)+'"><figcaption>'+esc(p.fc||'')+'</figcaption></figure>':'')+'<div class="corpo ex'+(p.f?'':' sem-foto')+'"><p class="chapeu" style="--ce:'+c[2]+'" data-ic="ponto av av-I">'+esc(CAT.I.l)+' · '+esc(c[1])+'</p><h2 class="nome">'+esc(p.n)+'</h2>'+(p.k?'<p class="meta">'+esc(p.k)+'</p>':'')+
    '<div class="ex-nasc"><b>'+esc(p.fr)+'</b>'+(nt?'<small>'+esc(nt)+'</small>':'')+'</div><p class="ex-ver"><a class="btn" href="'+PRE+'/explorers/'+esc(p.s)+'">'+esc(TXE.ver)+'</a></p>'+(p.t?'<p>'+esc(p.t)+'</p>':'')+acoes(p)+'</div>');
  const l=MKF.filter(f=>f.k==='I'&&f.ex!==p&&p.p!=='r'&&f.ex.p!=='r'&&distKm(f.xy,[p.x,p.y])<3);if(l.length){const d=document.createElement('div');d.className='lug-tb';d.innerHTML='<h3>'+esc(TXE.ou)+'</h3>';l.forEach(f=>d.appendChild(botLugar(f)));document.querySelector('#fichaConteudo .acoes').before(d)}
  // foto em pé: no celular aparece inteira, sem cortar o rosto; foto deitada (paisagem, mapa): mais ao centro
  const im=document.querySelector('#fichaConteudo .ex-fo img'),po=()=>{im.classList.toggle('pe',im.naturalWidth<=im.naturalHeight*1.05)};if(im) im.complete?po():im.addEventListener('load',po);
  $('aproximar').onclick=()=>voar([p.x,p.y],p.p==='r'?6:8);centrar([p.x,p.y])}
function botGuia(g){""")
open('v1/mapa-aventura/mapa-aventura-v98.js','w',encoding='utf-8').write(J)
