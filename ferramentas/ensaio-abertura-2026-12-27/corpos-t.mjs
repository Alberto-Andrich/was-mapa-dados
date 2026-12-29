import {Response as RR} from 'miniflare';globalThis.__R=RR;import {Miniflare} from 'miniflare';import fs from 'fs';import path from 'path';
const R='/home/claude/was-mapa-dados/';
const src=fs.readFileSync(R+'worker/corpos.js','utf8');
const mf=new Miniflare({modules:[{type:'ESModule',path:'i.js',contents:`import {comCorpo} from './corpos.js';
export default {async fetch(q){const u=new URL(q.url);const env={ASSETS:{fetch:r=>fetch('http://assets.local'+new URL(r.url).pathname)}};
return comCorpo(new Response('<html><body><header class="pg-avex-section"><h1>x</h1></header><p>fim</p></body></html>',{headers:{'content-type':'text/html'}}),u,env)}}`},{type:'ESModule',path:'corpos.js',contents:src}],compatibilityDate:'2025-01-01',
outboundService(q){const p=R+new URL(q.url).pathname.slice(1);return new globalThis.__R(fs.existsSync(p)?fs.readFileSync(p):'',{status:fs.existsSync(p)?200:404})}});
for(const p of ['/content/drawings-and-illustrations','/en/content/drawings-and-illustrations','/es/content/drawings-and-illustrations/','/fr/content/drawings-and-illustrations','/content/maps','/en/content/library','/world/where-is-the-end-of-the-world','/world/zermatt','/encounters','/en/duel-of-ideas','/content/toString','/','/useful-links','/fr/useful-links','/useful-links/x','/content/film-library','/es/content/film-library']){
 const t=await (await mf.dispatchFetch('http://x.org'+p)).text();console.log(p,t.length,(t.match(/id="was-[a-z-]+"/g)||[]).slice(0,2).join(),t.indexOf('</header>')<t.indexOf('id="was-'))}
await mf.dispose();
