// Prova: roda os DOIS motores inteiros (velho e novo), sem navegador, e compara o que cada um entrega para montar o mapa: a configuração e cada texto já na língua da página.
// node prova.js destinos|aventureiros|monta [pasta v1/mini do repositório] [pasta com o motor novo e os dados]
const fs=require('fs'),vm=require('vm'),path=require('path'),assert=require('assert'),zlib=require('zlib');
const SERIE=process.argv[2],V1=process.argv[3]||'/home/claude/was-mapa-dados/v1/mini',S=process.argv[4]||path.join(__dirname,'saida/v1/mini');
const X={destinos:['mini-mapa-destinos-v93.js','mini-mapa-destinos-v94.js','dados-destinos-1','/destinations/'],aventureiros:['mini-mapa-aventureiros-v9.js','mini-mapa-aventureiros-v10.js','dados-aventureiros-1','/aventureiros-e-exploradores/'],monta:['mini-mapa-v133.js','mini-mapa-monta-v1.js','-','/']}[SERIE];
const [VN,NN,D1,PG]=X,BASE='https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/'+D1+'/',LGS=['','/en','/es','/fr'];
const sa=fs.readFileSync(path.join(V1,VN),'utf8'),sb=fs.readFileSync(path.join(S,NN),'utf8');
const CFG=JSON.parse(sa.slice(sa.indexOf('const CFG=')+10,sa.indexOf('\n',sa.indexOf('const CFG='))).replace(/;$/,''));
const linha=n=>JSON.parse(sb.match(new RegExp('^const '+n+'=(.*);$','m'))[1]);
assert(!/\beval\b|new Function/.test(sb),'eval');
// Só três coisas são simuladas no motor: há WebGL, o MapLibre "carrega", e no lugar de desenhar o mapa a configuração é anotada, com os textos passados pela função lo() do próprio motor (tradução e dicionário DX)
const temFalha=sa.includes('const temGL=');
const gancho=s=>{const T=[['const M=MiniMapa(fig,cfg);','__anota(fig.__mmi,cfg,lo);return;'],['M=MiniMapa(fig,c);const m0=M;','__anota("monta",c,lo);M={box:null};const m0=M;'],['function carregaML(){','function carregaML(){return new Promise(()=>{});']];if(temFalha) T.push(['const temGL=()=>{','const temGL=()=>{return true;']);
  for(const [a,b] of T){assert.equal(s.split(a).length,2,a);s=s.replace(a,()=>b)}return new vm.Script(s)};
const V={velho:gancho(sa),novo:gancho(sb)};
const textos=(c,lo)=>{const o=[],w=v=>{if(typeof v==='string'){o.push(lo(v));return}if(Array.isArray(v)){v.forEach(w);return}if(v&&typeof v==='object'){if('pt' in v||'en' in v) o.push(lo(v));else for(const k in v) w(v[k])}};w(c);return JSON.stringify(o)};
async function roda(q,url,nf,mm,falhar,monta){const ped=[],cap={},tx={},avisos=[],sel=[];
  const fig=i=>{const c=new Set(['dw-fig-map']),at=mm&&typeof mm[i]==='string'?{'data-mm':mm[i]}:{};return {i,style:{},classList:{add:x=>c.add(x),remove:x=>c.delete(x),contains:x=>c.has(x)},matches:x=>x.split(',').some(y=>c.has(y.trim().slice(1))),hasAttribute:n=>n in at,getAttribute:n=>at[n],querySelector:()=>null,querySelectorAll:()=>[],c,closest:()=>null,parentNode:{querySelectorAll:()=>[]},insertBefore(){avisos.push('caixa')}}};
  const F=Array.from({length:nf},(_,i)=>fig(i)),el=()=>({style:{},append(){},appendChild(){},setAttribute(){}});
  const doc={documentElement:{lang:''},head:{appendChild(){}},createElement:el,addEventListener(){},querySelectorAll:x=>{sel.push(x);return /^figure\.(ds-fig-map|wmm-espera)/.test(x)?F.filter(f=>!/wmm-espera/.test(x)||f.c.has('wmm-espera')):[]}};
  const g={document:doc,location:{pathname:url,search:''},console,Promise,setTimeout:(f,t)=>setTimeout(f,t===1000?0:t),clearTimeout,AbortController,matchMedia:()=>({matches:false}),navigator:{userAgent:''},addEventListener(){},
    __anota:(i,c,lo)=>{cap[i]=JSON.stringify(c);tx[i]=textos(c,lo)},wasSemMapa:()=>avisos.push('wasSemMapa'),
    fetch:u=>{if(u.startsWith(BASE)){ped.push(u.slice(BASE.length));if(falhar) return Promise.reject(new Error('rede'));const p=path.join(S,D1,u.slice(BASE.length));return Promise.resolve(fs.existsSync(p)?{ok:true,json:async()=>JSON.parse(fs.readFileSync(p,'utf8'))}:{ok:false})}return Promise.reject(new Error('fora'))}};
  g.window=g;vm.createContext(g);V[q].runInContext(g);if(monta) g.WASmini.monta(F[0],monta);
  for(let i=0;i<10;i++) await new Promise(r=>setImmediate(r));if(falhar) await new Promise(r=>setTimeout(r,15));
  return {cap,tx,sel,fig:F.map(f=>[f.style.display||'',[...f.c].sort().join(' ')]),ped,avisos,api:typeof g.WASmini.monta}}
