// 27/12/2026: a reportagem inteira sai no código da página no domínio oficial (bom para busca e para quem lê sem script).
// O texto continua só no Worker. Sem isto a página funciona igual: o fim-do-mundo-1.0.3.js põe o mesmo corpo no navegador.
// Página nova servida assim: mais uma linha em CORPOS. Desfazer: tirar a linha.
const CORPOS = { '/world/where-is-the-end-of-the-world': ['was-fim-do-mundo', '/v1/reportagens/fim-do-mundo/corpo-1.0.3-'], '/content/drawings-and-illustrations': ['was-desenhos', '/v1/acervo/desenhos/corpo-2.2.0-'], '/world/explorers-today': ['was-exploradores-hoje', '/v1/exploradores/hoje/corpo-1.0.0-'], '/content/film-library': ['was-filmes', '/v1/filmes/catalogo/corpo-1.1.2-'], '/world/buried-in-antarctic-ice': ['was-relatos', '/v1/series/relatos/buried-in-antarctic-ice-1.0.3-'], '/world/hanging-over-aconcagua': ['was-relatos', '/v1/series/relatos/hanging-over-aconcagua-1.0.4-'], '/world/masters': ['was-mestres', '/v1/mestres/corpo-1.2.1-'], '/world/from-the-first-elements-to-the-stars': ['was-primeiros-elementos', '/v1/reportagens/primeiros-elementos/corpo-1.1.1-'], '/world/the-origin-of-life': ['was-origem-da-vida', '/v1/reportagens/origem-da-vida/corpo-1.1.1-'], '/world/the-great-extinctions': ['was-grandes-extincoes', '/v1/reportagens/grandes-extincoes/corpo-1.1.1-'], '/world/languages-in-contact': ['was-linguas-em-contato', '/v1/reportagens/linguas-em-contato/corpo-1.1.1-'], '/world/physics-and-mathematics-of-travel': ['was-fisica-da-viagem', '/v1/reportagens/fisica-da-viagem/corpo-1.1.1-'], '/world/the-exploration-of-space': ['was-exploracao-espacial', '/v1/reportagens/exploracao-espacial/corpo-1.0.0-'], '/world/everest-without-oxygen': ['was-everest-sem-oxigenio', '/v1/reportagens/everest-sem-oxigenio/corpo-1.0.0-'], '/world/conservation-and-preservation': ['was-conservar-preservar', '/v1/reportagens/conservar-preservar/corpo-1.0.2-'], '/about/privacy': ['was-legal', '/v1/legal/privacy-1.0.2-'], '/about/terms': ['was-legal', '/v1/legal/terms-1.0.0-'], '/about/removal-request': ['was-legal', '/v1/legal/removal-request-1.0.0-'], '/about/children-and-families': ['was-legal', '/v1/legal/children-and-families-1.0.0-'] };
// Série inteira: /<pasta> é a entrada e /<pasta>/<história> é o arquivo de mesmo nome. História nova: só subir os 4 arquivos. Guia: ferramentas/series/encontros/aprovados.
const SERIES = { encounters: ['was-encontros', '/v1/series/encontros/', '1.3.0'], 'duel-of-ideas': ['was-duelos', '/v1/series/duelos/', '1.2.0'], 'useful-links': ['was-links-uteis', '/v1/links-uteis/', '1.0.0'] };
// Bloco "No Duelo de ideias" no fim das páginas do Tribunal: [id, começo do arquivo, versão, depois de quê na entrada, depois de quê no caso]. O texto do caso continua no CMS. Desfazer: tirar a linha. Guia: ferramentas/series/duelos/estrutura.
const VOLTA = { 'court-of-history': ['was-duelos-volta', '/v1/series/duelos/volta-', '1.2.0', '#casos', '.w-richtext'] };
// 1/1/2027: história corrigida sobe de versão sozinha, sem refazer a série. Desfazer: tirar a linha.
const TROCA = { 'duel-of-ideas/bombard-lindemann-drinking-seawater': '1.2.1', 'duel-of-ideas/stefansson-amundsen-friendly-arctic': '1.2.1' };
const CABECA = 'header.pg-avex-section';
const tem = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
function acha(p) {
  p = p.replace(/\/+$/, '');
  let m = p.match(/^(?:\/(en|es|fr))?(\/(?:world|content|about)\/[a-z0-9-]+)$/);
  if (m) return tem(CORPOS, m[2]) ? [CORPOS[m[2]][0], CORPOS[m[2]][1] + (m[1] || 'pt') + '.html', CABECA] : null;
  m = p.match(/^(?:\/(en|es|fr))?\/([a-z-]+)(?:\/([a-z0-9-]+))?$/);
  const T = m && [SERIES, VOLTA].find(o => tem(o, m[2])); if (!T) return null;
  const [id, pasta, v, naEntrada, noCaso] = T[m[2]]; return [id, pasta + (m[3] || 'entrada') + '-' + (tem(TROCA, m[2] + '/' + m[3]) ? TROCA[m[2] + '/' + m[3]] : v) + '-' + (m[1] || 'pt') + '.html', (m[3] ? noCaso : naEntrada) || CABECA];
}
export async function comCorpo(r, url, env) {
  const c = acha(url.pathname);
  if (!c || r.status !== 200 || !/^text\/html/i.test(r.headers.get('content-type') || '') || typeof HTMLRewriter === 'undefined') return r;
  try {
    const x = await env.ASSETS.fetch(new Request(url.origin + c[1])); if (x.status !== 200) return r;
    const t = await x.text(); if (!t.includes('id="' + c[0] + '"')) return r;
    let foi = false;
    return new HTMLRewriter().on(c[2], { element(e) { if (!foi) { foi = true; e.after(t, { html: true }); } } }).transform(r);
  } catch (e) { return r; }
}
