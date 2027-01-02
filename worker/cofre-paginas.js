/* WAS · Cópia única das páginas, para o mundo inteiro (1/1/2027, porteiro 41). Guia: o começo de pagina(), em porteiro.js.
   Por quê: a cópia da borda (caches.default) vale só na cidade em que foi feita; cada cidade buscava tudo de novo no Webflow. Aqui fica uma cópia só, que todas as cidades consultam antes do Webflow.
   Onde: no cofre que já existe (ligação CONTAS, classe ContagemWAS), mas num objeto separado, chamado "paginas". A contagem de visitas mora no objeto "site" e não é tocada. Nada novo no wrangler.jsonc nem no painel.
   O que guarda: só página pública (200, HTML) e o mapa do site, buscados sem cookie, sem busca e sem parâmetros. Nenhum dado de quem visita.
   Rede apressada: 40 páginas diferentes em 5 minutos vindas do mesmo provedor na mesma cidade, ou 120 da mesma cidade. Ninguém é bloqueado: recebe a cópia de até 24 horas. A conta usa o número do provedor e o nome da cidade, nunca o IP, e fica só na memória, por 5 minutos.
   Desligar: LIGADA = false e subir. Tudo volta a ser como no porteiro 40. */
import { quem } from './contagem.js';
export const LIGADA = true;
const JANELA = 300000, POR_REDE = 40, POR_CIDADE = 120, MAX_REDES = 500; // por provedor+cidade e por cidade
const GUARDA = 604800000, MAX_PAGINAS = 20000, MAX_BYTES = 1500000; // 7 dias; hoje são cerca de 8 mil endereços; página comprimida maior que 1,5 MB não entra
const PRAZO_MS = 1200, DESCANSO_MS = 60000; // cofre lento ou fora do ar: o site segue sem ele, e depois de 3 falhas descansa 1 minuto
const NAO_LEVA = /^(?:set-cookie|vary|age|expires|date|cache-control|content-length|content-encoding|transfer-encoding|connection|server|report-to|nel|alt-svc|x-was-.*|cf-.*)$/i;

/* ---- lado do site ---- */
const passa = (corpo, filtro) => new Response(corpo).body.pipeThrough(filtro);
export const redesDe = cf => { const c = cf && cf.city ? cf.city + '|' + (cf.country || '') : ''; return c ? [...(cf.asn ? ['p|' + cf.asn + '|' + c] : []), 'c|' + c] : []; };
let falhas = 0, parada = 0;
// null = desligada: pagina() faz tudo como antes
export function copiaUnica(env, cf) {
  if (!LIGADA || !env || !env.CONTAS) return null;
  const pede = (rota, opcoes) => env.CONTAS.get(env.CONTAS.idFromName('paginas'), { locationHint: 'enam' }).fetch('https://cofre/' + rota, { method: 'POST', ...opcoes });
  const tenta = async (f, prazo = PRAZO_MS) => {
    if (Date.now() < parada) return null; let t;
    try { const r = await Promise.race([f(), new Promise((_, nao) => { t = setTimeout(() => nao(new Error('prazo')), prazo); })]); falhas = 0; return r; }
    catch (e) { if (++falhas >= 3) { parada = Date.now() + DESCANSO_MS; falhas = 0; } return null; } finally { clearTimeout(t); }
  };
  return {
    suspeito: req => quem(req)[0] === 'suspeito', // a mesma regra do painel de visitas
    // devolve { apressada, hora, resp }, sem resp quando não há cópia; null quando o cofre não respondeu. conta: true só para quem se apresenta como navegador
    le: (u, conta, agora) => tenta(async () => {
      const r = await pede('pagina-le', { body: JSON.stringify({ u, agora, redes: conta ? redesDe(cf) : [] }) }), apressada = r.headers.get('x-apressada') === '1';
      if (r.status === 204) return { apressada }; if (r.status !== 200) throw new Error('cofre ' + r.status);
      const h = new Headers(JSON.parse(decodeURIComponent(r.headers.get('x-cab')))), corpo = await r.arrayBuffer(); // o corpo inteiro chega dentro do prazo
      return { apressada, hora: Number(r.headers.get('x-hora')), resp: new Response(passa(corpo, new DecompressionStream('gzip')), { status: 200, headers: h }) };
    }),
    // r: uma cópia da resposta, só para isto. Chamada por trás: ninguém espera
    guarda: async (u, hora, r) => {
      if (Date.now() < parada) return;
      const cab = [...r.headers].filter(([k]) => !NAO_LEVA.test(k)), corpo = await new Response(passa(r.body, new CompressionStream('gzip'))).arrayBuffer(); if (corpo.byteLength > MAX_BYTES) return;
      await tenta(async () => { const x = await pede('pagina-guarda', { body: corpo, headers: { 'x-u': u, 'x-hora': String(hora), 'x-cab': encodeURIComponent(JSON.stringify(cab)) } }); if (!x.ok) throw new Error('cofre ' + x.status); }, 5000); // por trás, sem pressa
    },
  };
}