const igual=(a,b,u)=>{for(const k of ['cap','tx','sel','fig','avisos','api']) assert.deepStrictEqual(b[k],a[k],u+' '+k)};
const fora=s=>s.slice(s.indexOf('(function(){'));
(async()=>{
  process.on('unhandledRejection',e=>{if(!/fora/.test(e&&e.message)) throw e});
  if(SERIE==='monta'){
    assert.equal(fora(sb).replace(/\/\/ monta-v1:.*\n/,''),fora(sa).replace(/^const CFG=.*$/m,()=>'const CFG={};'));console.log('código igual ao do v133, menos a tabela');
    const P=['travel-requirements'].concat(['nepal','tanzania','argentina','iceland','kenya','australia','indonesia','canada','peru'].map(x=>'travel-requirements-'+x));let n=0;
    for(const s of P){assert(!(s in CFG),s);for(const l of LGS) for(const c of [{k:'D',so:1,pts:[],sel:-1},{k:'D',so:1,pts:[],sel:-1,c:[84.1,28.4]}]){const u=l+'/'+s,a=await roda('velho',u,1,null,0,{...c}),b=await roda('novo',u,1,null,0,{...c});igual(a,b,u);assert(b.cap.monta);assert.equal(b.ped.length,0);n++}}
    console.log('páginas x línguas x (mundo, país) iguais:',n,'| nenhuma página está na tabela que saiu');
    const ks=Object.keys(CFG);let d=0;for(const k of ks) for(const l of LGS) for(const c0 of [].concat(CFG[k])) if(c0&&typeof c0==='object'){const c=()=>JSON.parse(JSON.stringify(c0)),a=await roda('velho',l+'/travel-requirements',1,null,0,c()),b=await roda('novo',l+'/travel-requirements',1,null,0,c());igual(a,b,k);d++}
    console.log('e qualquer mapa passado por WASmini.monta sai igual (os do próprio v133, 4 línguas):',d);return}
  const IDX=linha('IDX'),TXT=linha('TXT'),ks=Object.keys(CFG);assert.deepEqual(Object.keys(IDX),ks);
  // 1. arquivo por arquivo
  for(const k of ks) assert.deepStrictEqual(JSON.parse(fs.readFileSync(path.join(S,D1,k+'-'+IDX[k]+'.json'),'utf8')),CFG[k],k);
  const dx=s=>(s.match(/^const DX=.*$/m)||[''])[0];assert.equal(dx(sb),dx(sa));console.log('arquivos de dados iguais à tabela:',ks.length,'| dicionário DX igual:',dx(sa).length,'bytes');
  // 2. todas as páginas da tabela, figura sem data-mm, 4 línguas
  let n=0,figs=0;for(const k of ks) for(const l of LGS){
    const u=l+(k.startsWith('mundo-was--')?'/mundo-was/'+k.slice(11):PG+k),nf=Math.max(3,Array.isArray(CFG[k])?CFG[k].length:0),a=await roda('velho',u,nf),b=await roda('novo',u,nf);
    igual(a,b,u);assert(Object.keys(b.cap).length,u);assert.deepEqual(b.ped,[k+'-'+IDX[k]+'.json'],u);
    for(const i in b.cap){const c=JSON.parse(JSON.stringify(Array.isArray(CFG[k])?CFG[k][i]:CFG[k]));if(c.k==='M') c.k='G';assert.equal(b.cap[i],JSON.stringify(c))}n++;figs+=Object.keys(b.cap).length}
  console.log('páginas da tabela x 4 línguas iguais:',n,'| mapas entregues:',figs);
  // 3. destinos: os 512 guias no ar (e o lote que houver em teste/figuras-lote.json.gz) com as figuras verdadeiras do CMS
  if(SERIE==='destinos') for(const arq of ['figuras-guias','figuras-lote']){const fp=path.join(__dirname,'teste',arq+'.json.gz');if(!fs.existsSync(fp)) continue;const G=JSON.parse(zlib.gunzipSync(fs.readFileSync(fp)));let g=0,c={},lt=[];
    for(const s in G) for(const L of ['pt','en','es','fr']){const mm=G[s][L],u=(L==='pt'?'':'/'+L)+PG+s,a=await roda('velho',u,mm.length,mm),b=await roda('novo',u,mm.length,mm);igual(a,b,u);if(mm.length) assert(Object.keys(b.cap).length,u);
      const q=b.ped.map(x=>/^textos-/.test(x)?'textos':'página').join(' + ')||'nenhum';c[q]=(c[q]||0)+1;if(/textos/.test(q)) lt.push(L+' '+s);g++}
    console.log(arq+': guias de verdade x 4 línguas iguais:',g,'| arquivo pedido:',JSON.stringify(c));console.log('  pedem a tabela de textos:',lt.join(', '))}
  // 4. tabela de textos
  for(const L of ['en','es','fr']){const T=new Map(),w=v=>{if(Array.isArray(v)){v.forEach(w);return}if(v&&typeof v==='object'){if(typeof v.pt==='string'&&typeof v[L]==='string'){if(!T.has(v.pt)) T.set(v.pt,v[L]);return}for(const k in v) w(v[k])}};w(CFG);
    const N=new Map();TXT[L].forEach(h=>Object.entries(JSON.parse(fs.readFileSync(path.join(S,D1,'textos-'+L+'-'+h+'.json'),'utf8'))).forEach(([a,b])=>N.has(a)||N.set(a,b)));assert.equal(N.size,T.size);for(const [a,b] of T) assert.equal(N.get(a),b);console.log('textos',L,T.size,'iguais')}
  // 5. data-mm sem a língua da página, em página com e sem mapa próprio (e com px, em que a página vence)
  let d=0;const corta=(v,L)=>Array.isArray(v)?v.map(x=>corta(x,L)):v&&typeof v==='object'?Object.fromEntries(Object.entries(v).filter(([q])=>!(typeof v.pt==='string'&&q===L)).map(([q,x])=>[q,corta(x,L)])):v;
  for(let i=0;i<ks.length;i+=5) for(const L of ['en','es','fr']){const c=[].concat(CFG[ks[i]]).find(x=>x&&typeof x==='object'),mm=[JSON.stringify(corta(c,L))];for(const s of [ks[i],'pagina-sem-mapa']){const u='/'+L+PG+s,a=await roda('velho',u,1,mm),b=await roda('novo',u,1,mm);igual(a,b,u);d++}}
  const q=await Promise.all(['velho','novo'].map(x=>roda(x,PG+'pagina-sem-mapa',1,['{quebrado'])));igual(q[0],q[1],'data-mm quebrado');console.log('figuras com data-mm sem a língua iguais:',d);
  // 6. sem dados: duas tentativas e um aviso só; página sem mapa: nenhum pedido
  const f1=await roda('novo',PG+ks.find(k=>!Array.isArray(CFG[k])),2,null,true);assert.deepEqual(f1.avisos,['wasSemMapa']);assert.equal(f1.ped.length,2);assert.deepEqual(f1.cap,{});
  const z=await roda('novo',PG+'nao-existe',1),c=await roda('novo',PG+'constructor',1);assert.equal(z.ped.length+c.ped.length,0);
  console.log('sem dados: wasSemMapa uma vez, depois de 2 tentativas | página sem mapa: 0 pedidos');
})().catch(e=>{console.error('DIFERENTE',e);process.exit(1)});
