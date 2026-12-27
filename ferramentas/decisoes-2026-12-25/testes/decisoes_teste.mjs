// 27/12/2026: "Escoltado no Iêmen" também voltou (só "Um amigo na fronteira" segue retida). Rodar com o porteiro no ar: MF=/tmp/mf node ferramentas/decisoes-2026-12-25/testes/decisoes_teste.mjs worker/porteiro.js
// 26/12/2026: Caiaque vs Lava voltou; entra no lugar de ferramentas/decisoes-2026-12-25/testes/decisoes_teste.mjs.
// Testa as decisões de 25/12/2026 num Worker de verdade (workerd, via miniflare), sem rede. Rodar por roda.sh.
import fs from 'node:fs'; import path from 'node:path'; import { gunzipSync } from 'node:zlib'; import { createHash } from 'node:crypto'; import { createRequire } from 'node:module';
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js'))('miniflare');
const F = process.argv[2], K = 'ensaio', H = createHash('sha256').update(K).digest('hex'), W = 'https://www.worldadventuresociety.org', SRC = fs.readFileSync(F, 'utf8');
const le = n => gunzipSync(fs.readFileSync(`backup-webflow/oficial-antigo-2026-12-22/${n}.gz`)).toString();
const SERIE = le('mundo-was_uma-foto-uma-historia'), AUTORES = le('conteudo_autores'), FORA = ['um-amigo-na-fronteira'], VOLTOU = 'escoltado-no-iemen';
const pag = b => '<html><head><title>x</title></head><body>' + b + '</body></html>', FB = 'https://www.facebook.com/worldadventuresociety/';
const cart = (s, t) => `<div role="listitem" class="w-dyn-item"><div class="nome">${t}</div><a href="/historias/${s}" class="w-inline-block">ver</a><p>texto antigo ${t}</p></div>`;
const AUTOR = pag('<h1>Arthur</h1><div class="w-dyn-list"><div class="w-dyn-items">' + cart('nos-trilhos-da-vida', 'TRILHOS') + cart('escoltado-no-iemen', 'IEMEN') + `<div class="w-dyn-item">FORA-DO-NINHO<div class="w-dyn-list">${cart('um-amigo-na-fronteira', 'AMIGO')}${cart('pedalando-na-agua', 'AGUA')}</div></div></div></div>`);
const LD = '{"@type":"Organization","sameAs":["https://www.instagram.com/was/","' + FB + '","https://x.com/was"],"n":"não </b> & é"}';
const GERAL = pag('<nav><ul><li><a href="/en/world/itineraries">Plan your journey</a></li><li><a href="/library">Library</a></li></ul></nav><p>Veja <a href="/mundo-was/roteiros?x=1#a">roteiros</a>, <a href="https://www.worldadventuresociety.org/es/world/itineraries">ruta</a> e <a href="/historias/caiaque-vs-lava">lava</a><a href="/historias/caiaque-vs-lava-2">outra</a>.</p>'
  + `<p><a class="txt" href="${FB}">nossa página</a> <a href="https://www.facebook.com/worldadventuresocietybrasil">parecido</a> <a href="https://www.facebook.com/worldbyland/">Mundo por Terra</a></p>`
  + `<div class="footer-section"><a href="/world/roteiros">Roteiros</a><a class="footer-iconlink-link w-inline-block" href="https://instagram.com/was"><img alt="i"></a><a class="footer-iconlink-link w-inline-block" href="${FB}"><img alt="f"></a></div>`
  + `<script type="application/ld+json">${LD}</script><script type="application/ld+json">{"sameAs":"https:\\/\\/facebook.com\\/worldadventuresociety"}</script><script type="application/ld+json">{"sameAs":["${FB}","https://x.com/was"]}</script><script>var u="${FB}"</script>`);