/* ---- lado do cofre: chamado por ContagemWAS.fetch quando a rota começa com "pagina-" ---- */
// quantas páginas diferentes cada rede pediu nos últimos 5 minutos
export function apressada(mapa, chaves, u, agora) {
  let sim = false;
  for (const k of chaves) {
    let m = mapa.get(k); if (!m) { if (mapa.size >= MAX_REDES) mapa.delete(mapa.keys().next().value); m = new Map(); } else mapa.delete(k);
    mapa.set(k, m); m.delete(u); m.set(u, agora); // as mais antigas ficam na frente
    for (const [x, t] of m) { if (agora - t < JANELA && m.size <= 400) break; m.delete(x); }
    if (m.size >= (k[0] === 'p' ? POR_REDE : POR_CIDADE)) sim = true;
  }
  return sim;
}
export async function cofrePaginas(obj, rota, req) {
  const sql = obj.sql; if (!obj.redes) { obj.redes = new Map(); obj.limpou = 0; sql.exec('CREATE TABLE IF NOT EXISTS paginas(u TEXT PRIMARY KEY, hora INTEGER NOT NULL, cab TEXT NOT NULL, corpo BLOB NOT NULL)'); }
  if (rota === 'pagina-le') {
    const c = await req.json(), h = { 'x-apressada': apressada(obj.redes, (c.redes || []).slice(0, 2), c.u, c.agora) ? '1' : '0' }, r = [...sql.exec('SELECT hora, cab, corpo FROM paginas WHERE u=?', c.u)][0];
    return r ? new Response(r.corpo, { headers: { ...h, 'x-hora': String(r.hora), 'x-cab': r.cab } }) : new Response(null, { status: 204, headers: h });
  }
  if (rota === 'pagina-guarda') {
    const u = req.headers.get('x-u') || '', hora = Number(req.headers.get('x-hora')), corpo = await req.arrayBuffer(); if (!u || !(hora > 0) || !corpo.byteLength || corpo.byteLength > MAX_BYTES) return new Response(null, { status: 400 });
    sql.exec('INSERT INTO paginas(u,hora,cab,corpo) VALUES(?,?,?,?) ON CONFLICT(u) DO UPDATE SET hora=excluded.hora, cab=excluded.cab, corpo=excluded.corpo WHERE excluded.hora>paginas.hora', u, hora, req.headers.get('x-cab') || '%5B%5D', corpo); // a mais nova vence
    if (hora - obj.limpou > 3600000) { // faxina, uma vez por hora
      obj.limpou = hora; sql.exec('DELETE FROM paginas WHERE hora<?', hora - GUARDA);
      const n = [...sql.exec('SELECT COUNT(*) AS n FROM paginas')][0].n; if (n > MAX_PAGINAS) sql.exec('DELETE FROM paginas WHERE u IN (SELECT u FROM paginas ORDER BY hora LIMIT ?)', n - MAX_PAGINAS);
    }
    return new Response(null, { status: 204 });
  }
  return new Response(null, { status: 404 });
}
