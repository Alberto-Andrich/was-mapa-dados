// Base do ensaio da virada: sobe o Worker INTEIRO de hoje (worker/index.js e vizinhos, sem cópia) no simulador da Cloudflare (miniflare), com relógio falso e um Webflow de mentira.
// Nada sai para a internet. Única troca no código: o HASH do link secreto vira o de uma chave de ensaio. MF = pasta onde está node_modules/miniflare (padrão /tmp/mf).
import fs from 'node:fs'; import path from 'node:path'; import { createHash } from 'node:crypto'; import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
export const AQUI = path.dirname(fileURLToPath(import.meta.url)), RAIZ = path.resolve(AQUI, '../..');
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '/tmp/mf'), 'x.js'))('miniflare');
export { R };
export const W = 'https://www.worldadventuresociety.org', CHAVE = 'ensaio-da-virada', H0 = Date.UTC(2026, 11, 31, 23, 59, 0);
export const HORAS = { '1 min antes': H0 - 60000, '1 s antes': H0 - 1000, 'no segundo': H0, '1 min depois': H0 + 60000, '1 h depois': H0 + 3600000, '1/1/2027 meio-dia': Date.UTC(2027, 0, 1, 15, 0, 0) };
export const LGS = ['', '/en', '/es', '/fr'];
export const GENTE = { 'user-agent': 'Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36', 'accept-language': 'pt-BR,pt;q=0.9', accept: 'text/html', 'sec-fetch-mode': 'navigate', 'sec-fetch-dest': 'document', 'sec-fetch-site': 'none' };
const PASTA = process.env.WORKER || path.join(RAIZ, 'worker');
// página como o Webflow a entrega, em resumo: título, descrição, etiqueta de foto vazia, cabeçalho e corpo com o endereço pedido
export const pagWebflow = (p, cab = '') => '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>PORTAL ' + p + '</title><meta name="description" content="d"><meta content="" property="og:image">' + cab + '</head><body><header class="pg-avex-section"></header><h1>PORTAL ' + p + '</h1></body></html>';

export async function sobe({ webflow, api, env = {} } = {}) {
  const idas = [];
  const outbound = async q => {
    const u = new URL(q.url); idas.push({ m: q.method, h: u.hostname, p: u.pathname, q: u.search, ua: q.headers.get('user-agent') });
    if (/^api(-cdn)?\.webflow\.com$/.test(u.hostname)) return api ? api(q, u) : new R('{"items":[],"pagination":{"total":0}}', { headers: { 'content-type': 'application/json' } });
    if (webflow) { const r = await webflow(q, u); if (r) return r; }
    return new R(pagWebflow(u.pathname), { headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'max-age=0, must-revalidate' } });
  };
  const ler = f => fs.readFileSync(path.join(PASTA, f), 'utf8');
  const hash = createHash('sha256').update(CHAVE).digest('hex');
  const mods = fs.readdirSync(PASTA).filter(f => f.endsWith('.js')).map(f => { let c = ler(f); if (f === 'porteiro.js') { const n = c.replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${hash}'`); if (n === c) throw new Error('HASH não encontrado'); c = n; } return { type: 'ESModule', path: f, contents: c }; });
  // relógio: cada pedido traz a hora que vale para ele (x-relogio). Os sec-fetch-* e o referer viajam com outro nome, porque o fetch do Node impõe os seus.
  const casca = `import w from './index.js'; export { ContagemWAS } from './index.js'; const real = Date.now.bind(Date); let dif = 0; Date.now = () => real() + dif;
  export default { async fetch(q, env, ctx) { const h = new Headers(q.headers), t = Number(h.get('x-relogio') || 0); dif = t ? t - real() : 0; h.delete('x-relogio'); for (const [k, v] of [...h]) if (k.startsWith('x-h-')) { h.set(k.slice(4), v); h.delete(k); }
    if (!q.headers.has('x-h-sec-fetch-mode')) for (const k of ['sec-fetch-mode', 'sec-fetch-dest', 'sec-fetch-site']) if (!q.headers.has('x-h-' + k)) h.delete(k);
    let n = new Request(q, { headers: h }); const c = q.headers.get('x-pais'); h.delete('x-pais'); n = new Request(n, { headers: h, cf: { country: c || 'BR' } });
    Object.defineProperty(n, 'cf', { value: { country: c || 'BR' } });
    return w.fetch(n, env, ctx); } }`;
  const mf = new Miniflare({ modules: [{ type: 'ESModule', path: 'casca.js', contents: casca }, ...mods], compatibilityDate: '2026-07-30', cf: false, bindings: env,
    durableObjects: { CONTAS: { className: 'ContagemWAS', useSQLite: true } },
    serviceBindings: { ASSETS: async q => { const p = path.join(RAIZ, decodeURIComponent(new URL(q.url).pathname)); return p.startsWith(path.join(RAIZ, 'v1')) && fs.existsSync(p) && fs.statSync(p).isFile() ? new R(fs.readFileSync(p)) : new R('404', { status: 404 }); } },
    outboundService: outbound });
  const pede = async (p, t, o = {}) => {
    const h = { 'x-relogio': String(t), 'x-pais': o.pais || 'BR' };
    for (const [k, v] of Object.entries({ ...GENTE, ...(o.h || {}) })) if (v != null) h[/^(sec-fetch-|referer)/.test(k) ? 'x-h-' + k : k] = v;
    const r = await mf.dispatchFetch(p.startsWith('http') ? p : W + p, { method: o.m || 'GET', headers: h, redirect: 'manual', body: o.corpo });
    const c = k => r.headers.get(k); return { s: r.status, l: c('location'), cc: c('cache-control'), copia: c('x-was-copia'), rb: c('x-robots-tag'), etag: c('etag'), ck: c('set-cookie'), c, t: await r.text() };
  };
  return { mf, pede, idas };
}
export function placar() { let bom = 0, ruim = 0; const f = []; return { ok(n, c, x = '') { if (c) bom++; else { ruim++; f.push(n + (x !== '' ? ' | ' + x : '')); if (ruim <= 40) console.log('  FALHOU', n, x); } return c; }, fim(t) { console.log(`${t}: ${bom} certos, ${ruim} falhas`); return ruim; } }; }
