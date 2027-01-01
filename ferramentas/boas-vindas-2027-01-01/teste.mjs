// Prova das boas-vindas no simulador da Cloudflare, com uma Brevo de mentira. Nada sai para a internet e nenhuma chave real é usada. Na raiz: MF=/tmp/mf node ferramentas/boas-vindas-2027-01-01/teste.mjs
// Só no teste: 1 minuto vira 400 ms e 1 dia vira 8 s (ou fica inteiro), e as listas ganham números.
import fs from 'node:fs'; import path from 'node:path'; import { createHmac } from 'node:crypto'; import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..'), PASTA = process.env.WORKER || RAIZ + '/worker';
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '/tmp/mf'), 'x.js'))('miniflare');
const SEG = 'segredo-de-ensaio', W = 'https://www.worldadventuresociety.org', G = W + '/v1/newsletter/gancho', dorme = ms => new Promise(r => setTimeout(r, ms));
let bom = 0, ruim = 0; const ok = (n, c, x = '') => { c ? bom++ : ruim++; console.log((c ? '  certo  ' : '  FALHOU ') + n + (c || x === '' ? '' : ' | ' + JSON.stringify(x))); };
const troca = (s, a, b) => { if (!s.includes(a)) throw new Error('não achei: ' + a); return s.replace(a, b); };

async function sobe({ env = {}, listas = true, dia = 86400000, muda = [] } = {}) {
  const b = { modo: 'ok', contatos: new Map(), emails: [], chaves: new Set(), idas: [], n: 100 };
  const brevo = async q => {
    const u = new URL(q.url); if (u.hostname !== 'api.brevo.com') { b.fora = u.hostname; return new R('x', { status: 599 }); }
    const c = q.method === 'GET' ? null : await q.json(), jj = (o, s = 200) => new R(s === 204 ? null : JSON.stringify(o), { status: s }); b.idas.push([q.method, u.pathname, c]);
    if (q.headers.get('api-key') !== 'chave-de-ensaio') return jj({ code: 'unauthorized' }, 401);
    if (b.modo === 'cai') throw new Error('fora'); if (b.modo !== 'ok' && b.modo !== 'perde') return jj({ code: 'x' }, +b.modo);
    if (u.pathname === '/v3/smtp/email') { const k = c.headers.IdempotencyKey; if (b.chaves.has(k)) return jj({ code: 'duplicate_request' }, 400); b.chaves.add(k); b.emails.push(c); return b.modo === 'perde' ? jj({}, 502) : jj({ messageId: 'x' }, 201); }
    if (u.pathname === '/v3/contacts' && q.method === 'POST') { if (b.contatos.has(c.email)) return jj({ code: 'duplicate_parameter' }, 400); b.contatos.set(c.email, { id: ++b.n, email: c.email, emailBlacklisted: false, listIds: c.listIds, attributes: c.attributes }); return jj({ id: b.n }, 201); }
    const i = decodeURIComponent(u.pathname.split('/')[3] || ''), t = u.searchParams.get('identifierType') === 'contact_id' ? [...b.contatos.values()].find(x => String(x.id) === i) : b.contatos.get(i); if (!t) return jj({ code: 'document_not_found' }, 404);
    if (q.method === 'GET') return jj(t); if (c.emailBlacklisted !== undefined) t.emailBlacklisted = c.emailBlacklisted; Object.assign(t.attributes, c.attributes || {}); t.listIds = [...new Set([...t.listIds, ...(c.listIds || [])])].filter(x => !(c.unlinkListIds || []).includes(x)); return jj(null, 204);
  };
  const mods = fs.readdirSync(PASTA).filter(f => f.endsWith('.js')).map(f => { let c = fs.readFileSync(PASTA + '/' + f, 'utf8');
    if (f === 'boas-vindas.js') { c = troca(c, 'MINUTO = 60000, DIA = 86400000', `MINUTO = 400, DIA = ${dia}`); if (listas) c = c.replace(/const LISTAS = \{[^}]*\}/, 'const LISTAS = { geral: 3, PT: 11, EN: 12, ES: 13, FR: 14 }'); for (const [a, z] of muda) c = troca(c, a, z); }
    return { type: 'ESModule', path: f, contents: c }; });
  mods.sort(x => x.path === 'index.js' ? -1 : 1); const registros = [];
  const mf = new Miniflare({ modules: mods, compatibilityDate: '2026-07-30', cf: false, bindings: { BREVO_API_KEY: 'chave-de-ensaio', WEBFLOW_GANCHO_SEGREDO: SEG, ...env }, durableObjects: { CONTAS: { className: 'ContagemWAS', useSQLite: true }, BOASVINDAS: { className: 'BoasVindasWAS', useSQLite: true } },
    serviceBindings: { ASSETS: async () => new R('404', { status: 404 }) }, outboundService: brevo, handleRuntimeStdio(o, e) { o.on('data', d => registros.push(String(d))); e.on('data', d => registros.push(String(d))); } });
  await mf.ready; return { b, mf, registros, fim: () => mf.dispose() };
}
const pacote = (m = {}, p = {}) => { const data = { Nome: 'Ana', Sobrenome: 'Teste', 'E-mail': 'ana@example.com', Idioma: 'PT', 'Autorização': 'true', Consentimento: 'x', 'Versão do texto': 'NEWSLETTER-2027-01-PT', Origem: 'Newsletter do portal', ...m }; for (const k in data) if (data[k] === undefined) delete data[k]; return { triggerType: 'form_submission', payload: { name: 'Cadastrar Mailing', siteId: '5c8fb586e1e6032286bcf1ef', data, submittedAt: new Date().toISOString(), id: 'x', formId: 'y', ...p } }; };
const manda = async (x, c, { t = Date.now(), seg = SEG, h = {}, cru } = {}) => { const corpo = cru || JSON.stringify(c), a = createHmac('sha256', seg).update(t + ':' + corpo).digest('hex'); const r = await x.mf.dispatchFetch(G, { method: 'POST', body: corpo, headers: { 'content-type': 'application/json', 'x-webflow-timestamp': String(t), 'x-webflow-signature': a, ...h } }); return { s: r.status, j: await r.json() }; };
const ate = async (f, ms = 5000) => { const t = Date.now(); while (Date.now() - t < ms) { if (f()) return true; await dorme(25); } return false; };
const link = e => e.textContent.match(/https:\S+\/sair\?c=\S+/)[0];

