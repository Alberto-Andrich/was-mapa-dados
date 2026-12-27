// Prova dos remendos (1, 2 e 3). Roda contra uma cópia remendada do Worker: WORKER=/pasta/worker node 5_remendos.mjs
import { sobe, placar, H0, LGS, R, CHAVE } from './base.mjs';
const { ok, fim } = placar(); let modo = 'ok', atraso = 0; const dorme = ms => new Promise(r => setTimeout(r, ms)), apis = []; let cdn = true;
const webflow = async (q, u) => { if (atraso) await dorme(atraso); if (modo === 'cai') throw new Error('fora'); if (modo !== 'ok') return new R('erro', { status: +modo, headers: { 'content-type': 'text/html' } }); return null; };
const api = async (q, u) => { apis.push(u.hostname); if (u.hostname.startsWith('api-cdn') && !cdn) return new R('x', { status: 500 }); return new R('{"items":[{"id":"a","fieldData":{"slug":"a","name":"A"}}],"pagination":{"total":1}}', { headers: { 'content-type': 'application/json' } }); };
// chave desligada, "0" ou ausente: nada muda
for (const v of [undefined, '', '0']) { const x = await sobe({ webflow, env: v === undefined ? {} : { WAS_SEGURAR: v } }); const r = await x.pede('/lives', H0); ok('chave ' + v + ': portal abre na hora', r.s === 200 && r.t.includes('PORTAL')); await x.mf.dispose(); }
// chave ligada
let x = await sobe({ webflow, env: { WAS_SEGURAR: '1' } });
for (const l of LGS) { let r = await x.pede(l || '/', H0 - 1000); ok('chave ligada, antes da hora: teaser ' + (l || '/'), r.s === 200 && r.t.includes('wt-hero'));
  for (const p of ['', '/lives', '/world/huni-kuin']) { r = await x.pede(l + p || '/', H0 + 5000); ok('chave ligada, depois: espera ' + l + p, r.s === 503 && r.t.includes('was-espera') && r.t.includes(`<html lang="${{ '': 'pt-BR', '/en': 'en', '/es': 'es', '/fr': 'fr' }[l]}"`) && r.cc === 'no-store' && r.c('retry-after') === '60' && !r.t.includes('PORTAL'), r.s); } }
let r = await x.pede('/lives', H0 + 5000, { h: { cookie: 'was_porta=' + CHAVE } }); ok('chave ligada: o link secreto vê o portal', r.s === 200 && r.t.includes('PORTAL')); r = await x.pede('/porta/' + CHAVE, H0 + 5000); ok('chave ligada: o link secreto entra', /was_porta=/.test(r.ck || '')); r = await x.pede('/robots.txt', H0 + 5000); ok('chave ligada: robots 200', r.s === 200); await x.mf.dispose();
// Webflow ruim
x = await sobe({ webflow, api, env: { WEBFLOW_TOKEN: 'x' } }); const T = H0 + 60000;
await x.pede('/lives', T); for (const m of ['cai', '500', '503', '429']) { modo = m; for (const l of LGS) { r = await x.pede(l + '/radar', T); ok('sem cópia, Webflow ' + m + l, r.s === 503 && r.t.includes('was-espera') && !r.rb); } r = await x.pede('/lives', T + 2e7); ok('cópia velha segue no ar, ' + m, r.copia === 'socorro' && r.s === 200, r.copia); r = await x.pede('/sitemap.xml', T); ok('mapa do site 503, ' + m, r.s === 503 && r.t === '503'); }
modo = '404'; r = await x.pede('/nao-existe', T); ok('404 do Webflow continua 404', r.s === 404); modo = 'ok'; r = await x.pede('/radar', T); ok('voltou: página entra', r.s === 200);
// cópia vencida: sai na hora, refaz por trás, um pedido só
atraso = 1500; x.idas.length = 0; let t0 = Date.now(); const v = await Promise.all(Array.from({ length: 100 }, () => x.pede('/lives', T + 700000))); ok('100 pessoas na cópia vencida: ninguém espera', Date.now() - t0 < 1400 && v.every(y => y.copia === 'refazendo'), Date.now() - t0); await dorme(2500); ok('e só 1 pedido ao Webflow', x.idas.length === 1, x.idas.length); r = await x.pede('/lives', T + 701000); ok('a seguinte já é a nova', r.copia === 'guardada'); atraso = 0;
r = await x.pede('/lives', T + 700000 + 3601000); ok('vencida há mais de 1 hora: busca antes de responder', r.copia === 'nova', r.copia);
atraso = 12000; t0 = Date.now(); r = await x.pede('/films/chang', T); ok('Webflow mudo: espera em 10 s, não 12', r.s === 503 && Date.now() - t0 < 11500, Date.now() - t0); atraso = 0;
// listas
const D = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/destinos-home-1.json?l='; apis.length = 0; r = await x.pede(D + 'en', T); ok('lista pela cópia do Webflow', r.s === 200 && apis.join() === 'api-cdn.webflow.com', apis.join()); cdn = false; apis.length = 0; r = await x.pede(D + 'fr', T); ok('cópia falhou: endereço de sempre', r.s === 200 && apis.join() === 'api-cdn.webflow.com,api.webflow.com', apis.join());
await x.mf.dispose(); process.exitCode = fim('remendos') ? 1 : 0;
