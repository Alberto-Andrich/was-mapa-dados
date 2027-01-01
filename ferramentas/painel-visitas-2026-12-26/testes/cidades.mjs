// Cidades (27/12/2026): contagem, limite, cofre antigo e tela com texto malicioso. Antes: sh monta.sh. Uso: node cidades.mjs [pasta das capturas]
// PACOTE_ANTIGO=<index.js de antes das cidades> usa o Worker antigo de verdade para criar o cofre; sem ele, o cofre antigo é imitado.
import fs from 'fs'; import os from 'os'; import path from 'path'; import assert from 'assert'; import crypto from 'crypto'; import { createRequire } from 'module'; import { fileURLToPath } from 'url';
const T = process.env.PAINEL_TMP || '/tmp/painel-dev', { Miniflare, Response } = createRequire(T + '/')('miniflare4'), AQUI = path.dirname(fileURLToPath(import.meta.url)), FOTOS = process.argv[2];
const CHAVE = crypto.randomBytes(12).toString('hex'), SENHA = crypto.randomBytes(12).toString('hex'), HASH = crypto.createHash('sha256').update(CHAVE).digest('hex'), W = 'https://www.worldadventuresociety.org';
// O simulador estraga acentos do cf e completa o que falta com "Austin": por isso o lugar chega à função da cidade por um cabeçalho só deste ensaio
const prepara = f => fs.readFileSync(f, 'utf8').replace(/HASH = "[0-9a-f]{64}"/, `HASH = "${HASH}"`), puro = prepara(T + '/pacote/index.js'), cod = puro.replace('cidadeDe(req.cf)', 'cidadeDe(JSON.parse(decodeURIComponent(req.headers.get("x-lugar"))))'); assert(cod !== puro);
const sobe = (script, extra = {}) => new Miniflare({ modules: true, script, compatibilityDate: '2026-08-01', cf: false, durableObjects: { CONTAS: { className: 'ContagemWAS', useSQLite: true } }, serviceBindings: { ASSETS: () => new Response('a') },
  outboundService: () => new Response('<!doctype html><html><head></head><body>Oi</body></html>', { headers: { 'content-type': 'text/html' } }), ...extra });
const gente = (o = {}) => ({ 'user-agent': 'Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36', 'accept-language': 'pt-BR', 'sec-fetch-mode': 'navigate', 'sec-fetch-dest': 'document', 'sec-fetch-site': 'none', ...o });
const vai = (m, p, h = gente(), lugar = {}, o = {}) => { const { country = 'BR', asOrganization = 'Claro NXT' } = lugar; return m.dispatchFetch(W + p, { headers: { ...h, 'x-lugar': encodeURIComponent(JSON.stringify({ country, ...lugar })) }, redirect: 'manual', cf: { country, asOrganization }, ...o }); };
const dorme = ms => new Promise(r => setTimeout(r, ms)); let n = 0; const ok = (c, t) => { assert(c, t); n++; console.log('ok', t); };
const cria = async m => (await vai(m, '/porta/painel', gente({ 'content-type': 'application/x-www-form-urlencoded', origin: W, 'sec-fetch-site': 'same-origin' }), {}, { method: 'POST', body: new URLSearchParams({ senha: SENHA, outra: SENHA, chave: CHAVE }).toString() })).headers.get('set-cookie').split(';')[0];
const le = async (m, cookie) => (await vai(m, '/porta/painel/dados.json', gente({ cookie }))).json(), acha = (d, k) => (d.topos.cidade.itens.find(x => x.k === k) || { n: 0 }).n;
const BH = { city: 'Belo Horizonte', region: 'Minas Gerais', regionCode: 'MG', latitude: '-19.92083', longitude: '-43.93778', postalCode: '98765-432' };

