/* WAS · Arquivos do Webflow servidos pelo nosso domínio (1/1/2027, porteiro 41).
   Por quê: cada página carrega do CDN do Webflow uns 200 KB comprimidos de CSS, JS e imagens do menu. Robô que finge navegador, sem memória, baixa isso em CADA página, e conta na banda do Webflow.
   O que faz: no HTML entregue, troca https://cdn.prod.website-files.com/<pasta>/... por /v1/wf/<pasta>/...; o Worker busca cada arquivo uma vez no CDN e guarda: na cidade e, se for CSS ou JS, também na cópia do mundo (cofre-paginas.js).
   Publicação nova: o Webflow muda o nome do arquivo (o código no meio do nome), então o endereço novo é buscado sozinho. Nada a fazer. Só entra arquivo com esse código no nome: o conteúdo de um endereço nunca muda.
   Lista fechada: só o CDN do Webflow, só as duas pastas da WAS, só as extensões abaixo. Falhou: 302 para o endereço original, e a página não quebra.
   Os bytes saem iguais aos do CDN, então o integrity das páginas continua valendo. O caminho mantém a forma do original: pedaço de JS ou url() relativos caem aqui também.
   Desligar: TROCA = false e subir. As páginas voltam a apontar para o CDN na hora; a rota fica, para quem está com a página aberta. */
export const TROCA = false; // 1/1/2027, 23h48: desligada por escolha (estilos e programas são só 4% da banda dos arquivos). Ligar: true
export const ROTA_WF = '/v1/wf/';
const CDN = 'https://cdn.prod.website-files.com/', CASA = 'https://www.worldadventuresociety.org';
const PASTA = /^(?:5c8fb586e1e6032286bcf1ef|5c923f7917f49d6c349d9483)(?:\/|%2F)/i; // o site e o CMS da WAS
const TIPOS = { css: 'text/css; charset=utf-8', js: 'text/javascript; charset=utf-8', webp: 'image/webp', svg: 'image/svg+xml', woff2: 'font/woff2' };
const FIXO = /(?:\/|%2F)[0-9a-f]{24}(?:_|%2F)[^\/]*$|\.[0-9a-f]{8,40}(?:\.min)?\.[a-z0-9]+$/i; // código do arquivo no nome
const MAX = 8000000, PRAZO = 6000, DESCANSO = 60000;
let falhas = 0, parada = 0;

const limpo = c => PASTA.test(c) && c.length < 400 && /^[A-Za-z0-9._()%\/@+,!-]+$/.test(c) && !/\.\.|\/\/|%(?:2e|5c|00|25|0[ad])/i.test(c);
const tipoDe = c => { const e = (c.match(/\.([a-z0-9]+)$/i) || [])[1]; return e && Object.hasOwn(TIPOS, e.toLowerCase()) ? e.toLowerCase() : ''; };
// endereço do CDN -> caminho nosso; null quando não é caso de trocar. O %2F vira ~ para nenhuma normalização de endereço no caminho o desfazer
export function paraNos(endereco, quais = /^(?:css|js)$/) {
  if (!String(endereco).startsWith(CDN)) return null;
  const c = endereco.slice(CDN.length); return limpo(c) && quais.test(tipoDe(c)) && FIXO.test(c) ? ROTA_WF + c.replace(/%2F/gi, '~') : null;
}
// caminho nosso -> [endereço do CDN, tipo]; tipo vazio = só desvia, não guarda; null = não é nosso
export function paraCdn(caminho) {
  const c = caminho.slice(ROTA_WF.length).replace(/~/g, '%2F'); if (!limpo(c)) return null;
  return [CDN + c, FIXO.test(c) ? tipoDe(c) : ''];
}

