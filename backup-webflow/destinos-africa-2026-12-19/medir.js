globalThis.medir=()=>{const L=c=>{const m=c.match(/[\d.]+/g);if(!m)return null;const[r,g,b,a]=m.map(Number);return{r,g,b,a:a===undefined?1:a}};
const lum=({r,g,b})=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
const bg=el=>{let cols=[];for(let e=el;e;e=e.parentElement){const c=L(getComputedStyle(e).backgroundColor);if(c&&c.a>0){cols.push(c);if(c.a>=1)break}}let o={r:255,g:255,b:255};for(const c of cols.reverse()){o={r:c.r*c.a+o.r*(1-c.a),g:c.g*c.a+o.g*(1-c.a),b:c.b*c.a+o.b*(1-c.a)}}return o};
const root=document.getElementById('inicio').parentElement;const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);const bad={};let n=0;
while(w.nextNode()){const t=w.currentNode;if(!t.textContent.trim())continue;const el=t.parentElement;if(el.closest('script,style'))continue;const cs=getComputedStyle(el);if(cs.display==='none'||cs.visibility==='hidden')continue;n++;
const f=L(cs.color),b=bg(el);const l1=lum(f),l2=lum(b);const r=(Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05);const big=parseFloat(cs.fontSize)>=24||(parseFloat(cs.fontSize)>=18.6&&+cs.fontWeight>=700);
if(r<(big?3:4.5)){const k=t.textContent.trim().slice(0,18)+' '+r.toFixed(2);bad[k]=1}}
return {tema:document.documentElement.getAttribute('data-tema'),n,bad:Object.keys(bad).slice(0,12),h1:document.querySelector('h1')?.textContent.slice(0,40),capa:(()=>{const i=document.querySelector('.ds-hero-img');return i?i.naturalWidth+'x'+i.naturalHeight:null})(),secoes:root.querySelectorAll('h2').length}};
