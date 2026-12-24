// Prova do worker-index.patch, sem rede: node ferramentas/livros/teste-worker-foto.mjs
// Aplica o patch numa cópia temporária e compara as respostas do Worker de hoje com as do Worker mudado.
import { execFileSync } from 'node:child_process'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import assert from 'node:assert/strict'; import { pathToFileURL, fileURLToPath } from 'node:url';
const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..'), tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'was-worker-'));
for (const v of ['antes', 'depois']) { fs.cpSync(path.join(raiz, 'worker'), path.join(tmp, v, 'worker'), { recursive: true }); fs.writeFileSync(path.join(tmp, v, 'package.json'), '{"type":"module"}'); }
if (!fs.readFileSync(path.join(raiz, 'worker/index.js'), 'utf8').includes('fotoWorker')) execFileSync('git', ['apply', path.join(raiz, 'ferramentas/livros/worker-index.patch')], { cwd: path.join(tmp, 'depois'), env: { ...process.env, GIT_CEILING_DIRECTORIES: tmp } });
else console.log('AVISO: o patch já está em worker/index.js; a comparação antes/depois não vale.');
assert.ok(fs.readFileSync(path.join(tmp, 'depois/worker/index.js'), 'utf8').includes('fotoWorker(f)'), 'patch aplicado');
const U = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/EbonAtoll-7c0fa3ca-1600.webp?f=4x3', MON = 'b8aa2b5a1c74195e8f365637c432619e';
const L = (slug, x) => ({ id: slug, fieldData: { slug, name: slug, estante: MON, 'autor-es': 'Fulano de Tal', publicar: true, 'ordem-na-estante': 1, ...x } });
const antigos = [L('com-capa', { 'tem-capa-do-livro': true, 'img-thumb-1x1-600x600': { url: 'https://cdn/x/capa.jpg' } }), L('com-foto', { 'foto-do-card-livre': { url: 'https://cdn/x/foto.jpg' } }),
  L('as-duas', { 'foto-do-card-livre': { url: 'https://cdn/x/f.jpg' }, 'img-thumb-1x1-600x600': { url: 'https://cdn/x/c.jpg' }, 'tem-capa-do-livro': true }), L('sem-nada', {}), L('campo-nulo', { 'foto-do-card-livre': null, 'foto-de-compartilhamento-worker': null })];
const novos = [L('novo', { 'foto-de-compartilhamento-worker': U }), L('foto-e-campo', { 'foto-do-card-livre': { url: 'https://cdn/x/f2.jpg' }, 'foto-de-compartilhamento-worker': U }), L('campo-ruim', { 'foto-de-compartilhamento-worker': 'javascript:alert(1)' })];
let livros = antigos;
const perfil = [{ id: 'p1', fieldData: { slug: 'fulano-de-tal', name: 'Fulano de Tal', corpo: 'montanha' } }];
globalThis.fetch = async u => { const it = String(u).includes('64deae254b5dc28b318043cb') ? livros : String(u).includes('64deae254b5dc28b3180428d') ? perfil : []; return new Response(JSON.stringify({ items: it, pagination: { total: it.length } })); };
globalThis.caches = { default: { match: async () => undefined, put: async () => {} } };
const antes = (await import(pathToFileURL(path.join(tmp, 'antes/worker/index.js')))).default, depois = (await import(pathToFileURL(path.join(tmp, 'depois/worker/index.js')))).default;
const pede = async (w, rota) => { const r = await w.fetch(new Request('https://was-mapa-dados.albertoandrich.workers.dev' + rota), { WEBFLOW_TOKEN: 'teste', ASSETS: {} }, { waitUntil() {} }); const j = await r.json(); assert.equal(r.status, 200, rota); delete j.gerado; return j; };
const rotas = ['pt', 'en', 'es', 'fr'].flatMap(l => ['/v1/cms/livros-bib-1.json?l=' + l, '/v1/cms/livros-home-1.json?l=' + l, '/v1/cms/livros-perfil-1.json?s=fulano-de-tal&l=' + l]);
for (const r of rotas) assert.deepEqual(await pede(depois, r), await pede(antes, r), r);
console.log('ok: livros antigos iguais nas', rotas.length, 'rotas');
livros = [...antigos, ...novos];
const f = Object.fromEntries((await pede(depois, '/v1/cms/livros-bib-1.json?l=pt')).itens.map(x => [x.s, x.f]));
assert.equal(f['novo'], U.replace('-1600', '-800')); assert.equal(f['foto-e-campo'], 'https://cdn/x/f2.jpg'); assert.equal(f['campo-ruim'], ''); assert.equal(f['com-capa'], 'https://cdn/x/capa.jpg'); assert.equal(f['sem-nada'], '');
assert.ok((await pede(depois, '/v1/cms/livros-perfil-1.json?s=fulano-de-tal&l=pt')).autor.find(x => x.s === 'novo').f.endsWith('-800.webp?f=4x3'));
assert.ok(!(await pede(depois, '/v1/cms/livros-home-1.json?l=pt')).itens.some(x => x.s === 'novo'), 'home só mostra livro com capa');
console.log('ok: livro novo com a foto do Worker; imagem do CMS continua na frente; home sem mudança'); fs.rmSync(tmp, { recursive: true });
