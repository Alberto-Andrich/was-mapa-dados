// Prova: roda os DOIS motores inteiros (v157 e v158), sem navegador, e compara o que cada um entrega para montar o mapa.
// node prova.js [v157.js] [pasta com v158 e dados-1]
const fs=require('fs'),vm=require('vm'),path=require('path'),assert=require('assert');
const A=process.argv[2]||'/home/claude/was-mapa-dados/v1/mini/mini-mapa-v157.js',S=process.argv[3]||path.join(__dirname,'saida/v1/mini');
const B=path.join(S,'mini-mapa-v158.js'),BASE='https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/dados-1/';
const sa=fs.readFileSync(A,'utf8'),sb=fs.readFileSync(B,'utf8');
const CFG=JSON.parse(sa.slice(sa.indexOf('const CFG=')+10,sa.indexOf('\n',sa.indexOf('const CFG='))).replace(/;$/,''));
const IDX=JSON.parse(sb.match(/^const IDX=(.*);$/m)[1]),TXT=JSON.parse(sb.match(/^const TXT=(.*);$/m)[1]);
assert(!/\beval\b|new Function/.test(sb),'eval');
// só duas coisas são simuladas no motor: há WebGL, e no lugar de desenhar o mapa a configuração é anotada
const gancho=s=>{for(const [a,b] of [['const M=MiniMapa(fig,cfg);','__anota(fig.__mmi,cfg);return;'],['const temGL=()=>{','const temGL=()=>{return true;'],['function carregaML(){','function carregaML(){return Promise.resolve();']]){assert.equal(s.split(a).length,2,a);s=s.replace(a,()=>b)}return new vm.Script(s)};
const V={velho:gancho(sa),novo:gancho(sb)};
async function roda(q,url,nf,mm,falhar){const ped=[],cap={},avisos=[];
  const fig=i=>{const c=new Set(['dw-fig-map']),at=mm&&mm[i]!==undefined?{'data-mm':mm[i]}:{};return {i,style:{},classList:{add:x=>c.add(x),remove:x=>c.delete(x),contains:x=>c.has(x)},matches:x=>x.split(',').some(y=>c.has(y.trim().slice(1))),hasAttribute:n=>n in at,getAttribute:n=>at[n],querySelector:()=>null,querySelectorAll:()=>[],c,closest:()=>null,parentNode:{querySelectorAll:()=>[]},insertBefore(){avisos.push('caixa')}}};
  const F=Array.from({length:nf},(_,i)=>fig(i));
  const el=()=>({style:{},append(){},appendChild(){},setAttribute(){}});
  const doc={documentElement:{lang:''},head:{appendChild(){}},createElement:el,addEventListener(){},querySelectorAll:x=>/^figure\.(ds-fig-map|wmm-espera)/.test(x)?F.filter(f=>!/wmm-espera/.test(x)||f.c.has('wmm-espera')):[]};
  const g={document:doc,location:{pathname:url,search:''},console,Promise,setTimeout:(f,t)=>setTimeout(f,t===1000?0:t),clearTimeout,AbortController,matchMedia:()=>({matches:false}),navigator:{userAgent:''},addEventListener(){},
    __anota:(i,c)=>{cap[i]=JSON.stringify(c)},wasSemMapa:()=>avisos.push('wasSemMapa'),
    fetch:u=>{if(u.startsWith(BASE)){ped.push(u.slice(BASE.length));if(falhar) return Promise.reject(new Error('rede'));const p=path.join(S,'dados-1',u.slice(BASE.length));return Promise.resolve(fs.existsSync(p)?{ok:true,json:async()=>JSON.parse(fs.readFileSync(p,'utf8'))}:{ok:false})}return Promise.reject(new Error('fora'))}};
  g.window=g;vm.createContext(g);V[q].runInContext(g);
  for(let i=0;i<8;i++) await new Promise(r=>setImmediate(r));if(falhar) await new Promise(r=>setTimeout(r,15));
  return {cap,fig:F.map(f=>[f.style.display||'',[...f.c].sort().join(' ')]),ped,avisos,api:typeof g.WASmini.monta}}