console.log('== desligado');
for (const [n, o] of [['sem chave da Brevo', { env: { BREVO_API_KEY: '' } }], ['sem segredo do Webflow', { env: { WEBFLOW_GANCHO_SEGREDO: '' } }], ['sem números das listas', { listas: false }]]) { const x = await sobe(o), r = await manda(x, pacote()); await dorme(200); ok(n + ': 503 e nada vai à Brevo', r.s === 503 && !x.b.idas.length, r); await x.fim(); }

console.log('== assinatura e conteúdo'); let x = await sobe(), r;
r = await manda(x, pacote(), { seg: 'outro' }); ok('assinatura errada: 401', r.s === 401, r);
r = await manda(x, pacote(), { h: { 'x-webflow-signature': '' } }); ok('sem assinatura: 401', r.s === 401, r);
r = await manda(x, pacote(), { t: Date.now() - 46 * 60000 }); ok('aviso com mais de 45 minutos: 401', r.s === 401, r);
r = await manda(x, pacote(), { t: Date.now() + 10 * 60000 }); ok('aviso do futuro: 401', r.s === 401, r);
{ const t = Date.now(), c = JSON.stringify(pacote()), a = createHmac('sha256', SEG).update(t + ':' + c).digest('hex'), q = await x.mf.dispatchFetch(G, { method: 'POST', body: c.replace('ana@', 'eva@'), headers: { 'x-webflow-timestamp': String(t), 'x-webflow-signature': a } }); ok('e-mail trocado depois de assinado: 401', q.status === 401, q.status); await q.text(); }
{ const q = await x.mf.dispatchFetch(G); ok('GET: 405', q.status === 405); await q.text(); }
r = await manda(x, null, { cru: 'x'.repeat(40000) }); ok('corpo enorme: 413', r.s === 413, r);
r = await manda(x, null, { cru: '{"a":' }); ok('assinado mas quebrado: ignorado', r.s === 200 && !!r.j.ignorado, r);
for (const [n, m, p] of [['outro formulário', {}, { name: 'Contato' }], ['outro site', {}, { siteId: 'z' }], ['outra origem (Avise-me)', { Origem: 'Teaser' }], ['sem aceite', { 'Autorização': 'false' }], ['sem versão do texto', { 'Versão do texto': undefined }]]) { r = await manda(x, pacote(m, p)); ok(n + ': ignorado', r.s === 200 && !!r.j.ignorado, r); }
for (const e of ['', undefined, 'ana', 'ana@', '@example.com', 'ana@example', 'ana@exa mple.com', 'a@example.com,b@example.com', 'a@example.com\nbcc:b@example.com', 'ana..b@example.com', '<ana@example.com>', 'x'.repeat(70) + '@example.com', ['a@example.com', 'b@example.com']]) { r = await manda(x, pacote({ 'E-mail': e })); ok('e-mail malformado ' + JSON.stringify(e === undefined ? null : String(e).slice(0, 34)) + ': ignorado', r.s === 200 && r.j.ignorado === 'e-mail', r); }
await dorme(300); ok('até aqui, nenhuma ida à Brevo', x.b.idas.length === 0, x.b.idas);

