// Testa a cópia das páginas na borda (worker/porteiro.js, função pagina). node ferramentas/robos/copia_teste.mjs
import { pagina } from '../../worker/porteiro.js';
let n = 0, modo = 'ok', ok = 0, ruim = 0; const cofre = { m: new Map(), async match(q) { const x = this.m.get(q.url); return x && x.clone(); }, async put(q, r) { this.m.set(q.url, r); } };
globalThis.fetch = async q => { n++; if (modo === 'cai') throw new Error('fora'); const u = q.url || q; if (modo === '503') return new Response('x', { status: 503 });
  if (/nada/.test(u)) return new Response('404', { status: 404, headers: { 'content-type': 'text/html' } }); if (/foto/.test(u)) return new Response('b', { headers: { 'content-type': 'image/png' } });
  return new Response('<p>' + n, { headers: { 'content-type': 'text/html; charset=utf-8', 'set-cookie': 'a=1', vary: 'x' } }); };
const W = 'https://www.worldadventuresociety.org', T = 1e12, v = async (p, t = T, o = {}) => { const q = new Request(W + p, o); return pagina(q, new URL(q.url), null, t, cofre); };
const c = (nome, x) => { x ? ok++ : (ruim++, console.log('FALHOU', nome)); };
let r = await v('/en/a'); c('nova', r.headers.get('x-was-copia') === 'nova' && n === 1 && await r.text() === '<p>1');
r = await v('/en/a?utm_source=ig&fbclid=9', T + 1e3); c('guardada com marca de campanha', r.headers.get('x-was-copia') === 'guardada' && n === 1 && await r.text() === '<p>1'); c('sem cookie nem hora', !r.headers.get('set-cookie') && !r.headers.get('x-was-hora'));
r = await v('/en/a', T + 601e3); c('renova depois de 10 min', r.headers.get('x-was-copia') === 'nova' && n === 2);
modo = '503'; r = await v('/en/a', T + 2e6); c('socorro no 503', r.status === 200 && r.headers.get('x-was-copia') === 'socorro' && await r.text() === '<p>2');
modo = 'cai'; r = await v('/en/a', T + 2e6); c('socorro na queda', r.headers.get('x-was-copia') === 'socorro'); let e = 0; try { await v('/en/nova', T); } catch { e = 1; } c('sem cópia, erro segue', e === 1);
modo = 'ok'; cofre.m.clear(); for (const p of ['/nada', '/foto', '/search?query=x', '/en/search', '/a?p_page=2']) { await v(p); c('não guarda ' + p, cofre.m.size === 0); }
await v('/a', T, { method: 'POST', body: 'x' }); c('POST não guarda', cofre.m.size === 0); await v('/a', T, { method: 'HEAD' }); c('HEAD não guarda', cofre.m.size === 0);
console.log('ok', ok, 'falhas', ruim); process.exit(ruim ? 1 : 0);
