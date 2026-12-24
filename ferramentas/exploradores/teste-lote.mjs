// Prova do worker-index.patch dos exploradores, sem rede: node ferramentas/exploradores/teste-lote.mjs
import { execFileSync } from 'node:child_process'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import assert from 'node:assert/strict'; import { pathToFileURL, fileURLToPath } from 'node:url';
const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..'), tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'was-expl-'));
for (const v of ['antes', 'depois']) { fs.cpSync(path.join(raiz, 'worker'), path.join(tmp, v, 'worker'), { recursive: true }); fs.writeFileSync(path.join(tmp, v, 'package.json'), '{"type":"module"}'); }
if (fs.readFileSync(path.join(raiz, 'worker/index.js'), 'utf8').includes('const alt1')) console.log('AVISO: o patch já está em worker/index.js; a comparação antes/depois não vale.');
else execFileSync('git', ['apply', path.join(raiz, 'ferramentas/exploradores/worker-index.patch')], { cwd: path.join(tmp, 'depois'), env: { ...process.env, GIT_CEILING_DIRECTORIES: tmp } });
const LOC = { pt: '64deae2f4b5dc28b318084c2' };
const lote = ['exploradores-lote1.json', 'exploradores-lote1-2.json'].flatMap(f => JSON.parse(fs.readFileSync(path.join(raiz, 'ferramentas/cms/fila', f))).itens).filter(i => i.cmsLocaleId === LOC.pt);
const velho = { id: 'v', fieldData: { slug: 'velho', name: 'Velho', corpo: "<img src='x' alt='outro'>", 'foto-principal': { url: 'https://cdn/v.jpg', alt: null } } }, sem = { id: 's', fieldData: { slug: 'sem', name: 'Sem', corpo: '' } };
let itens = [velho, sem];
globalThis.fetch = async () => new Response(JSON.stringify({ items: itens, pagination: { total: itens.length } }));
globalThis.caches = { default: { match: async () => undefined, put: async () => {} } };
const w = {}; for (const v of ['antes', 'depois']) w[v] = (await import(pathToFileURL(path.join(tmp, v, 'worker/index.js')))).default;
const pede = async v => { const r = await w[v].fetch(new Request('https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/exploradores-home-1.json?l=pt'), { WEBFLOW_TOKEN: 't', ASSETS: {} }, { waitUntil() {} }); assert.equal(r.status, 200); const j = await r.json(); delete j.gerado; return j; };
assert.deepEqual(await pede('depois'), await pede('antes')); console.log('ok: perfis antigos iguais; perfil sem foto nenhuma continua fora');
itens = [velho, ...lote]; const j = await pede('depois'); assert.equal(j.itens.length, lote.length + 1);
for (const x of j.itens.slice(1)) assert.ok(/leves-h\/.+-800\.webp$/.test(x.f) && x.alt && x.cr && x.k && x.d, x.s);
console.log('ok:', lote.length, 'perfis novos com foto do Worker, alt e crédito'); fs.writeFileSync('/tmp/home.json', JSON.stringify(j)); fs.rmSync(tmp, { recursive: true });
