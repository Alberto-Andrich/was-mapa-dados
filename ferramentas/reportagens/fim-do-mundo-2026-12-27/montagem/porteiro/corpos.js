// PROPOSTA (27/12/2026), não aplicada: a reportagem inteira sai no código da página no domínio oficial (bom para busca e para quem lê sem script).
// O texto continua só no Worker. Sem isto a página funciona igual: o fim-do-mundo-1.0.0.js põe o mesmo corpo no navegador.
// Página nova servida assim: mais uma linha em CORPOS. Desfazer: tirar a linha.
const CORPOS = { '/world/where-is-the-end-of-the-world': ['was-fim-do-mundo', '/v1/reportagens/fim-do-mundo/corpo-1.0.0-'] };
export async function comCorpo(r, url, env) {
  const m = url.pathname.replace(/\/+$/, '').match(/^(?:\/(en|es|fr))?(\/world\/[a-z0-9-]+)$/), c = m && Object.prototype.hasOwnProperty.call(CORPOS, m[2]) && CORPOS[m[2]];
  if (!c || r.status !== 200 || !/^text\/html/i.test(r.headers.get('content-type') || '') || typeof HTMLRewriter === 'undefined') return r;
  try {
    const x = await env.ASSETS.fetch(new Request(url.origin + c[1] + (m[1] || 'pt') + '.html')); if (x.status !== 200) return r;
    const t = await x.text(); if (!t.includes('id="' + c[0] + '"')) return r;
    let foi = false;
    return new HTMLRewriter().on('header.pg-avex-section', { element(e) { if (!foi) { foi = true; e.after(t, { html: true }); } } }).transform(r);
  } catch (e) { return r; }
}
