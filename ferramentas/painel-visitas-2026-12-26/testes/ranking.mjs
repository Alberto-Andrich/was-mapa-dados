// Ranking de páginas (28/12/2026): somas por período, limite de 50, página de espera à parte, custo, cofre antigo e tela. Antes: sh monta.sh. Uso: node ranking.mjs [pasta das capturas]
// PACOTE_ANTIGO=<index.js de antes do ranking> cria o cofre com o Worker antigo de verdade; sem ele, essa parte usa o Worker atual.
import fs from 'fs'; import os from 'os'; import path from 'path'; import assert from 'assert'; import crypto from 'crypto'; import { createRequire } from 'module'; import { fileURLToPath } from 'url'; import { DatabaseSync } from 'node:sqlite';
import { ContagemWAS } from '../../../worker/contagem-cofre.js';
const T = process.env.PAINEL_TMP || '/tmp/painel-dev', { Miniflare, Response: Resp } = createRequire(T + '/')('miniflare4'), AQUI = path.dirname(fileURLToPath(import.meta.url)), FOTOS = process.argv[2], W = 'https://www.worldadventuresociety.org';
let n = 0; const ok = (c, t) => { assert(c, t); n++; console.log('ok', t); }, dorme = ms => new Promise(r => setTimeout(r, ms));

/* 1. o cofre sozinho, com um SQLite de verdade e o relógio na mão */
const db = new DatabaseSync(':memory:'); let leituras = [];
const sql = { exec(q, ...a) { const s = db.prepare(q); if (/^SELECT/.test(q)) { if (/dim='pagina'/.test(q)) leituras.push(a); return s.all(...a); } s.run(...a); return []; } };
const novo = () => new ContagemWAS({ storage: { sql } }); let o = novo();
const H = s => Date.parse(s + ':00-03:00') / 3600000, AGORA = Date.parse('2027-02-10T15:30:00-03:00'), HOJE = '2027-02-10';
const poe = (quando, chave, q, dim = 'pagina') => sql.exec('INSERT INTO horas(hora,dim,chave,n) VALUES(?,?,?,?)', H(quando), dim, chave, q);
poe('2026-12-28T10:00', 'teaser', 500); poe('2026-12-31T21:00', '/', 1000); poe('2026-12-31T21:00', 'outras', 7);
poe('2027-01-11T23:00', '/velha', 40); poe('2027-01-12T00:00', '/world/expeditions', 30); // 30 dias: de 12/01 a 10/02
poe('2027-02-03T23:00', '/', 5); poe('2027-02-04T00:00', '/destinations/petra', 20);     // 7 dias: de 04/02 a 10/02
poe('2027-02-09T23:00', '/destinations/petra', 3); poe('2027-02-10T00:00', '/', 2); poe('2027-02-10T15:00', '/news-now', 9); poe('2027-02-10T15:00', 'paginas', 11, 'total');
const antes = JSON.stringify(db.prepare('SELECT * FROM horas').all()), curto = r => r.itens.map(x => x.k + '=' + x.n).join(' ');
let r = o.dados('', AGORA).ranking;
ok(curto(r.dia) === '/news-now=9 /=2' && r.dia.total === 11, 'hoje: só o dia de Brasília, do maior para o menor');
ok(curto(r.d7) === '/destinations/petra=23 /news-now=9 /=2' && r.d7.total === 34, '7 dias: a meia-noite do 7º dia entra, a hora anterior não');
ok(curto(r.d30) === '/world/expeditions=30 /destinations/petra=23 /news-now=9 /=7' && r.d30.total === 69, '30 dias: a meia-noite do 30º dia entra, a hora anterior não');
ok(curto(r.tudo) === '/=1007 /velha=40 /world/expeditions=30 /destinations/petra=23 /news-now=9' && r.tudo.total === 1116, 'desde o início: soma tudo');
ok(r.tudo.espera === 500 && r.d30.espera === 0 && r.tudo.fora === 7 && r.tudo.quantos === 5, 'página de espera e endereços fora do padrão saem à parte');
ok(curto(o.dados('2026-12-28', AGORA + 6000).ranking.dia) === '' && o.dados('2026-12-28', AGORA + 6000).ranking.dia.espera === 500 && curto(o.dados('2026-12-31', AGORA + 12000).ranking.dia) === '/=1000', 'o dia escolhido muda só o ranking do dia');
/* guarda de 60 s e leitura só do que muda */
const soma = (q, agora) => o.soma({ h: [[Math.floor(agora / 3600000), 'pagina', '/news-now', q]] }, agora), nn = (x, p) => x.ranking[p].itens.find(i => i.k === '/news-now').n;
soma(1, AGORA + 20000); leituras = []; let d = o.dados('', AGORA + 20000);
ok(nn(d, 'dia') === 10 && nn(d, 'tudo') === 9 && leituras.length === 1, 'antes de 60 s os períodos longos não são refeitos; o dia é');
leituras = []; d = o.dados('', AGORA + 61000); const corte = Math.floor(AGORA / 3600000) - 1;
ok(nn(d, 'd7') === 10 && nn(d, 'd30') === 10 && nn(d, 'tudo') === 10 && leituras.length === 4 && leituras.filter(a => a[0] === corte).length === 3, 'depois de 60 s são refeitos, lendo de novo só as últimas horas');
let t = AGORA; for (let i = 1; i <= 40; i++) { t += 3600000 * 1.4; o.soma({ h: [[Math.floor(t / 3600000), 'pagina', '/p' + i % 7, i], [Math.floor(t / 3600000) - 1, 'pagina', '/news-now', 2]] }, t); const a = o.dados('', t).ranking, b = novo().dados('', t).ranking; assert.deepEqual(a, b); }
ok(true, '56 horas de contas, virando 2 meias-noites e com hora atrasada: a soma guardada é sempre igual à soma feita do zero');
for (let i = 0; i < 120; i++) sql.exec('INSERT INTO horas(hora,dim,chave,n) VALUES(?,?,?,?)', Math.floor(t / 3600000), 'pagina', '/x/' + i, 100 + i); t += 61000;
r = novo().dados('', t).ranking; ok(r.dia.itens.length === 50 && r.tudo.itens.length === 50 && r.dia.quantos > 120 && r.dia.itens[0].n >= r.dia.itens[49].n, 'no máximo 50 páginas; o total de páginas diferentes continua certo');
ok(JSON.parse(antes).every(x => { const y = db.prepare('SELECT n FROM horas WHERE hora=? AND dim=? AND chave=?').get(x.hora, x.dim, x.chave); return y && y.n >= x.n; }) && db.prepare("SELECT COUNT(*) c FROM sqlite_master WHERE type='table'").get().c === 5, 'nenhum número antigo sumiu; só a tabela vistos é nova (1/1/2027)');

