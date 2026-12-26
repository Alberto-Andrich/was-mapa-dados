// Roda a funcao corrige() real de cada script sobre os dados reais e confere as 24 trocas.
const fs=require('fs'),R='/home/claude/was-mapa-dados/v1/',J=f=>JSON.parse(fs.readFileSync(R+f));
const fn=(f,n)=>{const s=fs.readFileSync(R+f,'utf8'),i=s.indexOf('function corrige('),e=s.indexOf('\nfunction ',i+5);return new Function(s.slice(i,e)+';return corrige')()};
const d=J('linha-do-tempo/linha-do-tempo-detalhes.json').det,fr=J('linha-do-tempo/linha-do-tempo-fr.json').t;d['x-rotapolar'].x[3]=fr['80c918ae'];
const a=JSON.stringify(d);fn('linha-do-tempo/linha-do-tempo-1.10.1.js')(d);const g=J('globo-tempo/globo-tempo-dados.json'),ga=JSON.parse(JSON.stringify(g));fn('globo-tempo/globo-tempo-1.8.6.js')(g);
let n=0,m=0;const A=JSON.parse(a);for(const k in d)for(const f of ['x','lx'])(d[k][f]||[]).forEach((t,i)=>{if(t!==A[k][f][i])n++});g.itens.forEach((x,i)=>(x.x||[]).forEach((t,j)=>{if(t!==ga.itens[i].x[j]){m++;console.log(t)}}));
console.log('linha do tempo',n,'de 20; globo',m,'de 4');for(const i of [0,1,2,3])console.log(d['x-pandiani-atlantico'].lx[i].split('\n').pop());
