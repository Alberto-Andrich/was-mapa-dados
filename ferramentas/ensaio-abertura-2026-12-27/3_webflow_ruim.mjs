// Parte 4: Webflow fora do ar, com erro, recusando (429) ou lento, com e sem cópia guardada; pedidos por visitante; pico; listas da home (API do Webflow). Uso: node 3_webflow_ruim.mjs
import { sobe, placar, H0, R, pagWebflow, GENTE, W } from './base.mjs';
const { ok, fim } = placar(); let modo = 'ok', atraso = 0, naApi = 0, limite = Infinity; const dorme = ms => new Promise(r => setTimeout(r, ms));
const { mf, pede, idas } = await sobe({ env: { WEBFLOW_TOKEN: 'de-mentira' },
  webflow: async (q, u) => { if (atraso) await dorme(atraso); if (modo === 'cai') throw new Error('fora do ar'); if (modo !== 'ok') return new R('erro do Webflow', { status: +modo, headers: { 'content-type': 'text/html' } }); return null; },
  api: async (q, u) => { naApi++; if (naApi > limite) return new R('{"code":"too_many_requests"}', { status: 429 }); const tot = { '6b0837c81c01a8c7356ac72e': 509, '6b0837c0a87db1ef502abe95': 304, '64deae254b5dc28b318043cb': 506 }[u.pathname.split('/')[3]] || 60, off = +u.searchParams.get('offset'); return new R(JSON.stringify({ items: Array.from({ length: Math.max(0, Math.min(100, tot - off)) }, (_, i) => ({ id: 'i' + (off + i), fieldData: { slug: 's' + (off + i), name: 'N' + (off + i) } })), pagination: { total: tot } }), { headers: { 'content-type': 'application/json' } }); } });
const T = H0 + 60000, tenta = async (p, t, o) => { try { return await pede(p, t, o); } catch (e) { return { s: 'ERRO SEM RESPOSTA (na Cloudflare: página de erro 1101)', t: '' }; } };
try {
  await pede('/lives', T); // esta tem cópia
  for (const m of ['cai', '500', '503', '429']) { modo = m;
    let r = await tenta('/lives', T + 700000); ok(`Webflow ${m}, página com cópia: segue no ar`, r.s === 200 && ['socorro', 'refazendo'].includes(r.copia), r.s + ' ' + r.copia);
    r = await tenta('/radar', T); ok(`Webflow ${m}, página SEM cópia: página de espera nossa`, /wt-espera|was-espera/.test(r.t), r.s + (r.t ? ' "' + r.t.slice(0, 40) + '"' : ''));
    r = await tenta('/search?query=x', T); ok(`Webflow ${m}, busca: página de espera nossa`, /was-espera/.test(r.t), r.s);
    r = await tenta('/sitemap.xml', T); console.log(`  mapa do site com Webflow ${m}:`, r.s); }
  modo = 'ok'; atraso = 6000; let t0 = Date.now(); let r = await pede('/lives', T + 700000); let d = Date.now() - t0; ok('Webflow lento (6 s), página com cópia de 11 min: não faz o visitante esperar', d < 2500, d + ' ms, ' + r.copia); atraso = 0;
  // pedidos por visitante e pico
  idas.length = 0; for (let i = 0; i < 50; i++) await pede('/galerias/antarctica', T + i * 1000); ok('50 visitas seguidas na mesma página: 1 pedido ao Webflow', idas.length === 1, idas.length);
  atraso = 400; idas.length = 0; await Promise.all(Array.from({ length: 200 }, () => pede('/films/chang', T))); console.log('  200 visitas NO MESMO INSTANTE numa página ainda sem cópia:', idas.length, 'pedidos ao Webflow'); idas.length = 0; await Promise.all(Array.from({ length: 200 }, () => pede('/films/chang', T + 5000))); console.log('  as 200 seguintes:', idas.length); atraso = 0;
  // o que não ganha cópia
  idas.length = 0; for (const p of ['/pagina?x=1', '/search?query=a', '/pagina?utm_source=ig']) { await pede(p, T); await pede(p, T + 1000); } console.log('  duas visitas a cada: com ?x=1, busca, com utm_source:', idas.length, 'pedidos ao Webflow (2 + 2 + 1)');
  // listas da home e dos perfis, na API do Webflow (limite: 120 por minuto no plano CMS ou Business)
  const D = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/', conta = async (u, n = 1) => { naApi = 0; const x = await Promise.all(Array.from({ length: n }, () => pede(D + u, T))); return naApi + ' (' + [...new Set(x.map(y => y.s))].join() + ')'; };
  let soma = 0; for (const u of ['destinos-home-1.json?l=en', 'exploradores-home-1.json?l=en', 'livros-home-1.json?l=en', 'serie-home-1.json?c=perrengues&l=en', 'serie-home-1.json?c=descobertas&l=en', 'contagens-1.json', 'livros-perfil-1.json?s=s1&l=en', 'livros-bib-1.json?l=en', 'aventureiros-frases-1.json?l=en', 'aventureiros-cards-1.json']) { const c = await conta(u); soma += parseInt(c); console.log('  pedidos à API, 1ª visita:', u, c); }
  console.log('  soma, uma língua num ponto da Cloudflare:', soma); console.log('  10 pessoas ao mesmo tempo na lista de destinos em espanhol, sem cópia:', await conta('destinos-home-1.json?l=es', 10));
  limite = 0; r = await pede(D + 'destinos-home-1.json?l=fr', T); console.log('  API recusando, sem cópia:', r.s, r.cc, '(a home usa os 100 itens da própria página)'); limite = Infinity;
} finally { await mf.dispose(); }
process.exitCode = fim('Webflow ruim') ? 1 : 0;
