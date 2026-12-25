# mapa-aventura-v100 (25/12/2026): ícones nítidos em qualquer zoom do navegador e tela, e mapa mais leve ao mexer. Só desempenho e desenho: dados, textos e cards são os da v99.
# Uso, na raiz do repositório: python3 ferramentas/mapa/versao_100.py  (a v99 precisa existir)
# Para medir uma mudança por vez: python3 ferramentas/mapa/versao_100.py nitidez,visao /pasta/fora/do/repo/teste.js  (nomes em MUDANCAS)
import sys
MUDANCAS=['nitidez','visao','leve']
# medidas e reprovadas, fora da v100 (ver V100.md); ficam aqui só para repetir a medição
REPROVADAS=['sombra','desfoque']
quais=sys.argv[1].split(',') if len(sys.argv)>1 else MUDANCAS
sai=sys.argv[2] if len(sys.argv)>2 else 'v1/mapa-aventura/mapa-aventura-v100.js'
assert set(quais)<=set(MUDANCAS+REPROVADAS),quais
assert quais==MUDANCAS or len(sys.argv)>2,'uma versão parcial nunca vai para v1/'
J=open('v1/mapa-aventura/mapa-aventura-v99.js',encoding='utf-8').read()
def t(a,b,n=1):
    global J
    assert J.count(a)==n,(J.count(a),a[:90]); J=J.replace(a,b)
def bloco(ini,fim,b):
    global J
    assert J.count(ini)==1,(J.count(ini),ini[:90]); i=J.index(ini); f=J.index(fim,i); J=J[:i]+b+J[f:]
J='/* mapa-aventura-v100 (25/12/2026): ícones desenhados na escala real da tela (até 3x); na visão mundial, ao mexer, a imagem pronta desliza e estica, e é redesenhada ao parar; o modo leve só baixa a nitidez durante o movimento. Base: v99. Gerado por ferramentas/mapa/versao_100.py; LEIA: ferramentas/mapa/V100.md */\n'+J

