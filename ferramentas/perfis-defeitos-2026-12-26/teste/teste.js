// ajustes chega 1,2 s depois, como no espelho (la a faixa ficou segundos dentro do rodape). A regra branca da galeria e SUPOSTA: imita o resultado visto, nao o CSS real.
// uso: node teste.js  (pagina simulada; o CSS do Webflow nao esta no repo: as medidas imitam o espelho em 26/12/2026)
const {chromium}=require('/opt/npm-tools/node_modules/playwright'),fs=require('fs'),R='/home/claude/was-mapa-dados/v1/';
const B='https://was-mapa-dados.albertoandrich.workers.dev/v1/';
const nomes=['Cristian Dimitrius','Celso Cavallini','Maximo Kausch','Max Fercondini','Madhusudan "Deepak" Patidar','Allan Piccinin'];
const slug=['cristian-dimitrius','celso-cavallini','maximo-kausch','max-fercondini','madhusudan-deepak-patidar','allan-piccinin'];
const css=`body{margin:0;overflow-x:hidden;font-family:Arial;background:#000;color:#fff}.menu{height:70px;background:#000}
.cpg-explorers-section{display:flex;flex-direction:column;align-items:center;background:#000}.cx{max-width:670px;width:100%}.perfil{height:300px;background:#050a14;margin-bottom:60px}
.cpg-explorers-outros-title{font-size:34px;border-left:8px solid #b90000;padding-left:20px}.cpg-explorers-outros-list{list-style:none;margin:30px 0;padding:0;display:grid;gap:16px;grid-template-columns:repeat(6,minmax(0,1fr))}
.cpg-explorers-outros-link{color:#fff;text-decoration:none;display:block;background:#11161d}.cpg-explorers-outros-nome{display:flex;align-items:center;justify-content:center;text-align:center;font:600 20px/1.25 Montserrat,"DejaVu Sans",sans-serif}
@media(max-width:767px){.cpg-explorers-outros-list{grid-template-columns:repeat(3,minmax(0,1fr));margin:30px 10px}}
.dw-section{padding:60px 20px;background:#000}.dw-wrap{max-width:1380px;margin:0 auto}.dw-h2{max-width:820px;margin:0 auto 20px;font-size:36px;border-left:8px solid #b90000;padding-left:20px;box-sizing:border-box}.dw-card{background:#11161d;padding:26px}.dw-card-link{color:inherit}
.footer-section{background:#000;min-height:200px}.w-condition-invisible{display:none}html:not(#k1):not(#k2):not(#k3) .gal h3{color:#fff!important}html:not(#k1):not(#k2):not(#k3) .gal .rot{color:#bbb!important}.gal a{color:#aaa}`;
const lista=nomes.map((n,i)=>`<li class="cpg-explorers-outros-item"><a class="cpg-explorers-outros-link" href="/en/aventureiros-e-exploradores/${slug[i]}"><img class="cpg-explorers-outros-img" alt=""><div class="cpg-explorers-outros-nome">${n}</div></a></li>`).join('');
const head=(c)=>`<div class="perfil ${c}"><h1>Nome do perfil</h1></div>`;
const secao=c=>`<div class="cpg-explorers-section"><div class="cx">${head(c)}<div class="cpg-explorers-outros-title">Other explorers and adventurers</div><ul class="cpg-explorers-outros-list">${lista}</ul></div></div>`;
const foot='<footer class="footer-section"><div class="footer-masterdiv">Rodape</div></footer>';
const P={ // vazio = perfil sem corpo; longo = com #av2 e cabeca velha escondida
 vazio:['/en/aventureiros-e-exploradores/thiago-salles',secao('')+foot],
 longo:['/en/aventureiros-e-exploradores/igor-belly','<div id="av2"><div id="av2-corpo"><div class="dw-section" id="corpo">Corpo</div></div></div>'+secao('w-condition-invisible')+foot],
 galeria:['/galerias/antarctica',`<div class="gal"><h2>Mais sobre este tema</h2><h3 class="rot">Exploradores que passaram por aqui</h3><div class="w-dyn-list"><div role="list"><div role="listitem"><a href="/explorers/amyr-klink"><h3>Amyr Klink</h3><p>Texto</p></a></div></div></div></div>`+foot]};
