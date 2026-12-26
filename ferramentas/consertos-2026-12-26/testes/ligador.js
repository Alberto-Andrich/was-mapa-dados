/* Compara os links do ligador 1.0.1 x 1.0.2 em corpos de guias. Uso: node ligador.js corpos.json dic.json
   corpos.json: {"slug|lingua": html}; dic.json: {lingua: [[nome, endereço]]}. */
const fs=require('fs'),path=require('path'),{chromium}=require(process.env.PW||'playwright');
const A=path.join(__dirname,'../../../v1/site/site-registrados-1.0.1.js'),B=path.join(__dirname,'../v1/site/site-registrados-1.0.2.js');
const bl=(f,n)=>{const s=fs.readFileSync(f,'utf8'),i=s.indexOf('/* ---- '+n),j=s.indexOf('/* ---- ',i+10);return s.slice(i,j<0?undefined:j)};
(async()=>{const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const pg=await br.newPage();
const erros=[];pg.on('console',m=>{if(m.type()=='error')erros.push(m.text())});pg.on('pageerror',e=>erros.push(String(e)));
await pg.route('**/*',r=>r.request().url()=='http://was.test/'?r.fulfill({contentType:'text/html',body:'<!doctype html><body></body>'}):r.abort());
await pg.goto('http://was.test/');
const C=JSON.parse(fs.readFileSync(process.argv[2])),D=JSON.parse(fs.readFileSync(process.argv[3]));
const cod={x1:bl(B,'xclinks1'),a:bl(A,'xclinks2'),b:bl(B,'xclinks2')},dif=[];let n=0,tot=0;
for(const k of Object.keys(C)){const [slug,l]=k.split('|');
 const r=await pg.evaluate(async([html,slug,l,cod,d])=>{const out=[];
  for(const v of ['a','b']){document.body.innerHTML='<main>'+html.replace(/ (src|srcset|data-orig)=/g,' data-x=').replace(/<script[\s\S]*?<\/script>/g,'')+'</main>';
   const loc={pathname:(l=='pt'?'':'/'+l)+(slug[0]=='@'?'/':'/destinations/'+slug)};
   new Function('location',cod.x1)(loc);window.xcL.D=()=>Promise.resolve(d.map(x=>x.slice()));
   new Function('location',cod[v])(loc);await new Promise(r=>setTimeout(r,0));await Promise.resolve();
   out.push([...document.querySelectorAll('a.xc-in')].map(a=>{const r=document.createRange(),p=a.closest('p,li,.dw-tl-t');r.setStart(p,0);r.setEndBefore(a);const b=r.toString();return a.textContent+' > '+a.getAttribute('href')+' | '+b.slice(-60)+'['+a.textContent+']'+p.textContent.slice(b.length+a.textContent.length).slice(0,40)}));}
  return out},[C[k],slug,l,cod,D[l]]);
 n++;tot+=r[0].length;const s=r[0].filter(x=>!r[1].includes(x)),e=r[1].filter(x=>!r[0].includes(x));
 if(s.length||e.length)dif.push([k,s,e]);}
console.log('corpos',n,'links antes',tot,'com diferença',dif.length,'erros',erros.length,erros.slice(0,3));
for(const [k,s,e] of dif){for(const x of s)console.log(k,'\n   SAI  ',x);for(const x of e)console.log(k,'\n   ENTRA',x)}
await br.close()})();
