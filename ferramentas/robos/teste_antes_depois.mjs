// Compara dois porteiros (antes e depois) sem rede. Uso: node ferramentas/robos/teste_antes_depois.mjs <porteiro-antes.js> <regex dos endereços que PODEM mudar>
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { pathToFileURL } from 'node:url'; import { createHash } from 'node:crypto';
const [antes, re] = [process.argv[2], new RegExp(process.argv[3])], K = 'ensaio', H = createHash('sha256').update(K).digest('hex'), T = fs.mkdtempSync(path.join(os.tmpdir(), 'pt-'));
const monta = async (n, f) => { const d = path.join(T, n, 'worker'); fs.mkdirSync(d, { recursive: true }); fs.writeFileSync(path.join(T, n, 'package.json'), '{"type":"module"}');
  fs.writeFileSync(d + '/porteiro.js', fs.readFileSync(f, 'utf8').replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`)); for (const x of ['teaser-html.js', 'robots.js', 'alts.js', 'alts-destinos.js']) fs.copyFileSync('worker/' + x, d + '/' + x);
  return import(pathToFileURL(d + '/porteiro.js').href); };
const A = await monta('a', antes), B = await monta('b', 'worker/porteiro.js'), W = 'https://www.worldadventuresociety.org';
globalThis.fetch = async r => new Response('SITE ' + (r.url || r), { headers: { 'cache-control': 'public, max-age=99' } });
const pede = async (M, p, t, o) => { const r = new Request(W + p, { redirect: 'manual', ...o }); Object.defineProperty(r, 'cf', { value: { country: 'BR' } }); const x = await M.porteiro(r, new URL(W + p), t); return JSON.stringify([x.status, x.headers.get('location'), x.headers.get('cache-control'), createHash('sha1').update(await x.text()).digest('hex')]); };
const ps = [...new Set(JSON.stringify(JSON.parse(fs.readFileSync('v1/busca/indice.json'))).match(/"\/[a-z0-9\/-]*"/g).map(x => x.slice(1, -1)))]; let ig = 0, mu = [], ruim = 0;
for (const p0 of ps) for (const l of ['', '/en', '/es', '/fr']) { const p = l + p0; for (const [n, t, o] of [['aberto', A.ABERTURA, {}], ['link', A.ABERTURA - 864e5, { headers: { cookie: 'was_porta=' + K } }], ['teaser', A.ABERTURA - 864e5, {}]]) {
  const [a, b] = [await pede(A, p, t, o), await pede(B, p, t, o)]; if (a === b) { ig++; if (re.test(p) && n !== 'teaser') { ruim++; console.log('devia mudar', n, p); } } else if (re.test(p) && n !== 'teaser') mu.push(n + ' ' + p + ' ' + b.slice(0, 40)); else { ruim++; console.log('mudou sem dever', n, p); } } }
console.log('iguais', ig, 'mudaram', mu.length, 'erros', ruim, mu.slice(0, 3)); process.exit(ruim ? 1 : 0);