/* 1. o que conta e o que não conta */
let m = sobe(cod), c = await cria(m);
await vai(m, '/', gente(), BH); await vai(m, '/', gente(), BH);
await vai(m, '/en', gente({ referer: W + '/', 'sec-fetch-site': 'same-origin' }), BH);
await vai(m, '/', gente({ 'user-agent': 'Mozilla/5.0 (compatible; Googlebot/2.1)' }), { city: 'Cidade do Robô', regionCode: 'CA', country: 'US' });
await vai(m, '/en', gente(), { city: 'Cidade do Servidor', country: 'US', asOrganization: 'Amazon.com' });
await vai(m, '/', gente({ cookie: 'was_porta=x' }), { city: 'Cidade da Equipe' });
await vai(m, '/', gente()); await vai(m, '/', gente(), { city: ' \u0000\t ' });
await vai(m, '/fr', gente(), { city: 'Lyon', region: 'Auvergne-Rhône-Alpes', regionCode: 'ARA', country: 'FR' });
await dorme(1500); let d = await le(m, c), cru = JSON.stringify(d);
ok(acha(d, 'Belo Horizonte|MG|BR') === 2, 'cidade contada por visita; clique dentro do site não conta de novo');
ok(d.total.robo === 1 && !cru.includes('Cidade do Robô'), 'robô não conta cidade');
ok(d.total.suspeito === 1 && !cru.includes('Cidade do Servidor'), 'servidor alugado não conta cidade');
ok(d.total.equipe === 1 && !cru.includes('Cidade da Equipe'), 'equipe não conta cidade');
ok(d.total.visitas === 5 && d.topos.cidade.quantos === 2, 'visita sem cidade continua contada como visita, sem inventar cidade');
ok(acha(d, 'Lyon|Auvergne-Rhône-Alpes|FR') === 1, 'fora do Brasil guarda o nome da região');
ok(!/19\.92|43\.93|98765-432/.test(cru), 'latitude, longitude e CEP não são guardados');
/* 2. texto malicioso */
const MAU = '<img src=x onerror="window.furou=1">\u202e';
await vai(m, '/', gente(), { city: MAU + '|x\ty\nz', region: '<script>window.furou=1</script>', country: 'PT' }); await vai(m, '/en', gente(), { city: 'Á'.repeat(5000), region: 'R'.repeat(5000), country: '<b>' });
await dorme(6500); d = await le(m, c); const ks = d.topos.cidade.itens.map(x => x.k);
ok(ks.every(k => k.split('|').length === 3 && k.length <= 94 && !/\p{C}/u.test(k)), 'sem caractere de controle, sem barra a mais e com tamanho limitado');
ok(ks.some(k => k.startsWith('<img') && k.endsWith('|PT')) && ks.some(k => /^Á{50}\|R{40}\|XX$/.test(k)), 'o texto estranho é guardado como texto; país inválido vira XX');
const comMau = d; await m.dispose();
/* 3. limite por hora */
m = sobe(cod); c = await cria(m);
if (Date.now() % 3600000 > 3570000) await dorme(35000); // não atravessa a virada da hora
for (let i = 0; i < 450; i += 150) { await Promise.all(Array.from({ length: 150 }, (_, k) => vai(m, '/', gente(), { city: 'Vila ' + (i + k), regionCode: 'MG' }))); await dorme(1300); }
d = await le(m, c); const soma = d.topos.cidade.itens.reduce((s, x) => s + x.n, d.topos.cidade.resto);
ok(d.total.visitas === 450 && soma === 450 && d.topos.cidade.quantos === 401 && acha(d, 'outras') === 50, '450 cidades numa hora: 400 nomes, 50 em "outras", nenhuma visita perdida');
ok(d.topos.cidade.itens.length === 12, 'o painel recebe só as 12 mais frequentes'); await m.dispose();
/* 4. cofre que já existe */
const pasta = fs.mkdtempSync(path.join(os.tmpdir(), 'cofre-')), disco = { durableObjectsPersist: pasta }, antigo = process.env.PACOTE_ANTIGO;
assert(cod.includes('cidade: 400, ')); m = sobe(antigo ? prepara(antigo) : cod.replace('cidade: 400, ', ''), disco); c = await cria(m);
for (let i = 0; i < 3; i++) await vai(m, '/', gente(), BH); await dorme(1500); const a = await le(m, c); assert(a.total.visitas === 3); await m.dispose();
m = sobe(cod, disco); d = await le(m, c);
ok(d.total.visitas === 3 && d.topos.pais.itens[0].n === 3 && d.desde === a.desde && d.topos.cidade.itens.length === 0, 'cofre antigo' + (antigo ? ' (Worker antigo de verdade)' : '') + ': senha, sessão e números continuam; cidade começa vazia');
await vai(m, '/', gente(), BH); await dorme(6500); d = await le(m, c); ok(d.total.visitas === 4 && acha(d, 'Belo Horizonte|MG|BR') === 1, 'no cofre antigo a cidade passa a contar'); const misto = d; await m.dispose(); fs.rmSync(pasta, { recursive: true });

