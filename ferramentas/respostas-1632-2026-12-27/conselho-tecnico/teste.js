// Monta páginas de mentira com os dois blocos novos (textos reais da cópia de 26/12) e confere o script. Uso: NODE_PATH=<pasta com jsdom> node teste.js
const {JSDOM}=require('jsdom'),fs=require('fs'),p=require('path');const R=p.join(__dirname,'../../..');
const js=fs.readFileSync(p.join(__dirname,'v1/site/conselho-tecnico-1.0.0.js'),'utf8');const J=JSON.parse(fs.readFileSync(R+'/backup-webflow/institucionais-2026-12-26/quem-somos.json','utf8'));
const TT={pt:'Conselho Técnico',en:'Technical Council',es:'Consejo Técnico',fr:'Conseil technique'};let falhas=0;const ok=(c,m)=>{if(!c){falhas++;console.log('FALHA',m)}};
for(const pg of J){const l=pg.label,pt=J[0].result.nodes,tr=Object.fromEntries(pg.result.nodes.filter(n=>n.text).map(n=>[n.id,n.text.html]));
 const h=(pre,a,b)=>pt.filter(n=>n.text&&n.id.startsWith(pre)&&(a===undefined||(n.id.slice(-6)>=a&&n.id.slice(-6)<=b))).map(n=>tr[n.id]||n.text.html);
 const bloco=(pre,tag)=>{let o='',ab=false;for(const x of h(pre)){if(/dw-h2/.test(x)){o+=x+'<div class="grade">'}else if(tag.test(x)){o+=(ab?'</div>':'')+'<div class="cartao">'+x;ab=true}else o+=x}return o+'</div></div>'};
 for(const esconde of [0,1]){
 const nav=h('9b6956cc').join('');
 const html=`<html><body>${nav}<div style="${esconde?'display:none':''}"><section id="conselho" class="dw-section">${bloco('fc5a52d9',/eq-place/)}</section><section id="brasil"><h2 class="dw-h2">x</h2></section></div><div style="${esconde?'':'display:none'}"><section class="dw-section">${bloco('4cc606f1',/eq-item-t/)}</section></div></body></html>`;
 const w=new JSDOM(html,{runScripts:'outside-only',url:'https://x.org'+(l==='pt'?'':'/'+l)+'/about/quem-somos'}).window;const antes=w.document.querySelectorAll('.eq-names').length;w.eval(js);w.document.dispatchEvent(new w.Event('DOMContentLoaded'));w.eval(js);
 const d=w.document,ct=d.querySelectorAll('.was-ct');ok(ct.length===2,l+' blocos '+ct.length);ct.forEach(c=>{ok(c.querySelectorAll('.cartao').length===30,l+' cartões '+c.querySelectorAll('.cartao').length);ok(c.querySelectorAll('.eq-names').length===30&&!c.querySelector('.eq-role'),l+' nomes');ok(c.querySelector('h2').textContent===TT[l],l+' título');ok(/Marcos Palhares/.test(c.querySelector('.cartao').textContent),l+' Marcos');ok(!/Oliani|Kausch|Fercondini|Vandeira|Honor|honor/.test(c.textContent),l+' quem saiu')});
 ok(d.querySelectorAll('.eq-names').length===antes+60,l+' o resto mudou');ok(d.querySelectorAll('#conselho-tecnico').length===1&&d.getElementById('conselho-tecnico')===ct[esconde],l+' id no bloco visível');
 ok(d.querySelectorAll('.dw-nav-a[href="#conselho-tecnico"]').length===1,l+' atalho');ok(new RegExp(TT[l],'i').test(d.querySelector('.dw-lead').textContent),l+' abertura: '+d.querySelector('.dw-lead').textContent);}}
console.log(falhas?falhas+' falhas':'TUDO CERTO: 4 línguas, 2 blocos');process.exit(falhas?1:0);