/* 2. o Worker inteiro no simulador */
const CHAVE = crypto.randomBytes(12).toString('hex'), SENHA = crypto.randomBytes(12).toString('hex'), HASH = crypto.createHash('sha256').update(CHAVE).digest('hex');
const prepara = (f, aberto) => { let c = fs.readFileSync(f, 'utf8').replace(/HASH = "[0-9a-f]{64}"/, `HASH = "${HASH}"`); const re = /ABERTURA = Date\.UTC\(2026, 11, 31, 23, 59, 0\)/; assert(re.test(c)); return c.replace(re, aberto ? 'ABERTURA = 1' : 'ABERTURA = 9e12'); };
const NOMES = fs.readFileSync(AQUI + '/../../../v1/painel/nomes-1.0.0.json', 'utf8'), pasta = fs.mkdtempSync(path.join(os.tmpdir(), 'cofre-'));
const sobe = script => new Miniflare({ modules: true, script, compatibilityDate: '2026-08-01', cf: false, durableObjects: { CONTAS: { className: 'ContagemWAS', useSQLite: true } }, durableObjectsPersist: pasta, serviceBindings: { ASSETS: q => new URL(q.url).pathname === '/v1/painel/nomes-1.0.0.json' ? new Resp(NOMES, { headers: { 'content-type': 'application/json' } }) : new Resp('x', { status: 404 }) },
  outboundService: () => new Resp('<!doctype html><html><head></head><body>Oi</body></html>', { headers: { 'content-type': 'text/html' } }) });
