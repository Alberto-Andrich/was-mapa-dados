// Testa o conserto do JSON-LD num Worker de verdade (workerd, via miniflare), sem rede: porteiro de hoje contra o proposto.
// Uso, na raiz do repo: MF=/tmp/mf node ferramentas/seo-ld-2026-12-26/testes/ld_teste.mjs [porteiro-novo.js] [porteiro-antes.js]
// Molde: HTML real guardado em backup-webflow/oficial-antigo-2026-12-22. Título e descrição: v1/busca/indice.json. JSON-LD: ld-de-hoje.json (levantamento de 26/12/2026).
import fs from 'node:fs'; import path from 'node:path'; import { gunzipSync } from 'node:zlib'; import { createHash } from 'node:crypto'; import { createRequire } from 'node:module';
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js'))('miniflare');
const D = 'ferramentas/seo-ld-2026-12-26/', NOVO = process.argv[2] || D + 'porteiro.js', ANTES = process.argv[3] || 'worker/porteiro.js', W = 'https://www.worldadventuresociety.org';
const H = createHash('sha256').update('ensaio').digest('hex'), LG = ['pt', 'en', 'es', 'fr'], esc = s => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/'/g, '&#x27;').replace(/</g, '&lt;');
const LDS = JSON.parse(fs.readFileSync(D + 'testes/ld-de-hoje.json', 'utf8')), INDICE = new Map(JSON.parse(fs.readFileSync('v1/busca/indice.json', 'utf8')).itens.map(i => [i.p, i]));
const MOLDE = gunzipSync(fs.readFileSync('backup-webflow/oficial-antigo-2026-12-22/mundo-was_exploradores-e-aventureiros.gz')).toString();
const html = (t, d, lds, antes = '') => MOLDE.replace('<title>Exploradores e Aventureiros</title>', () => antes + (t === null ? '' : `<title>${esc(t)}</title>`) + (d === null ? '' : `<meta content="${esc(d)}" name="description"/>`)).replace('</head>', () => lds.map(x => `<script type="application/ld+json">${x}</script>`).join('') + '</head>');
const site = new Map(), poe = (p, h) => site.set(p, { h });
for (const [p, ld] of Object.entries(LDS)) if (ld) for (const l of LG) { const [t, d] = INDICE.get(p).l[l]; poe((l === 'pt' ? '' : '/' + l) + p, html(t, d, [JSON.stringify(ld)])); }
// todas as páginas do índice que não são fixas, nas 4 línguas, com um JSON-LD cheio de endereço antigo: nenhuma pode mudar
const VELHO = JSON.stringify(LDS['/world/aeropostale']), FIXA = /^\/(?:(?:world|about|content)\/[a-z0-9-]+|radar)$/, cms = [];
for (const p of INDICE.keys()) if (!FIXA.test(p)) for (const l of LG) { const q = l === 'pt' ? p : '/' + l + (p === '/' ? '' : p); cms.push(q); poe(q, `<html><head><title>T</title><meta name="description" content="D"></head><body><script type="application/ld+json">${VELHO}</script></body></html>`); }
// casos difíceis
const BATS = JSON.stringify(LDS['/world/bats']), RUINS = { quebrado: '{"@type":"Article","inLanguage":"pt-BR","url":"https://worldadventuresociety.org/mundo-was/rota-polar",}', vazio: '', texto: '"oi"', nulo: 'null', numero: '7', lista: '[1,null]', grafo: '{"@graph":[null,3,{"@type":"BreadcrumbList","itemListElement":[null]}]}' };
for (const [n, x] of Object.entries(RUINS)) poe('/en/world/ruim-' + n, html('Title', 'Desc', [x]));
poe('/en/world/tarde', html(null, null, [], '').replace('<meta charset="utf-8"/>', `<meta charset="utf-8"/><script type="application/ld+json">${BATS}</script><title>Late</title>`));
poe('/en/world/sem-descricao', html('Only title', null, [BATS]));
poe('/en/world/dois', html('A & B "c" d\'e <f> | World Adventure Society', 'x </script> y', ['{"@type":"Organization","name":"World Adventure Society","url":"https://worldadventuresociety.org"}', BATS, RUINS.quebrado]));
const CERTO = JSON.stringify({ '@context': 'https://schema.org', '@type': 'Article', headline: 'My own headline', description: 'My own', keywords: 'a, b', inLanguage: 'en', mainEntityOfPage: W + '/en/world/polar-route', mentions: [{ '@type': 'Person', name: 'Roald Amundsen', url: W + '/explorers/roald-amundsen' }] });
poe('/en/world/polar-route', html('Another title', 'Another', [CERTO])); poe('/world/solto', html('T', 'D', ['{"url":"https://worldadventuresociety.org/mundo-was/pagina-que-nao-existe","image":"https://was-mirror.webflow.io.outro.com/mundo-was/rota-polar","b":"https://worldadventuresociety.org.br/mundo-was/rota-polar"}']));
poe('/fr/world/pedacos', html('Titre', 'Résumé', [BATS])); poe('/en/world/devagar', html('Title', 'Desc', [BATS]));
// Dentro do Worker: /devagar chega em duas metades com 1,5 s entre elas, /pedacos de 7 em 7 bytes; para /devagar a resposta é o tempo do 1º pedaço e do fim
const INDEX = `import { porteiro, ABERTURA } from './porteiro.js'; const rede = globalThis.fetch;
globalThis.fetch = async q => { const u = q.url || String(q), r = await rede(q), lento = u.includes('/devagar'); if (!lento && !u.includes('/pedacos')) return r;
  const b = new Uint8Array(await r.arrayBuffer()), passo = lento ? Math.ceil(b.length / 2) : 7; let i = 0;
  return new Response(new ReadableStream({ async pull(c) { if (lento && i) await new Promise(f => setTimeout(f, 1500)); if (i >= b.length) return c.close(); c.enqueue(b.slice(i, i + passo)); i += passo; } }), { headers: r.headers }); };
export default { async fetch(q, e, c) { const u = new URL(q.url), r = await porteiro(q, u, ABERTURA + (q.headers.get('x-t') === 'depois' ? 1 : -864e5), c); if (!u.pathname.includes('/devagar')) return r;
  const t = Date.now(), le = r.body.getReader(); await le.read(); const um = Date.now() - t; while (!(await le.read()).done); return Response.json([um, Date.now() - t]); } }`;
