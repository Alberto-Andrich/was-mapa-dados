// Fichas da equipe só com o nome: noindex, follow (etiqueta e cabeçalho) e fora do mapa do site, sem tocar em nenhuma outra página. Worker de verdade (miniflare), sem rede.
// Uso, na raiz: MF=/tmp/mf node ferramentas/seo-2026-12-26/testes/fichas_teste.mjs
import fs from 'node:fs'; import path from 'node:path'; import { createHash } from 'node:crypto'; import { createRequire } from 'node:module';
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js'))('miniflare');
const D = 'ferramentas/seo-2026-12-26/porteiro/', K = 'ensaio', H = createHash('sha256').update(K).digest('hex'), W = 'https://www.worldadventuresociety.org';
const cod = fs.readFileSync(D + 'porteiro.js', 'utf8').replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`);
const troca = (s, a, b) => { if (s.split(a).length !== 2) throw new Error('trecho: ' + a); return s.replace(a, b); };
const semLista = cod.replace(/const SO_NOME = new Set\('[^']*'/, "const SO_NOME = new Set(''"), menosUm = troca(cod, ' adson-lins ', ' '), comHl = troca(cod, 'const HREFLANG = false', 'const HREFLANG = true');
if (semLista === cod) throw new Error('lista não achada');
const itens = JSON.parse(fs.readFileSync('v1/busca/indice.json')).itens, fora = JSON.parse(fs.readFileSync('v1/busca/indice.json')).fora;
const lista = new Set(fs.readFileSync(D + 'fichas-so-nome.txt', 'utf8').trim().split('\n')), lgs = ['', '/en', '/es', '/fr'];
const mods = { novo: cod, sem: semLista, menos: menosUm, hl: comHl };
const mf = new Miniflare({ compatibilityDate: '2026-08-01', modules: [{ type: 'ESModule', path: 'index.js', contents: Object.keys(mods).map(k => `import * as ${k} from './${k}.js';`).join('\n') + `const M = { ${Object.keys(mods)} };
export default { async fetch(q, e, c) { const o = []; for (const x of await q.json()) { if (x.xml) { o.push(M[x.v].limpaSitemap(x.xml)); continue; } const u = new URL(x.p, '${W}'), n = new Request(u, { method: x.m || 'GET', redirect: 'manual', headers: { 'user-agent': 'Googlebot/2.1', ...x.h } }); Object.defineProperty(n, 'cf', { value: { country: 'BR' } });
 const r = await M[x.v].porteiro(n, u, M[x.v].ABERTURA + (x.d ?? 1), c), t = await r.text(); o.push({ s: r.status, h: [...r.headers].filter(z => z[0] !== 'x-was-copia').sort(), t }); } return Response.json(o); } }` },
  ...Object.entries(mods).map(([k, contents]) => ({ type: 'ESModule', path: k + '.js', contents })), ...['teaser-html.js', 'robots.js', 'alts.js', 'alts-destinos.js'].map(x => ({ type: 'ESModule', path: x, contents: fs.readFileSync('worker/' + x, 'utf8') }))],
  outboundService: q => { const u = new URL(q.url), s = u.searchParams.get('erro'); return new R('<!doctype html><html><head><title>t</title>' + (u.searchParams.has('robo') ? '<meta name="robots" content="index, follow"/>' : '') + '</head><body><h1>' + u.pathname + '</h1></body></html>', { status: s ? +s : 200, headers: { 'content-type': 'text/html; charset=utf-8' } }); } });
const pede = async xs => { const o = []; for (let i = 0; i < xs.length; i += 400) o.push(...await (await mf.dispatchFetch('http://t/', { method: 'POST', body: JSON.stringify(xs.slice(i, i + 400)) })).json()); return o; };
let bom = 0, ruim = 0; const ok = (n, c, x = '') => { c ? bom++ : (ruim++, ruim < 20 && console.log('FALHOU', n, x)); };
const tag = r => new Map(r.h).get('x-robots-tag') || '', metas = r => (r.t.match(/<meta name="robots"[^>]*>/g) || []), META = '<meta name="robots" content="noindex, follow">', aberta = (r, p) => r.s === 200 && r.t.includes('<h1>' + p + '</h1>');
const marcada = (r, p) => aberta(r, p) && tag(r) === 'noindex, follow' && metas(r).length === 1 && metas(r)[0] === META && r.t.indexOf(META) < r.t.indexOf('</head>');
try {
  ok('157 na lista', lista.size === 157, lista.size);
  const eq = itens.filter(x => x.p.startsWith('/staff/')); ok('a lista é igual às fichas sem texto do índice', eq.filter(x => !Object.values(x.l).some(v => v && v[1])).map(x => x.p.slice(7)).filter(x => x !== 'al-andrich').sort().join() === [...lista].sort().join());
  ok('a ficha do fundador (al-andrich) fica no Google: vai ganhar texto', !lista.has('al-andrich'));
  // 1. todas as páginas do índice (e as de fora dele), nas 4 línguas: só as 157 mudam; todas as outras saem idênticas, byte a byte e cabeçalho a cabeçalho
  const ps = [...new Set([...itens.map(x => x.p), ...fora])].flatMap(p => lgs.map(l => l + (p === '/' && l ? '' : p)));
  await pede(ps.map(p => ({ v: 'sem', p }))); // enche a cópia da borda, a mesma para os dois
  const [a, b] = [await pede(ps.map(p => ({ v: 'novo', p }))), await pede(ps.map(p => ({ v: 'sem', p })))]; let mudou = 0;
  ps.forEach((p, i) => { const m = p.match(/^(?:\/(?:en|es|fr))?\/staff\/([^/]+)$/); if (m && lista.has(m[1])) { mudou++; ok('marcada ' + p, marcada(a[i], p)); ok('fora a marca, igual ' + p, a[i].t.replace(META, '') === b[i].t && JSON.stringify(a[i].h.filter(x => x[0] !== 'x-robots-tag')) === JSON.stringify(b[i].h)); } else ok('intacta ' + p, JSON.stringify(a[i]) === JSON.stringify(b[i])); });
  ok('628 respostas marcadas (157 x 4)', mudou === 628, mudou);
  // 2. mapa do site: saem exatamente as 628
  const xml = '<urlset>' + ps.map(p => '<url><loc>' + W + p + '</loc></url>').join('') + '</urlset>', locs = t => new Set([...t.matchAll(/<loc>([^<]+)/g)].map(m => m[1].slice(W.length)));
  const [n, s] = (await pede([{ v: 'novo', xml }, { v: 'sem', xml }])).map(locs), saiu = [...s].filter(p => !n.has(p)); ok('saem 628 do mapa', saiu.length === 628 && saiu.every(p => /\/staff\//.test(p) && lista.has(p.split('/').pop())) && [...n].every(p => s.has(p)), saiu.length); ok('a ficha com texto fica no mapa', n.has('/staff/alvanir-jornada-oliveira') && n.has('/fr/staff/alvanir-jornada-oliveira'));
  // 3. vizinhos parecidos e formas do endereço
  const X = 'adson-lins', viz = ['/staff', '/staff/' + X + '-2', '/staff/x-' + X, '/staff/' + X + '/fotos', '/autores/' + X, '/aventureiros-e-exploradores/alexandre-socci', '/' + X, '/de/staff/' + X, '/world/staff/' + X];
  (await pede(viz.map(p => ({ v: 'novo', p })))).forEach((r, i) => ok('vizinho intacto ' + viz[i], !tag(r) && !metas(r).length, tag(r)));
  for (const [q, p] of [['/staff/' + X + '/', '/staff/' + X + '/'], ['/en/staff/' + X + '?utm_source=x', '/en/staff/' + X], ['/staff/' + X + '?a=1', '/staff/' + X], ['/staff/Adson-Lins', '/staff/Adson-Lins']]) { const [r] = await pede([{ v: 'novo', p: q }]); ok('forma ' + q, marcada(r, p)); }
  let [r] = await pede([{ v: 'novo', p: '/staff/' + X + '?robo=1' }]); ok('a etiqueta do Webflow é trocada, não somada', marcada(r, '/staff/' + X), metas(r)); [r] = await pede([{ v: 'novo', p: '/library?robo=1' }]); ok('noutra página, a etiqueta do Webflow fica', metas(r).length === 1 && /index, follow/.test(metas(r)[0]) && !tag(r));
  [r] = await pede([{ v: 'novo', p: '/staff/' + X, m: 'HEAD' }]); ok('HEAD também avisa', r.s === 200 && tag(r) === 'noindex, follow'); [r] = await pede([{ v: 'novo', p: '/staff/' + X + '?erro=404' }]); ok('erro 404 não é mexido', r.s === 404 && !tag(r));
  (await pede([1, 2, 3].map(() => ({ v: 'novo', p: '/staff/' + X })))).forEach(r => ok('cópia guardada na borda: uma etiqueta só', marcada(r, '/staff/' + X)));
  // 4. voltar é tirar o nome da lista: a mesma página, já guardada na borda, volta na hora
  (await pede(lgs.map(l => ({ v: 'menos', p: l + '/staff/' + X })))).forEach((r, i) => ok('voltou ' + lgs[i], aberta(r, lgs[i] + '/staff/' + X) && !tag(r) && !metas(r).length)); [r] = await pede([{ v: 'menos', p: '/staff/adalberto-nunes-da-silva' }]); ok('as outras seguem marcadas', marcada(r, '/staff/adalberto-nunes-da-silva'));
  const [m2] = (await pede([{ v: 'menos', xml }])).map(locs); ok('voltou ao mapa do site, só ela', [...m2].filter(p => !n.has(p)).join() === lgs.map(l => l + '/staff/' + X).sort((x, y) => ps.indexOf(x) - ps.indexOf(y)).join());
  // 5. com hreflang ligado, ficha marcada não promete tradução; a que tem texto, sim
  const [h1, h2] = await pede([{ v: 'hl', p: '/staff/' + X }, { v: 'hl', p: '/staff/alvanir-jornada-oliveira' }]); ok('hreflang', !/hreflang/.test(h1.t) && marcada(h1, '/staff/' + X) && /hreflang/.test(h2.t));
  // 6. antes da abertura: nada muda para o público; no link secreto a página abre e segue com o aviso dele
  const [t1, t2, l1] = await pede([{ v: 'novo', p: '/staff/' + X, d: -1 }, { v: 'sem', p: '/staff/' + X, d: -1 }, { v: 'novo', p: '/staff/' + X, d: -1, h: { cookie: 'was_porta=' + K } }]); ok('teaser igual', JSON.stringify(t1) === JSON.stringify(t2) && t1.s === 302); ok('link secreto', aberta(l1, '/staff/' + X) && tag(l1) === 'noindex, nofollow' && metas(l1)[0] === META);
  // 7. o robots.txt deixa o Google ler as fichas: sem isso ele não veria o aviso
  ok('robots.txt não fecha /staff', !/Disallow:\s*\/(?:staff|\s|$)/m.test(JSON.stringify((await import('node:fs')).readFileSync('worker/robots.js', 'utf8')).split('User-agent: *')[1].replace(/\\+n/g, '\n')));
} finally { await mf.dispose(); }
console.log('ok', bom, 'falhas', ruim); process.exit(ruim ? 1 : 0);