(async()=>{const b=await chromium.launch({executablePath:fs.existsSync('/usr/bin/google-chrome')?'/usr/bin/google-chrome':undefined});let ruim=0;
for(const vt of ['1.1.38','1.1.39'])for(const k in P)for(const tema of ['claro','escuro'])for(const w of [390,768,1400,1920]){
 const p=await b.newPage({viewport:{width:w,height:900}}),er=[];p.on('pageerror',e=>er.push(e.message));
 await p.addInitScript(t=>{try{localStorage.setItem('wasTema',t)}catch(e){}},tema);
 await p.route('**/*',async r=>{if(r.request().url().includes('/ajustes/'))await new Promise(z=>setTimeout(z,1200));const u=new URL(r.request().url());
  if(u.hostname=='site.test')return r.fulfill({contentType:'text/html',body:`<!doctype html><html><head><meta charset=utf-8><style>${css}</style><script src="${B}tema/tema-${vt}.js"></script></head><body><div class="menu"></div>${P[k][1]}<script src="${B}sugestoes/wascontinue-1.1.4.js"></script></body></html>`});
  if(u.pathname.includes('aventureiros-frases'))return r.fulfill({json:{f:{}}});
  const f=R+u.pathname.replace('/v1/','');if(u.hostname.includes('workers.dev')&&fs.existsSync(f)&&fs.statSync(f).isFile())return r.fulfill({body:fs.readFileSync(f),contentType:f.endsWith('json')?'application/json':'text/javascript'});return r.abort()});
 await p.goto('http://site.test'+P[k][0]);await p.waitForTimeout(5600);
 const m=await p.evaluate(()=>{const q=s=>document.querySelector(s),y=e=>e?Math.round(e.getBoundingClientRect().top+scrollY):null,x=e=>e?Math.round(e.getBoundingClientRect().left):null;
  const lum=c=>{const v=c.match(/[\d.]+/g).slice(0,3).map(n=>{n/=255;return n<=.03928?n/12.92:((n+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]};
  const ct=e=>{if(!e)return null;let f=e;while(f&&f!==document.documentElement&&/^rgba\(.*, 0\)$|transparent/.test(getComputedStyle(f).backgroundColor))f=f.parentElement;const a=lum(getComputedStyle(e).color),z=lum(f&&f!==document.documentElement?getComputedStyle(f).backgroundColor:(document.documentElement.dataset.tema=='claro'?'rgb(247,245,240)':'rgb(0,0,0)'));return +((Math.max(a,z)+.05)/(Math.min(a,z)+.05)).toFixed(1)};
  const c=q('#continue-a-aventura');let sobra=-99;document.querySelectorAll('.cpg-explorers-outros-nome').forEach(n=>{const g=document.createRange();g.selectNodeContents(n);const r=n.closest('a').getBoundingClientRect();for(const z of g.getClientRects())sobra=Math.max(sobra,Math.round(Math.max(z.right-r.right,r.left-z.left)))});
  return {perfil:y([...document.querySelectorAll('.perfil,#corpo')].find(e=>e.offsetHeight)),faixa:y(c),outros:y(q('.cpg-explorers-outros-title')),tit:x(q('#continue-a-aventura .dw-h2')),cart:x(q('#continue-a-aventura .dw-card')),sub:ct(q('.was-ca-sub')),sobra,fonte:q('.cpg-explorers-outros-nome')&&getComputedStyle(q('.cpg-explorers-outros-nome')).fontSize,gal:[ct(q('.gal a h3')),ct(q('.gal .rot'))]}});
 let ok=!er.length;if(k=='galeria')ok=ok&&m.gal[0]>=4.5&&m.gal[1]>=4.5;else ok=ok&&m.faixa>m.perfil&&(k=='vazio'?m.faixa>m.outros:m.faixa<m.outros)&&Math.abs(m.tit-m.cart)<=1&&m.sub>=4.5&&m.sobra<=0;
 if(vt=='1.1.39'&&!ok)ruim++;console.log(vt,k,tema,w,ok?'ok':'FALHA',JSON.stringify(m),er.join('|'));
 if((w==1920||w==390)&&tema=='claro')await p.screenshot({path:`${__dirname}/${vt}-${k}-${tema}-${w}.png`,fullPage:true});
 await p.close()}
await b.close();console.log('falhas na versao nova:',ruim)})();