const gente = (h = {}) => ({ 'user-agent': 'Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36', 'accept-language': 'pt-BR', 'sec-fetch-mode': 'navigate', 'sec-fetch-dest': 'document', 'sec-fetch-site': 'none', ...h });
const vai = (m, p, h = gente(), x = {}) => m.dispatchFetch(W + p, { headers: h, redirect: 'manual', cf: { country: 'BR', asOrganization: 'Claro NXT' }, ...x });
let m = sobe(prepara(process.env.PACOTE_ANTIGO || T + '/pacote/index.js', false));
const c = (await vai(m, '/porta/painel', gente({ 'content-type': 'application/x-www-form-urlencoded', origin: W, 'sec-fetch-site': 'same-origin' }), { method: 'POST', body: new URLSearchParams({ senha: SENHA, outra: SENHA, chave: CHAVE }).toString() })).headers.get('set-cookie').split(';')[0];
const le = async () => (await vai(m, '/porta/painel/dados.json', gente({ cookie: c }))).json();
for (let i = 0; i < 3; i++) await vai(m, '/'); await dorme(1500); const velho = await le(); await m.dispose();
m = sobe(prepara(T + '/pacote/index.js', false)); const vazio = await le();
ok(velho.total.paginas === 3 && vazio.total.paginas === 3 && vazio.desde === velho.desde && vazio.ranking.dia.itens.length === 0 && vazio.ranking.tudo.espera === 3, 'cofre antigo' + (process.env.PACOTE_ANTIGO ? ' (Worker antigo de verdade)' : '') + ': sessão e números continuam; antes da abertura só a página de espera');
let q = await vai(m, '/porta/painel/dados.json'); ok(q.status === 401 && !(await q.text()).includes('ranking'), 'sem sessão: 401, sem ranking'); await m.dispose();
m = sobe(prepara(T + '/pacote/index.js', true));
await vai(m, '/world/expeditions'); await vai(m, '/en/world/expeditions/'); await vai(m, '/fr'); await vai(m, '/Pagina%20Estranha'); await vai(m, '/world/expeditions', gente({ cookie: 'was_porta=x' })); await vai(m, '/world/expeditions', gente({ 'user-agent': 'Googlebot/2.1' }));
for (const p of ['/world/expeditions', '/en/world/expeditions/', '/Pagina%20Estranha']) await vai(m, '/porta/visto', gente({ origin: W, 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'no-cors', 'sec-fetch-dest': 'empty' }), { method: 'POST', body: 'p=' + encodeURIComponent(p) }); // 1/1/2027: confirmadas
await dorme(1500); d = await le();
ok(curto(d.ranking.tudo) === '/world/expeditions=2 /=1' && d.ranking.tudo.fora === 1 && d.ranking.tudo.espera === 3 && d.total.equipe === 1, 'portal aberto: línguas somadas; equipe e robô fora do ranking');
q = await vai(m, '/v1/painel/nomes-1.0.0.json', gente({ 'sec-fetch-dest': 'empty' })); ok(q.status === 200 && (await q.json())['/world/expeditions'].startsWith('Expedições'), 'o arquivo de nomes sai no próprio domínio oficial');
const pagina = await vai(m, '/porta/painel', gente({ cookie: c })), CSP = pagina.headers.get('content-security-policy'), REAL = await pagina.text(); ok(/connect-src 'self'/.test(CSP) && REAL.includes('data-modo="real"'), 'a política de segurança do painel deixa ler o arquivo de nomes'); await m.dispose(); fs.rmSync(pasta, { recursive: true });

/* 3. tela, com a página e a política de segurança que o Worker entrega */
const { chromium } = createRequire('/opt/npm-tools/node_modules/')('playwright'), b = await chromium.launch(), HTML = fs.readFileSync(AQUI + '/../painel.html', 'utf8');
const abre = async (w, tema, dados, nomes = NOMES) => { const h = w < 500 ? 844 : 950, x = await b.newContext({ viewport: { width: w, height: h }, colorScheme: tema, deviceScaleFactor: w < 500 ? 2 : 1, timezoneId: 'America/Sao_Paulo' }), p = await x.newPage(), er = []; p.on('pageerror', e => er.push(e.message)); p.on('console', z => z.type() === 'error' && !/404/.test(z.text()) && er.push(z.text()));
  await x.route('**/*', z => { const u = z.request().url(); return u.includes('dados.json') ? z.fulfill({ json: dados }) : u.includes('/nomes-') ? (nomes === null ? z.fulfill({ status: 404, body: 'x' }) : z.fulfill({ contentType: 'application/json', body: nomes })) : dados ? z.fulfill({ headers: { 'content-type': 'text/html; charset=utf-8', 'content-security-policy': CSP }, body: REAL }) : z.fulfill({ contentType: 'text/html; charset=utf-8', body: HTML }); });
  await p.goto(W + '/porta/painel'); await p.waitForSelector('#nums b'); await p.waitForTimeout(250); return { p, er, x, foto: async f => { if (!FOTOS) return; await p.screenshot({ path: `${FOTOS}/${f}-inteiro.png`, fullPage: true }); await p.locator('#ranking').screenshot({ path: `${FOTOS}/${f}-ranking.png` }); } }; };
const L = x => x.p.locator('#l-pagina li'), txt = x => x.p.locator('#ranking').innerText();
const medir = () => { // sobra lateral, alvos de toque e contraste de cada texto do bloco
  const lum = c => { const v = c.match(/[\d.]+/g).slice(0, 3).map(x => (x /= 255) <= .03928 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; }, fundo = e => { for (; e; e = e.parentElement) { const c = getComputedStyle(e).backgroundColor; if (!/^rgba.*, 0\)$/.test(c)) return c; } };
  let pior = 99; const R = document.getElementById('ranking'); for (const e of R.querySelectorAll('*')) if (e.offsetParent && [...e.childNodes].some(x => x.nodeType === 3 && x.data.trim())) { const a = lum(getComputedStyle(e).color), z = lum(fundo(e)); pior = Math.min(pior, (Math.max(a, z) + .05) / (Math.min(a, z) + .05)); }
  return { sobra: document.documentElement.scrollWidth - innerWidth, alvo: Math.min(...[...R.querySelectorAll('a,button')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().height)), pior }; };