const muda = (atr, quais) => ({ element(e) { const v = paraNos(e.getAttribute(atr) || '', quais); if (v) e.setAttribute(atr, v); } });
const IMG = { element(e) { if (e.getAttribute('srcset')) return; const v = paraNos(e.getAttribute('src') || '', /^(?:webp|svg)$/); if (v) e.setAttribute('src', v); } }; // só as do menu e do rodapé, iguais em todas as páginas
// depois de todas as outras reescritas da página. Vale também para a página de erro 404
export function comArquivos(r) {
  if (!TROCA || Date.now() < parada || typeof HTMLRewriter === 'undefined' || !/^text\/html/i.test(r.headers.get('content-type') || '')) return r;
  try {
    const l = r.headers.get('link'); // aviso de preload no cabeçalho: sem trocar aqui, o navegador baixaria duas vezes
    if (l && l.includes(CDN)) { r = new Response(r.body, r); r.headers.set('link', l.replace(/<(https:[^>]+)>/g, (m, u) => '<' + (paraNos(u) || u) + '>')); }
    if (!r.body) return r;
    return new HTMLRewriter().on('script[src^="' + CDN + '"]', muda('src')).on('link[href^="' + CDN + '"]', muda('href'))
      .on('nav img, footer img, [class*="menu"] img, [class*="footer"] img', IMG).transform(r);
  } catch (e) { return r; }
}

export async function arquivoWf(req, url, ctx, mundo, cofre = globalThis.caches && caches.default) {
  const nada = (t, s, h = {}) => new Response(t, { status: s, headers: { 'content-type': 'text/plain; charset=utf-8', 'cache-control': 'no-store', ...h } });
  if (req.method !== 'GET' && req.method !== 'HEAD') return nada('405', 405, { allow: 'GET, HEAD' });
  const alvo = paraCdn(url.pathname); if (!alvo) return nada('404', 404);
  const [cdn, tipo] = alvo, desvia = () => new Response(null, { status: 302, headers: { location: cdn, 'cache-control': 'no-store', 'access-control-allow-origin': '*' } });
  if (!tipo) return desvia();
  const chave = new Request(CASA + url.pathname), util = tipo === 'css' || tipo === 'js', tras = p => { p = Promise.resolve(p).catch(() => {}); if (ctx && ctx.waitUntil) ctx.waitUntil(p); }; // sem o que vier depois de "?": ninguém enche o cofre
  const monta = (corpo, como) => new Response(corpo, { headers: { 'content-type': TIPOS[tipo], 'cache-control': 'public, max-age=31536000, immutable', 'access-control-allow-origin': '*', 'x-content-type-options': 'nosniff', 'x-was-copia': como } });
  const sai = r => req.method === 'HEAD' ? new Response(null, r) : r;
  try {
    const g = cofre && await cofre.match(chave).catch(() => null); if (g) { const s = new Response(g.body, g); s.headers.set('x-was-copia', 'guardada'); return sai(s); }
    const m = util && mundo ? await mundo.le(cdn, false, Date.now()) : null;
    if (m && m.resp) { const b = await m.resp.arrayBuffer(); if (cofre) tras(cofre.put(chave, monta(b, 'guardada'))); return sai(monta(b, 'mundo')); }
    const r = await fetch(cdn, { redirect: 'manual', headers: { accept: '*/*', 'accept-encoding': 'br, gzip', 'user-agent': 'WAS-porteiro' }, signal: AbortSignal.timeout(PRAZO) });
    if (r.status >= 500 || r.status === 429 || r.status === 403) throw new Error('cdn ' + r.status);
    if (r.status !== 200 || /^text\/html/i.test(r.headers.get('content-type') || '') || +(r.headers.get('content-length') || 0) > MAX) { tras(r.body && r.body.cancel()); return desvia(); }
    const b = await r.arrayBuffer(); falhas = 0; if (!b.byteLength || b.byteLength > MAX) return desvia(); // inteiro antes de guardar: nunca guarda pela metade
    if (cofre) tras(cofre.put(chave, monta(b, 'guardada'))); if (util && mundo) tras(mundo.guarda(cdn, Date.now(), monta(b, 'mundo')));
    return sai(monta(b, 'nova'));
  } catch (e) { if (++falhas >= 5) { parada = Date.now() + DESCANSO; falhas = 0; } return desvia(); } // CDN recusando: as páginas voltam a apontar para ele por 1 minuto
}
