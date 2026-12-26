// RSS do portal nas 4 línguas (26/12/2026). Guia e como desfazer: ferramentas/rss-2026-12-26/LEIA.md
// Os dados vêm de rss-dados.js, escrito por ferramentas/rss/gerar.mjs junto do índice da busca. O porteiro decide QUANDO isto aparece (só depois da abertura) e O QUE está escondido.
import DADOS from './rss-dados.js';
const CASA = 'https://www.worldadventuresociety.org';
export const LINGUAS = ['pt', 'en', 'es', 'fr'];
const CANAL = {
  pt: ['pt-BR', 'World Adventure Society', 'Novidades do portal: guias de destino, reportagens, histórias, exploradores, galerias e filmes.'],
  en: ['en', 'World Adventure Society', 'New on the site: destination guides, feature stories, histories, explorers, photo galleries and films.'],
  es: ['es', 'World Adventure Society', 'Novedades del portal: guías de destino, reportajes, historias, exploradores, galerías y películas.'],
  fr: ['fr', 'World Adventure Society', 'Les nouveautés du site : guides de destination, reportages, récits, explorateurs, galeries et films.'],
};
export const TIPOS = {
  guia: { pt: 'Guias de destino', en: 'Destination guides', es: 'Guías de destino', fr: 'Guides de destination' },
  reportagem: { pt: 'Reportagens', en: 'Feature stories', es: 'Reportajes', fr: 'Reportages' },
  historia: { pt: 'Histórias', en: 'Stories', es: 'Historias', fr: 'Récits' },
  explorador: { pt: 'Exploradores', en: 'Explorers', es: 'Exploradores', fr: 'Explorateurs' },
  galeria: { pt: 'Galerias de fotos', en: 'Photo galleries', es: 'Galerías de fotos', fr: 'Galeries de photos' },
  filme: { pt: 'Filmes', en: 'Films', es: 'Películas', fr: 'Films' },
};
// letras de controle não existem em XML 1.0; metade solta de par (emoji cortado) também não
const limpo = t => String(t == null ? '' : t).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\ufffe\uffff]/g, '').replace(/[\ud800-\udbff](?![\udc00-\udfff])|(?<![\ud800-\udbff])[\udc00-\udfff]/g, '');
const x = t => limpo(t).replace(/&/g, '&#x26;').replace(/</g, '&#x3C;').replace(/>/g, '&#x3E;').replace(/"/g, '&#x22;');
const emHtml = t => limpo(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); // a descrição é lida como HTML: o texto é protegido duas vezes
const rfc822 = d => new Date(d).toUTCString().replace('GMT', '+0000');
const pre = l => l === 'pt' ? '' : '/' + l;
export const endereco = l => CASA + pre(l) + '/rss.xml';

export function monta(l, escondida = () => false, dados = DADOS) {
  const [lingua, nome, sobre] = CANAL[l], itens = dados.itens.filter(i => !escondida(i.p) && !escondida(pre(l) + i.p)), capa = CASA + (pre(l) || '/');
  if (!itens.length) return '';
  return '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
    + `\n<title>${x(nome)}</title><link>${capa}</link><description>${x(sobre)}</description><language>${lingua}</language>`
    + `<lastBuildDate>${rfc822(dados.gerado)}</lastBuildDate><ttl>180</ttl><atom:link href="${endereco(l)}" rel="self" type="application/rss+xml"/>`
    + itens.map(i => { const u = x(CASA + pre(l) + i.p); return `\n<item><title>${x(i.l[l][0])}</title><link>${u}</link><guid isPermaLink="true">${u}</guid><pubDate>${rfc822(i.d)}</pubDate><category>${x(TIPOS[i.t][l])}</category><description>${x(emHtml(i.l[l][1]))}</description>`
      + (i.i ? `<enclosure url="${x(i.i[0])}" length="${i.i[1]}" type="${i.i[2]}"/>` : '') + '</item>'; }).join('')
    + '\n</channel></rss>\n';
}
// montado uma vez por língua e guardado na memória do Worker: não consulta o Webflow nem a rede
const PRONTO = {};
const pronto = (l, escondida) => PRONTO[l] || (PRONTO[l] = (() => { const t = monta(l, escondida); let h = 5381; for (let i = 0; i < t.length; i++) h = (h * 33 ^ t.charCodeAt(i)) >>> 0; return { t, tag: '"' + t.length.toString(36) + '-' + h.toString(36) + '"' }; })());

const FEED = /^(?:\/(en|es|fr))?\/rss\.xml$/;
// Endereços que programas de leitura tentam sozinhos, e os RSS por coleção do Webflow (/colecao/rss.xml), que trariam páginas escondidas: todos vão para o RSS da língua.
const OUTROS = /^(?:\/(en|es|fr))?\/(?:(?:[^\/]+\/)+rss\.xml|rss|feed|feed\.xml|atom\.xml|rss\.xml)\/?$/;
// null = não é assunto do RSS, e o porteiro segue como sempre
export function responde(req, url, escondida, ensaio = false) {
  let m = url.pathname.match(FEED);
  if (!m) {
    m = url.pathname.match(OUTROS); if (!m || !DADOS.itens.length) return null;
    return new Response(null, { status: 301, headers: { location: pre(m[1] || 'pt') + '/rss.xml', 'cache-control': ensaio ? 'private, no-store' : 'public, max-age=3600' } });
  }
  const { t, tag } = pronto(m[1] || 'pt', escondida); if (!t) return null;
  if (req.method !== 'GET' && req.method !== 'HEAD') return new Response('405', { status: 405, headers: { allow: 'GET, HEAD' } });
  const h = { 'content-type': 'application/rss+xml; charset=utf-8', 'cache-control': ensaio ? 'private, no-store' : 'public, max-age=1800, stale-while-revalidate=86400', etag: tag, 'last-modified': new Date(DADOS.gerado).toUTCString(), 'x-content-type-options': 'nosniff' };
  if (ensaio) h['x-robots-tag'] = 'noindex, nofollow';
  const tem = (req.headers.get('if-none-match') || '').split(',').map(v => v.trim().replace(/^W\//, ''));
  if (tem.includes(tag) || tem.includes('*')) return new Response(null, { status: 304, headers: h });
  return new Response(req.method === 'HEAD' ? null : t, { headers: h });
}
// uma etiqueta por página, só a da língua dela (cerca de 140 letras)
export const etiqueta = url => { if (!DADOS.itens.length) return ''; const l = (url.pathname.match(/^\/(en|es|fr)(?:\/|$)/) || [])[1] || 'pt'; return '<link rel="alternate" type="application/rss+xml" title="World Adventure Society RSS" href="' + endereco(l) + '">'; };
