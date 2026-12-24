# mapa-aventura-v95 (24/12/2026, 13h06, pedido do Alberto): na busca, um lugar = um resultado. Uso, na raiz: python3 ferramentas/mapa/versao_95.py
J=open('v1/mapa-aventura/mapa-aventura-v94.js',encoding='utf-8').read()
def t(a,b):
    global J
    assert J.count(a)==1,(J.count(a),a[:80]); J=J.replace(a,b)
J='/* mapa-aventura-v95 (24/12/2026, pedido do Alberto): na busca, o mesmo lugar aparece uma vez só (guia, destaque, mergulho e outras fichas de mesmo nome se juntam); no card, "Neste lugar também" leva às outras fichas. Base: v94. Gerado por ferramentas/mapa/versao_95.py */\n'+J
t("const achados=nomes.filter(o=>o.s.includes(q)).sort((a,b)=>(b.pr||0)-(a.pr||0)||a.n.length-b.n.length).slice(0,8);",
  "const achados=umPorLugar(nomes.filter(o=>o.s.includes(q)).sort((a,b)=>(b.pr||0)-(a.pr||0)||a.n.length-b.n.length)).slice(0,8);")
t("function lugGuia(){try{", r"""// v95: um lugar, um resultado. Junta quando a ficha está ligada ao guia (GUI.lig) e o nome dela cabe no nome do guia, sem contar "parque nacional", "monte" etc.
const GENER=new Set('parque parques parc parcs nacional nacionais national nationaux nationale park parks monte mount mont montanha pico peak vulcao volcano volcan volcans ilha ilhas island islands isla islas ile iles reserva reserve area aire protegida protegee protected de do da dos das del the of la le les el los las du des et e and y marinho marine marino marin natural naturelle nature'.split(' '));
function nucleo(x){return slug(x).split('-').filter(p=>p&&!GENER.has(p))}
function mesmoLugar(a,b){const A=nucleo(a),B=new Set(nucleo(b));return A.length>0&&A.every(p=>B.has(p))}
function umPorLugar(l){if(!GUI||!AV.A) return l;const gr={},out=[];
  for(const o of l){const k=o.d?['D']:o.c?['C']:o.mg?['G']:o.tk?['T']:o.b?['B']:o.av?o.av:null;let g=null;
    if(k&&k[0]==='A') g=k[1];else if(k) g=guiaDe(k[0],o.n);else if(o.f) g=GUIS[(GUI.lig.N||{})[String(o.f.properties.q)]];
    if(!g||(!(k&&k[0]==='A')&&!mesmoLugar(o.n,g.n))){out.push(o);continue}
    let r=gr[g.s];if(!r){r=gr[g.s]={n:g.n,g,ks:[],av:['A',g]};out.push(r)}
    if(k&&k[0]!=='A'&&!r.ks.includes(CAT[k[0]].l)) r.ks.push(CAT[k[0]].l);if(o.d) r.d=o.d}
  for(const k in gr){const r=gr[k];r.t=[AV.A.nome,...r.ks,r.g.pais].join(' · ')+(r.g.a?' · ⚠ '+TXG.av:'')}
  return out}
const TBM={pt:'Neste lugar também',en:'Also at this place',es:'En este lugar también',fr:'Aussi à cet endroit'}[LDAD]||'Neste lugar também';
function irmas(g){if(g.a) return;const fc=$('fichaConteudo'),ac=fc.querySelector('.acoes'),l=(g.mk&&g.mk.irm||[]).filter(x=>x.el!==ativo);if(!l.length||!ac||fc.querySelector('.lug-tb')) return;
  const d=document.createElement('div');d.className='lug-tb';d.innerHTML='<h3>'+esc(TBM)+'</h3>';
  l.forEach(x=>{const b=document.createElement('button');b.type='button';b.innerHTML='<small>'+esc(CAT[x.k].l)+'</small><span>'+esc(x.nome.split(' · ')[0])+'</span>';b.addEventListener('click',()=>x.abre(x.el));d.appendChild(b)});ac.before(d)}
(function(){const st=document.createElement('style');st.textContent='.wasmapa .ficha .lug-tb button{display:block;width:100%;min-height:48px;margin:0 0 8px;padding:8px 14px;text-align:left;border:1px solid #6b7480;border-radius:5px;background:#1b222b;color:#fff;font:600 15px/1.3 Lato,system-ui,sans-serif;cursor:pointer}.wasmapa .ficha .lug-tb button:hover{border-color:#fff}.wasmapa .ficha .lug-tb button:focus-visible{outline:3px solid #fff;outline-offset:2px}.wasmapa .ficha .lug-tb small{display:block;color:#c3c9d1;font-size:12px;font-weight:400}';document.head.appendChild(st)})();
function lugGuia(){try{""")
t("if(!g) return;botGuia(g);","if(!g) return;botGuia(g);irmas(g);")
open('v1/mapa-aventura/mapa-aventura-v95.js','w',encoding='utf-8').write(J)
T=open('v1/tutorial/mapa-tutorial-2.0.0.js',encoding='utf-8').read()
for a,b in (('em mais de 6 mil lugares','em mais de 10 mil lugares'),('in over 6,000 places','in over 10,000 places'),('en más de 6000 lugares','en más de 10 000 lugares'.replace(' 000','\u00a0000')),("dans plus de 6'+NB+'000 lieux","dans plus de 10'+NB+'000 lieux")):
    assert T.count(a)==1,a; T=T.replace(a,b)
open('v1/tutorial/mapa-tutorial-2.0.1.js','w',encoding='utf-8').write('/* 2.0.1 (24/12/2026): mais de 10 mil lugares. Base: 2.0.0 */\n'+T)