console.log('== caminho feliz e repetido');
r = await manda(x, pacote({ 'E-mail': ' Ana@Example.com ' })); ok('aceito', r.s === 200 && r.j.ok && !r.j.ignorado, r);
ok('1 e-mail', await ate(() => x.b.emails.length === 1)); let e = x.b.emails[0], c = x.b.contatos.get('ana@example.com');
ok('contato nas listas geral e PT, só com os dados necessários', c && c.listIds.join() === '3,11' && JSON.stringify(Object.keys(c.attributes).sort()) === JSON.stringify(['DATA_AUTORIZACAO', 'FIRSTNAME', 'LASTNAME', 'LINGUA', 'ORIGEM', 'TEXTO_AUTORIZACAO']) && c.attributes.LINGUA === 'PT' && c.attributes.TEXTO_AUTORIZACAO === 'NEWSLETTER-2027-01-PT' && /^\d{4}-\d\d-\d\d$/.test(c.attributes.DATA_AUTORIZACAO), c);
ok('remetente, resposta e um só destinatário', e.sender.email === 'news@worldadventuresociety.org' && e.replyTo.email === 'contact@worldadventuresociety.org' && e.to.length === 1 && e.to[0].email === 'ana@example.com' && !e.cc && !e.bcc);
ok('saudação com o nome e nenhuma marca sobrando', e.htmlContent.includes('Olá, Ana!') && e.textContent.includes('Olá, Ana!') && !/\{\{|\{%|\}\}/.test(e.htmlContent + e.textContent));
ok('link de cancelar sem e-mail dentro, no HTML e no texto', e.htmlContent.includes(link(e)) && !/ana|%40|@/i.test(link(e)), link(e));
for (let i = 0; i < 4; i++) await manda(x, pacote()); { const p = pacote(), t = Date.now(); await Promise.all(Array.from({ length: 12 }, () => manda(x, p, { t }))); } await dorme(900); ok('repetido 16 vezes, 12 ao mesmo tempo: continua 1 e-mail', x.b.emails.length === 1, x.b.emails.length);
{ const p = pacote({ 'E-mail': 'duplo@example.com' }), t = Date.now(); await Promise.all(Array.from({ length: 15 }, () => manda(x, p, { t }))); await dorme(700); ok('endereço novo, 15 avisos no mesmo instante: 1 e-mail', x.b.emails.filter(z => z.to[0].email === 'duplo@example.com').length === 1); }

console.log('== línguas e nomes');
for (const [n, m, l, lg, ola] of [['EN', { Idioma: 'EN' }, 12, 'en', 'Hello, Ana!'], ['ES', { Idioma: 'es' }, 13, 'es', '¡Hola, Ana!'], ['FR', { Idioma: 'FR' }, 14, 'fr', 'Bonjour Ana'], ['sem idioma, página em espanhol', { Idioma: undefined, 'Versão do texto': 'NEWSLETTER-2027-01-ES' }, 13, 'es', '¡Hola, Ana!'], ['idioma estranho e versão sem língua', { Idioma: 'XX', 'Versão do texto': 'NEWSLETTER-2027-01' }, 12, 'en', 'Hello, Ana!']]) { await dorme(450); const a = 'l' + l + Math.random().toString(36).slice(2, 7) + '@example.com'; await manda(x, pacote({ ...m, 'E-mail': a })); await ate(() => x.b.emails.some(z => z.to[0].email === a)); const z = x.b.emails.find(z => z.to[0].email === a); ok(n, z && z.htmlContent.includes(`<html lang="${lg}"`) && z.htmlContent.includes(ola) && x.b.contatos.get(a).listIds.join() === '3,' + l && link(z).includes('-' + lg.toUpperCase() + '-'), z && z.subject); }
await dorme(450);
for (const [n, nome, tem] of [['nome com acento, apóstrofo e hífen', 'Zoë D’Ávila-Müller', 'Zoë D’Ávila-Müller!'], ['nome com endereço: cai fora', 'Ganhe em http://golpe.com', ''], ['nome com site curto: cai fora', 'golpe.com', ''], ['nome com código: cai fora', '<img src=x>', ''], ['nome com chave da Brevo: cai fora', '{{ contact.EMAIL }}', ''], ['nome vazio', '', ''], ['nome muito longo', 'a'.repeat(60), ''], ['nome com $&', 'A$&B', '']]) { const a = 'n' + Math.random().toString(36).slice(2, 8) + '@example.com'; await manda(x, pacote({ Nome: nome, 'E-mail': a })); await ate(() => x.b.emails.some(z => z.to[0].email === a)); const z = x.b.emails.find(z => z.to[0].email === a); ok(n, z && (tem ? z.htmlContent.includes('Olá, ' + tem) : z.htmlContent.includes('>Olá!<') && x.b.contatos.get(a).attributes.FIRSTNAME === undefined)); await dorme(60); }

console.log('== troca de língua, contato antigo e equipe');
await manda(x, pacote({ 'E-mail': 'troca@example.com' })); await ate(() => x.b.emails.some(z => z.to[0].email === 'troca@example.com')); await manda(x, pacote({ 'E-mail': 'troca@example.com', Idioma: 'FR', Nome: 'Outro' })); await ate(() => x.b.contatos.get('troca@example.com').listIds.includes(14)); c = x.b.contatos.get('troca@example.com');
ok('inscreveu-se de novo em francês: muda de lista, sem segundo e-mail, nome mantido', c.listIds.join() === '3,14' && c.attributes.LINGUA === 'FR' && c.attributes.FIRSTNAME === 'Ana' && x.b.emails.filter(z => z.to[0].email === 'troca@example.com').length === 1, c);
x.b.contatos.set('equipe@example.com', { id: 7, email: 'equipe@example.com', emailBlacklisted: false, listIds: [3, 11, 12, 13, 14], attributes: { FIRSTNAME: 'Beto' } }); await dorme(450); await manda(x, pacote({ 'E-mail': 'equipe@example.com' })); await ate(() => x.b.emails.some(z => z.to[0].email === 'equipe@example.com')); c = x.b.contatos.get('equipe@example.com'); ok('equipe, em todas as listas: continua em todas', c.listIds.length === 5 && c.attributes.FIRSTNAME === 'Beto', c);

console.log('== cancelar');
e = x.b.emails[0]; const L = link(e); let q = await x.mf.dispatchFetch(L), h = await q.text(); ok('abrir o link não cancela (antivírus abre sozinho)', q.status === 200 && h.includes('<form method="post">') && h.includes('lang="pt-BR"') && x.b.contatos.get('ana@example.com').emailBlacklisted === false && /noindex/.test(q.headers.get('x-robots-tag')));
q = await x.mf.dispatchFetch(L, { method: 'POST' }); h = await q.text(); ok('o botão cancela na Brevo', q.status === 200 && h.includes('Inscrição cancelada') && x.b.contatos.get('ana@example.com').emailBlacklisted === true);
for (const [n, u] of [['código adulterado', L.slice(0, -1) + (L.endsWith('0') ? '1' : '0')], ['outro contato', L.replace(/c=\d+/, 'c=102')], ['outra língua', L.replace('-PT-', '-EN-')], ['sem código', W + '/v1/newsletter/sair'], ['lixo', W + '/v1/newsletter/sair?c=<script>']]) { q = await x.mf.dispatchFetch(u, { method: 'POST' }); h = await q.text(); ok('cancelar com ' + n + ': recusa', q.status === 400 && !h.includes('<script')); } ok('ninguém mais foi cancelado', [...x.b.contatos.values()].filter(z => z.emailBlacklisted).length === 1);
x.b.modo = 'cai'; const e2 = x.b.emails.find(z => z.to[0].email === 'duplo@example.com'); q = await x.mf.dispatchFetch(link(e2), { method: 'POST' }); h = await q.text(); ok('Brevo fora do ar na hora de cancelar: a pessoa vê que deu certo', q.status === 200 && h.includes('cancelada')); await dorme(600); x.b.modo = 'ok'; ok('e o cancelamento entra quando a Brevo volta', await ate(() => x.b.contatos.get('duplo@example.com').emailBlacklisted, 6000));

console.log('== quem já cancelou');
let antes = x.b.emails.length; r = await manda(x, pacote({ 'E-mail': 'duplo@example.com' })); await ate(() => x.b.contatos.get('duplo@example.com').attributes.NOVO_PEDIDO); c = x.b.contatos.get('duplo@example.com'); ok('pede de novo: segue descadastrado, sem e-mail, com NOVO_PEDIDO anotado', r.s === 200 && c.emailBlacklisted && !!c.attributes.NOVO_PEDIDO && x.b.emails.length === antes, c);
x.b.contatos.set('antigo@example.com', { id: 8, email: 'antigo@example.com', emailBlacklisted: true, listIds: [3], attributes: {} }); await manda(x, pacote({ 'E-mail': 'antigo@example.com', Idioma: 'EN' })); await ate(() => x.b.contatos.get('antigo@example.com').attributes.NOVO_PEDIDO); c = x.b.contatos.get('antigo@example.com'); ok('cancelou numa campanha antiga: idem, e não entra na lista nova', c.emailBlacklisted && c.listIds.join() === '3' && x.b.emails.length === antes, c);
ok('nenhuma chamada tirou alguém da lista de cancelados', !x.b.idas.some(i => i[2] && i[2].emailBlacklisted === false)); ok('só a Brevo foi chamada', !x.b.fora, x.b.fora);
const diario = x.registros.join(''); ok('nenhum e-mail nos registros', !/example\.com/.test(diario)); await x.fim();

console.log('== Brevo fora do ar');
for (const m of ['cai', '500', '429', '401']) { x = await sobe(); x.b.modo = m; r = await manda(x, pacote()); ok(m + ': o Webflow recebe 200 (a fila guardou)', r.s === 200 && r.j.ok, r); await dorme(700); ok(m + ': nada saiu', !x.b.emails.length && !x.b.contatos.size); x.b.modo = 'ok'; ok(m + ': voltou, sai 1 e-mail', await ate(() => x.b.emails.length === 1, 8000) && x.b.contatos.size === 1); await dorme(500); ok(m + ': e só 1', x.b.emails.length === 1); ok(m + ': falha anotada, sem e-mail nos registros', /boas-vindas: falhou pessoa/.test(x.registros.join('')) && !/example\.com/.test(x.registros.join(''))); await x.fim(); }
x = await sobe(); x.b.modo = 'perde'; await manda(x, pacote()); await ate(() => x.b.emails.length === 1); x.b.modo = 'ok'; await dorme(2500); ok('resposta perdida depois do envio: não manda de novo', x.b.emails.length === 1, x.b.emails.length); { const n = x.b.idas.length; await dorme(800); ok('e a fila acabou', x.b.idas.length === n); } await x.fim();
x = await sobe({ dia: 400 }); x.b.modo = '500'; await manda(x, pacote()); await dorme(5500); { const n = x.b.idas.length; await dorme(2500); ok('7 dias sem Brevo: desiste e apaga da fila', x.b.idas.length === n && n >= 3, [n, x.b.idas.length]); } await x.fim();

console.log('== rajada');
x = await sobe({ muda: [['MAX_MIN = 10, MAX_DIA = 100', 'MAX_MIN = 10, MAX_DIA = 25']] }); const rs = await Promise.all(Array.from({ length: 60 }, (_, i) => manda(x, pacote({ 'E-mail': `p${i}@example.com` })))); ok('60 pessoas de uma vez: todas aceitas', rs.every(z => z.s === 200 && z.j.ok)); const marcas = []; let v = 0; const T0 = Date.now(); while (Date.now() - T0 < 6000) { if (x.b.emails.length !== v) { for (; v < x.b.emails.length; v++) marcas.push(Date.now()); } await dorme(10); }
const pior = Math.max(...marcas.map(t => marcas.filter(z => z >= t && z < t + 330).length)); ok('nunca mais de 10 por minuto', pior <= 10, pior); ok('teto do dia respeitado (25 no ensaio, 100 de verdade)', x.b.emails.length === 25, x.b.emails.length); ok('e os 60 contatos já estão nas listas', x.b.contatos.size === 60, x.b.contatos.size); await x.fim();
x = await sobe({ dia: 4000, muda: [['MAX_MIN = 10, MAX_DIA = 100', 'MAX_MIN = 10, MAX_DIA = 5']] }); await Promise.all(Array.from({ length: 8 }, (_, i) => manda(x, pacote({ 'E-mail': `d${i}@example.com` })))); await dorme(1500); const d1 = x.b.emails.length; ok('passou do teto: o resto sai no dia seguinte', d1 === 5 && await ate(() => x.b.emails.length === 8, 8000), [d1, x.b.emails.length]); await x.fim();
x = await sobe(); for (let i = 0; i < 8; i++) await manda(x, pacote({ 'E-mail': `vi.ti.ma+${i}@gmail.com` })); await manda(x, pacote({ 'E-mail': 'vitima@gmail.com' })); await dorme(900); ok('variações do mesmo Gmail (+1, +2, pontos): no máximo 3', x.b.emails.length === 3, x.b.emails.length); await x.fim();
x = await sobe({ muda: [['MAX_FILA = 2000', 'MAX_FILA = 5']] }); x.b.modo = 'cai'; const cheia = []; for (let i = 0; i < 8; i++) cheia.push((await manda(x, pacote({ 'E-mail': `f${i}@example.com` }))).s); ok('fila cheia: 503, o Webflow tenta de novo', cheia.filter(s => s === 503).length === 3, cheia); await x.fim();
console.log(`boas-vindas: ${bom} certos, ${ruim} falhas`); process.exitCode = ruim ? 1 : 0;
