// Roda as funções novas do globo 1.8.7 e da linha 1.10.3 nos dados de hoje e lista o que muda. Uso: node teste_scripts.js
const fs=require('fs'),V=__dirname+'/../../../v1/',J=p=>JSON.parse(fs.readFileSync(V+p,'utf8')),S=p=>fs.readFileSync(V+p,'utf8');
const pega=(s,n)=>{const l=s.split('\n').find(x=>x.startsWith('function '+n+'('));if(!l)throw n;return eval('('+l+')')};
const muda=(a,b)=>Object.keys(b).filter(k=>JSON.stringify(a[k])!==JSON.stringify(b[k]));
const g0=J('globo-tempo/globo-tempo-dados.json'),g=J('globo-tempo/globo-tempo-dados.json');pega(S('globo-tempo/globo-tempo-1.8.7.js'),'tegetthoff')(g);
g.itens.forEach((x,i)=>{const m=muda(g0.itens[i],x);if(m.length)console.log('globo',x.id,m.join(' '))});
const s=S('linha-do-tempo/linha-do-tempo-1.10.3.js'),d0=J('linha-do-tempo/linha-do-tempo-dados.json'),d=J('linha-do-tempo/linha-do-tempo-dados.json');pega(s,'tegItens')(d.itens);
d.itens.forEach((x,i)=>{const m=muda(d0.itens[i],x);if(m.length)console.log('linha',x.id,m.join(' '))});
const t0=J('linha-do-tempo/linha-do-tempo-detalhes.json').det,t=J('linha-do-tempo/linha-do-tempo-detalhes.json').det;pega(s,'tegDet')(t);
for(const k in t){const m=muda(t0[k],t[k]);if(m.length)console.log('linha, detalhes',k,m.join(' '))}