const worker = F => new Miniflare({ modules: [
  { type: 'ESModule', path: 'index.js', contents: INDEX },
  { type: 'ESModule', path: 'porteiro.js', contents: fs.readFileSync(F, 'utf8').replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`) },
  ...['teaser-html.js', 'robots.js', 'alts.js', 'alts-destinos.js'].map(x => ({ type: 'ESModule', path: x, contents: fs.readFileSync('worker/' + x, 'utf8') }))],
  compatibilityDate: '2026-08-01', outboundService: q => { const s = site.get(new URL(q.url).pathname); return s ? new R(s.h, { headers: { 'content-type': 'text/html; charset=utf-8' } }) : new R('404', { status: 404 }); } });
const A = worker(ANTES), B = worker(NOVO); let bom = 0, ruim = 0; const ok = (n, c, x = '') => { c ? bom++ : (ruim++, ruim < 40 && console.log('FALHOU', n, String(x).slice(0, 300))); };
const pede = async (M, p, modo = 'depois') => { const r = await M.dispatchFetch(W + p, { redirect: 'manual', headers: modo === 'depois' ? { 'x-t': 'depois' } : modo === 'link' ? { cookie: 'was_porta=ensaio' } : {} }); return { s: r.status, l: r.headers.get('location'), t: await r.text() }; };
const LD = /<script type="application\/ld\+json">([\s\S]*?)<\/script>/g, blocos = t => [...t.matchAll(LD)].map(m => m[1]), semLd = t => t.replace(LD, '<ld>');
const strings = (x, k = '', f = []) => { if (typeof x === 'string') f.push([k, x]); else if (x && typeof x === 'object') for (const [c, y] of Object.entries(x)) strings(y, Array.isArray(x) ? k : c, f); return f; };
const iguais = new Map(), amostra = {};
try {
  // 0) a tabela de endereços contra as regras 301 do Webflow e o índice
  const regras = fs.readFileSync('backup-webflow/slugs-ingles-2026-12-20/redirects-2026-12-21-leva5.csv', 'utf8').trim().split(/\r?\n/).slice(1).map(l => l.split(','));
  const segue = p => { for (let n = 0; n < 9; n++) { const r = regras.find(([a]) => new RegExp('^' + a + '$').test(p)); if (!r) break; const q = p.replace(new RegExp('^' + r[0] + '$'), r[1].replace(/%(\d)/g, '$$$1')); if (q === p) break; p = q; } return p; };
  const parques = JSON.parse(fs.readFileSync('backup-webflow/paginas-parques-antigas-2026-12-15/de-para.json', 'utf8')), fonte = fs.readFileSync(NOVO, 'utf8').match(/const LD_ENDERECOS[\s\S]*?(?=\/\/ nomes soltos)/)[0], tabela = new Function(fonte + 'return LD_ENDERECOS')();
  for (const [de, para] of tabela) { const s = de.split('/').pop(); ok('tabela ' + de, INDICE.has(para) && LG.every(l => INDICE.get(para).l[l]) && para === (s in parques ? '/destinations/' + parques[s] : s === 'igor-belly' ? '/aventureiros-e-exploradores/igor-bely' : segue(de)), para + ' ' + segue(de)); }
  // 1) as páginas fixas com JSON-LD, nas 4 línguas
  for (const [p, orig] of Object.entries(LDS)) if (orig) for (const l of LG) for (const modo of ['depois', 'link']) {
    const q = (l === 'pt' ? '' : '/' + l) + p, a = await pede(A, q, modo), b = await pede(B, q, modo), n = modo + ' ' + q; let o; ok(n + ' resto da página igual', a.s === 200 && b.s === 200 && semLd(a.t) === semLd(b.t));
    try { o = JSON.parse(blocos(b.t)[0]); } catch (e) { ok(n + ' JSON válido', false, e); continue; }
    if (modo === 'depois') amostra[q] = o; const f = strings(o), eu = (o['@graph'] || [o]).find(x => x.inLanguage), [t, d] = INDICE.get(p).l[l];
    for (const [k, u] of f) { if (/webflow\.io/.test(u)) ok(n + ' sem endereço do espelho', false, u); if (!/^https?:\/\/(www\.)?worldadventuresociety\.org/.test(u)) continue; ok(n + ' www', u.startsWith(W), u);
      const c = u.slice(W.length).replace(/#.*/, ''), base = c.replace(/^\/(en|es|fr)(?=\/|$)/, '').replace(/\/$/, '') || '/'; ok(n + ' endereço existe', INDICE.has(base), u); if (base !== '/' || k === 'item') ok(n + ' endereço na língua', l === 'pt' ? !/^\/(en|es|fr)(\/|$)/.test(c) : c.startsWith('/' + l), u); }
    ok(n + ' sem 301 mil', !/\b301[.,\s]?(mil|000)/.test(JSON.stringify(o)), JSON.stringify(o).match(/.{20}\b301.{9}/));
    for (const g of o['@graph'] || []) if (g['@type'] === 'BreadcrumbList') { ok(n + ' trilha numerada', g.itemListElement.length >= 2 && g.itemListElement.every((x, i) => x.position === i + 1 && x.name && x.item)); ok(n + ' trilha acaba na página', g.itemListElement.at(-1).item === W + q, g.itemListElement.at(-1).item); }
    if (l === 'pt') { ok(n + ' texto português não muda', JSON.stringify(strings(o).filter(([k, x]) => k !== '@type' && !/^http/.test(x) && x !== 'Mundo WAS')) === JSON.stringify(strings(orig).filter(([k, x]) => k !== '@type' && !/^http/.test(x) && x !== 'Mundo WAS')).replace('301 mil', '302 mil')); continue; }
    ok(n + ' língua', eu.inLanguage === l); ok(n + ' título', (eu.headline || eu.name) === t.replace(/ \| (WAS )?World Adventure Society$/, ''), eu.headline || eu.name); if (eu.description) ok(n + ' descrição', eu.description === d.replace(/301(?=.000| mil)/, '302'), eu.description);
    const velhas = new Set(strings(orig).map(x => x[1])); for (const [k, x] of f) if (velhas.has(x) && !/^http|^#|^\d|^PT/.test(x) && !/^@/.test(k)) iguais.set(x, (iguais.get(x) || new Set()).add(l));
  }
  // 2) páginas do CMS e as outras: idênticas ao porteiro de hoje
  for (const q of cms) { const [a, b] = [await pede(A, q), await pede(B, q)]; ok('não muda ' + q, a.s === b.s && a.l === b.l && a.t === b.t); }
  for (const p of Object.keys(LDS)) if (!LDS[p]) { poe(p, html('T', 'D', [])); const [a, b] = [await pede(A, p), await pede(B, p)]; ok('sem JSON-LD, não muda ' + p, a.t === b.t); }
  // 3) casos difíceis
  for (const [n, x] of Object.entries(RUINS)) { const [a, b] = [await pede(A, '/en/world/ruim-' + n), await pede(B, '/en/world/ruim-' + n)]; ok('passa intacto: ' + n, a.t === b.t && (n === 'vazio' || blocos(b.t)[0] === x), blocos(b.t)[0]); }
  let b = blocos((await pede(B, '/en/world/tarde')).t)[0]; ok('JSON-LD antes do título: fica como está', b === BATS, b);
  b = JSON.parse(blocos((await pede(B, '/en/world/sem-descricao')).t)[0]); ok('sem descrição na página: sai a portuguesa', b.headline === 'Only title' && !('description' in b) && b.inLanguage === 'en');
  let t = (await pede(B, '/en/world/dois')).t, v = blocos(t); ok('3 blocos', v.length === 3 && JSON.parse(v[0]).url === W && v[2] === RUINS.quebrado, v.length); b = JSON.parse(v[1]); ok('entidades e </script>', b.headline === 'A & B "c" d\'e <f>' && b.description === 'x </script> y' && !/<\/script>/.test(v[1]), v[1]);
  ok('página já certa (Rota Polar) não muda', blocos((await pede(B, '/en/world/polar-route')).t)[0] === CERTO);
  b = JSON.parse(blocos((await pede(B, '/world/solto')).t)[0]); ok('endereço desconhecido e domínio parecido', b.url === W + '/mundo-was/pagina-que-nao-existe' && b.image === 'https://was-mirror.webflow.io.outro.com/mundo-was/rota-polar' && b.b === 'https://worldadventuresociety.org.br/mundo-was/rota-polar', JSON.stringify(b));
  b = JSON.parse(blocos((await pede(B, '/fr/world/pedacos')).t)[0]); ok('chegando de 7 em 7 bytes', b.headline === 'Titre' && b.description === 'Résumé' && b.inLanguage === 'fr', JSON.stringify(b));
  for (const modo of ['teaser']) for (const p of ['/', '/en', '/world/bats', '/en/world/bats']) { const [x, y] = [await pede(A, p, modo), await pede(B, p, modo)]; ok('antes da abertura, igual ' + p, JSON.stringify(x) === JSON.stringify(y)); }
  // 4) a página continua saindo aos poucos: o começo chega antes de o Webflow terminar
  for (const [n, M] of [['hoje', A], ['novo', B]]) { const [um, fim] = JSON.parse((await pede(M, '/en/world/devagar?x=1')).t); console.log('1º pedaço', n, um, 'ms; fim', fim, 'ms'); ok('sem atraso ' + n, um < 500 && fim >= 1400, um + ' ' + fim); }
  for (const [n, M] of [['hoje', A], ['novo', B]]) { const i = performance.now(); for (let k = 0; k < 400; k++) await pede(M, '/en/world/great-explorers'); console.log('maior JSON-LD (18 mil letras), por pedido,', n, ((performance.now() - i) / 400).toFixed(2), 'ms'); }
} finally { await A.dispose(); await B.dispose(); }
if (process.env.VER) { console.log('IGUAIS AO PORTUGUÊS:', [...iguais].map(([x, l]) => x + ' [' + [...l] + ']').join(' | ')); for (const p of process.env.VER.split(',')) console.log(p, JSON.stringify(amostra[p], null, 1)); }
console.log(`certo ${bom}, falhou ${ruim}`); process.exit(ruim ? 1 : 0);
