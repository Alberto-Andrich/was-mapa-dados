// Pagina simulada, scripts reais (tema, ajustes, menu 3.62, wascontinue, lacos). As medidas imitam o espelho em 26/12/2026: logo a 80-147 px abaixo de 768, a 15-99 acima; em /explorers/ a 10-76.
// Galeria no claro: a cor escura do titulo foi vista no espelho; aqui e copiada na pagina de teste (o CSS do Webflow nao esta no repo).
// uso: node teste.js [nova]
const {chromium}=require('/opt/npm-tools/node_modules/playwright'),fs=require('fs'),R='/home/claude/was-mapa-dados/v1/',B='https://was-mapa-dados.albertoandrich.workers.dev/v1/';
const css=`body{margin:0;overflow-x:hidden;font-family:Lato,"DejaVu Sans",sans-serif;background:#11161d;color:#fff}.menu-topbar{position:fixed;top:0;left:0;right:0;height:69px;background:#000;border-bottom:1px solid #a00;z-index:900}
.menu-homelink{position:fixed;top:15px;left:50%;transform:translateX(-50%);z-index:1000}.manu-masterlogo{width:82px;height:84px;border-radius:50%;background:#225;display:block}
.pg-avex-section{background:#000;padding:130px 0 60px}.pg-avex-head-div,.pg-galeria-titlediv{display:flex}.pg-avex-head-div:before,.pg-galeria-titlediv:before{content:"";width:66px;height:66px;background:#b90000}h1,.gt{margin:16px 0 0 50px;font:700 42px/1.2 Montserrat,"DejaVu Sans"}
.gal{padding:166px 0 60px}.gt{margin:0 0 0 18px}html[data-tema="claro"] .gal{color:#1a1d21}.gt+.gt{margin-left:9px}.grade{height:900px;margin-top:60px;background:#456}
@media(max-width:767px){.menu-homelink{position:absolute;top:80px}.exp .menu-homelink{top:10px}.manu-masterlogo{width:66px;height:67px}.pg-avex-section{padding-top:90px}.gal{padding-top:126px}.pg-avex-head-div:before,.pg-galeria-titlediv:before{width:6px;height:40px}h1,.gt{font-size:36px}h1{margin-left:46px}.gt{font-size:34px}}
@media(max-width:479px){h1{font-size:28px}.gt{font-size:28px}}
.dw-section{padding:60px 20px}.dw-card{padding:0 26px 20px;background:#11161d;overflow:hidden}.cpg-explorers-section{background:#11161d}.footer-section{min-height:100px;background:#000}`;
const logo='<a class="menu-homelink" href="/"><span class="manu-masterlogo"></span></a><header class="menu-topbar"></header>',foot='<footer class="footer-section"><div class="footer-masterdiv">Rodape</div></footer>';
const hd=t=>`<header class="pg-avex-section"><div class="pg-avex-head-div"><h1 class="pg-avex-head-title">${t}</h1></div></header>`;
const perfil=n=>`<div id="av2">${hd(n)}<div id="av2-corpo"><div class="dw-section" id="para-ler"><h2 class="dw-h2">Para ler</h2></div></div></div><div class="cpg-explorers-section"><div class="cx"><div class="cpg-explorers-outros-title">Outros exploradores</div><ul class="cpg-explorers-outros-list"></ul></div></div>${foot}`;
const P={equipe:['/sobre-a-was/quem-somos',hd('Nossa equipe')+'<div class="dw-section" style="height:1200px"><p class="dw-lead">Texto</p></div>'+foot],
 galeria:['/content/photo-galleries','<div class="gal"><div class="pg-galeria-titlediv"><div class="gt">Galeria de</div><div class="gt">Fotos</div></div><div class="grade"></div></div>'+foot],
 karina:['/aventureiros-e-exploradores/karina-oliani',perfil('Karina Oliani')],
 explorer:['/explorers/sylvia-earle',hd('Sylvia Earle')+'<div class="dw-section" style="height:1200px">Texto</div>'+foot]};
