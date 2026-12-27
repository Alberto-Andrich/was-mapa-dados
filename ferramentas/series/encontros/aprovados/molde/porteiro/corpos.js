// 27/12/2026: a reportagem inteira sai no código da página no domínio oficial (bom para busca e para quem lê sem script).
// O texto continua só no Worker. Sem isto a página funciona igual: o fim-do-mundo-1.0.3.js põe o mesmo corpo no navegador.
// Página nova servida assim: mais uma linha em CORPOS. Desfazer: tirar a linha.
const CORPOS = { '/world/where-is-the-end-of-the-world': ['was-fim-do-mundo', '/v1/reportagens/fim-do-mundo/corpo-1.0.3-'] };
// Série inteira: /<pasta> é a entrada e /<pasta>/<história> é o arquivo de mesmo nome. História nova: só subir os 4 arquivos. PROPOSTA de ferramentas/series/encontros/aprovados.
const SERIES = { encounters: ['was-encontros', '/v1/series/encontros/', '1.0.0'] };
const tem = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
function acha(p) {
  p = p.replace(/\/+$/, '');
  let m = p.match(/^(?:\/(en|es|fr))?(\/world\/[a-z0-9-]+)$/);
  if (m) return tem(CORPOS, m[2]) ? [CORPOS[m[2]][0], CORPOS[m[2]][1] + (m[1] || 'pt') + '.html'] : null;
  m = p.match(/^(?:\/(en|es|fr))?\/([a-z-]+)(?:\/([a-z0-9-]+))?$/);
  if (!m || !tem(SERIES, m[2])) return null;
  const [id, pasta, v] = SERIES[m[2]]; return [id, pasta + (m[3] || 'entrada') + '-' + v + '-' + (m[1] || 'pt') + '.html'];
}
export async function comCorpo(r, url, env) {
  const c = acha(url.pathname);
  if (!c || r.status !== 200 || !/^text\/html/i.test(r.headers.get('content-type') || '') || typeof HTMLRewriter === 'undefined') return r;
  try {
    const x = await env.ASSETS.fetch(new Request(url.origin + c[1])); if (x.status !== 200) return r;
    const t = await x.text(); if (!t.includes('id="' + c[0] + '"')) return r;
    let foi = false;
    return new HTMLRewriter().on('header.pg-avex-section', { element(e) { if (!foi) { foi = true; e.after(t, { html: true }); } } }).transform(r);
  } catch (e) { return r; }
}