# ---- 1) nitidez ----
if 'nitidez' in quais:
    # Os ícones eram feitos sempre em 2x. O MapLibre só copia ponto a ponto (sem borrar) quando a escala do ícone é igual à do mapa.
    t("const PR=2,MKF=[]","const nitReal=()=>Math.max(1,Math.min(3,devicePixelRatio||1));\nlet PR=nitReal();const MKF=[]")
    # o MapLibre corta o desenho em 4096 px: numa tela de 2560 px com escala 2 (5120 px) o mapa inteiro era feito em 1,6x e esticado
    t("  renderWorldCopies:true,cooperativeGestures:false,","  maxCanvasSize:[6144,4096],renderWorldCopies:true,cooperativeGestures:false,")
    t("map.addImage('mk-vazio',{width:76,height:76,data:new Uint8Array(76*76*4)},{pixelRatio:2});","mkVazio();")
    t("function mkMontar(){","""function mkVazio(){const l=Math.round(38*PR);map.addImage('mk-vazio',{width:l,height:l,data:new Uint8Array(l*l*4)},{pixelRatio:PR})}
// zoom do navegador ou troca de tela: a escala muda, e os ícones são refeitos nela
function mkEscala(){const n=nitReal();if(Math.abs(n-PR)<.01||!map.getLayer('mk')) return;PR=n;for(const o of [MKI,ICG,BOLA]) for(const k in o) delete o[k];
  const ids=map.listImages().filter(i=>/^(mk|mkg|nm|na)-/.test(i));ids.forEach(i=>map.removeImage(i));[...new Set(MKF.map(ik))].forEach(mkImagens);if(ids.includes('mk-vazio')) mkVazio();
  for(const i of ids) if(!map.hasImage(i)) mkFalta(i);visPedir();map.triggerRepaint()}
addEventListener('resize',()=>requestAnimationFrame(mkEscala));
(function olha(){try{matchMedia('(resolution:'+(devicePixelRatio||1)+'dppx)').addEventListener('change',()=>{olha();if(Math.abs(map.getCanvas().width-map.getCanvas().clientWidth*map.getPixelRatio())>2) map.resize();mkEscala()},{once:true})}catch(_){}})();
function mkMontar(){""")
    # a mesma receita que atende ao pedido de imagem que falta serve para refazer
    t("  map.on('styleimagemissing',e=>{const id=e.id||'';","  map.on('styleimagemissing',e=>mkFalta(e.id||''));\n")
    i=J.index("  map.on('styleimagemissing',e=>mkFalta(e.id||''));\n")+len("  map.on('styleimagemissing',e=>mkFalta(e.id||''));\n"); f=J.index("\n",i); corpo=J[i:f]
    assert corpo.endswith("{pixelRatio:PR})});"),corpo[-60:]
    J=J[:i].rstrip('\n')+J[f:]
    t("function mkVazio(){","function mkFalta(id){"+corpo[:-3]+"}\nfunction mkVazio(){")
    # roseta mostra o ícone 25% maior: desenha nesse tamanho em vez de esticar
    t("icone:MKI[ik(u.f)]&&MKI[ik(u.f)].b,","icone:MKI[ik(u.f)]&&icMaior(ik(u.f)),")
    t("m.style.width=o.icone.width/PR*1.25+'px'","m.style.width=o.icone.width/(o.icone._e||PR*.8)+'px'")
    t("function mkImagens(k){","function icMaior(k){const p=PR;PR=Math.max(2,p)*1.25;try{const c=icone(k,false);c._e=PR/1.25;return c}finally{PR=p}}\nfunction mkImagens(k){")
    # polo norte no globo: guardado por escala
    t("const ico=k=>{if(ICO[k]==null){try{ICO[k]=MKI[k]&&MKI[k].b.toDataURL()}catch(_){ICO[k]=''}}return ICO[k]}","const ico=k=>{const q=k+'|'+PR;if(ICO[q]==null){try{ICO[q]=MKI[k]&&MKI[k].b.toDataURL()}catch(_){ICO[q]=''}}return ICO[q]}")
    t(".join(',');if(sig===sigM&&marcas) return;",".join(',')+'|'+PR;if(sig===sigM&&marcas) return;")