const txt=fs.readFileSync(R+'lacos/lacos-1.0.6.js','utf8').split('\n').find(l=>l.startsWith('var CFG=')),CFG=eval('('+txt.slice(8).replace(/;\s*$/,'')+')');
const itens=CFG['karina-oliani'].lacos.map(x=>({s:x.s,f:'https://site.test/f.png',cr:'Foto de teste',n:x.s}));
(async()=>{const b=await chromium.launch({executablePath:fs.existsSync('/usr/bin/google-chrome')?'/usr/bin/google-chrome':undefined});let ruim=0;const so=process.argv[2]=='nova';
async function abre(vt,k,tema,w,o={}){const p=await b.newPage({viewport:{width:w,height:900}}),er=[],ped={cms:0};p.on('pageerror',e=>er.push(e.message));await p.addInitScript(t=>{try{localStorage.setItem('wasTema',t)}catch(e){}},tema);
 await p.route('**/*',async r=>{const u=new URL(r.request().url());
  if(u.pathname=='/f.png')return r.fulfill({contentType:'image/svg+xml',body:'<svg xmlns="http://www.w3.org/2000/svg" width="9" height="9"><rect width="9" height="9" fill="#678"/></svg>'});
  if(u.hostname=='site.test')return r.fulfill({contentType:'text/html',body:`<!doctype html><html lang="pt"><head><meta charset=utf-8><style>${css}</style><script src="${B}tema/tema-${vt}.js"></script></head><body class="${k=='explorer'?'exp':''}">${logo}${P[k][1]}<script src="${B}menu/menu-3.62.js"></script>${k=='karina'?`<script src="${B}site/avfundo-1.1.0.js"></script><script src="${B}sugestoes/wascontinue-1.1.5.js"></script>`:''}</body></html>`});
  if(u.pathname.includes('exploradores-home')){ped.cms++;if(o.falha&&ped.cms<=o.falha)return r.abort();return r.fulfill({json:{itens}})}
  if(u.pathname.includes('wassugestoes')&&o.atraso)await new Promise(z=>setTimeout(z,o.atraso));
  const f=R+u.pathname.replace('/v1/','');if(u.hostname.includes('workers.dev')&&fs.existsSync(f)&&fs.statSync(f).isFile())return r.fulfill({body:fs.readFileSync(f),contentType:f.endsWith('json')?'application/json':'text/javascript'}).catch(()=>{});return r.abort()});
 await p.goto('http://site.test'+P[k][0]);return{p,er,ped}}
const med=p=>p.evaluate(()=>{const q=s=>document.querySelector(s),g=q('.manu-masterlogo'),l=g.getBoundingClientRect(),vis=getComputedStyle(g).visibility!='hidden',h=q('h1,.pg-galeria-titlediv'),r=document.createRange();r.selectNodeContents(h);
 const bate=x=>vis&&x.width>1&&x.left<l.right&&x.right>l.left&&x.top<l.bottom&&x.bottom>l.top;
 const lum=c=>{const v=c.match(/[\d.]+/g).slice(0,3).map(n=>{n/=255;return n<=.03928?n/12.92:((n+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]},e=q('h1,.gt');let f=e;while(f&&/, 0\)$|transparent/.test(getComputedStyle(f).backgroundColor))f=f.parentElement;const a=lum(getComputedStyle(e).color),z=lum(f?getComputedStyle(f).backgroundColor:'rgb(0,0,0)');
 const m=q('#wn-dr .wn-bmap');return{logo:[Math.round(l.top),Math.round(l.bottom)],vis,titulo:[...r.getClientRects()].some(bate),topo:Math.round(r.getBoundingClientRect().top),ct:+((Math.max(a,z)+.05)/(Math.min(a,z)+.05)).toFixed(1),aberto:!!m&&m.offsetHeight>0,mapa:!!m&&m.offsetHeight>0&&bate(m.getBoundingClientRect()),barra:[...document.querySelectorAll('.wn-bar .wn-g>*')].some(b=>bate(b.getBoundingClientRect()))}});
// contraste pelos pixels da tela: o fundo do tema e uma camada a parte (fundo-1.0.1.js), que a cor calculada nao mostra
const contraste=async p=>{const x=await p.evaluate(()=>{const e=[...document.querySelectorAll('h1,.gt')].pop(),r=e.getBoundingClientRect();return{x:Math.max(0,r.left),y:r.top,width:Math.min(120,r.width),height:r.height}}),u='data:image/png;base64,'+(await p.screenshot({clip:x})).toString('base64');
 return p.evaluate(async u=>{const i=new Image();i.src=u;await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const g=c.getContext('2d');g.drawImage(i,0,0);const d=g.getImageData(0,0,c.width,c.height).data,f=n=>{n/=255;return n<=.03928?n/12.92:((n+.055)/1.055)**2.4};let a=1,z=0;for(let k=0;k<d.length;k+=4){const l=.2126*f(d[k])+.7152*f(d[k+1])+.0722*f(d[k+2]);a=Math.min(a,l);z=Math.max(z,l)}return +((z+.05)/(a+.05)).toFixed(1)},u)};
for(const vt of so?['1.1.41']:['1.1.40','1.1.41'])for(const k in P)for(const tema of ['claro','escuro'])for(const w of [320,390,500,768,1400]){
 const {p,er}=await abre(vt,k,tema,w);await p.waitForTimeout(2600);const F=[],a=await med(p);a.ct=await contraste(p);let m={},d={};
 if(a.titulo)F.push('logo no titulo');if(a.ct<4.5)F.push('contraste '+a.ct);
 if(w<1150){await p.click('#wn-ham');await p.waitForTimeout(250);m=await med(p);if(!m.aberto)F.push('gaveta nao abriu');if(m.mapa)F.push('logo no botao do mapa');if(m.barra)F.push('logo nos botoes da barra');
  if((k=='equipe'||k=='galeria')&&w==500)await p.screenshot({path:`${__dirname}/${vt}-${k}-${tema}-menu.png`});
  await p.evaluate(()=>dispatchEvent(new Event('resize')));await p.waitForTimeout(150);if((await med(p)).mapa)F.push('resize: logo no mapa');
  if(tema=='claro')await p.click('#wn-ham');else await p.keyboard.press('Escape');await p.waitForTimeout(250);d=await med(p);
  if(d.aberto||!d.vis||d.logo[0]!=a.logo[0]||d.topo!=a.topo)F.push('nao voltou ao fechar');
  if(k=='galeria'&&w==500)await p.screenshot({path:`${__dirname}/${vt}-${k}-${tema}.png`})}
 if(w==1400){await p.setViewportSize({width:500,height:900});await p.waitForTimeout(300);if((await med(p)).titulo)F.push('estreitar: logo no titulo');await p.setViewportSize({width:1400,height:900});await p.waitForTimeout(300);if((await med(p)).topo!=a.topo)F.push('alargar: nao voltou')}
 if(er.length)F.push('erro '+er.join('|'));if(F.length&&vt=='1.1.41')ruim++;
 console.log(vt,k,tema,w,F.length?'FALHA '+F.join('; '):'ok','logo',a.logo.join('-'),'contraste',a.ct,'menu',m.logo?(m.vis?m.logo.join('-'):'some'):'-');await p.close()}
// Lacos: a faixa nasce depois dos dados (3 s e 20 s), e o pedido dos dados falha 1 e 2 vezes
for(const vt of so?['1.1.41']:['1.1.40','1.1.41'])for(const [nome,o,esp,quer,ped0] of [['faixa rapida',{},4000,true,1],['faixa 3 s',{atraso:3000},6000,true,1],['faixa 20 s',{atraso:20000},23500,true,1],['dados falham 1 vez',{falha:1},14000,true,2],['dados falham sempre',{falha:9},25000,false,2]]){
 const {p,er,ped}=await abre(vt,'karina','escuro',500,o);await p.waitForTimeout(esp);
 const x=await p.evaluate(()=>{const s=document.querySelector('#continue-a-aventura');return s&&{lacos:s.classList.contains('was-lacos'),cartoes:s.querySelectorAll('.dw-card').length,sobra:[...s.querySelectorAll('h3.was-ca-sub')].filter(h=>!(h.nextElementSibling&&h.nextElementSibling.matches('.dw-cards'))).length,semfoto:[...s.querySelectorAll('img')].filter(i=>!i.getAttribute('src')).length}});
 const ok=x&&x.lacos===quer&&x.cartoes>0&&!x.sobra&&!x.semfoto&&ped.cms===ped0&&!er.length;if(!ok&&vt=='1.1.41')ruim++;console.log(vt,'LACOS',nome,ok?'ok':'FALHA',JSON.stringify(x),'pedidos',ped.cms,er.join('|'));await p.close()}
await b.close();console.log('falhas na versao nova:',ruim)})();