let piorC = 99, menor = 99;
for (const w of [320, 390, 820, 1440]) for (const tema of ['light', 'dark']) {
  const s = await abre(w, tema); assert(await L(s).count() === 10); const v = await s.p.evaluate(medir); assert(v.sobra <= 0 && v.alvo >= 40 && v.pior >= 4.5, JSON.stringify({ w, tema, ...v })); piorC = Math.min(piorC, v.pior); menor = Math.min(menor, v.alvo);
  const nome = `exemplo-${w}-${tema === 'light' ? 'claro' : 'escuro'}`; await s.foto(nome);
  const um = await txt(s); await s.p.click('[data-per=d7]'); const dois = await txt(s); assert(um !== dois && dois.includes('De 25/12 a 31/12') && await s.p.getAttribute('[data-per=d7]', 'aria-pressed') === 'true');
  await s.p.click('[data-per=tudo]'); assert((await txt(s)).includes('Desde 27/12/2026')); await s.p.click('#r-mais'); assert(await L(s).count() === 30); await s.p.click('#r-mais'); assert(await L(s).count() === 50 && (await txt(s)).includes('Mostrar só as 10')); assert((await s.p.evaluate(medir)).sobra <= 0); if (w === 1440 || w === 390) await s.foto(nome + '-50'); await s.p.click('#r-mais'); assert(await L(s).count() === 10);
  await s.p.click('[data-per=dia]'); await s.p.click('[data-dia=ontem]'); assert((await txt(s)).includes('Ontem') && (await txt(s)).includes('ainda não estava aberto')); assert.deepEqual(s.er, []); await s.x.close(); }
ok(true, `exemplo em 320, 390, 820 e 1440 px, claro e escuro: 4 períodos, 10, 30 e 50 páginas, sem sobra lateral; menor contraste ${piorC.toFixed(1)}; menor alvo ${menor} px`);
Object.assign(vazio, { agora: Date.UTC(2026, 11, 30, 15), hoje: '2026-12-30', dia: '2026-12-30' }); // como era antes da abertura
for (const w of [390, 1440]) for (const tema of ['light', 'dark']) { const s = await abre(w, tema, vazio), z = await txt(s), v = await s.p.evaluate(medir); assert(/começa a encher na abertura do portal/.test(z) && z.includes('Página de espera: 3 aberturas') && !(await s.p.locator('#r-mais').isVisible()) && v.sobra <= 0 && v.pior >= 4.5, z); assert.deepEqual(s.er, []); await s.foto(`real-vazio-${w}-${tema === 'light' ? 'claro' : 'escuro'}`); await s.x.close(); }
ok(true, 'dados de verdade antes da abertura: frase explicando e página de espera à parte');
let s = await abre(390, 'light', d); const a = L(s).first().locator('a');
ok((await a.innerText()).includes('Expedições') && await a.getAttribute('href') === W + '/world/expeditions' && await a.getAttribute('target') === '_blank' && await a.getAttribute('rel') === 'noopener' && (await txt(s)).includes('fora do padrão do site: 1 abertura.') && !s.er.length, 'nome em português, endereço clicável em aba nova'); await s.foto('real-aberto-390-claro'); await s.x.close();
s = await abre(390, 'light', d, null); ok((await a_(s)) === '/world/expeditions' && !s.er.length, 'sem o arquivo de nomes: mostra o endereço, sem erro'); await s.x.close();
s = await abre(390, 'light', d, 'isto não é json'); ok((await a_(s)) === '/world/expeditions' && !s.er.length, 'arquivo de nomes estragado: mostra o endereço, sem erro'); await s.x.close();
s = await abre(390, 'light', d, JSON.stringify({ '/world/expeditions': '<img src=x onerror="window.furou=1">', '/': { a: 1 } })); ok((await txt(s)).includes('<img src=x') && await s.p.evaluate(() => !window.furou && !document.querySelector('#ranking img')) && !s.er.length, 'nome malicioso aparece como texto e não executa'); await s.x.close();
const semR = { ...d }; delete semR.ranking; s = await abre(390, 'light', semR); ok(!s.er.length && await s.p.locator('#l-pais li').count() > 0, 'resposta sem o campo ranking não quebra o painel'); await s.x.close();
async function a_(s) { return (await L(s).first().locator('a').innerText()).trim(); }
await b.close(); console.log(n + ' conferências certas'); process.exit(0);
