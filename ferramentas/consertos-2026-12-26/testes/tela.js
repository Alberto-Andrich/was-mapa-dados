/* Confere os outros consertos num Chrome local, sem internet. Uso: node tela.js [pasta das telas] */
const fs=require('fs'),path=require('path'),{chromium}=require(process.env.PW||'playwright');
const AQ=path.join(__dirname,'..'),R=path.join(AQ,'../..'),SAI=process.argv[2]||'/tmp/telas';fs.mkdirSync(SAI,{recursive:true});
const W='https://was-mapa-dados.albertoandrich.workers.dev/',LS=['pt','en','es','fr'],pre=l=>l=='pt'?'':'/'+l;
const nums=['Domínio','direitos reservados','Rudnick e '];let ruim=0;const ok=(c,t)=>{if(!c)ruim++;console.log(c?'ok  ':'RUIM',t)};
(async()=>{const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
let corpo='';const erros=[];
async function pagina(url,html,w,h){const pg=await br.newPage({viewport:{width:w||1280,height:h||900}});pg.on('pageerror',e=>erros.push(url+' '+e));
 await pg.route('**/*',r=>{const u=r.request().url();
  if(u.startsWith(W)){const p=decodeURIComponent(u.slice(W.length).split('?')[0]);for(const b of [AQ,R]){const f=path.join(b,p);if(fs.existsSync(f))return r.fulfill({path:f,headers:{'access-control-allow-origin':'*'}})}return r.fulfill({status:404,body:''})}
  if(u.startsWith('http://was.test/')&&r.request().resourceType()=='document')return r.fulfill({contentType:'text/html; charset=utf-8',body:html});return r.abort()});
 await pg.goto('http://was.test'+url);return pg}
const doc=(b,t)=>`<!doctype html><html data-tema="${t||'escuro'}"><meta charset=utf-8><meta name=viewport content="width=device-width"><body style="margin:0;background:${t=='claro'?'#f4efe4':'#080b0f'}">${b}`;
const s=p=>`<script src="${W}v1/${p}"></script>`;
/* 1. caixa do Manaslu e Saúde do viajante */
for(const l of LS)for(const t of ['escuro','claro'])for(const w of [390,1280]){
 const pg=await pagina(pre(l)+'/destinations/manaslu',doc('<section id=seguranca><div class=dw-wrap style="padding:20px"></div></section>'+s('destinos/servicos-destino-1.0.4.js'),t),w);
 await pg.waitForSelector('.sd-al');const r=await pg.evaluate(()=>[document.querySelector('.sd-al .sd-t').innerText,document.documentElement.scrollWidth>innerWidth]);
 ok(/5.106/.test(r[0])&&/5.135/.test(r[0])&&/5.160/.test(r[0])&&!r[1],`manaslu ${l} ${t} ${w}: ${w==390&&t=='claro'?r[0]:'igual'}`);
 if(l=='fr'||l=='pt')await pg.screenshot({path:`${SAI}/manaslu-${l}-${t}-${w}.png`,clip:{x:0,y:0,width:w,height:420}});await pg.close()}
for(const l of LS){const T=[];for(const v of ['1.0.3','1.0.4']){const pg=await pagina(pre(l)+'/destinations/cho-oyu',doc('<section id=seguranca><div class=dw-wrap></div></section>'+s('destinos/servicos-destino-'+v+'.js')));await pg.waitForSelector('.sd-al');T.push(await pg.innerText('.sd-cx'));await pg.close()}ok(T[0]===T[1],'cho-oyu '+l+' igual entre 1.0.3 e 1.0.4')}
for(const l of LS){const T=[];for(const v of ['1.0.7','1.0.8']){const pg=await pagina(pre(l)+'/travel-health?pais=np',doc('<div id=was-saude></div>'+s('saude/saude-'+v+'.js'),'claro'));await pg.waitForSelector('.sv-alt',{state:'attached'});T.push(await pg.evaluate(()=>{const li=[...document.querySelectorAll('.sv-alt li')].map(e=>e.textContent),c=document.querySelector('#was-saude').cloneNode(true);c.querySelectorAll('.sv-alt').forEach(e=>e.remove());return{li,resto:c.textContent.replace(/\s+/g,' ')}}));
  if(v=='1.0.8'&&l=='pt'){const e=await pg.$('.sv-alt');await e.scrollIntoViewIfNeeded();await pg.screenshot({path:SAI+'/saude-pt.png'})}await pg.close()}
 const [a,b]=T,semM=x=>x.li.filter(y=>!/^Manaslu/.test(y)).sort().join('|');
 ok(a.resto===b.resto&&a.li.length===b.li.length&&semM(a)===semM(b)&&/5.106/.test(b.li.find(y=>/^Manaslu/.test(y))),`saúde ${l}: só o Manaslu muda (posição na lista: ${a.li.findIndex(y=>/^Manaslu/.test(y))+1} para ${b.li.findIndex(y=>/^Manaslu/.test(y))+1} de ${a.li.length})`)}
/* 2. Petra */
for(const w of [500,1280,1920]){const pg=await pagina('/destinations/petra',doc(`<style>.ds-hero-img{display:block;width:100%;aspect-ratio:${w<768?1.512:2.46};object-fit:cover;object-position:50% 20%}</style><figure style="margin:0"><img class=ds-hero-img src="${W}v1/leves-h/El_Monasterio__Petra__Jordania__2011-09-30__DD_01-f0b811ab-1600.webp"></figure>`+s('capas/capa-foco-1.0.3.js')),w);
 await pg.waitForTimeout(300);ok(await pg.evaluate(()=>getComputedStyle(document.querySelector('.ds-hero-img')).objectPosition)=='50% 100%','petra '+w);await pg.screenshot({path:`${SAI}/petra-${w}.png`});await pg.close()}
{const pg=await pagina('/destinations/hunza-valley',doc('<img class=ds-hero-img style="object-position:50% 20%">'+s('capas/capa-foco-1.0.3.js')));ok(await pg.evaluate(()=>document.querySelector('img').style.objectPosition)=='50% 20%','outro guia não muda');await pg.close()}
/* 4. mosaico da home */
for(const l of LS){const pg=await pagina(pre(l)+'/',doc('<div id=faixa-galeria><div class=home-section-galeria><div class=home-galeria-head><a class=ge-todos href="#">'+['Ver todas as galerias →','See all galleries →','Ver todas las galerías →','Voir toutes les galeries →'][LS.indexOf(l)]+'</a></div><div class=home-galeria-masterdiv></div></div></div><a class=ge-todos href="#">Ver todos os exploradores</a>')); 
 const src=fs.readFileSync(path.join(AQ,'v1/site/wasmosaico-1.0.6.js'),'utf8');const r=await pg.evaluate(src=>{const out={c:new Set(),h:new Set()};const sec=document.querySelector('.home-section-galeria');for(let i=0;i<150;i++){sec.__wmh=0;document.querySelectorAll('.wmh-grid,.wmh-nota').forEach(e=>e.remove());(0,eval)(src);document.querySelectorAll('.wmh-t').forEach(a=>{out.c.add(a.title);out.c.add(a.querySelector('.wmh-c').textContent);out.h.add(a.getAttribute('href'))})}
  return{c:[...out.c],h:[...out.h],b:[...document.querySelectorAll('.ge-todos')].map(a=>a.getAttribute('href'))}},src);
 const pt=r.c.filter(x=>nums.some(n=>x.includes(n)));ok(l=='pt'?pt.length>0:pt.length==0,`mosaico ${l}: ${r.c.length} créditos, em português ${pt.length}; ex.: ${r.c.find(x=>/ublic domain|ominio p|omaine p|omínio p/.test(x))}`);
 ok(r.h.length==1&&r.b[0]==pre(l)+'/content/photo-galleries'&&r.b[1]=='#',`botão ${l}: ${r.b[0]}; o outro botão fica como estava`);await pg.close()}
console.log('erros de script:',erros.length,erros.slice(0,3),'| ruins:',ruim);await br.close()})();
