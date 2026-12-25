// Testa o H1 das páginas sem H1 num Worker de verdade (workerd, via miniflare), sem rede: o "Webflow" é o HTML guardado em backup-webflow/oficial-antigo-2026-12-22.
// Uso, na raiz do repo: MF=/pasta/com/node_modules node ferramentas/robos/h1_teste.mjs [porteiro.js]   (npm i miniflare@4 numa pasta fora do repo)
import fs from 'node:fs'; import path from 'node:path'; import { gunzipSync } from 'node:zlib'; import { createHash } from 'node:crypto'; import { createRequire } from 'node:module';
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js'))('miniflare');
const F = process.argv[2] || 'ferramentas/robos/porteiro-h1-proposta.js', K = 'ensaio', H = createHash('sha256').update(K).digest('hex'), W = 'https://www.worldadventuresociety.org';
const le = n => gunzipSync(fs.readFileSync(`backup-webflow/oficial-antigo-2026-12-22/${n}.gz`)).toString();
const semFace = s => s.replace(/<a href="https:\/\/www\.facebook\.com\/worldadventuresociety\/"[^>]*>[\s\S]*?<\/a>/g, ''); // 25/12: o porteiro tira o ícone do Facebook antigo
const LOGO = le('downloads_logo-da-was'), EXPL = le('mundo-was_exploradores-e-aventureiros'), HIST = le('sobre-a-was_historico-de-atividades');
const troca = (s, a, b) => { if (!s.includes(a)) throw new Error('modelo mudou: ' + a); return s.replace(a, b); };
const EFR = troca(EXPL, '<div class="pg-avex-head-title">Exploradores<br/>e Aventureiros</div>', '<div role="heading" aria-level="1" class="pg-avex-head-title">Explorateurs<br/>et aventuriers</div>'); // texto de ferramentas/frances-2026-12-25/expl-fr.json
const HR = troca(HIST, 'class="pg-historico-header-div"', 'role="heading" aria-level="1" class="pg-historico-header-div"');
const site = {
  '/downloads/was-logo': LOGO, '/world/explorers-and-adventurers': EXPL, '/fr/world/explorers-and-adventurers': EFR, '/about/activity-history': HIST, '/en/about/activity-history': HR,
  '/es/about/activity-history': troca(HIST, '<footer', '<h1 class="x">Outro</h1><footer'), // H1 já existe, e só no fim da página
  '/es/downloads/was-logo': troca(LOGO, '</body>', '<script>var a="<h1>molde</h1>"</script><!-- <h1>nota</h1> --></body>'), // H1 só dentro de código: não conta
  '/fr/about/activity-history': '<html><head></head><body><div class="outro">Sem o título esperado</div></body></html>', '/world/itineraries': '<html><head></head><body><div>x</div></body></html>', '/library': LOGO,
  '/en/autores/fulano': '<html><head></head><body><div class="cpg-autores-autordiv"><div class="cpg-autores-galerias-title">Fulano</div><div class="cpg-autores-parag">Bio</div></div><div class="cpg-autores-galerias-title">Outro</div></body></html>' };
