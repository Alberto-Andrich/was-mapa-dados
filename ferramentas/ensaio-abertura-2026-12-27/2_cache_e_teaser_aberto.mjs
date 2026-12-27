// Parte 2 e 6: a página do teaser não pode ficar guardada depois da hora; quem está com o teaser aberto passa sozinho; formulário e aviso de inscrição. Uso: node 2_cache_e_teaser_aberto.mjs
import vm from 'node:vm'; import { sobe, placar, H0, LGS, W } from './base.mjs';
const { ok, fim } = placar(), { mf, pede, idas } = await sobe();
try {
  // A. quanto tempo o navegador ou uma cópia no caminho pode guardar o teaser: hora do pedido + max-age nunca passa da abertura
  for (const seg of [3600, 90, 60, 59.5, 30, 1, 0.9, 0.3]) for (const l of LGS) {
    const t = H0 - seg * 1000, r = await pede(l || '/', t), m = +((r.cc || '').match(/max-age=(\d+)/) || [0, 0])[1];
    ok(`teaser ${l || '/'} pedido ${seg} s antes`, r.s === 200 && r.t.includes('wt-hero') && (l ? t + m * 1000 <= H0 : r.cc === 'private, no-cache'), r.cc);
    ok(`teaser ${l || '/'} sem ETag nem data`, !r.etag && !r.c('last-modified'));
  }
  // B. o mesmo endereço, pedido antes e no segundo da abertura: a borda não guarda o teaser
  for (const l of LGS) { await pede(l || '/', H0 - 1); const r = await pede(l || '/', H0); ok('virou no mesmo endereço ' + (l || '/'), r.t.includes('PORTAL')); }
  // C. desvios de antes não ficam na memória do navegador
  for (const p of ['/lives', '/en/destinations/petra', '/historias/x']) { const r = await pede(p, H0 - 5000); ok('desvio de antes sem guardar ' + p, r.s === 302 && r.cc === 'no-store'); }
  // D. link secreto com ensaio-cache guarda a página do PORTAL (e só ela) na mesma chave do público
  const ck = { cookie: 'was_porta=ensaio-da-virada' }; await pede('/films/chang?ensaio-cache=1', H0 - 30 * 60000, { h: ck }); let r = await pede('/films/chang', H0 - 60000); ok('cópia aquecida não vaza antes da hora', r.s === 302);
  idas.length = 0; r = await pede('/films/chang', H0 - 30 * 60000 + 599000); ok('ainda antes: teaser', r.s === 302); r = await pede('/films/chang', H0 + 1000); ok('aquecida há 30 min: portal, e o Webflow é consultado', r.t.includes('PORTAL') && ['nova', 'refazendo'].includes(r.copia), r.copia);
  // E. visitante com o teaser aberto: roda o script de verdade da página num relógio falso
  const html = {}; for (const l of LGS) html[l] = (await pede(l || '/', H0 - 60000)).t;
  const recarga = (l, agora, adianto = 0) => { // devolve em que segundo (hora certa) a página pediu para recarregar
    const s = [...html[l].matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]).filter(x => x.includes('location.reload')); if (s.length !== 1) return null;
    let rel = agora, saiu = null; const fila = []; const ctx = { location: { hostname: 'www.worldadventuresociety.org', reload() { saiu = rel; } }, Math, setInterval(f, ms) { const o = { f, em: rel + ms, ms }; fila.push(o); return o; }, clearInterval(o) { fila.splice(fila.indexOf(o), 1); }, setTimeout(f, ms) { fila.push({ f, em: rel + ms }); }, Date: { UTC: Date.UTC, now: () => rel + adianto } };
    vm.runInNewContext(s[0], ctx); for (let i = 0; i < 100000 && saiu === null && fila.length; i++) { fila.sort((a, b) => a.em - b.em); const o = fila[0]; rel = o.em; if (o.ms) o.em += o.ms; else fila.shift(); o.f(); } return (saiu - H0) / 1000; };
  for (const l of LGS) { const x = Array.from({ length: 300 }, () => recarga(l, H0 - 60000)); ok('teaser aberto recarrega sozinho ' + (l || '/'), Math.min(...x) >= 3 && Math.max(...x) <= 42, Math.min(...x) + ' a ' + Math.max(...x)); if (!l) console.log('  recarrega entre', Math.min(...x).toFixed(1), 'e', Math.max(...x).toFixed(1), 's depois da hora'); }
  // relógio do aparelho adiantado 5 minutos: quantas vezes recarrega à toa até a hora?
  let t = H0 - 5 * 60000, n = 0; while (t < H0 && n < 500) { t = H0 + recarga('/en', t, 5 * 60000) * 1000; n++; } console.log('  aparelho 5 min adiantado: recarrega', n, 'vezes, e entra no portal na hora certa');
  // se o teaser fosse posto de volta DEPOIS da hora (só mudando a data do porteiro), quem o abre entraria em laço:
  const laco = recarga('/en', H0 + 600000); console.log('  teaser aberto 10 min DEPOIS da hora: recarrega de novo', (laco - 600).toFixed(1), 's depois, e assim sem fim');
  // F. aviso de inscrição: antes, no meio da virada e depois
  for (const [nome, q] of [['antes', H0 - 60000], ['teaser ainda aberto, já passou da hora', H0 + 20000], ['1/1/2027', H0 + 9e7]]) { r = await pede('/porta/inscrito', q, { m: 'POST', corpo: 'teaser', h: { origin: W, 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'no-cors', 'sec-fetch-dest': 'empty' } }); ok('aviso de inscrição ' + nome, r.s === 204, r.s); }
  ok('formulário do teaser fala direto com o Webflow, não com a página', !/action=/.test(html[''].match(/<form[^>]*>/)[0]));
} finally { await mf.dispose(); }
process.exitCode = fim('cache e teaser aberto') ? 1 : 0;