const SM = '<?xml version="1.0"?><urlset>' + ['/', '/world/itineraries', '/es/world/itineraries', '/world/routes-and-trails', ...FORA.flatMap(s => ['/historias/' + s, '/fr/historias/' + s]), '/historias/' + VOLTOU, '/fr/historias/' + VOLTOU, '/historias/onca-pintada', '/destinations/petra', '/fr/destinations/petra', '/destinations/dead-sea', '/en/destinations/dead-sea', '/paises/nepal'].map(p => `<url><loc>${W}${p}</loc></url>`).join('') + '</urlset>';
const LAVA = pag('<h1>Caiaque vs Lava</h1>'), IEMEN = pag('<h1>Escoltado no Iêmen</h1>'), site = { ...Object.fromEntries(['', '/en', '/es', '/fr'].flatMap(g => ['', '/'].flatMap(b => [[g + '/historias/caiaque-vs-lava' + b, LAVA], [g + '/historias/' + VOLTOU + b, IEMEN]]))), '/world/one-photo-one-story': SERIE, '/en/autores/arthur-simoes': AUTOR, '/content/authors': AUTORES, '/library': GERAL, '/destinations/petra': GERAL, '/fr/destinations/petra/': GERAL, '/destinations/dead-sea': GERAL, '/en/destinations/dead-sea': GERAL, '/paises/nepal': GERAL, '/guias-de-destino/vulcoes': GERAL };
const modulos = s => new Miniflare({ modules: [
  { type: 'ESModule', path: 'index.js', contents: `import { porteiro, ABERTURA } from './porteiro.js'; export default { fetch(q, e, c) { return porteiro(q, new URL(q.url), ABERTURA + (q.headers.get('x-t') === 'depois' ? 1 : -864e5), c); } }` },
  { type: 'ESModule', path: 'porteiro.js', contents: s.replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`) },
  ...['teaser-html.js', 'robots.js', 'alts.js', 'alts-destinos.js'].map(x => ({ type: 'ESModule', path: x, contents: fs.readFileSync('worker/' + x, 'utf8') }))],
  compatibilityDate: '2026-08-01', outboundService: q => { const p = new URL(q.url).pathname; if (p === '/sitemap.xml') return new R(SM, { headers: { 'content-type': 'application/xml' } }); const h = site[p]; return h ? new R(h, { headers: { 'content-type': 'text/html; charset=utf-8' } }) : new R('404', { status: 404 }); } });
let bom = 0, ruim = 0; const ok = (n, c, x = '') => { c ? bom++ : (ruim++, console.log('FALHOU', n, String(x).slice(0, 400))); };
const pedir = mf => async (p, modo) => { const r = await mf.dispatchFetch(W + p, { redirect: 'manual', headers: modo === 'depois' ? { 'x-t': 'depois' } : modo === 'link' ? { cookie: 'was_porta=' + K } : {} }); return { s: r.status, l: r.headers.get('location'), t: await r.text(), x: r.headers.get('x-robots-tag') }; };
const liga = (modo, lista, face = '') => { let s = SRC; for (const [a, b] of [["const GUIAS = 'desligado';", `const GUIAS = '${modo}';`], ['const LIBERADOS = new Set(`\n`', 'const LIBERADOS = new Set(`\n' + lista + '\n`'], ["const FACEBOOK = '';", `const FACEBOOK = '${face}';`]]) { if (s.split(a).length !== 2) throw new Error('mudou: ' + a); s = s.replace(a, () => b); } return s; };

ok('a cópia sai com os guias desligados e a lista vazia', /const GUIAS = 'desligado';/.test(SRC) && /const LIBERADOS = new Set\(`\n`/.test(SRC));
let mf = modulos(SRC), pede = pedir(mf), r;
try {
  for (const modo of ['link', 'depois']) for (const g of ['', '/en', '/es', '/fr']) {
    for (const s of FORA) for (const f of ['', '/', '?utm_source=a']) { r = await pede(g + '/historias/' + s + f, modo); ok(`${modo} ${g} ${s}${f}`, r.s === 302 && r.l === g + '/world/one-photo-one-story', r.s + ' ' + r.l); }
    for (const p of ['/world/itineraries', '/world/itineraries/', '/mundo-was/roteiros', '/world/roteiros', '/mundo-was/itineraries']) { r = await pede(g + p, modo); ok(`${modo} ${g}${p}`, r.s === 302 && r.l === g + '/world/routes-and-trails', r.s + ' ' + r.l); }
  }
  for (const modo of ['link', 'depois']) for (const g of ['', '/en', '/es', '/fr']) for (const f of ['', '/', '?utm_source=a']) { r = await pede(g + '/historias/caiaque-vs-lava' + f, modo); ok(`${modo} ${g} Caiaque vs Lava abre${f}`, r.s === 200 && r.t.includes('Caiaque vs Lava') && r.x === (modo === 'link' ? 'noindex, nofollow' : null), r.s + ' ' + r.l + ' ' + r.x); }
  for (const modo of ['link', 'depois']) for (const g of ['', '/en', '/es', '/fr']) for (const f of ['', '/', '?utm_source=a']) { r = await pede(g + '/historias/' + VOLTOU + f, modo); ok(`${modo} ${g} Iêmen abre${f}`, r.s === 200 && r.t.includes('Escoltado no Iêmen') && r.x === (modo === 'link' ? 'noindex, nofollow' : null), r.s + ' ' + r.l + ' ' + r.x); }
  for (const p of ['/historias/onca-pintada', '/historias/caiaque-vs-lava-2', '/world/itineraries-2', '/world/routes-and-trails']) { r = await pede(p, 'depois'); ok('não desvia ' + p, r.s === 404); }
  for (const p of ['/fr/historias/caiaque-vs-lava', '/fr/historias/' + VOLTOU, '/fr/world/itineraries']) { r = await pede(p); ok('público antes da abertura: teaser ' + p, r.s === 302 && r.l === '/fr'); }
  r = await pede('/sitemap.xml', 'depois'); const locs = [...r.t.matchAll(/<loc>https:\/\/[^/]+([^<]*)/g)].map(m => m[1]);
  ok('mapa do site', locs.join() === '/,/world/routes-and-trails,/historias/escoltado-no-iemen,/fr/historias/escoltado-no-iemen,/historias/onca-pintada,/destinations/petra,/fr/destinations/petra,/destinations/dead-sea,/en/destinations/dead-sea,/paises/nepal' && r.t.endsWith('</urlset>'), locs);
  for (const modo of ['link', 'depois']) {
    r = await pede('/world/one-photo-one-story', modo); const links = s => [...s.matchAll(/href="\/historias\/([a-z0-9-]+)"/g)].map(m => m[1]), antes = links(SERIE), agora = links(r.t);
    ok(modo + ' série: saíram só as retidas', FORA.every(s => antes.includes(s) && !agora.includes(s)) && agora.join() === antes.filter(s => !FORA.includes(s)).join(), agora);
    ok(modo + ' série: o texto antigo delas também sai', SERIE.includes('imitada por outras pessoas') && !r.t.includes('Um Amigo na Fronteira') && r.t.includes('/historias/' + VOLTOU) && r.t.includes('Caiaque vs Lava</div>') && r.t.includes('Onça Pintada'));
    ok(modo + ' série: um cartão por história', (SERIE.match(/w-dyn-item"/g) || []).length - (r.t.match(/w-dyn-item"/g) || []).length === antes.filter(s => FORA.includes(s)).length);
    ok(modo + ' série real: ícone do Facebook sai, Instagram fica', SERIE.includes('facebook.com/worldadventuresociety') && !r.t.includes('facebook.com/worldadventuresociety') && /href="https:\/\/www\.instagram\.com/.test(r.t));
    r = await pede('/en/autores/arthur-simoes', modo); ok(modo + ' autor: sai Amigo, ficam Iêmen, Trilhos e Água', !/AMIGO/.test(r.t) && /IEMEN/.test(r.t) && /TRILHOS/.test(r.t) && /AGUA/.test(r.t) && /FORA-DO-NINHO/.test(r.t), r.t);
  }
  r = await pede('/library', 'depois');
  ok('menu e rodapé sem Roteiros', !/Plan your journey|>Roteiros</.test(r.t) && r.t.includes('>Library<'), r.t);
  ok('no texto, o link vai para Rotas', r.t.includes('<a href="/world/routes-and-trails?x=1#a">roteiros</a>') && r.t.includes('<a href="https://www.worldadventuresociety.org/es/world/routes-and-trails">ruta</a>') && !/itineraries/.test(r.t), r.t);
  ok('link de Caiaque vs Lava voltou, nome parecido fica', r.t.includes('<a href="/historias/caiaque-vs-lava">lava</a>') && r.t.includes('/historias/caiaque-vs-lava-2'));
  ok('Facebook: ícone sai, texto fica sem link, outros perfis ficam', !r.t.includes('<img alt="f">') && r.t.includes('<img alt="i">') && / nossa página |<p>nossa página /.test(r.t) && r.t.includes('worldadventuresocietybrasil') && r.t.includes('facebook.com/worldbyland/'), r.t);
  const lds = s => [...s.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)].map(m => JSON.parse(m[1]));
  ok('dados estruturados válidos e sem Facebook', JSON.stringify(lds(r.t)) === JSON.stringify([{ '@type': 'Organization', sameAs: ['https://www.instagram.com/was/', 'https://x.com/was'], n: 'não </b> & é' }, { sameAs: [] }, { sameAs: ['https://x.com/was'] }]), JSON.stringify(lds(r.t)));
  ok('outros scripts intactos', r.t.includes(`<script>var u="${FB}"</script>`));
  for (const p of ['/destinations/petra', '/en/destinations/dead-sea', '/paises/nepal']) { r = await pede(p, 'depois'); ok('desligado: sem noindex ' + p, r.s === 200 && r.x === null, r.x); }
  await mf.dispose();
  for (const [modo, lista, x, y] of [['firme', 'petra', 'noindex, follow', 0], ['brando', 'petra', null, 0], ['firme', '', null, 1]]) {
    mf = modulos(liga(modo, lista)); pede = pedir(mf); const n = `${modo} [${lista}] `;
    for (const p of ['/destinations/petra', '/fr/destinations/petra/', '/paises/nepal', '/guias-de-destino/vulcoes']) { r = await pede(p, 'depois'); ok(n + p + ' livre', r.s === 200 && r.x === null, r.x); }
    for (const p of ['/destinations/dead-sea', '/en/destinations/dead-sea', '/destinations/dead-sea']) { r = await pede(p, 'depois'); ok(n + p, r.s === 200 && r.x === x && r.t.includes('>Library<'), r.x); }
    r = await pede('/destinations/nao-existe', 'depois'); ok(n + '404 segue 404', r.s === 404 && r.x === null);
    r = await pede('/sitemap.xml', 'depois'); ok(n + 'mapa do site', r.t.includes('/destinations/petra<') && r.t.includes('/fr/destinations/petra<') && r.t.includes('dead-sea') === !!y && r.t.includes('/paises/nepal'), r.t);
    r = await pede('/destinations/dead-sea', 'link'); ok(n + 'link secreto como antes', r.x === 'noindex, nofollow'); r = await pede('/destinations/dead-sea'); ok(n + 'antes da abertura: teaser', r.s === 302 && r.l === '/');
    await mf.dispose();
  }
  mf = modulos(liga('desligado', '', 'https://www.facebook.com/nova.was')); pede = pedir(mf); r = await pede('/library', 'depois');
  ok('Facebook novo: o ícone volta com o endereço novo', r.t.includes('<a class="footer-iconlink-link w-inline-block" href="https://www.facebook.com/nova.was"><img alt="f"></a>') && lds(r.t)[0].sameAs[1] === 'https://www.facebook.com/nova.was', r.t);
} finally { await mf.dispose().catch(() => {}); }
console.log('ok', bom, 'falhas', ruim); process.exit(ruim ? 1 : 0);
