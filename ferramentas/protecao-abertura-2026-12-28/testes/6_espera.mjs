// Prova da página de espera e da multidão. Uso, contra uma cópia remendada: WORKER=/pasta/worker node 6_espera.mjs
import vm from 'node:vm'; import { sobe, placar, H0, LGS, R, CHAVE } from '../../ensaio-abertura-2026-12-27/base.mjs';
const { ok, fim } = placar(), dorme = ms => new Promise(r => setTimeout(r, ms)); let modo = '503', atraso = 0;
const webflow = async () => { if (atraso) await dorme(atraso); if (modo === 'cai') throw new Error('fora'); return modo === 'ok' ? null : new R('erro', { status: +modo, headers: { 'content-type': 'text/html' } }); };
const T = H0 + 60000, VIRA = Date.UTC(2027, 0, 2, 3, 0, 0), x = await sobe({ webflow }), LG = { '': 'pt-BR', '/en': 'en', '/es': 'es', '/fr': 'fr' };
const FESTA = { '': 'para a inauguração do portal', '/en': 'for the opening of our portal', '/es': 'a la inauguración del portal', '/fr': 'pour l’inauguration du portail' }, SOZINHA = { '': 'ela tenta de novo sozinha', '/en': 'it keeps trying on its own', '/es': 'vuelve a intentarlo sola', '/fr': 'elle réessaie toute seule' };
let r, html;
for (const l of LGS) for (const p of ['', '/lives', '/search?query=petra', '/nao-guardada?x=1']) for (const [q, festa] of [[H0, 1], [T, 1], [VIRA - 1000, 1], [VIRA, 0], [VIRA + 9e8, 0]]) {
  r = await x.pede(l + p || '/', q); const n = (l || '/') + p + ' ' + new Date(q).toISOString();
  ok('503 da WAS ' + n, r.s === 503 && r.t.includes('was-espera') && r.c('retry-after') === '60' && r.cc === 'no-store', r.s + ' ' + r.cc);
  ok('língua ' + n, r.t.includes(`<html lang="${LG[l]}">`) && r.c('content-language') === LG[l] && r.t.includes(SOZINHA[l]));
  ok('inauguração só até 1/1 ' + n, r.t.includes(FESTA[l]) === !!festa && /inaugura|opening/i.test(r.t) === !!festa);
  ok('nada para o buscador guardar, e sem noindex ' + n, !r.rb && !/noindex|canonical|hreflang/.test(r.t));
  ok('não vaza nada ' + n, !/porta\/|was_porta|webflow\.io/.test(r.t) && !r.ck);
}
for (const m of ['cai', '500', '502', '503', '504', '429']) { modo = m; r = await x.pede('/radar', T); ok('dispara com ' + m, r.s === 503 && r.t.includes('was-espera')); }
for (const m of ['404', '403', '301']) { modo = m; r = await x.pede('/radar', T); ok('não dispara com ' + m, r.s === +m && !r.t.includes('was-espera'), r.s); }
modo = '503'; r = await x.pede('/radar', T, { m: 'HEAD' }); ok('HEAD: 503 sem corpo', r.s === 503 && r.t === ''); r = await x.pede('/radar', H0 - 1000); ok('antes da hora: não aparece', !r.t.includes('was-espera')); r = await x.pede('/radar', H0 - 1000, { h: { cookie: 'was_porta=' + CHAVE } }); ok('antes da hora, pelo link secreto: continua como hoje', !r.t.includes('was-espera'));
html = (await x.pede('/radar', T)).t; modo = 'ok'; r = await x.pede('/radar', T + 1000); ok('a espera não ficou guardada: a visita seguinte entra', r.s === 200 && r.t.includes('PORTAL') && r.copia === 'nova', r.s + ' ' + r.copia);
// script da página: espera crescente e sorteada
const scr = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]).filter(s => s.includes('location.reload')); ok('um script só', scr.length === 1);
const roda = (cofre, agora) => { let ms; vm.runInNewContext(scr[0], { Math, JSON, Date: { now: () => agora }, setTimeout: (f, t) => { ms = t; }, location: {}, ...(cofre ? { sessionStorage: { getItem: k => cofre[k] ?? null, setItem: (k, v) => { cofre[k] = v; } } } : {}) }); return ms / 1000; };
const faixas = [[10, 20], [20, 40], [40, 80], [80, 160], [90, 180], [90, 180], [90, 180]], vistos = faixas.map(() => []);
for (let i = 0; i < 1000; i++) { const c = {}; let t = 1e12; faixas.forEach((f, k) => { const s = roda(c, t); vistos[k].push(s); t += s * 1000 + 500; }); }
faixas.forEach(([a, b], k) => { const mi = Math.min(...vistos[k]), ma = Math.max(...vistos[k]); ok(`tentativa ${k + 1}: ${a} a ${b} s`, mi >= a && ma <= b && ma - mi > (b - a) * 0.9, mi + ' a ' + ma); });
{ const c = {}; roda(c, 1e12); roda(c, 1e12 + 3e4); const s = roda(c, 1e12 + 3e4 + 6e5 + 1); ok('10 min depois, recomeça curto', s >= 10 && s <= 20, s); ok('navegador sem memória: 10 a 20 s, sem erro', roda(null, 1e12) <= 20); const ruim = { was_espera: 'lixo' }; let e = 0; try { e = roda(ruim, 1e12); } catch (z) {} ok('memória estragada: não trava', e >= 10 && e <= 20); }
{ const v = []; for (let i = 0; i < 40; i++) v.push(+(await (async () => { modo = '503'; return (await x.pede('/sem-script', T)).t; })()).match(/<noscript><meta http-equiv="refresh" content="(\d+)"/)[1]); ok('sem JavaScript: 45 a 104 s, sorteado', Math.min(...v) >= 45 && Math.max(...v) <= 104 && new Set(v).size > 8); }
// Webflow vivo, mas com 12 s de demora: a página atrasada é guardada e a tentativa seguinte entra
modo = 'ok'; atraso = 12000; r = await x.pede('/films/chang', T); ok('demorou 12 s: espera', r.s === 503 && r.t.includes('was-espera'), r.s); await dorme(3500); const antes = x.idas.length; r = await x.pede('/films/chang', T + 15000); ok('tentativa seguinte já acha a cópia, sem ir ao Webflow', r.s === 200 && r.copia === 'guardada' && x.idas.length === antes, r.s + ' ' + r.copia); atraso = 0;
await x.mf.dispose();
// multidão: 600 pessoas chegam no mesmo segundo a 4 entradas sem cópia, e o Webflow aguenta só 50 pedidos por segundo
{ let janela = 0, n = 0, relogio = T; const y = await sobe({ webflow: async () => { if (++n > 50) return new R('muitos', { status: 429 }); return null; } });
  let gente = Array.from({ length: 600 }, (_, i) => ({ l: LGS[i % 4] || '/', c: {}, em: T })), voltas = 0, total = 0; const primeira = {}; let ultimo = 0;
  while (gente.length && voltas < 400) { gente.sort((a, b) => a.em - b.em); const seg = Math.floor(gente[0].em / 1000), lote = gente.filter(g => Math.floor(g.em / 1000) === seg); n = 0; const rs = await Promise.all(lote.map(g => y.pede(g.l, seg * 1000)));
    total += lote.length; voltas++; lote.forEach((g, i) => { if (rs[i].s === 200) { g.fim = 1; ultimo = seg - T / 1000; } else { ok('na multidão, só a nossa página', rs[i].t.includes('was-espera')); g.v = (g.v || 0) + 1; g.em = seg * 1000 + roda(g.c, seg * 1000) * 1000; } }); if (voltas === 1) primeira.espera = lote.filter(g => !g.fim).length; gente = gente.filter(g => !g.fim); }
  console.log(`  multidão de 600 no mesmo segundo, Webflow com 50 por segundo: ${primeira.espera} viram a espera; todos dentro em ${ultimo} s; ${total} pedidos ao todo`); ok('todos entram sozinhos em até 45 s', !gente.length && ultimo <= 45, ultimo); await y.mf.dispose(); }
process.exitCode = fim('página de espera') ? 1 : 0;
