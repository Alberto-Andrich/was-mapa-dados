// Ensaio sem rede do desvio da reportagem Huni Kuin. Não altera worker/porteiro.js: monta cópias numa pasta temporária.
// Uso, na raiz do repositório: node ferramentas/huni-kuin-fora/teste_porteiro.mjs
// Compara "sem" e "com" o desvio em todas as páginas do índice da busca, nas 4 línguas, e nos endereços antigos. Só a reportagem pode mudar.
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
import { createHash } from 'node:crypto'; import { spawnSync } from 'node:child_process';
const guia = fs.readFileSync('ferramentas/huni-kuin-fora/CORTAR.md', 'utf8');
// cada troca do guia: <!-- troca N --> seguido de dois blocos ```js (antes e depois)
const trocas = [...guia.matchAll(/<!-- troca \d+ -->[\s\S]*?```js\n([\s\S]*?)\n```[\s\S]*?```js\n([\s\S]*?)\n```/g)].map(m => [m[1], m[2]]);
if (trocas.length !== 4) throw new Error('esperava 4 trocas no CORTAR.md, achei ' + trocas.length);
const hoje = fs.readFileSync('worker/porteiro.js', 'utf8'), aplicado = /\bFORA\b/.test(hoje);
let sem = hoje, com = hoje;
for (const [a, b] of trocas) {
  const de = aplicado ? b : a; if (hoje.split(de).length !== 2) throw new Error('trecho não aparece exatamente 1 vez: ' + de.slice(0, 80));
  if (aplicado) sem = sem.replace(b, () => a); else com = com.replace(a, () => b);
}
const K = 'chave-de-ensaio', H = createHash('sha256').update(K).digest('hex'); // chave inventada só para o ensaio
const T = fs.mkdtempSync(path.join(os.tmpdir(), 'porteiro-'));
const monta = async (nome, s) => {
  const d = path.join(T, nome); fs.mkdirSync(path.join(d, 'worker'), { recursive: true }); fs.mkdirSync(path.join(d, 'ferramentas/teaser'), { recursive: true });
  fs.writeFileSync(path.join(d, 'package.json'), '{"type":"module"}');
  fs.writeFileSync(path.join(d, 'worker/porteiro.js'), s.replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`));
  for (const f of ['worker/teaser-html.js', 'worker/robots.js', 'ferramentas/teaser/porteiro_teste.mjs']) fs.copyFileSync(f, path.join(d, f));
  return { d, m: await import(pathToFileURL(path.join(d, 'worker/porteiro.js')).href) };
};
const A = await monta('sem', sem), B = await monta('com', com);
globalThis.fetch = async r => new Response('SITE ' + (r.url || r), { headers: { 'cache-control': 'public, max-age=99' } });
const W = 'https://www.worldadventuresociety.org', AB = A.m.ABERTURA; let passou = 0, ruim = 0;
const ok = (n, c) => { c ? passou++ : (ruim++, console.log('FALHOU', n)); };
const pede = async (M, p, t, o = {}) => { const r = new Request(W + p, { redirect: 'manual', ...o }); Object.defineProperty(r, 'cf', { value: { country: 'BR' } }); const x = await M.m.porteiro(r, new URL(W + p), t); return [x.status, x.headers.get('location'), x.headers.get('cache-control'), await x.text()].join('|'); };
const COOKIE = { headers: { cookie: 'was_porta=' + K } }, momentos = [['depois da abertura', AB, {}], ['link secreto', AB - 864e5, COOKIE], ['teaser', AB - 864e5, {}]];

// 1. a reportagem vai para a lista, na mesma língua
const alvo = [];
for (const lg of ['', '/en', '/es', '/fr']) for (const pasta of ['world', 'mundo-was']) for (const fim of ['', '/', '?utm_source=x']) alvo.push([lg + '/' + pasta + '/huni-kuin' + fim, lg + '/world/expeditions']);
for (const [p, para] of alvo) for (const [n, t, o] of momentos.slice(0, 2)) ok(n + ' ' + p, (await pede(B, p, t, o)) === `302|${para}|no-store|`);
for (const [p] of alvo) ok('teaser continua igual ' + p, (await pede(A, p, AB - 864e5)) === (await pede(B, p, AB - 864e5)));

// 2. nada mais muda
const paginas = JSON.parse(fs.readFileSync('v1/busca/indice.json', 'utf8')).itens.map(i => i.p).filter(p => p !== '/world/huni-kuin');
const extras = ['/robots.txt', '/sitemap.xml', '/wp-login.php', '/membership/plans', '/temas/mergulho', '/world', '/world/huni', '/world/huni-kuin-2', '/world/huni-kuin/x', '/world/x-huni-kuin', '/galerias/huni-kuin-rio-jordao', '/search?query=huni+kuin', '/de/world/huni-kuin'];
let n = 0;
for (const p of [...paginas, ...paginas.filter(p => p.startsWith('/world/')).map(p => p.replace('/world/', '/mundo-was/')), ...extras]) for (const lg of ['', '/en', '/es', '/fr']) for (const [m, t, o] of momentos) { const q = lg + p; n++; const a = await pede(A, q, t, o), b = await pede(B, q, t, o); if (a !== b) ok('mudou sem querer: ' + m + ' ' + q, false); }
ok('comparados ' + n, n > 20000); console.log('pedidos comparados, iguais nos dois:', n);

// 3. mapa do site
const u = x => `<url>\n<loc>${W}${x}</loc>\n</url>\n`, x = '<urlset>' + u('/world/inuit') + u('/world/huni-kuin') + u('/en/world/huni-kuin') + u('/indicacoes-de-literatura/una-isi-kayawa') + '</urlset>';
ok('mapa do site', B.m.limpaSitemap(x) === '<urlset>' + u('/world/inuit') + u('/indicacoes-de-literatura/una-isi-kayawa') + '</urlset>');

// 4. o ensaio que já existia
const r = spawnSync('node', ['ferramentas/teaser/porteiro_teste.mjs', K], { cwd: B.d, encoding: 'utf8' }); console.log('ensaio antigo:', (r.stdout + r.stderr).trim()); ok('ensaio antigo', /falhou 0\s*$/.test(r.stdout));
fs.rmSync(T, { recursive: true, force: true });
console.log('passou', passou, 'falhou', ruim); process.exit(ruim ? 1 : 0);