const mf = new Miniflare({ modules: [
  { type: 'ESModule', path: 'index.js', contents: `import { porteiro, ABERTURA } from './porteiro.js'; export default { fetch(q, e, c) { const t = q.headers.get('x-t'); return porteiro(q, new URL(q.url), ABERTURA + (t === 'depois' ? 1 : -864e5), c); } }` },
  { type: 'ESModule', path: 'porteiro.js', contents: fs.readFileSync(F, 'utf8').replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`) },
  ...['teaser-html.js', 'robots.js', 'alts.js', 'alts-destinos.js'].map(x => ({ type: 'ESModule', path: x, contents: fs.readFileSync('worker/' + x, 'utf8') }))],
  compatibilityDate: '2026-08-01', outboundService: q => { const h = site[new URL(q.url).pathname]; return h ? new R(h, { headers: { 'content-type': 'text/html; charset=utf-8' } }) : new R('404', { status: 404 }); } });
let bom = 0, ruim = 0; const ok = (n, c, x = '') => { c ? bom++ : (ruim++, console.log('FALHOU', n, x)); };
const pede = async (p, modo) => { const r = await mf.dispatchFetch(W + p, { redirect: 'manual', headers: modo === 'depois' ? { 'x-t': 'depois' } : modo === 'link' ? { cookie: 'was_porta=' + K } : {} }); return { s: r.status, l: r.headers.get('location'), t: await r.text(), c: r.headers.get('cache-control') }; };
const h1s = t => [...t.replace(/<script[\s\S]*?<\/script>|<!--[\s\S]*?-->/g, '').matchAll(/<h1\b[^>]*>([\s\S]*?)<\/h1>/g)].map(m => m[1].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim());
// tira o que o porteiro acrescenta: tem de sobrar o HTML de origem, letra por letra
const volta = t => t.replace(/<style>html h1:where[\s\S]*?<\/style>/, '').replace('<meta property="og:image" content="https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-og-1200.jpg">', '').replace(/<link rel="canonical"[^>]*><script defer src="\/v1\/site\/medicao[^>]*><\/script>/, '');
try {
  for (const modo of ['link', 'depois', 'depois']) for (const [p, txt] of [['/downloads/was-logo', 'Clique na imagem para baixar o logo da WAS'], ['/downloads/was-logo/', null], ['/es/downloads/was-logo', 'Clique na imagem para baixar o logo da WAS'],
    ['/world/explorers-and-adventurers', 'Exploradores e Aventureiros'], ['/fr/world/explorers-and-adventurers', 'Explorateurs et aventuriers'], ['/about/activity-history', 'Histórico DE Atividades'], ['/en/about/activity-history', 'Histórico DE Atividades']]) {
    if (!txt) continue; const r = await pede(p, modo), h = h1s(r.t);
    ok(modo + ' ' + p + ' tem um H1', r.s === 200 && h.length === 1 && h[0] === txt, JSON.stringify(h)); ok(p + ' sem role=heading', !/role="heading"/.test(r.t)); ok(p + ' estilo uma vez', r.t.split('<style>html h1:where').length === 2);
    ok(p + ' canonical', r.t.includes('<link rel="canonical" href="' + W + p + '">')); ok(p + ' mesma quantidade de texto', r.t.length > semFace(site[p]).length);
  }
  let r = await pede('/about/activity-history', 'depois');
  ok('classes mantidas e span nos dois blocos', /<h1 class="pg-historico-header-div" data-was-h1=""><span class="pg-historico-head-txt1" data-was-h1p="">Histórico DE<\/span> <span class="pg-historico-head-txt2" data-was-h1p="">Atividades<\/span> <\/h1>/.test(r.t), (r.t.match(/<h1[\s\S]{0,300}/) || [])[0]);
  const desfaz = volta(r.t).replace(/<h1 class="pg-historico-header-div" data-was-h1="">([\s\S]*?)<\/h1>/, (m, x) => '<div class="pg-historico-header-div">' + x.replace(/<span( class="[^"]*") data-was-h1p="">([\s\S]*?)<\/span> /g, '<div$1>$2</div>') + '</div>');
  ok('resto da página intacto', desfaz === semFace(volta(HIST)), desfaz.length + ' ' + HIST.length);
  for (const p of ['/es/about/activity-history', '/fr/about/activity-history', '/library']) for (const modo of ['link', 'depois']) { r = await pede(p, modo); ok(modo + ' ' + p + ' não muda', volta(r.t) === semFace(site[p]), h1s(r.t)); }
  for (const p of ['/downloads/was-logo', '/en/about/activity-history', '/world/explorers-and-adventurers']) { r = await pede(p, 'teaser'); ok('escondido até a abertura ' + p, r.s === 302 && r.l === (p.startsWith('/en') ? '/en' : '/') && r.t === ''); }
  r = await pede('/en/autores/fulano', 'depois'); ok('autor: só o nome vira H1', h1s(r.t).join('|') === 'Fulano' && r.t.includes('>Outro</div>'), h1s(r.t));
} finally { await mf.dispose(); }
console.log('ok', bom, 'falhas', ruim); process.exit(ruim ? 1 : 0);
