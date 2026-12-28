// Prova que só a ordem das línguas mudou e que cada língua continua ligada ao endereço certo. Nada de rede nem navegador.
// Uso: JSDOM=/tmp/jd/node_modules/jsdom node teste/teste.js   (sem JSDOM, tenta require('jsdom'))
const fs = require('fs'), path = require('path'), assert = require('assert');
const { JSDOM, VirtualConsole } = require(process.env.JSDOM || 'jsdom');
const AQUI = path.join(__dirname, '..'), RAIZ = path.join(AQUI, '../..'), V = JSON.parse(fs.readFileSync(AQUI + '/versoes.json'));
const velho = n => fs.readFileSync(path.join(RAIZ, V.find(x => x.novo.includes(n)).sai), 'utf8');
const novo = n => fs.readFileSync(path.join(AQUI, 'v1-novos', V.find(x => x.novo.includes(n)).novo.slice(3)), 'utf8');
const ORD = ['en', 'pt', 'es', 'fr'], PG = ['pt', 'en', 'es', 'fr'], pre = l => l === 'pt' ? '' : '/' + l;
const espera = ms => new Promise(r => setTimeout(r, ms));
let ok = 0, ruim = 0; const T = async (n, f) => { try { await f(); ok++; console.log('ok   ' + n) } catch (e) { ruim++; console.log('FALHA ' + n + '\n     ' + String(e.stack).split('\n').slice(0, 6).join('\n     ')) } };
function abre(html, url, fetchFalso) {
  const vc = new VirtualConsole(), erros = []; vc.on('jsdomError', e => { if (!/Not implemented|Could not load/.test(e.message)) erros.push(e.message) });
  const d = new JSDOM('<!doctype html><html lang="pt-BR"><head>' + (html.head || '') + '</head><body>' + (html.body || '') + '</body></html>', { url, runScripts: 'outside-only', pretendToBeVisual: true, virtualConsole: vc });
  const w = d.window; w.fetch = fetchFalso || (() => Promise.reject(new Error('sem rede'))); w.matchMedia = () => ({ matches: false, addEventListener() { }, addListener() { } });
  w.scrollTo = () => { }; w.Element.prototype.scrollIntoView = () => { }; w.IntersectionObserver = class { observe() { } unobserve() { } disconnect() { } };
  return { w, D: w.document, erros };
}
const ordena = a => [...a].sort();

