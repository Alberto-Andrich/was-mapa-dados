// Compara a lista de fichas "só com o nome" com o índice da busca do site. Só lê, não muda nada. Uso, na raiz do repo: node ferramentas/seo-2026-12-26/porteiro/fichas.mjs [porteiro.js]
// O índice relê cada página em até 7 dias; "tem texto" aqui quer dizer: descrição, ou um parágrafo de 60 letras ou mais, em pelo menos uma língua.
import fs from 'node:fs';
const F = process.argv[2] || 'ferramentas/seo-2026-12-26/porteiro/porteiro.js', m = fs.readFileSync(F, 'utf8').match(/const SO_NOME = new Set\('([a-z0-9 -]*)'/);
if (!m) { console.error('PAREI: não achei a lista SO_NOME em ' + F); process.exit(1); }
const lista = new Set(m[1].split(' ').filter(Boolean)), ind = JSON.parse(fs.readFileSync('v1/busca/indice.json')), eq = new Map(ind.itens.filter(x => x.p.startsWith('/staff/')).map(x => [x.p.slice(7), Object.values(x.l).some(v => v && v[1])]));
const diz = (t, a) => console.log(t + ': ' + a.length + (a.length ? ' -> ' + a.join(' ') : ''));
console.log('índice de ' + ind.gerado + ' | fichas ' + eq.size + ' | na lista ' + lista.size);
diz('ganharam texto, podem SAIR da lista (conferir a página antes)', [...lista].filter(x => eq.get(x) === true));
diz('sem texto e FORA da lista', [...eq].filter(([x, t]) => !t && !lista.has(x)).map(x => x[0]));
diz('na lista, mas a página não está no índice', [...lista].filter(x => !eq.has(x)));
