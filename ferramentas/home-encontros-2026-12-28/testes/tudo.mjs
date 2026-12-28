// Testes da faixa dos Encontros, sem navegador e sem rede. Roda os arquivos de v1-novos/ sobre o v1/ de verdade, num DOM simulado (jsdom).
// Uso, na raiz do repositório: JSDOM=/tmp/jd node ferramentas/home-encontros-2026-12-28/testes/tudo.mjs     (JSDOM = pasta que tem node_modules/jsdom)
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url)), D = path.dirname(AQUI), R = path.resolve(D, '..', '..'), NOVO = path.join(D, 'v1-novos'), W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/';
const { JSDOM, VirtualConsole } = createRequire(path.join(process.env.JSDOM || '/tmp/jd', 'x.js'))('jsdom');
let certos = 0, falhas = 0; const ok = (c, m, x = '') => { if (c) certos++; else { falhas++; console.log('FALHA', m, x); } };
const arq = q => [path.join(NOVO, q), path.join(R, 'v1', q)].find(f => fs.existsSync(f) && fs.statSync(f).isFile());
const LG = ['pt', 'en', 'es', 'fr'], pre = l => l === 'pt' ? '' : '/' + l, dorme = ms => new Promise(r => setTimeout(r, ms)), LISTA = 'series/lista-encontros-home-1.json';
const J = JSON.parse(fs.readFileSync(path.join(NOVO, LISTA), 'utf8')).c.encontros, nove = JSON.parse(fs.readFileSync(path.join(D, 'escolha.json'), 'utf8')).nove;

async function home(l, scripts, { modo = {}, corpo = '<div id="materias-home"></div>', espera = 250 } = {}) {
  const vc = new VirtualConsole(), avisos = [], erros = [], pedidos = []; vc.on('warn', (...a) => avisos.push(a.join(' '))); vc.on('jsdomError', e => erros.push(e.message)); vc.on('error', (...a) => erros.push(a.join(' ')));
  const d = new JSDOM(`<!doctype html><html lang="${l}" data-tema="claro"><head></head><body>${corpo}</body></html>`, { url: 'https://www.worldadventuresociety.org' + (pre(l) || '/'), runScripts: 'outside-only', virtualConsole: vc }), w = d.window;
  w.fetch = u => { u = String(u); pedidos.push(u); const q = u.startsWith(W) ? u.slice(W.length).split('?')[0] : null, m = q && modo[q];
    if (m === 'pendura') return new Promise(() => {}); if (m === 'cai') return Promise.reject(new Error('rede')); if (m === 500) return Promise.resolve(new Response('', { status: 500 }));
    if (typeof m === 'string') return Promise.resolve(new Response(m)); const f = q && arq(q); return Promise.resolve(f ? new Response(fs.readFileSync(f)) : new Response('', { status: 404 })); };
  w.Math.random = Math.random; for (const s of scripts) { try { w.eval(fs.readFileSync(arq('home/' + s), 'utf8')); } catch (e) { erros.push(s + ': ' + e.message); } }
  await dorme(espera); return { w, doc: w.document, avisos, erros, pedidos, fecha: () => w.close() };
}
const f = (h, x = 'encontros') => h.doc.getElementById('faixa-' + x), tx = e => e ? e.textContent : '';

