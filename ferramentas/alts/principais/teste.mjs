// Testa a proposta sem rede. Uso: MF=/pasta/com/node_modules node ferramentas/alts/principais/teste.mjs   (na pasta: npm i miniflare@4 jsdom)
// 1) dados de alts.json; 2) lista da home e páginas num Worker de verdade (Miniflare), com a API do Webflow de mentira; 3) script da home (jsdom), com a lista chegando a tempo e atrasada.
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { createRequire } from 'node:module'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url)), RAIZ = path.resolve(AQUI, '../../..'), req = createRequire(path.join(path.resolve(process.env.MF), 'x.js'));
const { Miniflare, Response: R } = req('miniflare'), { JSDOM } = req('jsdom');
let ruim = 0; const ve = (ok, n, x) => { if (!ok) ruim++; console.log(ok ? 'ok    ' : 'FALHOU', n, ok ? '' : x ?? ''); };
const LG = ['pt', 'en', 'es', 'fr'], D = JSON.parse(fs.readFileSync(AQUI + '/alts.json', 'utf8')), S = Object.keys(D);

// 1. dados
const at = fs.readFileSync(RAIZ + '/v1/home/destinos-atlas-1.0.39.js', 'utf8').split('\n').find(l => l.includes('var FOTOW=')), FOTOW = new Function(at + ';return FOTOW')();
ve(S.length === 273, '273 destinos', S.length);
ve(S.every(s => LG.every(l => (D[s][l] || '').length >= 30)), 'as 4 línguas em todos');
const longos = S.flatMap(s => LG.filter(l => D[s][l].length > (l === 'pt' ? 130 : 155)).map(l => s + ':' + l + ':' + D[s][l].length)); ve(!longos.length, 'tamanho', longos);
ve(!S.some(s => LG.some(l => /[—–"<>]/.test(D[s][l]) || /^(foto|photo|image|imagem|imagen) /i.test(D[s][l]))), 'sem travessão longo, aspas retas ou "foto de"');
ve(S.every(s => fs.existsSync(path.join(RAIZ, D[s].foto))), 'todas as fotos estão no repositório');
const outra = S.filter(s => !D[s].cms && !(FOTOW[s] && FOTOW[s][0].endsWith('/' + D[s].foto))); ve(!outra.length, 'a foto descrita é a da tabela FOTOW (rodar de novo se a foto de capa mudar)', outra);
ve(new Set(S.map(s => D[s].pt)).size === S.length, 'nenhum texto repetido');

// 2. Worker
const T = fs.mkdtempSync(path.join(os.tmpdir(), 'alts-')); execFileSync('node', [AQUI + '/aplicar.mjs', T]);
const img = 'https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/';
const itens = [
  { slug: 'venice', name: 'NOME' }, { slug: 'banff-national-park', name: 'NOME', 'foto-principal': { url: img + D['banff-national-park'].cms + '.jpeg', alt: null } },
  { slug: 'manu-national-park', name: 'NOME', 'foto-principal': { url: img + 'aaaaaaaaaaaaaaaaaaaaaaaa_foto-nova.jpeg', alt: null } }, { slug: 'petra', name: 'NOME', 'foto-principal': { url: img + 'a.jpeg', alt: 'Alt do CMS' } }, { slug: 'constructor', name: 'NOME' }];
const pag = `<html><head></head><body><img src="${img}${D['banff-national-park'].cms}.jpeg" alt=""><img src="${img}bbbbbbbbbbbbbbbbbbbbbbbb_${D['banff-national-park'].cms.split('_')[1]}_x.jpeg"><img src="${img}${D['banff-national-park'].cms}.jpeg" alt="Texto próprio"><img src="${img}z.jpeg" alt=""></body></html>`;
const fora = r => new URL(r.url).hostname === 'api.webflow.com' ? R.json({ items: itens.map(f => ({ fieldData: f })), pagination: { total: itens.length } }) : new R(pag, { headers: { 'content-type': 'text/html; charset=utf-8' } });
const le = (n, d) => ({ type: 'ESModule', path: n, contents: fs.readFileSync(path.join(d, n), 'utf8') }), W = RAIZ + '/worker';
const mods = [le('porteiro.js', T), le('alts-destinos.js', T), le('teaser-html.js', W), le('robots.js', W), le('alts.js', W)], base = { modulesRoot: '/', compatibilityDate: '2026-08-01', outboundService: fora };
let mf = new Miniflare({ ...base, bindings: { WEBFLOW_TOKEN: 'teste' }, modules: [le('index.js', T), ...mods] });
for (const l of LG) {
  const j = await (await mf.dispatchFetch('https://was-mapa-dados.exemplo.workers.dev/v1/cms/destinos-home-1.json?l=' + l)).json(), a = Object.fromEntries((j.itens || []).map(i => [i.s, i.alt]));
  ve(a.venice === D.venice[l] && a['banff-national-park'] === D['banff-national-park'][l] && a['manu-national-park'] === 'NOME' && a.petra === 'Alt do CMS' && a.constructor === 'NOME', 'lista da home ' + l, a);
}
await mf.dispose();
mf = new Miniflare({ ...base, modules: [{ type: 'ESModule', path: 'main.js', contents: "import { porteiro, ABERTURA } from './porteiro.js'; export default { fetch(q, e, c) { return porteiro(q, new URL(q.url), ABERTURA + 1, c); } }" }, ...mods] });
for (const l of LG) {
  const t = await (await mf.dispatchFetch('https://www.worldadventuresociety.org' + (l === 'pt' ? '' : '/' + l) + '/library')).text(), a = [...t.matchAll(/<img[^>]*>/g)].map(m => (m[0].match(/alt="([^"]*)"/) || [, ''])[1]), b = D['banff-national-park'][l];
  ve(a.length === 4 && a[0] === b && a[1] === b && a[2] === 'Texto próprio' && a[3] === '', 'página ' + l, a);
}
await mf.dispose();

// 3. Script da home
const js = fs.readFileSync(T + '/destinos-atlas-1.0.40.js', 'utf8');
const item = (s, n, src) => `<div class="dst-item"><a class="dst-link" data-slug="${s}" href="#"></a><img class="dst-foto${src ? '' : ' w-dyn-bind-empty'}" ${src ? 'src="' + src + '"' : ''} alt=""><div class="dst-txt"><div class="dst-nome">${n}</div><div class="dst-cont">Europa</div><div class="dst-cat">x</div><div class="dst-resumo">r</div></div></div>`;
for (const l of LG) for (const modo of ['a tempo', 'atrasada', 'sem lista']) {
  const dom = new JSDOM(`<body><div id="destinos-home"><div class="home-galeria-head"></div><div class="dsa-stage"></div><div class="dsa-index"><span class="dsa-index-count"></span><div class="dsa-tabs"></div><div class="w-dyn-list"><div class="dst-list">${item('banff-national-park', 'Banff', img + D['banff-national-park'].cms + '.jpeg')}${item('venice', 'Veneza')}</div></div></div></div></body>`, { url: 'https://x.org' + (l === 'pt' ? '/' : '/' + l), runScripts: 'outside-only', pretendToBeVisual: true });
  const w = dom.window; w.matchMedia = () => ({ matches: false, addEventListener() {}, addListener() {} }); w.IntersectionObserver = class { observe() {} disconnect() {} unobserve() {} };
  let solta; const lista = { itens: ['banff-national-park', 'venice', 'petra'].map(s => ({ s, n: 'N ' + s, c: 'Europa', cat: '', r: '', f: D[s].cms ? img + D[s].cms + '.jpeg' : '', alt: D[s][l] })) };
  w.fetch = () => modo === 'sem lista' ? Promise.reject(new Error('x')) : new Promise(r => { solta = () => r({ ok: true, json: async () => lista }); if (modo === 'a tempo') solta(); });
  if (modo === 'atrasada') { const st = w.setTimeout.bind(w); w.setTimeout = (f, ms) => st(f, ms === 2500 ? 0 : ms); }
  let erro = ''; try { w.eval(js); await new Promise(r => setTimeout(r, 60)); if (modo === 'atrasada') { solta(); await new Promise(r => setTimeout(r, 60)); } } catch (e) { erro = e.stack; }
  const a = Object.fromEntries([...w.document.querySelectorAll('.dst-item')].map(i => [i.querySelector('.dst-link').getAttribute('data-slug'), i.querySelector('.dst-foto').getAttribute('alt')]));
  const ok = modo === 'sem lista' ? a.venice === (l === 'pt' ? FOTOW.venice[1] : 'Veneza') : ['banff-national-park', 'venice', 'petra'].every(s => a[s] === D[s][l]);
  ve(ok && !erro, `script da home ${l}, lista ${modo}`, erro || a); w.close();
}
fs.rmSync(T, { recursive: true }); console.log(ruim ? ruim + ' FALHA(S)' : 'TUDO CERTO'); process.exit(ruim ? 1 : 0);
