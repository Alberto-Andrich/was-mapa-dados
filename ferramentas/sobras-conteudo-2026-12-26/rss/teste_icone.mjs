// Aplica o diff numa cópia do porteiro e abre 5 páginas de mentira no miniflare, sem rede. Uso, na raiz do repo: MF=/tmp/mf node ferramentas/sobras-conteudo-2026-12-26/rss/teste_icone.mjs
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { createRequire } from 'node:module';
const { Miniflare } = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js'))('miniflare');
const D = 'ferramentas/sobras-conteudo-2026-12-26/rss', T = fs.mkdtempSync(path.join(os.tmpdir(), 'icone-')); fs.cpSync('worker', T + '/worker', { recursive: true });
execFileSync('patch', ['-p1', '-d', T, '-i', path.resolve(D, 'porteiro-icone.diff')], { stdio: 'inherit' });
const icone = fs.readFileSync(D + '/icone.html', 'utf8').trim();
fs.writeFileSync(T + '/worker/t.js', `import { completa } from './porteiro.js'; import * as rss from './rss.js';
export default { fetch(q) { const u = new URL(q.url); return completa(new Response('<html><head><title>x</title></head><body><footer><a class="footer-iconlink-link" href="https://www.youtube.com/x">y</a>' + ${JSON.stringify(icone)} + '</footer></body></html>', { headers: { 'content-type': 'text/html' } }), u, false, u.searchParams.has('sem') ? null : rss); } };`);
const mods = ['t.js', ...fs.readdirSync(T + '/worker').filter(f => f.endsWith('.js') && f !== 't.js')].map(f => ({ type: 'ESModule', path: T + '/worker/' + f }));
const mf = new Miniflare({ modules: mods, modulesRoot: T + '/worker', compatibilityDate: '2025-01-01' }); let mal = 0;
for (const [p, quer] of [['/', '/rss.xml'], ['/en/films/moana', '/en/rss.xml'], ['/es', '/es/rss.xml'], ['/fr/world/castles', '/fr/rss.xml'], ['/environment', '/rss.xml'], ['/en?sem', null]]) {
  const h = await (await mf.dispatchFetch('https://www.worldadventuresociety.org' + p)).text(), a = h.match(/<a[^>]*data-was-rss[^>]*>/), t = a && a[0].match(/href="([^"]*)"/)[1];
  const ok = (t || null) === quer && h.includes('youtube.com/x'); if (!ok) mal++; console.log(ok ? 'ok  ' : 'ERRO', p, '->', t);
}
await mf.dispose(); fs.rmSync(T, { recursive: true }); console.log(mal ? 'HOUVE FALHA' : 'TUDO CERTO'); process.exit(mal ? 1 : 0);
