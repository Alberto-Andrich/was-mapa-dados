// uso: node teste.js  (pagina simulada: o CSS do Webflow nao esta no repo; "base" imita o que se mediu no espelho)
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');const R='/home/claude/was-mapa-dados/v1/';
const B='https://was-mapa-dados.albertoandrich.workers.dev/v1/';
const V={secao:'.cpg-explorers-section{width:100vw}',caixa:'.caixa{width:100vw;padding:0 10px;box-sizing:border-box}.cpg-explorers-outros-list{padding:0!important}'};
const item=i=>`<li class="cpg-explorers-outros-item"><a class="cpg-explorers-outros-link" href="/aventureiros-e-exploradores/x${i}"><div class="cpg-explorers-outros-img" style="background:#567"></div><div class="cpg-explorers-outros-nome">Nome ${i}</div></a></li>`;
const pag=(v,aj,wc,tema)=>`<!doctype html><html data-tema="${tema}"><meta charset=utf-8><style>body{margin:0;overflow-x:hidden;font-family:Arial;background:${tema=='claro'?'#f7f5f0;color:#111':'#000;color:#fff'}}
.cpg-explorers-outros-list{list-style:none;margin:0 auto;padding:0 10px;max-width:690px;box-sizing:border-box;display:grid;gap:10px;grid-template-columns:repeat(3,minmax(0,1fr))}.dw-section{padding:30px 20px}.dw-card-link{color:inherit}@media(max-width:600px){${V[v]}}</style>
<body><div id=av2><div class="dw-section">Corpo</div></div><section class="cpg-explorers-section"><div class="caixa"><div class="cpg-explorers-outros-title">Outros exploradores e aventureiros</div><ul class="cpg-explorers-outros-list">${[1,2,3,4,5,6].map(item).join('')}</ul></div></section><div style="height:900px"></div><footer class="footer-section"><div class="footer-masterdiv">Rodape</div></footer>
<script src="${B}ajustes/${aj}"></script><script src="${B}sugestoes/${wc}"></script></body></html>`;
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',ignoreDefaultArgs:['--hide-scrollbars']});let ruim=0;
for(const v of ['secao','caixa'])for(const [aj,wc] of [['ajustes-1.0.50.js','wascontinue-1.1.3.js'],['ajustes-1.0.51.js','wascontinue-1.1.4.js']])for(const tema of ['escuro','claro'])for(const w of [390,500,768,1400]){
 const p=await b.newPage({viewport:{width:w,height:900}});const er=[];p.on('pageerror',e=>er.push(e.message));
 await p.route('**/*',r=>{const u=new URL(r.request().url());if(u.hostname=='site.test')return r.fulfill({contentType:'text/html',body:pag(v,aj,wc,tema)});
  if(u.pathname.includes('aventureiros-frases'))return r.fulfill({json:{f:{'fernando-barros':'Resumo de teste do Fernando ('+u.searchParams.get('l')+').'}}});
  const f=R+u.pathname.replace('/v1/','');if(u.pathname.startsWith('/v1/')&&!f.includes('lacos')&&fs.existsSync(f))return r.fulfill({body:fs.readFileSync(f),contentType:f.endsWith('json')?'application/json':'text/javascript'});return r.abort()});
 await p.goto('https://site.test/fr/aventureiros-e-exploradores/tiago-santa-ritta');await p.waitForTimeout(700);
 const m=async()=>p.evaluate(()=>({util:document.documentElement.clientWidth,dir:Math.round(Math.max(...[...document.querySelectorAll('.cpg-explorers-outros-item')].map(e=>e.getBoundingClientRect().right))),lista:Math.round(document.querySelector('.cpg-explorers-outros-list').getBoundingClientRect().width),frase:[...document.querySelectorAll('#continue-a-aventura .dw-card')].filter(d=>/fernando/.test(d.innerHTML)).map(d=>(d.querySelector('.dw-card-p')||{}).textContent||'SEM')}));
 const r=await m();const novo=aj.includes('51');const ok=r.dir<=r.util&&r.frase[0]!='SEM'&&!er.length;if(novo&&!ok)ruim++;
 console.log(v,aj.slice(8,14),tema,w,JSON.stringify(r),er.join('|'));
 if(novo&&w==500){await p.setViewportSize({width:1400,height:900});await p.waitForTimeout(300);const g=await m();await p.setViewportSize({width:500,height:900});await p.waitForTimeout(300);const q=await m();console.log('  500>1400>500',g.lista,q.dir,q.util);if(q.dir>q.util)ruim++}
 if(w==500&&v=='secao'){await p.locator('.cpg-explorers-section').scrollIntoViewIfNeeded();await p.screenshot({path:__dirname+`/${aj.slice(8,14)}-${tema}-500.png`})}
 await p.close()}
await b.close();console.log('falhas na versao nova:',ruim)})();
