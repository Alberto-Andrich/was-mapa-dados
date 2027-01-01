// Ensaio do Worker inteiro no simulador da Cloudflare (miniflare), com o pacote real que o wrangler montou. Antes: sh monta.sh
// Nada sai para a internet: o Webflow é de mentira. Uso: node teste.mjs [--telas]
import fs from 'fs'; import path from 'path'; import assert from 'assert'; import crypto from 'crypto'; import { createRequire } from 'module'; import { fileURLToPath } from 'url';
const T = process.env.PAINEL_TMP || '/tmp/painel-dev', { Miniflare, Response } = createRequire(T + '/')('miniflare4'), AQUI = path.dirname(fileURLToPath(import.meta.url));
let cod = fs.readFileSync(T + '/pacote/index.js', 'utf8');
const CHAVE = crypto.randomBytes(12).toString('hex'), HASH = crypto.createHash('sha256').update(CHAVE).digest('hex'); // link secreto de mentira, só deste ensaio
const velho = cod.match(/HASH = "([0-9a-f]{64})"/); assert(velho); cod = cod.replace(velho[1], HASH);
const reAb = /ABERTURA = Date\.UTC\(2026, 11, 31, 23, 59, 0\)/; assert(reAb.test(cod));
const W = 'https://www.worldadventuresociety.org', PAG = '<!doctype html><html><head><title>x</title></head><body><h1>Oi</h1></body></html>';
const sobe = (aberto, extra = {}, troca = c => c) => new Miniflare({ modules: true, script: troca(cod.replace(reAb, aberto ? 'ABERTURA = 1' : 'ABERTURA = 9e12')), compatibilityDate: '2026-08-01', cf: false,
  durableObjects: { CONTAS: { className: 'ContagemWAS', useSQLite: true } }, serviceBindings: { ASSETS: () => new Response('arquivo') },
  outboundService: r => { const p = new URL(r.url).pathname; return p === '/quebra' ? new Response('x', { status: 500 }) : p === '/nada' ? new Response(PAG, { status: 404, headers: { 'content-type': 'text/html' } }) : new Response(PAG, { headers: { 'content-type': 'text/html; charset=utf-8' } }); }, ...extra });
const CHROME = 'Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36';
const gente = (o = {}) => ({ 'user-agent': CHROME, 'accept-language': 'pt-BR,pt;q=0.9', 'sec-fetch-mode': 'navigate', 'sec-fetch-dest': 'document', 'sec-fetch-site': 'none', accept: 'text/html', ...o });
const vai = (m, p, h = gente(), cf = { country: 'BR', asOrganization: 'Claro NXT' }, o = {}) => m.dispatchFetch(p.startsWith('http') ? p : W + p, { headers: h, redirect: 'manual', cf, ...o });
const dorme = ms => new Promise(r => setTimeout(r, ms)); let n = 0; const ok = (c, t) => { assert(c, t); n++; console.log('ok', t); };
const form = (m, p, dados, h = {}) => vai(m, p, gente({ 'content-type': 'application/x-www-form-urlencoded', origin: W, 'sec-fetch-site': 'same-origin', ...h }), undefined, { method: 'POST', body: new URLSearchParams(dados).toString() });
const SENHA = crypto.randomBytes(12).toString('hex');