(async()=>{
  process.on('unhandledRejection',e=>{if(!/fora/.test(e&&e.message)) throw e});
  const ks=Object.keys(CFG);assert.deepEqual(Object.keys(IDX),ks);let n=0,figs=0,lin={};
  // 1. arquivo por arquivo: conteúdo idêntico ao do v157
  for(const k of ks) assert.deepStrictEqual(JSON.parse(fs.readFileSync(path.join(S,'dados-1',k+'-'+IDX[k]+'.json'),'utf8')),CFG[k],k);
  // 2. motores inteiros, 4 línguas
  for(const k of ks) for(const l of ['','/en','/es','/fr']){
    const u=l+(k.startsWith('mundo-was--')?'/mundo-was/'+k.slice(11):'/explorers/'+k),nf=Math.max(3,Array.isArray(CFG[k])?CFG[k].length:0);
    const a=await roda('velho',u,nf),b=await roda('novo',u,nf);
    assert.deepStrictEqual(b.cap,a.cap,u);assert.deepStrictEqual(b.fig,a.fig,u);assert(Object.keys(b.cap).length,u);assert.deepEqual(b.ped,[k+'-'+IDX[k]+'.json'],u);assert.deepEqual(b.avisos,a.avisos);
    // e a configuração é a da página, não só igual nos dois
    for(const i in b.cap){const c=JSON.parse(JSON.stringify(Array.isArray(CFG[k])?CFG[k][i]:CFG[k]));if(c.k==='M') c.k='G';assert.equal(b.cap[i],JSON.stringify(c))}
    n++;figs+=Object.keys(b.cap).length;lin[l||'/pt']=(lin[l||'/pt']||0)+1}
  console.log('páginas x línguas iguais:',n,JSON.stringify(lin),'| mapas entregues:',figs);
  // 3. tabela de textos = a que o v157 monta com todas as páginas
  for(const L of ['en','es','fr']){const T=new Map(),w=v=>{if(Array.isArray(v)){v.forEach(w);return}if(v&&typeof v==='object'){if(typeof v.pt==='string'&&typeof v[L]==='string'){if(!T.has(v.pt)) T.set(v.pt,v[L]);return}for(const k in v) w(v[k])}};w(CFG);
    const N=new Map();TXT[L].forEach(h=>Object.entries(JSON.parse(fs.readFileSync(path.join(S,'dados-1/textos-'+L+'-'+h+'.json'),'utf8'))).forEach(([a,b])=>N.has(a)||N.set(a,b)));assert.equal(N.size,T.size);for(const [a,b] of T) assert.equal(N.get(a),b);console.log('textos',L,T.size,'iguais')}
  // 4. figura com data-mm sem a língua da página (o que vem do CMS): os dois completam igual; página sem mapa próprio também
  let d=0;const corta=(v,L)=>Array.isArray(v)?v.map(x=>corta(x,L)):v&&typeof v==='object'?Object.fromEntries(Object.entries(v).filter(([q])=>!(typeof v.pt==='string'&&q===L)).map(([q,x])=>[q,corta(x,L)])):v;
  for(let i=0;i<ks.length;i+=9) for(const L of ['en','es','fr']){const c=[].concat(CFG[ks[i]]).find(x=>x&&typeof x==='object'),mm=[JSON.stringify(corta(c,L))];for(const s of [ks[i],'pagina-sem-mapa']){const u='/'+L+'/explorers/'+s,a=await roda('velho',u,1,mm),b=await roda('novo',u,1,mm);assert.deepStrictEqual(b.cap,a.cap,u);assert.deepStrictEqual(b.fig,a.fig,u);d++}}
  console.log('figuras com data-mm iguais:',d);
  // 5. sem dados: duas tentativas e wasSemMapa uma vez; página sem mapa: nenhum pedido
  for(const u of ['/explorers/matthew-flinders','/fr/explorers/roald-amundsen']){const f=await roda('novo',u,2,null,true);assert.deepEqual(f.avisos,['wasSemMapa']);assert.equal(f.ped.length,2);assert.deepEqual(f.cap,{})}
  const z=await roda('novo','/explorers/nao-existe',1),c=await roda('novo','/explorers/constructor',1);assert.equal(z.ped.length+c.ped.length,0);assert.equal(z.api,'function');
  console.log('sem dados: wasSemMapa chamado uma vez, depois de 2 tentativas | página sem mapa: 0 pedidos | WASmini.monta presente na hora');
})().catch(e=>{console.error('DIFERENTE',e);process.exit(1)});