(async () => {
  for (const x of V) await T('texto: ' + x.novo + ' desfeito volta a ser ' + path.basename(x.sai) + ', letra por letra', () => {
    let s = fs.readFileSync(path.join(AQUI, 'v1-novos', x.novo.slice(3)), 'utf8'); new (require('vm').Script)(s); s = s.slice(s.indexOf('\n') + 1);
    for (const [a, b] of x.trocas) { assert.equal(s.split(b).length, 2, 'troca aparece 1 vez: ' + b); s = s.split(b).join(a) }
    assert.ok(s === fs.readFileSync(path.join(RAIZ, x.sai), 'utf8'));
  });

  // MENU
  const NOME = { en: 'English', pt: 'Português', es: 'Español', fr: 'Français' };
  const alt = m => Object.entries(m).map(([l, p]) => `<link rel="alternate" hreflang="${l === 'pt' ? 'pt-BR' : l}" href="https://www.worldadventuresociety.org${p}">`).join('');
  const PAGS = [
    ['entrada', { pt: '/', en: '/en', es: '/es', fr: '/fr' }, true], ['entrada sem hreflang', { pt: '/', en: '/en', es: '/es', fr: '/fr' }, false],
    ['destino', { pt: '/destinations/petra', en: '/en/destinations/petra', es: '/es/destinations/petra', fr: '/fr/destinations/petra' }, true],
    ['destino sem hreflang', { pt: '/destinations/petra', en: '/en/destinations/petra', es: '/es/destinations/petra', fr: '/fr/destinations/petra' }, false],
    ['endereço diferente em cada língua', { pt: '/sobre/a', en: '/en/about/b', es: '/es/acerca/c', fr: '/fr/a-propos/d' }, true]];
  function menu(src, l, m, comAlt) {
    const { w, D, erros } = abre({ head: comAlt ? alt(m) : '' }, 'https://www.worldadventuresociety.org' + m[l] + '?x=1#y'); w.eval(src);
    const le = s => [...D.querySelectorAll(s)].map(e => ({ t: e.textContent, h: e.getAttribute('href'), l: e.getAttribute('hreflang'), g: e.getAttribute('lang'), b: e.tagName }));
    return { w, D, erros, barra: le('.wn-lang li > *'), gaveta: le('.wn-lg > *'), botao: (b => b && b.outerHTML)(D.querySelector('.wn-lang > button')) };
  }
  for (const [n, m, ca] of PAGS) for (const l of PG) await T('menu: ' + n + ', página em ' + l, async () => {
    const a = menu(velho('menu/menu'), l, m, ca), b = menu(novo('menu/menu'), l, m, ca); await espera(20);
    for (const k of ['barra', 'gaveta']) {
      assert.deepEqual(a[k].map(x => x.t), PG.map(x => NOME[x]), 'antes'); assert.deepEqual(b[k].map(x => x.t), ORD.map(x => NOME[x]), 'depois');
      for (const x of b[k]) { const c = ORD.find(z => NOME[z] === x.t); if (c === l) assert.deepEqual([x.b, x.h], ['B', null]); else assert.deepEqual([x.b, x.h, x.l, x.g], ['A', (m[c]) + '?x=1#y', c, c]) }
      assert.deepEqual(ordena(b[k].map(x => JSON.stringify(x))), ordena(a[k].map(x => JSON.stringify(x))), 'mesmos itens');
    }
    assert.equal(b.botao, a.botao); assert.ok(b.botao.includes(l.toUpperCase()));
    // o resto do menu, sem as duas listas, tem de ser igual
    for (const z of [a, b]) z.D.querySelectorAll('.wn-lang ul,.wn-lg').forEach(e => e.remove());
    assert.ok(a.D.querySelector('.wn').outerHTML === b.D.querySelector('.wn').outerHTML, 'resto do menu'); assert.deepEqual(b.erros, a.erros);
  });
  await T('menu: clicar grava a língua certa no cookie was_lg', () => {
    for (const s of ['.wn-lang', '.wn-lg']) for (const c of ['en', 'es', 'fr']) { const b = menu(novo('menu/menu'), 'pt', PAGS[2][1], true); b.D.addEventListener('click', e => e.preventDefault()); b.D.querySelector(s + ' a[hreflang=' + c + ']').click(); assert.match(b.D.cookie, new RegExp('was_lg=' + c)) }
  });

  // SELOS DOS LIVROS
  const COD = ['pt', 'en', 'es', 'fr', 'de', 'nl', 'ru', 'zh', 'ar', 'it', 'no', 'da', 'ja'], casos = [];
  for (let i = 1; i < 1 << 7; i++) { const s = COD.slice(0, 7).filter((_, k) => i >> k & 1); casos.push(s.join(' ')); s.forEach(o => casos.push(s.map(c => c === o ? c + '*' : c).join(' '))) }
  casos.push('ja it pt en', 'it* da fr en', 'en pt no*', 'ar zh ru fr pt');
  const selos = (src, l) => { const { w, D } = abre({ body: casos.map((c, i) => `<span ${i % 2 ? 'data-lv' : 'data-bib'}="selo">${c}</span>`).join('') }, 'https://x.org' + pre(l) + '/a'); w.eval(src); return new Promise(r => setTimeout(() => r([...D.querySelectorAll('span[data-idi]')].map(e => ({ c: [...e.querySelectorAll('abbr')].map(b => [b.textContent, b.title, b.className]), n: (e.querySelector('.was-idi-n') || {}).textContent, l: (e.querySelector('.was-idi-l') || {}).textContent, a: e.getAttribute('aria-label'), t: e.textContent }))), 30)) };
  for (const l of PG) await T('selos dos livros em ' + l + ': ' + casos.length + ' combinações de línguas', async () => {
    const a = await selos(velho('site/wasidiomas'), l), b = await selos(novo('site/wasidiomas'), l); assert.equal(b.length, casos.length); assert.equal(a.length, casos.length);
    b.forEach((x, i) => {
      assert.deepEqual(ordena(x.c.map(String)), ordena(a[i].c.map(String)), 'mesmos selos e mesmos nomes'); assert.deepEqual([x.n, x.l], [a[i].n, a[i].l]);
      const cs = x.c.map(c => c[0].toLowerCase()), o = (casos[i].match(/(..)\*/) || [])[1], quatro = cs.filter(c => c !== o && ORD.includes(c));
      if (o) assert.equal(cs[0], o, 'original em primeiro'); assert.deepEqual(quatro, ORD.filter(c => quatro.includes(c)));
      const outras = cs.filter(c => c !== o && !ORD.includes(c)), oa = a[i].c.map(c => c[0].toLowerCase()).filter(c => c !== o && !ORD.includes(c)); assert.deepEqual(outras, oa, 'outras línguas na mesma ordem'); assert.deepEqual(cs, (o ? [o] : []).concat(quatro, outras), 'as 4 antes das outras');
      assert.equal(x.a.split(' ').length, a[i].a.split(' ').length);
      const f = t => new Set(t.toLowerCase().match(/pt|en|es|fr/g) || []); if (!x.l) assert.deepEqual([...f(x.t)].sort(), [...f(a[i].t)].sort(), 'o filtro da coleção lê as mesmas línguas: ' + casos[i]);
    });
  });
  await T('selos: os 5 scripts que chamam os selos apontam para o arquivo novo, que existe', () => { for (const n of ['perfil-livros-1', 'perfil-livros-explorador', 'reportagem-livros', 'bib-complemento', 'livros-home']) { const s = novo(n), u = s.match(/https:[^']+\/v1\/(site\/wasidiomas-[\d.]+js)'/g); assert.equal(u.length, 1); assert.ok(fs.existsSync(AQUI + '/v1-novos/' + u[0].match(/v1\/(.+)'/)[1])) } });

  // PLANTÃO: os botões de língua são calculados, mas não entram na página; por isso não há versão nova
  await T('plantão 1.0.28 não mostra botões de língua', () => assert.equal(fs.readFileSync(RAIZ + '/v1/plantao/plantao-1.0.28.js', 'utf8').match(/\blgs\b/g).length, 1));

  // BUSCA
  const FR = { pt: 'em inglês, português, espanhol e francês', en: 'in English, Portuguese, Spanish and French', es: 'en inglés, portugués, español y francés', fr: 'sur l’anglais, le portugais, l’espagnol et le français' };
  for (const l of PG) await T('busca em ' + l + ': dica com a ordem nova', () => { const s = novo('busca/wasbusca'); assert.equal(s.split(FR[l]).length, 2) });
  await T('busca: aviso "encontrado em" lista as mesmas línguas, na ordem nova', () => {
    const pega = s => new Function('x', 'L', s.match(/var other = .+;/)[0] + ' return other'), a = pega(velho('busca/wasbusca')), b = pega(novo('busca/wasbusca'));
    for (const L of PG) for (let i = 0; i < 16; i++) { const lg = {}; PG.slice().reverse().forEach((c, k) => { if (i >> k & 1) lg[c] = 1 }); assert.deepEqual(ordena(a({ lg }, L)), ordena(b({ lg }, L))); assert.deepEqual(b({ lg }, L), ORD.filter(c => c !== L && lg[c])) } assert.deepEqual(b({}, 'pt'), []);
  });

  // MONTE A SUA COLEÇÃO
  const cole = (src, l) => { const m = src.match(/var LG=\[\[.+?\]\];/)[0], c = src.match(/function chk\(.+/)[0], t = src.match(/LG\.map\(function\(g,i\)\{return chk\('l'.+?\}\)\.join\(''\)/)[0]; const h = new Function('L', 'e', m + c + ';return ' + t)(PG.indexOf(l), x => x); const { D } = abre({ body: h }, 'https://x.org/'); return [...D.querySelectorAll('label')].map(x => ({ v: x.firstChild.value, t: x.textContent, c: x.firstChild.checked })) };
  for (const l of PG) await T('coleção em ' + l + ': caixas na ordem nova, mesmas marcadas', () => { const a = cole(velho('busca-assunto'), l), b = cole(novo('busca-assunto'), l); assert.deepEqual(b.map(x => x.v), ORD); assert.deepEqual(ordena(b.map(x => JSON.stringify(x))), ordena(a.map(x => JSON.stringify(x)))); assert.deepEqual(ordena(b.filter(x => x.c).map(x => x.v)), ordena([...new Set([l, 'en'])])) });

  // O QUE FAZEMOS
  const FO = { pt: ['em português, inglês, espanhol e francês', FR.pt], en: ['in Portuguese, English, Spanish and French', FR.en], es: ['en portugués, inglés, español y francés', FR.es], fr: ['en portugais, anglais, espagnol et français', 'en anglais, portugais, espagnol et français'] };
  for (const l of PG) await T('o que fazemos em ' + l + ': só a frase das línguas', () => {
    const r = s => { const { w, D } = abre({ body: '<section class="pgs-sobre"><div class="sobre-bottom-menu-div"></div></section>' }, 'https://x.org' + pre(l) + '/about/what-we-do'); w.eval(s); return D.body.innerHTML }, a = r(velho('o-que-fazemos')), b = r(novo('o-que-fazemos'));
    assert.ok(a.includes(FO[l][0]) && b.includes(FO[l][1])); assert.ok(a.replace(FO[l][0], FO[l][1]) === b);
  });
  console.log('\n' + ok + ' certos, ' + ruim + ' falhas'); process.exit(ruim ? 1 : 0);
})();
