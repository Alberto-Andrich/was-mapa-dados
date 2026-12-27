// Devolve, em JSON, a linha da volta como cada script a desenha (globo e linha do tempo depois da correção ao carregar; mini-mapas depois da curva).
const fs=require('fs'),V=__dirname+'/../../../v1/',S=p=>fs.readFileSync(V+p,'utf8'),J=p=>JSON.parse(S(p)),out={};
const pega=(s,n)=>{const l=s.split('\n').find(x=>x.startsWith('function '+n+'('));if(!l)throw n;return eval('('+l+')')};
const r=J('mapa-rotas-v4.json').rotas.find(r=>r.id=='payer-tegetthoff');out['mapa v112']=r.pts.slice(88);
const g=J('globo-tempo/globo-tempo-dados.json');pega(S('globo-tempo/globo-tempo-1.8.8.js'),'tegetthoff')(g);const t=g.itens.find(i=>i.id=='x-payer-tegetthoff');out['globo 1.8.8']=t.g[2];process.stderr.write(JSON.stringify(t.st)+'\n');
const d=J('linha-do-tempo/linha-do-tempo-detalhes.json').det;pega(S('linha-do-tempo/linha-do-tempo-1.10.4.js'),'tegDet')(d);out['linha 1.10.4']=d['x-payer-tegetthoff'].g[2];
for(const [f,ks] of [['mini-mapa-v148',['julius-payer','karl-weyprecht']],['mini-mapa-destinos-v92',['julius-payer','franz-josef-land']],['mini-mapa-aventureiros-v8',['julius-payer']]]){
  const s=S('mini/'+f+'.js'),i=s.indexOf('const CFG=')+10,C=eval('('+s.slice(i,s.indexOf('\n',i)).replace(/;\s*$/,'')+')'),a=s.indexOf('function suaveP('),b=s.indexOf('\nfunction suave(',a),e=s.indexOf('return o}',b)+9;
  const F=new Function(s.slice(a,e)+';return {suaveP,suaveG,suave}')();
  for(const k of ks){const c=C[k],l=c.lin.find(l=>/^(Retirada|A volta)/.test(l.n.pt));out[f+' '+k]=l.cru?(c.pol?F.suaveP(l.p,8):F.suave(l.p,8)):F.suaveG(l.p,l.al||(c.pts||[]).map(q=>[q[0],q[1]]))}}
console.log(JSON.stringify(out));