/* 5. tela */
const { chromium } = createRequire('/opt/npm-tools/node_modules/')('playwright'), b = await chromium.launch(), HTML = fs.readFileSync(AQUI + '/../painel.html', 'utf8');
const abre = async (w, h, tema, dados) => { const x = await b.newContext({ viewport: { width: w, height: h }, colorScheme: tema, deviceScaleFactor: w < 500 ? 2 : 1, timezoneId: 'America/Sao_Paulo' }), p = await x.newPage(), er = []; p.on('pageerror', e => er.push(e.message)); p.on('console', q => q.type() === 'error' && er.push(q.text()));
  await x.route('**/*', r => r.request().url().includes('dados.json') ? r.fulfill({ json: dados }) : r.fulfill({ contentType: 'text/html; charset=utf-8', body: dados ? HTML.replace('data-modo="exemplo"', 'data-modo="real"') : HTML }));
  await p.goto(W + '/porta/painel'); await p.waitForSelector('#nums b'); if (dados) await p.click('[data-so=todas]'); await p.waitForTimeout(200); return { p, er, fim: () => x.close() }; };
const caixa = p => p.locator('#l-cidade').innerText();
let q = await abre(390, 844, 'light', comMau), txt = await caixa(q.p);
ok(txt.includes('<img src=x') && await q.p.evaluate(() => !window.furou && !document.querySelector('#l-cidade img, #l-cidade script') && document.documentElement.scrollWidth <= innerWidth), 'na tela o texto malicioso aparece como texto, não executa e não estoura a largura');
if (FOTOS) await q.p.locator('#l-cidade').locator('..').screenshot({ path: FOTOS + '/malicioso-390.png' }); await q.fim();
const vazio = { ...misto, topos: { ...misto.topos, cidade: { itens: [], resto: 0, quantos: 0 } } }, velho = { ...misto.topos }; delete velho.cidade;
for (const [nome, dados, espera] of [['dia-anterior', { ...vazio, dia: '2026-12-26' }, 'Contagem de cidades começou em 27/12/2026.'], ['resposta sem o campo cidade', { ...misto, dia: '2026-12-27', topos: velho }, 'Contagem de cidades começou em 27/12/2026.'], ['dia seguinte sem cidade', { ...vazio, dia: '2026-12-28' }, 'Nenhuma cidade identificada neste dia.'], ['primeiro-dia', { ...misto, dia: '2026-12-27' }, 'Sem cidade conhecida: 3 visitas. A contagem de cidades começou neste dia, 27/12/2026.']]) {
  q = await abre(390, 844, 'dark', dados); txt = await caixa(q.p); ok(txt.includes(espera) && !q.er.length, 'tela, ' + nome + ': ' + espera); if (FOTOS && !nome.includes(' ')) await q.p.locator('#l-cidade').locator('..').screenshot({ path: FOTOS + '/' + nome + '-390-escuro.png' }); await q.fim(); }
for (const [w, h] of [[390, 844], [440, 956], [820, 1100], [1280, 900]]) for (const tema of ['light', 'dark']) {
  q = await abre(w, h, tema); txt = await caixa(q.p);
  const v = await q.p.evaluate(() => { const c = i => document.getElementById(i).parentElement.getBoundingClientRect(), a = c('l-pais'), z = c('l-cidade'); return { sobra: document.documentElement.scrollWidth - innerWidth, lado: Math.abs(a.top - z.top) < 1, linhas: document.querySelectorAll('#l-cidade li').length }; });
  assert(v.sobra <= 0 && v.lado === w > 640 && v.linhas === 12 && txt.includes('Belo Horizonte, MG, Brasil') && txt.includes('Paris, França')); assert.deepEqual(q.er, []);
  if (FOTOS) { const t = tema === 'light' ? 'claro' : 'escuro'; await q.p.screenshot({ path: `${FOTOS}/inteiro-${w}-${t}.png`, fullPage: true }); const y = await q.p.evaluate(() => document.getElementById('l-pais').parentElement.getBoundingClientRect().top + scrollY - 70); await q.p.evaluate(y => scrollTo(0, y), y); await q.p.screenshot({ path: `${FOTOS}/cidades-${w}-${t}.png` }); } await q.fim(); }
ok(true, 'exemplo em 390, 440, 820 e 1280 px, claro e escuro: 12 cidades, sem sobra lateral, sem erro; ao lado de Países a partir do tablet');
await b.close(); console.log(n + ' conferências certas'); process.exit(0);
