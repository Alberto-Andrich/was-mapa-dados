// node teste-mapa.js : carregador verdadeiro das v109 e v110 (fetch lê v1/ e v1-novos/), nas 4 línguas e 12 camadas: só pode mudar Sơn Đoòng. E a entrada 1.1.7 contra a 1.1.6.
const fs=require('fs'),vm=require('vm'),path=require('path');const V=path.join(__dirname,'../../v1/'),N=path.join(__dirname,'v1-novos/');const arq=p=>fs.existsSync(N+p)?N+p:V+p,le=p=>fs.readFileSync(arq(p),'utf8');
const KS=['dest','bal','cum','mt','c2','vu','fa','nf','rot','ew','cv','cs'];let falhas=0;const ok=(c,m)=>{console.log((c?'ok    ':'FALHA ')+m);if(!c)falhas++};const ped={109:new Set(),110:new Set()};
function carrega(v,L){const s=le(`mapa-aventura/mapa-aventura-v${v}.js`),a=s.indexOf("const GHB='https"),b=s.indexOf('const CAT={',a);const c={Promise,Set,JSON,Array,Error,console,window:{__wasI18n:{L}},fetch:async u=>{const p=u.replace(/^https:\/\/[^/]+\/v1\//,'');ped[v].add(p);return{ok:true,json:async()=>JSON.parse(le(p))}}};
  c.window.window=c.window;vm.createContext(c);vm.runInContext(s.slice(a,b)+';this.pega=pega;',c);return c}
const plano=o=>{const m=new Map();(function f(o,p){if(o&&typeof o==='object')for(const k in o)f(o[k],p+'/'+k);else m.set(p,o)})(o,'');return m};
const VILA={pt:/marca a vila de Phong Nha.*não é mostrada\.$/,en:/marks the village of Phong Nha.*not shown\.$/,es:/marca el pueblo de Phong Nha.*no se muestra\.$/,fr:/indique le village de Phong Nha.*n’est pas montrée\.$/};
(async()=>{for(const L of ['pt','en','es','fr']){const A=carrega(109,L),B=carrega(110,L),mud=[];
  for(const k of KS){const a=plano(await A.pega(k)),b=plano(await B.pega(k));if([...a.keys()].join()!==[...b.keys()].join())ok(false,L+k+' estrutura');for(const [p,v] of a)if(b.get(p)!==v)mud.push([k,p,b.get(p),v])}
  ok(mud.length===6&&mud.filter(m=>m[0]==='cv').length===3&&mud.every(m=>/\/pontos\/(0|30)\//.test(m[1])),L+': 6 valores mudam: '+mud.map(m=>m[0]+m[1]).join(' '));
  ok(mud.filter(m=>/\/x$/.test(m[1])).every(m=>m[2]===106.3053)&&mud.filter(m=>/\/y$/.test(m[1])).every(m=>m[2]===17.6119),L+': os dois pontos na vila');
  const t=mud.filter(m=>typeof m[2]==='string');ok(t.length===2&&t.every(m=>VILA[L].test(m[2])&&m[2].startsWith(m[3])),L+': '+t[1][2])}
 const f=(a,b)=>[...ped[a]].filter(x=>!ped[b].has(x)).join(' ');console.log('só v109:',f(109,110),'| só v110:',f(110,109));
 const x=le('uma-foto/entrada-1.1.6.js').split('\n'),y=le('uma-foto/entrada-1.1.7.js').split('\n').slice(1),d=x.map((l,i)=>[l,y[i]]).filter(q=>q[0]!==q[1]);
 ok(x.length===y.length&&d.length===4&&d.every(q=>/ i: '/.test(q[0])&&q[0].replace(/ i: '[^']*'/,'')===q[1].replace(/ i: '[^']*'/,'')&&!/WAS/.test(q[1])),'entrada: só a frase de abertura, nas 4 línguas:\n'+d.map(q=>q[1].match(/ i: '([^']*)'/)[1]).join('\n'));
 for(const p of ['mapa-aventura/mapa-cavernas-v6.json','mapa-aventura/mapa-fauna-ativ-v6.json','mapa-aventura/mapa-aventura-v110.js','mini/parados/hang-son-doong-mapa-1.svg']){const g=JSON.parse(fs.readFileSync(V+'mapa-aventura/mapa-cavernas-v5.json','utf8')).CV.pontos[0];ok(!le(p).includes(String(g.x))&&!le(p).includes(String(g.y)),p+': sem a coordenada antiga')}
 console.log(falhas?falhas+' FALHAS':'TUDO CERTO');process.exit(falhas?1:0)})();
