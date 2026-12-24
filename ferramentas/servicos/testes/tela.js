/* Teste no Chromium: calculadoras, saúde, emergência e plano; 4 línguas, 2 temas, 390 e 1440 px. Nada sai para a internet: o Worker é simulado com os arquivos de v1/.
   uso: NODE_PATH=$(npm root -g) node ferramentas/servicos/testes/tela.js [pasta das capturas] */
'use strict';
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), RA = path.join(__dirname, '../../..'), SAI = process.argv[2] || '/tmp/capturas-servicos'; fs.mkdirSync(SAI, { recursive: true });
const W = 'https://was-mapa-dados.albertoandrich.workers.dev/', SITE = 'https://www.worldadventuresociety.org', LG = ['pt', 'en', 'es', 'fr'];
const PG = { calc: ['adventure-calculators', 'was-calculadoras', 'v1/calculadoras/calculadoras-1.0.1.js', ''], saude: ['travel-health', 'was-saude', 'v1/saude/saude-1.0.6.js', '#guia-mordida-raiva'], emer: ['emergency-numbers', 'was-emergencia', 'v1/emergencia/emergencia-1.0.3.js', '?pais=ca'], plano: ['trip-plan', 'was-plano', 'v1/plano/plano-1.0.2.js', ''] };
let mal = 0, n = 0; function ok(t, c, x) { n++; if (!c) { mal++; console.log('FALHOU', t, x === undefined ? '' : x); } }
(async () => {
  const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  for (const larg of [390, 1440]) for (const tema of ['escuro', 'claro']) for (const g of LG) for (const k in PG) {
    const [end, id, js, extra] = PG[k], ctx = await b.newContext({ viewport: { width: larg, height: 900 } }), p = await ctx.newPage(), er = [], pedidos = [], t = `${k} ${g} ${tema} ${larg}`;
    p.on('pageerror', e => er.push(e.message)); p.on('console', m => { if (m.type() === 'error') er.push(m.text()); });
    await ctx.route('**/*', r => {
      const u = r.request().url();
      if (u.startsWith(W)) { const f = path.join(RA, new URL(u).pathname); pedidos.push(new URL(u).pathname); return fs.existsSync(f) ? r.fulfill({ path: f, headers: { 'access-control-allow-origin': '*', 'content-type': /json$/.test(f) ? 'application/json' : /js$/.test(f) ? 'text/javascript' : 'image/png' } }) : r.fulfill({ status: 404, body: '' }); }
      if (u.startsWith(SITE)) return r.fulfill({ contentType: 'text/html', body: `<!DOCTYPE html><html lang="${g}"${tema === 'claro' ? ' data-tema="claro"' : ''}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>t</title></head><body style="margin:0"><header class="pg-avex-section" style="padding:16px"><h1 style="font-family:sans-serif;color:${tema === 'claro' ? '#1a1d21' : '#fff'}">${end}</h1></header><section class="dw-section"><div id="${id}"></div></section><script src="${W}${js}" defer></script></body></html>` });
      return r.abort();
    });
    await p.goto(`${SITE}${g === 'pt' ? '' : '/' + g}/${end}${extra}`); await p.waitForTimeout(500);
    if (k === 'calc') {
      const tx = i => p.locator('#cc-r' + i).innerText(), er1 = i => p.locator('#cc-e-' + i).isVisible();
      const base = await tx(3); ok(t + ' começa em 4 noites', (await p.locator('#cc-r3 li').count()) === 4);
      for (const s of ['3.650', '3,650', '3 650', '3.650 m']) { await p.fill('#cc-a1', s); ok(`${t} "${s}"`, (await tx(3)) === base && !(await er1('a1'))); }
      for (const s of ['3,5', '3.65', '', 'abc', '9000', '36']) { await p.fill('#cc-a1', s); ok(`${t} "${s}" sem resultado`, (await er1('a1')) && !(await p.locator('#cc-r3 .cc-g').count())); }
      await p.locator('#cc-a1').blur(); if (g === 'pt' || g === 'fr') await p.screenshot({ path: `${SAI}/calc-erro-${g}-${tema}-${larg}.png` });
      await p.click('[data-m="3350"]'); ok(t + ' botão Cusco', (await p.locator('#cc-r3 li').count()) === 4 && !(await er1('a1')));
      await p.selectOption('#cc-cl', '2'); await p.selectOption('#cc-qm', '2'); await p.fill('#cc-su', '1.200'); ok(t + ' avisos aparecem', (await p.locator('#cc-r1 .cc-x').count()) > 0 && (await p.locator('#cc-r2 .cc-x').count()) > 1);
    }
    if (k === 'saude') { ok(t + ' 8 guias', (await p.locator('.sv-gi').count()) === 8); ok(t + ' raiva aberta', await p.locator('#sv-c-mordida-raiva').isVisible()); ok(t + ' pede guias-2', pedidos.includes('/v1/saude/guias-2.json') && !pedidos.includes('/v1/saude/guias.json')); ok(t + ' liga para emergência', (await p.locator('#sv-c-mordida-raiva a[href$="/emergency-numbers"]').count()) === 1); }
    if (k === 'emer') {
      ok(t + ' Canadá com 5 regiões', (await p.locator('[data-campo="resgate_mar"] .er-rg').count()) === 5); ok(t + ' pede paises-3', pedidos.includes('/v1/emergencia/paises-3.json') && !pedidos.includes('/v1/emergencia/paises.json'));
      if (g === 'pt') { await p.screenshot({ path: `${SAI}/emer-ca-${tema}-${larg}.png`, fullPage: true }); await p.goto(`${SITE}/${end}?pais=ye`); await p.waitForTimeout(400); ok(t + ' Iêmen 191 e 199', (await p.locator('[data-campo="ambulancia"] a').allInnerTexts()).join() === '191,199'); }
    }
    if (k === 'plano') { await p.selectOption('#pl-pais', 'ca'); await p.waitForTimeout(100); const f = await p.locator('.pl-folha').innerText(); ok(t + ' região no plano', f.includes('1 800 563 2444 (') && pedidos.includes('/v1/plano/telefones-2.json'), f.slice(0, 200)); }
    ok(t + ' sem rolagem lateral', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), await p.evaluate(() => document.documentElement.scrollWidth));
    /* contraste do texto visível: 4,5 (ou 3 para letra grande) */
    const ruim = await p.evaluate(ID => {
      const c = s => (s.match(/[\d.]+/g) || []).map(Number), l = a => { const [r, g, b] = a.map(v => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; }, o = [];
      document.querySelectorAll('#' + ID + ' *').forEach(e => { if (!e.offsetParent || ![...e.childNodes].some(x => x.nodeType === 3 && x.nodeValue.trim()) || e.closest('svg,option')) return; let f = e, bg; do { bg = c(getComputedStyle(f).backgroundColor); f = f.parentElement; } while (f && bg.length > 3 && bg[3] === 0); const s = getComputedStyle(e), a = l(c(s.color).slice(0, 3)), d = l(bg.slice(0, 3)), k = (Math.max(a, d) + .05) / (Math.min(a, d) + .05), min = parseFloat(s.fontSize) >= 24 ? 3 : 4.5; if (k < min) o.push(e.className + ' ' + k.toFixed(2) + ' ' + e.textContent.slice(0, 30)); }); return o.slice(0, 5);
    }, id); ok(t + ' contraste', !ruim.length, ruim);
    const tl = er.filter(x => !/404/.test(x)); ok(t + ' sem erro de script', !tl.length, tl);
    if (g === 'pt' || g === 'fr') await p.screenshot({ path: `${SAI}/${k}-${g}-${tema}-${larg}.png`, fullPage: k !== 'plano' });
    await ctx.close();
  }
  await b.close(); console.log(`${n - mal} de ${n} verificações de tela certas; capturas em ${SAI}`); process.exit(mal ? 1 : 0);
})();
