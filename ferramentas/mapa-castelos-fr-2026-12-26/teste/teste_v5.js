// node teste/teste.js : roda o carregador verdadeiro da v106 e da v107 (fetch lê v1/) nas 4 línguas e compara tudo o que o mapa recebe.
const fs=require('fs'),vm=require('vm'),path=require('path');const R=path.join(__dirname,'../../../v1/');
const KS=['dest','bal','cum','mt','c2','vu','fa','nf','rot','ew','cv','cs'];let falhas=0;const ok=(c,m)=>{console.log((c?'ok    ':'FALHA ')+m);if(!c)falhas++};
const ped={};
function carregador(v,L){const s=fs.readFileSync(R+`mapa-aventura/mapa-aventura-v${v}.js`,'utf8'),a=s.indexOf("const GHB='https"),b=s.indexOf('const CAT={',a);
  const c={Promise,Set,JSON,Array,Error,console,window:{__wasI18n:{L}},fetch:async u=>{const p=u.replace(/^https:\/\/[^/]+\/v1\//,'');(ped[v]=ped[v]||new Set()).add(p);return{ok:true,json:async()=>JSON.parse(fs.readFileSync(R+p,'utf8'))}}};
  vm.createContext(c);vm.runInContext(s.slice(a,b)+';this.pega=pega;this.NPT=NPT;this.pega0=pega0;',c);return c}
function tela(L){if(L==='pt')return x=>x;const s=fs.readFileSync(R+'mapa-aventura/mapa-aventura-v107.js','utf8'),a=s.indexOf('const D={'),b=s.indexOf("const AT=['title'",a);
  const c={};vm.createContext(c);vm.runInContext(`const L=${JSON.stringify(L)};`+s.slice(a,b)+';this.tr=tr;',c);return x=>{const r=c.tr(x);return r==null?x:r}}
const plano=o=>{const m=new Map();(function f(x,p){if(x&&typeof x==='object')for(const k in x)f(x[k],p+'/'+k);else m.set(p,x)})(o,'');return m};
// nomes e datas que são iguais nas duas línguas
const IGUAL=new Set(['Sigiriya','Sri Lanka','Masada','Israel','1459','1475','Eilean Donan','Olavinlinna','Kronborg','Arg-e Bam','Aït Benhaddou','Krak des Chevaliers','Castel del Monte','Alhambra','Portugal','Fasil Ghebbi, Gondar','Castillo San Felipe del Morro','Castillo San Felipe de Barajas','Casa da Torre de Garcia d’Ávila','Neuschwanstein','Porto Rico']);
const IG={en:new Set(IGUAL),es:new Set([...IGUAL,'Europa','África','Américas','citado desde 1274','Dinamarca','Brasil']),fr:new Set(IGUAL)};['Masada','Israel','Aït Benhaddou','Fasil Ghebbi, Gondar'].forEach(x=>IG.fr.delete(x));IG.en.delete('Porto Rico');IG.es.delete('Porto Rico');IG.es.delete('Krak des Chevaliers');
const nums=s=>(s.replace(/[\u00a0\u202f]/g,' ').replace(/\d+(st|nd|rd|th)\b/g,'').match(/\d+([.,]\d+)*/g)||[]).map(n=>n.replace(',','.')).sort().join();
// séculos, na ordem em que aparecem: romanos em pt, es e fr; ordinais em inglês
const ar=r=>[...r].reduce((t,c,i,z)=>{const V={I:1,V:5,X:10},n=V[c],m=V[z[i+1]]||0;return t+(n<m?-n:n)},0);
const sec=(s,L)=>(L==='en'?(s.match(/\d+(?=st|nd|rd|th)/g)||[]).map(Number):L==='fr'?[...s.matchAll(/\b([XVI]+)(?:e|er)(?=[–\s])/g)].filter(m=>!/(Muhammad|Singh) $/.test(s.slice(0,m.index))).map(m=>ar(m[1])):[...s.matchAll(/(?:sécs?\.|séculos?|siglos?) ([XVI]+)(?:(?:–| e | y )([XVI]+))?/g)].flatMap(m=>[m[1],m[2]].filter(Boolean).map(ar))).join();
(async()=>{for(const L of ['pt','en','es','fr']){const A=carregador(106,L),B=carregador(107,L),t=tela(L);
  for(const k of KS)if(k!=='cs'&&JSON.stringify(await A.pega(k))!==JSON.stringify(await B.pega(k)))ok(false,`${L} ${k}: mudou`);
  const pt=plano((({i18n,...r})=>r)(await B.pega0('cs'))),a=plano(await A.pega('cs')),b=plano(await B.pega('cs'));
  const NOVO=/^\/CS\/pontos\/(1|25)\/al\//;for(const p of b.keys())if(NOVO.test(p)&&a.has(p))ok(false,'aviso já existia');const av=[...b.keys()].filter(p=>NOVO.test(p));ok(av.filter(p=>/\/t\//.test(p)).length===8&&av.every(p=>b.get(p)!==''),`${L}: avisos de Masada e San Felipe nas 4 línguas`);ok([...a.keys()].join()===[...b.keys()].filter(p=>!NOVO.test(p)).join()&&[...pt.keys()].join()===[...b.keys()].join(),`${L}: mesma estrutura, ${b.size} valores; 11 camadas restantes comparadas`);
  let perd=0,mud=[],num=0,tl=0,fixo=0;for(const [p,v] of b){const texto=/^\/CS\/(nome|sing|lugar|ler|grupos)|\/(n|pais|reg|hist)$|\/info\//.test(p),q=pt.get(p);
    if(!texto){if(!NOVO.test(p)&&v!==a.get(p))fixo++;continue}
    if(L!=='pt'&&typeof v==='string'&&v===q&&v&&!IG[L].has(v)){perd++;console.log('   perdida',p,v)}
    if(v!==a.get(p))mud.push(p.replace('/CS/pontos/',''));
    if(typeof v==='string'){if(nums(v)!==nums(q)){num++;console.log('   número',p,'|',nums(q),'|',nums(v),'|',v.slice(0,80))}if(sec(v,L)!==sec(q,'pt')){num++;console.log('   século',p,sec(q,'pt'),'|',sec(v,L))}if(t(v)!==v){tl++;console.log('   tela mexe',p,v,'=>',t(v))}}}
  ok(!perd,`${L}: traduções perdidas ${perd}`);ok(!fixo,`${L}: coordenadas, fotos, créditos, links e avisos iguais`);ok(!num,`${L}: números e séculos iguais ao português`);ok(!tl,`${L}: a tradução da tela não mexe nos textos`);
  console.log('      mudaram:',mud.join(' '));if(L==='fr'){const f=[...b].filter(([p])=>p.endsWith('/n')).map(x=>x[1]);const N=[...pt].filter(([p])=>p.endsWith('/n')).map(x=>x[1]);ok(f.every((x,i)=>(B.NPT[x]||x)===N[i]),'fr: cada nome volta ao nome em português (ligações com guias e exploradores)')}}
 const d5=[...ped[106]],d6=[...ped[107]];console.log('só v106:',d5.filter(x=>!d6.includes(x)).join(' '),'| só v107:',d6.filter(x=>!d5.includes(x)).join(' '));
 console.log(falhas?falhas+' FALHAS':'TUDO CERTO');process.exit(falhas?1:0)})();
