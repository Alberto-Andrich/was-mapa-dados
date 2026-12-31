// node teste-lacos.js : roda lacos 1.0.9 e 1.0.10 numa pagina simulada e mostra os cartoes de Igor e Beto (perfis no ar que tem os dois, 4 linguas)
const fs=require('fs'),vm=require('vm'),V=__dirname+'/../../../v1/lacos/lacos-1.0.9.js',N=__dirname+'/v1-novo/lacos/lacos-1.0.10.js';
function el(c){return{className:c||'',style:{},textContent:'',children:[],removeAttribute(){},remove(){},classList:{s:new Set(),add(x){this.s.add(x)},contains(x){return this.s.has(x)}},appendChild(x){this.children.push(x)},after(){},querySelector(){return null},querySelectorAll(){return[]}}}
function card(){const p={a:el(),img:el(),'.dw-card-cred':el(),'.dw-kicker':el(),'.dw-card-h':el(),'.dw-card-p':el(),'.dw-card-more':el()};const c=el('dw-card');c.p=p;c.querySelector=q=>p[q]||null;c.cloneNode=()=>card();return c}
async function roda(arq,path){const grid=el(),tpl=card();tpl.parentElement=grid;const sec=el();sec.querySelector=q=>q=='.dw-card'?tpl:el();sec.querySelectorAll=()=>[grid];
 const document={getElementById:i=>i=='continue-a-aventura'?sec:null,createElement:()=>el(),head:el(),documentElement:el()};const w={};
 vm.runInNewContext(fs.readFileSync(arq,'utf8'),{window:w,document,location:{pathname:path},fetch:async()=>({ok:true,json:async()=>({itens:[]})}),MutationObserver:class{observe(){}disconnect(){}},setTimeout,console});
 await new Promise(r=>setTimeout(r,20));return grid.children.map(c=>({href:c.p.a.href,nome:c.p['.dw-card-h'].textContent,foto:c.p.img.src,cred:c.p['.dw-card-cred'].textContent}))}
(async()=>{let ruim=0,n=0;for(const s of['al-andrich','alexandre-socci','igor-bely','beto-pandiani'])for(const l of['','/en','/es','/fr']){
 const f=x=>/igor-bely|beto-pandiani/.test(x.href),p=l+'/aventureiros-e-exploradores/'+s,a=(await roda(V,p)).filter(f),d=await roda(N,p);
 if(!l)console.log(s,'\n ANTES ',JSON.stringify(a),'\n DEPOIS',JSON.stringify(d.filter(f)));
 for(const x of d.filter(f)){n++;if(!x.href.startsWith(l+'/aventureiros-e-exploradores/')||!/^(Igor Bely|Beto Pandiani)$/.test(x.nome)||!x.foto||!x.cred)ruim++}
 for(const x of d.filter(x=>!f(x)))if(!x.href.startsWith(l+'/explorers/'))ruim++}
 console.log(n,'cartoes conferidos,',ruim,'falhas');process.exit(ruim?1:0)})();
