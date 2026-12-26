// Que texto do quadro cada página do índice da busca recebe, 1.0.6 contra 1.0.5. Uso, na raiz: node ferramentas/consertos-2026-12-26-tarde2/testes/lista.mjs
import fs from 'fs';
const A = new URL('..', import.meta.url).pathname, le = f => fs.readFileSync(f, 'utf8');
const corta = s => s.slice(s.indexOf('var M=location'), s.indexOf('function esc(s)')).replace("if(/^\\/(contato", "if(/^\\/(contato").replace(/\)return;/g, ")return null;");
const f = c => new Function('location', 'window', corta(c) + ';return T.p');
const tm = le('v1/tema/tema-1.1.37.js'), i0 = tm.indexOf('var P=[['), P = [...tm.slice(i0, tm.indexOf(']];', i0)).matchAll(/\['(\/[^']+)','(\/[^']+)'\]/g)];
// a ponte do tema: o endereço que os scripts veem enquanto a página carrega
const ponte = (l, p) => { const m = P.find(x => p === x[1] || p.startsWith(x[1] + '/')); return m ? l + m[2] + p.slice(m[1].length) : l + p; };
const v5 = f(le('v1/melhorar/melhorar-1.0.5.js')), v6 = f(le(A + 'v1/melhorar/melhorar-1.0.6.js'));
const its = JSON.parse(le('v1/busca/indice.json')).itens.map(x => x.p), n = {}; let ruim = 0;
for (const l of ['', '/en', '/es', '/fr']) for (const p of its) {
  const velho = ponte(l, p), u = { pathname: velho }, w = velho === l + p ? {} : { __wasPonte: { novo: l + p, velho } }, a = v5(u, w), b = v6(u, w), g = a === b ? (a === null ? 'sem quadro' : 'igual') : 'mudou';
  if (g === 'mudou' && (!b || (l === '' && /traduz/.test(b)))) ruim++;
  const k = g + ' ' + (g === 'mudou' ? '/' + p.split('/')[1] + ' | ' + b.slice(0, 48) : ''); if (l === '' || g !== 'mudou') n[k] = (n[k] || 0) + 1;
}
console.log(n, 'ruins', ruim); process.exit(ruim ? 1 : 0);
