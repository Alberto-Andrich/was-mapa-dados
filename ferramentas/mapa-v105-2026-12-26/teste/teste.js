// node teste/teste.js : roda o carregador verdadeiro da v104 e da v105 (fetch lê os arquivos de v1/) nas 4 línguas e compara tudo o que o mapa recebe.
const fs=require('fs'),vm=require('vm'),path=require('path');const R=path.join(__dirname,'../../../v1/');
const KS=['dest','bal','cum','mt','c2','vu','fa','nf','rot','ew','cv','cs'];let falhas=0;const ok=(c,m)=>{console.log((c?'ok    ':'FALHA ')+m);if(!c)falhas++};
const raw={},ped={};
function carregador(v,L,falha){const s=fs.readFileSync(R+`mapa-aventura/mapa-aventura-v${v}.js`,'utf8'),a=s.indexOf("const GHB='https"),b=s.indexOf('const CAT={',a);
  const c={Promise,Set,JSON,Array,Error,console,window:{__wasI18n:{L}},fetch:async u=>{const p=u.replace(/^https:\/\/[^/]+\/v1\//,'');(ped[v]=ped[v]||new Set()).add(p);if(falha&&p.includes(falha))return{ok:false};return{ok:true,json:async()=>JSON.parse(fs.readFileSync(R+p,'utf8'))}}};
  c.window.window=c.window;vm.createContext(c);vm.runInContext(s.slice(a,b)+';this.pega=pega;this.NPT=NPT;this.SKIPD=SKIPD;this.pega0=pega0;',c);return c}
// tradutor da tela (primeira parte do script), sem DOM
function tela(v,L){if(L==='pt')return x=>x;const s=fs.readFileSync(R+`mapa-aventura/mapa-aventura-v${v}.js`,'utf8'),a=s.indexOf('const D={'),b=s.indexOf("const AT=['title'",a);
  const c={};vm.createContext(c);vm.runInContext(`const L=${JSON.stringify(L)};`+s.slice(a,b)+';this.tr=tr;',c);return x=>{const r=c.tr(x);return r==null?x:r}}
function folhas(o,p,f,key){if(typeof o==='string'||typeof o==='number'||typeof o==='boolean'||o===null)f(p,o,key);else if(Array.isArray(o))o.forEach((x,i)=>folhas(x,p+'/'+i,f,key));else if(o)for(const k in o)folhas(o[k],p+'/'+k,f,k)}
const plano=o=>{const m=new Map();folhas(o,'',(p,v,k)=>m.set(p,[v,k]));return m};
const EW='/EW/pontos/2/info/0/1';
(async()=>{
 for(const L of ['pt','en','es','fr']){const A=carregador(104,L),B=carregador(105,L),t4=tela(104,L),t5=tela(105,L);let txt=0,per=0,mud=[],reg=0,cav=0,semPt=0;
  for(const k of KS){const pt=plano(await A.pega0(k)),a=plano(await A.pega(k)),b=plano(await B.pega(k));
   if([...a.keys()].join()!==[...b.keys()].join())ok(false,`${L} ${k}: estrutura mudou`);
   for(const [p,[va,key]] of a){const vb=b.get(p)[0],vp=(pt.get(p)||[])[0];if(typeof va!=='string'){if(va!==vb)ok(false,`${L} ${k}${p}: número mudou`);continue}txt++;
    if(L!=='pt'&&va!==vp&&vb===vp){per++;console.log('   perdida',L,k,p,vp)}
    if(va!==vb){if(k==='cv')cav++;else if(key==='reg'||p==='/P/grupos/art'){reg++;if(t5('Destaque WAS · '+vb)!==t4('Destaque WAS · '+va))ok(false,`${L} ${k}${p}: na tela "${t4(va)}" virou "${t5(vb)}"`)}else mud.push([k,p,vb])}
    if(L!=='pt'&&!p.includes('/al/')&&!A.SKIPD.has(key)&&/[ãõ]|ção|ções|\b(não|uma|dos|das|pelo|pela|até)\b/.test(vb)&&vb===vp&&vb.length>40){semPt++;console.log('   em português',L,k,p,vb.slice(0,90))}}}
  ok(per===0,`${L}: ${txt} textos, traduções perdidas ${per}`);
  ok(mud.length===3,`${L}: ${mud.length} textos corrigidos: ${mud.map(m=>m[0]+m[1]).join(' ')}`);
  ok(mud.every(m=>!/cruzaram a Pass|atravessaram a Pass|crossed the North|through the North|cruzaron el Paso|traversé le pass|franchi le pass|^A maior dens|highest density|^La mayor dens|^La plus forte dens/.test(m[2])),`${L}: nenhum dos 3 tem a frase antiga`);
  ok((L==='fr')===(cav>0),`${L}: textos de Cavernas que mudaram ${cav}; continentes ${reg} (na tela, iguais à v104); frases longas em português ${semPt}`);
  ok(JSON.stringify(A.NPT)===JSON.stringify(B.NPT)||L==='fr',`${L}: nomes ligados ao português`+(L==='fr'?` ${Object.keys(A.NPT).length} para ${Object.keys(B.NPT).length}`:' iguais'));
  if(L!=='pt'){const C=carregador(105,L,'dados-v5'),e=await C.pega('ew');ok(plano(e).get(EW)[0]===mud.find(m=>m[0]==='ew')[2],`${L}: se o dicionário não vier, o texto corrigido aparece mesmo assim`)}}
 // Passagem Noroeste de outras pessoas: intacta (já coberto por "3 textos corrigidos"); arquivos pedidos
 const d4=[...ped[104]],d5=[...ped[105]];console.log('só v104:',d4.filter(x=>!d5.includes(x)).join(' '));console.log('só v105:',d5.filter(x=>!d4.includes(x)).join(' '));
 console.log(falhas?falhas+' FALHAS':'TUDO CERTO');process.exit(falhas?1:0)})();