/* 1. a faixa, nas 4 línguas; as outras iguais à 1.5.0 */
for (const [i, l] of LG.entries()) {
  const a = await home(l, ['serie-home-1.5.0.js']), h = await home(l, ['serie-home-1.6.0.js']), e = f(h);
  for (const x of ['tribunal', 'misterios', 'sobreviventes', 'servicos']) ok(f(a, x) && f(h, x) && f(a, x).outerHTML === f(h, x).outerHTML && f(h, x).innerHTML.length > 500, `${l}: ${x} igual à 1.5.0`);
  ok(e && !e.classList.contains('wsh-vz'), l + ': faixa montada'); if (!e) continue;
  const T3 = [...e.querySelectorAll('.wsh-t3 a')], T6 = [...e.querySelectorAll('.wsh-t6 a')], bt = e.querySelector('.wsh-btn');
  ok(T3.length === 3 && T6.length === 6, l + ': 3 + 6'); ok([...T3, ...T6].map(x => x.getAttribute('href')).join() === nove.map(s => `${pre(l)}/encounters/${s}`).join(), l + ': endereços e ordem');
  ok(T3.every(x => { const im = x.querySelector('.f img'); return im && im.src.startsWith(W) && fs.existsSync(path.join(R, 'v1', im.src.slice(W.length))); }), l + ': 3 fotos do Worker que existem');
  ok(T3.every(x => x.querySelector('.wsh-tag') && /wsh-en-t\d/.test(x.querySelector('.wsh-tag').className) && x.querySelector('.wsh-lido')), l + ': selo e texto para leitor de tela');
  ok([...T3, ...T6].every((x, j) => tx(x.querySelector('h3')) === J.L[j].n[i] && tx(x.querySelector('.wsh-ch')) === J.L[j].fr[i]), l + ': título e frase da língua');
  ok(bt.getAttribute('href') === pre(l) + '/encounters' && / \(31\)$/.test(tx(bt)), l + ': botão com o total', tx(bt));
  ok(e.querySelector('.wsh-tt img').src === W + 'icones-cabecalho/encontros-1.svg' && fs.existsSync(path.join(R, 'v1/icones-cabecalho/encontros-1.svg')), l + ': ícone 1');
  ok(tx(e.querySelector('h2')) === ['Encontros', 'Encounters', 'Encuentros', 'Rencontres'][i] && e.getAttribute('aria-label') === tx(e.querySelector('h2')), l + ': nome');
  ok(!/undefined|null|NaN|\[object|\u2014/.test(e.innerHTML), l + ': sem sobra de código nem travessão'); ok(!h.erros.length && !h.avisos.length, l + ': sem erro nem aviso', h.erros.concat(h.avisos).join(' | '));
  ok(h.pedidos.filter(u => u.includes(LISTA)).length === 1 && h.pedidos.every(u => u.startsWith(W)), l + ': um pedido, e nenhum ao Webflow'); a.fecha(); h.fecha();
}
/* 2. falhas da lista */
for (const [nome, m] of [['500', 500], ['sem rede', 'cai'], ['quebrada', '{"v":'], ['sem a série', '{"v":1,"c":{}}'], ['curta', JSON.stringify({ v: 1, c: { encontros: { n: [1, 1, 1, 1], o: [[0]], L: [J.L[0]] } } })]]) {
  const h = await home('fr', ['serie-home-1.6.0.js'], { modo: { [LISTA]: m } }), e = f(h), T = e ? [...e.querySelectorAll('.wsh-t3 a,.wsh-t6 a')] : [];
  ok(T.length === 9 && T.every(x => x.getAttribute('href').startsWith('/fr/encounters/')) && e.querySelectorAll('.wsh-t3 .f img').length === 3 && e.querySelectorAll('.wsh-t3 .wsh-tag').length === 3 && /\(31\)/.test(tx(e.querySelector('.wsh-btn'))), 'lista ' + nome + ': vem da entrada do Worker');
  ok(h.avisos.some(a => /encontros: lista pela página/.test(a)) && h.pedidos.every(u => u.startsWith(W)) && f(h, 'tribunal') && !h.erros.length, 'lista ' + nome + ': aviso, sem Webflow, Tribunal de pé', h.erros.join()); h.fecha();
}
{ const h = await home('pt', ['serie-home-1.6.0.js'], { modo: { [LISTA]: 'pendura' }, espera: 5400 }); ok(f(h) && f(h).querySelectorAll('.wsh-t3 a,.wsh-t6 a').length === 9, 'lista sem resposta: depois de 5 s vem da entrada'); h.fecha(); }
{ const h = await home('pt', ['serie-home-1.6.0.js'], { modo: { [LISTA]: 500, 'series/encontros/entrada-1.2.3-pt.html': 500 } }); ok(!f(h) && f(h, 'tribunal') && f(h, 'misterios') && f(h, 'sobreviventes'), 'tudo dos Encontros fora do ar: só ela some'); h.fecha(); }
/* 3. a ordem da home: 12 reportagens, 7 guias e as faixas, com os dois scripts juntos e o sorteio */
const js = fs.readFileSync(arq('home/rodizio-capas-2.5.0.js'), 'utf8'), DATA = js.match(/var DATA = \{([\s\S]*?)\n  \};/)[1], capas = [...DATA.matchAll(/'([\w-]+)': \['([rg])'/g)].map(m => [m[1], m[2]]);
const painel = ([n, t]) => `<div data-capa="${n}" data-tipo="${t}"><section class="capa-hero"><img class="capa-img" src="x"><p class="capa-kicker"></p><h2 class="capa-titulo"></h2><p class="capa-lead"></p><a class="dw-btn" href="/destinations/${n}"></a><p class="capa-cred"></p></section></div>`;
const corpo = '<div id="materias-home">' + capas.map(painel).join('') + '<div data-capa="recordes"></div><div><div id="neste-dia"></div></div>' + ['radar', 'destinos', 'exploradores', 'livros', 'perrengues', 'descobertas', 'galeria'].map(x => `<div id="faixa-${x}"></div>`).join('') + '</div>';
const ordem = async r => { const h = await home('pt', [r, r.includes('2.5') ? 'serie-home-1.6.0.js' : 'serie-home-1.5.0.js'], { corpo, espera: 60, modo: { 'cms/serie-home-1.json': '{"itens":[{"s":"x","n":"x","r":"x","f":"x"}]}' } }), o = h.doc.documentElement.getAttribute('data-rodizio').split(','), no = [...h.doc.getElementById('materias-home').children].map(e => e.getAttribute('data-capa') || e.id || 'nestedia'); ok(!h.erros.length, r + ' sem erro', h.erros.join()); ok(no.join() === o.join(), 'a página segue a ordem'); h.fecha(); return o; };
const capa = x => !/^faixa-|^nestedia$|^recordes$/.test(x), fixas = o => o.filter(x => !capa(x)).join(), G = capas.filter(c => c[1] === 'g').map(c => c[0]).concat('guia-destaque');
const velha = await ordem('rodizio-capas-2.4.0.js'); let v; ok(velha.length === 31, 'ordem de hoje com 31 lugares', velha.length);
for (let n = 0; n < 25; n++) {
  v = await ordem('rodizio-capas-2.5.0.js'); const p = v.indexOf('faixa-encontros');
  ok(v.length === 33 && new Set(v).size === 33, '33 lugares, nada repetido', v.length); ok(p === 9, 'Encontros é o 10º', p + 1); ok(v[p - 2] === 'nestedia' && v[p + 2] === 'faixa-planeje', 'entre Neste dia e Para onde ir');
  ok(v.every((x, q) => !q || capa(x) !== capa(v[q - 1])), 'capa e faixa se alternam', v.join()); ok(fixas(v.filter(x => x !== 'faixa-encontros')) === fixas(velha), 'as outras faixas na ordem de hoje');
  ok(v.filter(capa).filter(x => G.includes(x)).length === 6, '6 guias');
}
/* 4. arquivos */
for (const [n, a] of [['serie-home-1.6.0.js'], ['rodizio-capas-2.5.0.js']]) ok(!fs.existsSync(path.join(R, 'v1/home', n)) || fs.readFileSync(path.join(R, 'v1/home', n)).equals(fs.readFileSync(path.join(NOVO, 'home', n))), n + ': o número já está ocupado por outro arquivo em v1/home');
ok(J.L.length === 9 && J.L.every(x => fs.existsSync(path.join(R, 'v1', x.f)) && x.n.length === 4 && x.fr.length === 4), 'as 9 têm foto e 4 línguas');
console.log('ordem:', v.map(x => x.replace('faixa-', '#')).join(' · ')); console.log(`${certos} certos, ${falhas} falhas`); process.exit(falhas ? 1 : 0);