/* 1. antes da abertura */
let m = sobe(false), r = await vai(m, '/');
ok(r.status === 200 && (await r.text()).includes('/porta/inscrito'), 'teaser abre e avisa a inscrição');
await vai(m, '/en', gente({ referer: 'https://l.instagram.com/' , 'sec-fetch-site': 'cross-site' }), { country: 'US' });
await vai(m, '/', gente({ 'user-agent': 'WhatsApp/2.24 A' })); await vai(m, '/', gente({ 'user-agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)' }));
r = await vai(m, '/world/expeditions'); ok(r.status === 302, 'página interna continua escondida antes da abertura');
await vai(m, '/wp-login.php', gente({ 'user-agent': 'curl/8' }));
r = await vai(m, '/porta/painel'); let t = await r.text();
ok(r.status === 200 && t.includes('Crie a senha') && t.includes('name="chave"') && r.headers.get('x-robots-tag').includes('noindex') && r.headers.get('cache-control').includes('no-store'), 'sem senha criada: pede o link secreto; fora do Google e sem cópia');
r = await vai(m, '/porta/painel/dados.json'); ok(r.status === 401 && !(await r.text()).includes('total'), 'números negados a quem não entrou');
r = await form(m, '/porta/painel', { senha: SENHA, outra: SENHA, chave: 'errada' }); ok(r.status === 403, 'sem o link secreto ninguém cria a senha');
r = await form(m, '/porta/painel', { senha: SENHA, outra: SENHA, chave: CHAVE }, { origin: 'https://mau.exemplo' }); ok(r.status === 403, 'pedido vindo de outro site é negado');
r = await form(m, '/porta/painel', { senha: 'curta', outra: 'curta', chave: CHAVE }); ok(r.status === 400, 'senha curta é recusada');
r = await form(m, '/porta/painel', { senha: SENHA, outra: SENHA, chave: W + '/porta/' + CHAVE }); const bis = r.headers.get('set-cookie') || '';
ok(r.status === 303 && /HttpOnly; Secure; SameSite=Lax/.test(bis), 'com o link secreto a senha é criada e a sessão abre'); const cok = bis.split(';')[0];
r = await form(m, '/porta/painel', { senha: 'outra senha comprida', outra: 'outra senha comprida', chave: CHAVE }); ok(r.status === 401, 'depois de criada, o link secreto não troca a senha');
await dorme(1500); const le = async (mm, c = cok, q = '') => (await vai(mm, '/porta/painel/dados.json' + q, gente({ cookie: c }))).json();
let d = await le(m);
ok(d.total.visitas === 2 && d.total.paginas === 2 && d.total.robo === 3, 'teaser: 2 visitas e 3 robôs, separados');
ok(d.topos.pagina.itens[0].k === 'teaser' && d.topos.origem.itens.some(x => x.k === 'Instagram') && d.topos.pais.itens.some(x => x.k === 'US'), 'página, origem e país certos');
r = await vai(m, '/porta/inscrito', gente({ origin: W, 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'no-cors', 'sec-fetch-dest': 'empty' }), undefined, { method: 'POST', body: 'teaser' }); ok(r.status === 204, 'aviso de inscrição aceito');
await vai(m, '/porta/inscrito', gente({ origin: 'https://mau.exemplo' }), undefined, { method: 'POST', body: 'teaser' });
d = await le(m); ok(d.total['inscrito-teaser'] === 1, 'inscrição contada uma vez; a de outro site, não');
r = await vai(m, '/porta/' + CHAVE); ok(r.status === 302 && /was_porta/.test(r.headers.get('set-cookie')), 'o link secreto continua funcionando');
r = await vai(m, 'https://worldadventuresociety.org/porta/painel'); ok(r.status === 301, 'sem www: vai para o endereço certo');
for (let i = 0; i < 22; i++) r = await form(m, '/porta/painel', { senha: 'chute ' + i }); ok(r.status === 429, 'depois de 20 chutes a porta trava por 15 minutos');
r = await vai(m, '/porta/painel', gente({ cookie: cok })); t = await r.text(); ok(t.includes('data-modo="real"') && /script-src 'nonce-/.test(r.headers.get('content-security-policy')), 'quem já entrou continua dentro, no modo real'); await m.dispose();

/* 2. depois da abertura */
m = sobe(true); r = await form(m, '/porta/painel', { senha: SENHA, outra: SENHA, chave: CHAVE }); const c2 = r.headers.get('set-cookie').split(';')[0];
r = await vai(m, '/world/expeditions?utm_source=whatsapp'); ok(r.status === 200 && (await r.text()).includes('<h1>Oi</h1>'), 'portal aberto: a página sai');
await vai(m, '/es/destinations/petra', gente({ referer: W + '/es', 'sec-fetch-site': 'same-origin' }), { country: 'AR' });
await vai(m, '/destinations/petra', gente({ referer: 'https://www.google.com/', 'sec-fetch-site': 'cross-site', 'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Version/19.0 Safari/605.1.15' }), { country: 'FR' });
await vai(m, '/world/expeditions', gente({ 'sec-fetch-dest': 'empty', 'sec-fetch-mode': 'cors' })); await vai(m, '/world/expeditions', gente({ 'sec-purpose': 'prefetch' }));
await vai(m, '/world/expeditions', gente({ cookie: 'was_porta=x' })); await vai(m, '/world/expeditions', gente(), { country: 'US', asOrganization: 'Amazon.com' });
await vai(m, '/world/expeditions', gente({ 'user-agent': 'GPTBot/1.2' })); await vai(m, '/nada'); await vai(m, '/content/library?utm_source=fulano@exemplo.com&email=a@b.c');
await dorme(1500); d = await le(m, c2);
ok(d.total.visitas === 3 && d.total.paginas === 4, 'clique dentro do site é página, não é visita nova; script, prévia do navegador e erro 404 ficam fora');
ok(d.total.equipe === 1 && d.total.suspeito === 1 && d.total.robo === 1, 'equipe, servidor alugado e robô em contas separadas');
ok(d.topos.pagina.itens.find(x => x.k === '/destinations/petra').n === 2 && d.topos.lingua.itens.some(x => x.k === 'es'), 'a mesma página soma as línguas; a língua conta à parte');
ok(d.topos.origem.itens.some(x => x.k === 'WhatsApp') && d.topos.origem.itens.some(x => x.k === 'Google'), 'WhatsApp com marca e Google reconhecidos');
const cru = JSON.stringify(d); ok(!/fulano|a@b|Claro|Amazon|Mozilla|\d+\.\d+\.\d+\.\d+/.test(cru), 'nenhum e-mail, rede, navegador ou IP guardado');
/* carga: 1.500 pedidos quase juntos */
await dorme(5200); const antes = (await le(m, c2)).total.paginas; for (let i = 0; i < 15; i++) await Promise.all(Array.from({ length: 100 }, () => vai(m, '/').then(x => x.arrayBuffer())));
await dorme(6500); d = await le(m, c2); ok(d.total.paginas - antes === 1500 && !d.total.perdida, '1.500 páginas em rajada, 1.500 contadas'); await m.dispose();

/* 3. a contagem quebrada nunca derruba a página */
const falha = async (nome, extra, troca) => { const x = sobe(true, extra, troca), t0 = Date.now(), a = await vai(x, '/world/expeditions'), b = await a.text(), ms = Date.now() - t0; ok(a.status === 200 && b.includes('Oi') && ms < 1500, nome + ` (página em ${ms} ms)`); for (let i = 0; i < 5; i++) assert((await vai(x, '/')).status === 200); await dorme(1300); assert((await vai(x, '/')).status === 200); await x.dispose(); };
const muda = (de, para) => c => { assert(c.includes(de), de); return c.replace(de, para); };
await falha('sem o cofre ligado', { durableObjects: {} });
await falha('cofre dá erro', {}, muda('if (rota === "soma")', 'if (rota === "soma") throw new Error("x"); if (rota === "soma")'));
await falha('cofre trava e não responde', {}, muda('if (rota === "soma")', 'if (rota === "soma") await new Promise(r => setTimeout(r, 20000)); if (rota === "soma")'));
await falha('erro dentro da própria contagem', {}, muda('function quem(req) {', 'function quem(req) { throw new Error("x");'));
/* 4. quanto a contagem acrescenta */
const mede = async troca => { const x = sobe(true, {}, troca); for (let i = 0; i < 50; i++) await (await vai(x, '/')).arrayBuffer(); const v = []; for (let i = 0; i < 400; i++) { const a = performance.now(); await (await vai(x, '/')).arrayBuffer(); v.push(performance.now() - a); } await x.dispose(); v.sort((a, b) => a - b); return v[200]; };
const com = await mede(c => c), sem = await mede(muda('LIGADA = true', 'LIGADA = false')); console.log(`tempo mediano por página no simulador: sem contar ${sem.toFixed(2)} ms, contando ${com.toFixed(2)} ms`);
console.log(n + ' conferências certas'); 
if (process.argv.includes('--telas')) { // painel de verdade, servido pelo Worker, com visitas de ensaio
  const { chromium } = createRequire('/opt/npm-tools/node_modules/')('playwright'), b = await chromium.launch(); m = sobe(false); let criou = false;
  for (const [nome, w, h, tema] of [['computador-claro', 1280, 900, 'light'], ['celular-escuro', 390, 844, 'dark']]) {
    const c = await b.newContext({ viewport: { width: w, height: h }, colorScheme: tema, ignoreHTTPSErrors: true, timezoneId: 'America/Sao_Paulo' }), p = await c.newPage(), er = []; p.on('pageerror', e => er.push(e.message)); p.on('console', x => x.type() === 'error' && er.push(x.text()));
    await c.route('**/*', async q => { const a = q.request(), z = await vai(m, a.url(), { ...(await a.allHeaders()), 'accept-language': 'pt-BR', ...(a.method() === 'POST' ? { origin: W } : {}) }, undefined, { method: a.method(), body: a.postData() || undefined }), hs = Object.fromEntries(z.headers); const sc = hs['set-cookie']; if (sc) { const [k, v] = sc.split(';')[0].split('='); if (v) await c.addCookies([{ name: k, value: v, domain: 'www.worldadventuresociety.org', path: '/porta/painel', httpOnly: true, secure: true, sameSite: 'Lax' }]); delete hs['set-cookie']; }
      if (z.status === 303) return q.fulfill({ status: 200, contentType: 'text/html', body: '<meta http-equiv="refresh" content="0;url=/porta/painel">' }); return q.fulfill({ status: z.status, headers: hs, body: Buffer.from(await z.arrayBuffer()) }); });
    await p.goto(W + '/porta/painel'); await p.screenshot({ path: AQUI + '/../telas/' + (criou ? 'senha-' : 'criar-senha-') + nome + '.png' }); if (!criou) { await p.fill('[name=chave]', CHAVE); await p.fill('[name=outra]', SENHA); criou = true; } await p.fill('[name=senha]', SENHA); await p.click('button'); await p.waitForSelector('#nums b', { timeout: 8000 }); await p.waitForTimeout(500);
    const v = await p.evaluate(() => ({ modo: document.documentElement.dataset.modo, faixa: getComputedStyle(document.querySelector('.exemplo')).display, selos: [...document.querySelectorAll('.selo')].filter(e => e.offsetParent).length, estado: document.getElementById('estado').textContent }));
    assert(v.modo === 'real' && v.faixa === 'none' && v.selos === 0); assert.deepEqual(er, []); console.log('tela real', nome, v.estado); await p.screenshot({ path: AQUI + '/../telas/real-vazio-' + nome + '.png', fullPage: true }); await c.close(); }
  await b.close(); await m.dispose();
}
process.exit(0);
