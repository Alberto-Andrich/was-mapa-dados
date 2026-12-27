// Parte 1 e 3: antes = teaser, depois = portal, em cada tipo de página e nas 4 línguas; robots, mapa do site, noindex, canonical, hreflang. Uso: node 1_virada.mjs
import fs from 'node:fs'; import { sobe, placar, HORAS, H0, LGS, W, CHAVE, RAIZ, GENTE, R, pagWebflow } from './base.mjs';
const itens = JSON.parse(fs.readFileSync(RAIZ + '/v1/busca/indice.json')).itens, tem = new Set(itens.map(x => x.p));
const TIPOS = { home: '/', guia: '/destinations/petra', explorador: '/explorers/james-chuma', aventureiro: '/aventureiros-e-exploradores/al-andrich', reportagem: '/world/pantanal', galeria: '/galerias/antarctica', 'série (lista)': '/survivors', 'série (caso)': '/survivors/hms-wager', tribunal: '/court-of-history', radar: '/radar', 'radar (nota)': '/radar/coral-bleaching-forecast-2027', 'histórico': '/about/activity-history', 'histórico (item)': '/historico-de-atividades/diretoria-da-world-adventure-society-assina-ata-constitutiva', 'plantão': '/news-now', lives: '/lives', 'o que fazemos': '/about/what-we-do', 'fim do mundo': '/world/where-is-the-end-of-the-world', mapa: '/world/adventure-map', livro: itens.find(x => x.p.startsWith('/indicacoes-de-literatura/')).p, filme: '/films/chang', 'história': '/historias/caiaque-vs-lava', autor: '/autores/arthur-simoes', 'país': '/paises/argentina' };
const { ok, fim } = placar();
for (const [t, p] of Object.entries(TIPOS)) ok('existe no índice: ' + t + ' ' + p, tem.has(p));
const hl = p => ['pt-BR', 'en', 'es', 'fr'].map((l, i) => `<link rel="alternate" hreflang="${l}" href="${W}${LGS[i]}${p === '/' && i ? '' : p}">`).join('');
const xml = '<?xml version="1.0"?><urlset>' + [...itens.map(x => x.p), '/world/huni-kuin', '/membership/plans', '/checkout', '/temas/mergulho', '/staff/ed', '/search'].flatMap(p => LGS.map(l => `<url><loc>${W}${l}${p === '/' && l ? '' : p}</loc></url>`)).join('\n') + '</urlset>';
const { mf, pede, idas } = await sobe({ webflow: (q, u) => u.pathname === '/sitemap.xml' ? new R(xml, { headers: { 'content-type': 'application/xml' } }) : new R(pagWebflow(u.pathname, hl(u.pathname.replace(/^\/(en|es|fr)(?=\/|$)/, '') || '/')), { headers: { 'content-type': 'text/html; charset=utf-8', etag: '"wf"', 'cache-control': 'max-age=0' } }) });
const lang = { '': 'pt-BR', '/en': 'en', '/es': 'es', '/fr': 'fr' };
try {
  for (const [nome, t] of Object.entries(HORAS)) { const antes = t < H0;
    for (const [tipo, p] of Object.entries(TIPOS)) for (const l of LGS) {
      const u = l + (p === '/' && l ? '' : p), r = await pede(u, t), q = nome + ' · ' + tipo + ' · ' + (l || 'pt');
      if (antes) {
        if (p === '/') ok(q, r.s === 200 && r.t.includes('id="wt-hero"') && r.t.includes(`<html lang="${lang[l]}"`) && !r.t.includes('PORTAL'), r.s);
        else ok(q, r.s === 302 && r.l === (l || '/') && r.cc === 'no-store', r.s + ' ' + r.l);
      } else {
        ok(q, r.s === 200 && r.t.includes('PORTAL ' + u) && !r.t.includes('wt-hero'), r.s + ' ' + r.l);
        ok(q + ': sem noindex', !r.rb && !/noindex/i.test(r.t), r.rb || 'no código');
        ok(q + ': canonical', r.t.split('rel="canonical"').length === 2 && r.t.includes(`<link rel="canonical" href="${W}${u}">`));
        ok(q + ': hreflang do Webflow passa inteiro', r.t.split('hreflang=').length === 5);
        ok(q + ': medição de verdade, não a de ensaio', r.t.includes('/v1/site/medicao-') && !r.t.includes('data-ensaio'));
        ok(q + ': guarda no navegador curta', p === '/' && !l ? r.cc === 'private, no-cache' : r.cc === 'public, max-age=60', r.cc);
        if (tipo === 'fim do mundo') ok(q + ': texto inteiro no código', r.t.includes('id="was-fim-do-mundo"'));
      } }
    // robots e mapa do site
    let r = await pede('/robots.txt', t); ok(nome + ' · robots', r.s === 200 && /Sitemap: https:\/\/www\.worldadventuresociety\.org\/sitemap\.xml/.test(r.t) && (antes ? !/GPTBot/.test(r.t) : /GPTBot/.test(r.t)) && !/User-agent: \*\s*\nDisallow: \/\s*(\n|$)/.test(r.t));
    r = await pede('/sitemap.xml', t); const n = r.t.split('<loc>').length - 1;
    ok(nome + ' · mapa do site', r.s === 200 && (antes ? n === 4 : n > 7000 && !/huni-kuin|membership|checkout|\/temas\/|staff\/ed<|\/search</.test(r.t)), n + ' endereços'); if (!antes && t === H0) console.log('  mapa do site depois:', n, 'endereços de', xml.split('<loc>').length - 1, 'recebidos');
    r = await pede('/rss.xml', t); ok(nome + ' · RSS', antes ? r.s === 302 : r.s === 200 && r.t.includes('<rss'), r.s);
    // robôs: Google sempre entra; cópia para IA só é barrada depois
    r = await pede('/en', t, { h: { 'user-agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)', 'accept-language': null } }); ok(nome + ' · Googlebot em /en', r.s === 200 && !r.rb);
    r = await pede('/', t, { pais: 'US', h: { 'user-agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)', 'accept-language': null } }); ok(nome + ' · Googlebot em / fica em português', r.s === 200);
    r = await pede('/', t, { pais: 'US', h: { 'user-agent': 'WhatsApp/2.24 A', 'accept-language': null } }); ok(nome + ' · prévia do WhatsApp', r.s === 200);
    r = await pede('/lives', t, { h: { 'user-agent': 'GPTBot/1.2' } }); ok(nome + ' · GPTBot', r.s === (antes ? 302 : 403), r.s);
    // entrada pelo país
    for (const [pais, al, para] of [['BR', 'pt-BR', null], ['US', 'en-US', '/en'], ['AR', 'es-AR', '/es'], ['FR', 'fr-FR', '/fr'], ['JP', 'ja', '/en'], ['PT', 'pt-PT', null]]) { r = await pede('/', t, { pais, h: { 'accept-language': al } }); ok(nome + ' · entrada de ' + pais, para ? r.s === 302 && r.l === para && /no-store/.test(r.cc) : r.s === 200, r.s + ' ' + r.l); }
    // sem www, http, en. e pt.
    for (const [u, para] of [['https://worldadventuresociety.org/lives', W + '/lives'], ['http://www.worldadventuresociety.org/lives', W + '/lives'], ['https://en.worldadventuresociety.org/lives', W + '/en/lives'], ['https://pt.worldadventuresociety.org/lives', W + '/lives']]) { r = await pede(u, t); ok(nome + ' · ' + u, r.s === 301 && r.l === para, r.s + ' ' + r.l); }
  }
  // link secreto
  let r = await pede('/porta/' + CHAVE, H0 - 60000); ok('link secreto antes: entra', r.s === 302 && /was_porta=/.test(r.ck || ''));
  const ck = { cookie: 'was_porta=' + CHAVE }; r = await pede('/lives', H0 - 60000, { h: ck }); ok('com o link secreto, antes: portal, fora do Google', r.s === 200 && r.t.includes('PORTAL') && /noindex/.test(r.rb));
  r = await pede('/lives', H0, { h: ck }); ok('com o link secreto, depois: igual ao público', r.s === 200 && !r.rb && r.cc === 'public, max-age=60', r.rb);
  const n0 = idas.length; r = await pede('/porta/' + CHAVE, H0 + 60000); ok('link secreto DEPOIS da abertura leva ao portal', r.s === 302 && r.l === '/', r.s + '; o endereço com a chave foi mandado ao Webflow: ' + idas.slice(n0).some(x => x.p.includes(CHAVE)));
  r = await pede('/porta/sair', H0 + 60000); ok('/porta/sair depois da abertura leva ao portal', r.s === 302, r.s);
  r = await pede('/porta/painel', H0 + 60000); ok('painel de visitas depois da abertura', r.s === 200 && /noindex/.test(r.rb));
} finally { await mf.dispose(); }
process.exitCode = fim('virada') ? 1 : 0;