# ---- 2) visão mundial: fundo e ícones em duas folhas ----
if 'visao' in quais:
    # O fundo (imagem, pontinhos, rotas, nomes) é desenhado com margem numa folha que o navegador só desliza ou estica; os ícones ficam noutra folha, na escala da tela.
    t(".wasmapa .visao .vmk{",".wasmapa .visao canvas.vfu{right:auto;bottom:auto;transform-origin:0 0;will-change:transform}.wasmapa .visao canvas.vic{pointer-events:none}.wasmapa .visao .vmk{")
    t("visEl.appendChild(visCv);visCx=visCv.getContext('2d');","visCv.className='vfu';visEl.appendChild(visCv);visCx=visCv.getContext('2d');\n  visIc=document.createElement('canvas');visIc.className='vic';visIc.setAttribute('aria-hidden','true');visEl.appendChild(visIc);visIx=visIc.getContext('2d');")
    t("let visSuja=true,visQuer=false,visGd=null,visNit=0;","let visSuja=true,visQuer=false,visGd=null,visNit=0,visIc=null,visIx=null,visPara=true;")
    bloco("function visDesenhar(){visRaf=0;","const BOLA={};","""function visDesenhar(){visRaf=0;if(!VIS.on) return;const w=TAM.w||innerWidth,h=TAM.h||innerHeight,dr=devicePixelRatio||1,cheio=Math.min(dr,2),leve=FR.on&&visQuer,dpr=leve?Math.min(dr,1.25):cheio,df=Math.min(dr,3),di=leve?Math.min(dr,1.25):df;
  VIS.w=w;VIS.h=h;visLimitar();visQuer=false;if(visSuja&&visGd) visGd.ok=false;visSuja=false;
  let r=visCabe(w,h);if(!r){visGuarda(w,h,dpr);r=visCabe(w,h)||[(w-visGd.w)/2,(h-visGd.h)/2,1]}
  const k=r[2],st=visCv.style;st.width=visGd.w+'px';st.height=visGd.h+'px';st.transform=k===1?'translate('+Math.round(r[0]*dr)/dr+'px,'+Math.round(r[1]*dr)/dr+'px)':'translate('+r[0].toFixed(2)+'px,'+r[1].toFixed(2)+'px) scale('+k.toFixed(5)+')';
  clearTimeout(visNit);const fim=k===1&&visGd.dpr>=cheio;visPara=fim&&di===df;if(!visPara) visNit=setTimeout(fim?visAg:visPedir,180);
  const x=visIx,cw=Math.round(w*di),ch=Math.round(h*di);if(visIc.width!==cw||visIc.height!==ch){visIc.width=cw;visIc.height=ch}else{x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,cw,ch)}
  x.setTransform(di,0,0,di,0,0);VIS.di=di;x.globalAlpha=RISO?.25:1;mkVisao(x,w,h);x.globalAlpha=1;telaPedir();evDes()}
// o fundo guardado cobre a tela inteira? devolve [x, y, escala]. Acima e abaixo do mundo não há o que cobrir: ali só existe a cor do mar
function visCabe(w,h){const g=visGd;if(!g||!g.ok) return null;const k=VIS.s/g.s;if(k<.5||k>1.8) return null;
  let d=g.l0-VIS.l0;d-=2*Math.PI*Math.round(d/(2*Math.PI));const X=w/2+d*VIS.s-g.w*k/2,Y=h/2-(g.yc-VIS.yc)*VIS.s-g.h*k/2,m=g.h/2/g.s;
  return X<=0&&X+g.w*k>=w&&(Y<=0||g.yc+m>=YM)&&(Y+g.h*k>=h||g.yc-m<=-YM)?[X,Y,k]:null}
function visGuarda(w,h,dpr){const mx=Math.round(w*(w<700?.35:.2)),my=Math.round(h*.15),W=w+2*mx,H=h+2*my,g=visGd||(visGd={}),cw=Math.round(W*dpr),ch=Math.round(H*dpr);
  if(visCv.width!==cw||visCv.height!==ch){visCv.width=cw;visCv.height=ch}
  VIS.w=W;VIS.h=H;try{visFundo(visCx,W,H,dpr)}finally{VIS.w=w;VIS.h=h}
  Object.assign(g,{ok:true,s:VIS.s,l0:VIS.l0,yc:VIS.yc,w:W,h:H,dpr})}
""")
    t("  FR.on?visMover():visAg()}","  visMover()}")
    t("if(visGd){visGd.cv.width=visGd.cv.height=0;visGd=null}","if(visGd){visCv.width=visCv.height=visIc.width=visIc.height=0;visGd=null}")
    # passar o mouse na visão mundial redesenhava também o mapa detalhado, que está escondido embaixo
    t("function mkBrilho(){if(map.getLayer('mk-g'))","function mkBrilho(){if(!VIS.on&&map.getLayer('mk-g'))")
    t("visEl.style.pointerEvents='none';mkPoe();","visEl.style.pointerEvents='none';mkPoe();mkBrilho();")
    # ícone no ponto exato da tela quando o mapa não está esticando
    t("x.drawImage(im,X-iw/2,p[1]-ih/2,iw,ih)","const d=VIS.di;visPara?x.drawImage(im,Math.round((X-iw/2)*d)/d,Math.round((p[1]-ih/2)*d)/d,iw,ih):x.drawImage(im,X-iw/2,p[1]-ih/2,iw,ih)")

# ---- 3) modo leve: menos nitidez só enquanto o mapa anda ----
if 'leve' in quais:
    t("function levMapa(){if(!FR.on||!map.getLayer('mk')) return;const d=Math.min(devicePixelRatio||1,1.25);if(map.getPixelRatio()>d) map.setPixelRatio(d);","function levMapa(){if(!map.getLayer('mk')) return;levAnda();if(!FR.on) return;")
    t("function levLiga(por){","""// v100: a nitidez baixa quando o mapa começa a andar e volta inteira quando ele para. setPixelRatio encerraria o gesto da pessoa; por isso a troca é feita por dentro (MapLibre 5.24); noutra versão, sem essas funções, a nitidez não baixa.
let levTem=false;
function levAnda(){if(levTem||typeof map._resizeInternal!=='function') return;levTem=true;let baixo=false,tm=0;
  // em movimento: 1,25 no modo leve; nos outros, no máximo os 4096 px de lado que a v99 usava sempre (só conta em tela muito grande)
  const anda=()=>{const c=map.getContainer(),m=FR.on?1.25:Math.min(4096/(c.clientWidth||1),4096/(c.clientHeight||1));return m<(devicePixelRatio||1)-.01?m:0};
  const poe=v=>{baixo=!!v;map._overridePixelRatio=v||undefined;map._resizeInternal()};
  map.on('movestart',()=>{clearTimeout(tm);const m=baixo||VIS.on?0:anda();if(!m) return;poe(m);map.triggerRepaint()});
  const volta=()=>{if(map.isMoving()) return;poe(0);map.redraw()};
  map.on('moveend',()=>{if(!baixo) return;clearTimeout(tm);tm=setTimeout(volta,250)})}
function levLiga(por){""")
    # a perda agora é passageira: liga abaixo de 30 quadros por segundo (antes, 20), e a roda do mouse também conta
    t("if(s[s.length>>1]>50){levLiga('quadros');removeEventListener('pointerdown',ini,true)}","if(s[s.length>>1]>34){levLiga('quadros');removeEventListener('pointerdown',ini,true);removeEventListener('wheel',gira,true)}")
    t("  addEventListener('pointerdown',ini,true);addEventListener('pointermove',e=>{if(raf","  let tg=0;const gira=e=>{ini(e);if(!raf) return;mexeu=true;clearTimeout(tg);tg=setTimeout(fim,120)};addEventListener('wheel',gira,{capture:true,passive:true});\n  addEventListener('pointerdown',ini,true);addEventListener('pointermove',e=>{if(raf")

# ---- sem ganho medido: tirar o desfoque (backdrop-filter) do tutorial e do aviso de girar ----
if 'desfoque' in quais:
    t("background:rgba(11,17,25,.94);-webkit-backdrop-filter:blur(14px) saturate(1.2);backdrop-filter:blur(14px) saturate(1.2);","background:#0b1119;")
    t("background:rgba(5,8,12,.9);border:1px solid rgba(255,255,255,.16);border-radius:12px;","background:#080c11;border:1px solid rgba(255,255,255,.16);border-radius:12px;")
    t("color:#fff;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}'","color:#fff}'")

# ---- sem ganho medido: sombra das rotas desligada durante o zoom ----
if 'sombra' in quais:
    t("rtFiltro();levMapa();const cv=map.getCanvas();","rtFiltro();levMapa();for(const [l,o] of [['rt-c',.28],['rt-h',.5]]){map.setPaintProperty(l,'line-opacity-transition',{duration:0,delay:0});map.on('zoomstart',()=>map.setPaintProperty(l,'line-opacity',0));map.on('zoomend',()=>map.setPaintProperty(l,'line-opacity',o))}const cv=map.getCanvas();")

# ---- dados corrigidos: gnus da Grande Migração, contagem de 2026 (ferramentas/dados-2026/GNUS-MAPA.md) ----
for a,b in (('mapa-destaques-v2.json','mapa-destaques-v3.json'),('mapa-fauna-ativ-v2.json','mapa-fauna-ativ-v3.json'),('i18n/dados-v2-','i18n/dados-v3-')): t(a,b)

open(sai,'w',encoding='utf-8').write(J)
