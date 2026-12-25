// Monta porteiro/porteiro.js a partir do worker/porteiro.js de hoje, por trocas exatas (para se um trecho tiver mudado). Uso, na raiz do repo: node ferramentas/seo-2026-12-26/porteiro/monta.mjs
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url)), DE = process.argv[2] || 'worker/porteiro.js';
let s = fs.readFileSync(DE, 'utf8'); const antes = s;
const troca = (a, b) => { const n = s.split(a).length - 1; if (n !== 1) { console.error('PAREI: trecho achado ' + n + ' vezes: ' + a.slice(0, 90)); process.exit(1); } s = s.replace(a, () => b); };

// 4) robôs que leem a entrada como ela é
troca("const ROBO = /bot\\b|", "// 26/12/2026: a Inspeção de URL do Search Console, os outros leitores do Google e quem busca a pedido de um assistente também leem cada endereço como ele é\nconst ROBO = /Google-InspectionTool|GoogleOther|Google-CloudVertexBot|(?:ChatGPT|Claude|Perplexity)-User|bot\\b|");

// constantes e funções novas, logo antes das páginas do portal
troca("// Páginas do portal: acrescenta o canonical", `// ===== SEO da abertura, 26/12/2026. Guia e como desfazer: ferramentas/seo-2026-12-26/LEIA.md =====
// 1) hreflang: true = o porteiro liga as 4 línguas entre si, só na página que não trouxer hreflang do Webflow.
const HREFLANG = false;
// 2) Língua na entrada depois da abertura: true = quem chega de fora em / vai para a língua do país ou do aparelho. Ligar só com o menu 3.60 no ar.
const ENTRADA = false;
// Páginas que o índice da busca só achou em português: ficam sem hreflang até alguém conferir as outras línguas. Conferida: tirar o nome daqui.
const SO_PT = /^\\/historias\\/(?:de-volta-as-origens-da-terra|nos-trilhos-da-vida|onca-pintada)$/;
const FOTO_PADRAO = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-og-1200.jpg'; // página sem foto de compartilhamento
// páginas de sistema e de uso interno: fora do mapa do site e sem hreflang
const SEM_MAPA = /^(?:\\/(?:en|es|fr))?\\/(?:departamentos|especialidades-do-staff|site-styles|product|checkout|order-confirmation|paypal-checkout|search|reframe|photo-sheet-internal|folha-de-fotos-uso-interno|places-data|dados-lugares|em-breve-[a-z0-9]+|401|404)(?:\\/|$)/;
const etiquetasDeLingua = url => {
  const b = url.pathname.replace(/^\\/(?:en|es|fr)(?=\\/|$)/, '').replace(/\\/+$/, '');
  if (SO_PT.test(b) || SEM_MAPA.test(b)) return '';
  const u = l => ('https://' + OFICIAL + ((l === 'pt' ? '' : '/' + l) + b || '/')).replace(/[<>"]/g, encodeURIComponent).replace(/&/g, '&amp;');
  // x-default: para quem não fala nenhuma das 4. Nas páginas de dentro, inglês; na entrada, / quando ela escolhe a língua sozinha
  return ['pt', ...LINGUAS].map(l => [l, u(l)]).concat([['x-default', !b && ENTRADA ? u('pt') : u('en')]]).map(([l, h]) => '<link rel="alternate" hreflang="' + l + '" href="' + h + '">').join('');
};
// Entrada depois da abertura. Ordem: robô e pedido sem língua (o Googlebot não manda) leem / em português; clique dentro do site nunca é desviado; depois vale a escolha do menu (was_lg), o país e o aparelho.
export function linguaDaEntrada(req, pais) {
  const h = n => req.headers.get(n) || '', al = h('accept-language');
  if (ROBO.test(h('user-agent')) || !al) return 'pt';
  if (h('sec-fetch-mode') && h('sec-fetch-mode') !== 'navigate') return 'pt'; // script lendo a página, não uma pessoa chegando
  let de = ''; try { de = new URL(h('referer')).hostname; } catch (e) {}
  if (h('sec-fetch-site') === 'same-origin' || ehOficial(de)) return 'pt'; // já estava no site e clicou num link para /
  const c = h('cookie').match(/(?:^|;\\s*)was_lg=(pt|en|es|fr)(?:;|$)/); if (c) return c[1];
  if (PAIS[pais]) return PAIS[pais];
  const m = al.match(/^\\s*(pt|es|fr)\\b/i); // fora das listas de países: a primeira língua do aparelho; nos países mistos só o francês conta, como no teaser
  return m && (!MISTO.has(pais) || /fr/i.test(m[1])) ? m[1].toLowerCase() : 'en';
}
const naEntrada = (req, url) => url.pathname === '/' && (req.method === 'GET' || req.method === 'HEAD');
export function entrada(req, url, pais, ligada = ENTRADA) {
  if (!ligada || !naEntrada(req, url)) return null;
  const lg = linguaDaEntrada(req, pais);
  return lg === 'pt' ? null : vai('/' + lg + url.search, 302, { 'cache-control': 'private, no-store', vary: 'Cookie, Accept-Language, User-Agent, Referer, Sec-Fetch-Site' });
}
// a página / passa a depender de quem chega: o navegador não a guarda (a cópia na borda continua, uma por endereço)
export function soDele(r, req, url, ligada = ENTRADA) {
  if (!ligada || !naEntrada(req, url)) return r;
  const s = new Response(r.body, r); s.headers.set('cache-control', 'private, no-cache'); return s;
}

// Páginas do portal: acrescenta o canonical`);

// 2) foto padrão + hreflang, dentro de completa()
troca("    let tem = false;\n", "    let tem = false, foto = false, linguas = false, outro = false; // outro: o Webflow aponta outro endereço como o principal, ou pede para não indexar\n");
troca(".on('link[rel=\"canonical\"]', { element() { tem = true; } })", ".on('link[rel=\"canonical\"]', { element(e) { tem = true; if ((e.getAttribute('href') || '').replace(/\\/+$/, '') !== canon.replace(/\\/+$/, '')) outro = true; } })\n      .on('link[rel=\"alternate\"][hreflang]', { element() { linguas = true; } }).on('meta[name=\"robots\"]', { element(e) { if (/noindex/i.test(e.getAttribute('content') || '')) outro = true; } })");
troca(".on('meta[property=\"og:image\"]', VAZIO)", ".on('meta[property=\"og:image\"]', { element(e) { if ((e.getAttribute('content') || '').trim()) foto = true; else e.remove(); } })");
troca("f.before('<script defer src=\"' + MEDICAO", "if (HREFLANG && !linguas && !outro) f.before(etiquetasDeLingua(url), { html: true }); if (!foto) f.before('<meta property=\"og:image\" content=\"' + FOTO_PADRAO + '\">', { html: true }); f.before('<script defer src=\"' + MEDICAO");

// 1) endereços do site antigo
troca("const caminho = u =>", `// 26/12/2026: endereços do site antigo que não têm página nem regra no Webflow. Conferidos um a um: ferramentas/seo-2026-12-26/ENDERECOS.md
// 301 = a mesma página com outro nome. 302 = a mais próxima, enquanto não se decide se a antiga volta.
const GENTE = '/aventureiros-e-exploradores/';
const VELHOS = [
  [/^galerias\\/al-andrich-(a-beleza-oculta-da-natureza|santorini)$/, m => '/galerias/alberto-andrich-' + m[1], 301],
  [/^(?:videos\\/(?:alexandre-socci-kaiak(?:-no-vulcao-kilauea)?|teaser-do-programa-kaiak)|galerias-de-videos\\/alexandre-socci-videos)$/, () => GENTE + 'alexandre-socci'],
  [/^(?:videos\\/arthur-simoes-e-a-volta-ao-mundo-de-bicicleta|galerias-de-videos\\/arthur-simoes-videos)$/, () => GENTE + 'arthur-simoes'],
  [/^(?:videos\\/canyoning-ou-canionismo-por-sanner-moraes|galerias-de-videos\\/sanner-moraes-videos)$/, () => GENTE + 'sanner-moraes'],
  [/^(?:videos\\/mundo-por-terra-[a-z0-9-]+|galerias-de-videos\\/mundo-por-terra-videos)$/, () => GENTE + 'roy-rudnick-e-michelle-weiss'],
  [/^galerias-de-videos\\/(al-andrich|marcos-palhares|valter-patrial)-videos$/, m => GENTE + m[1]],
  [/^waslives(?:\\/[a-z0-9-]+)?$/, () => '/historico-de-atividades/was-inova-com-lives-inspiradoras-conectando-e-promovendo-a-aventura-responsavel'],
  [/^(?:(?:videos|galerias-de-videos|canal-was)(?:\\/[a-z0-9-]+)?|(?:conteudo|content)\\/(?:canal-was|was-channel))$/, () => '/content/film-library'],
  [/^(?:conteudo|content)\\/(?:autores|authors)$/, () => '/world/one-photo-one-story'],
  [/^aventureiros-e-exploradores\\/marlon-macarini$/, () => '/autores/marlon-macarini'],
  [/^aventureiros-e-exploradores\\/(?:bruno-vargas|sabrina-marmirolli-paschoal|thiago-salles|tiago-santa-ritta|vicente-albanez)$/, () => '/world/explorers-and-adventurers'],
];
const semVelhos = p => { const m = p.match(/^(\\/(?:en|es|fr))?\\/([a-z0-9-]+(?:\\/[a-z0-9-]+)?)\\/?$/); if (!m) return null; for (const [re, para, status] of VELHOS) { const v = m[2].match(re); if (v) return vai((m[1] || '') + para(v), status || 302, { 'cache-control': 'public, max-age=3600' }); } return null; };
const caminho = u =>`);
// 3) mapa do site
troca("return VAZIA.test(p) || APOIO.test(p)", "return SEM_MAPA.test(p) || !!semVelhos(p) || VAZIA.test(p) || APOIO.test(p)");

// ligações no porteiro
troca("    return semApoio(p) || semFora(p) || semGerais(p) || semRetidas(p) || semVazia(p) || marcaGuia(completa(await semCartoes(await umH1(await pagina(req, url, ctx), url), url), url, false), p);",
"    return entrada(req, url, req.cf && req.cf.country) || semApoio(p) || semFora(p) || semGerais(p) || semRetidas(p) || semVazia(p) || semVelhos(p) || soDele(marcaGuia(completa(await semCartoes(await umH1(await pagina(req, url, ctx), url), url), url, false), p), req, url);");
troca("semVazia(p); if (d) return d;", "semVazia(p) || semVelhos(p); if (d) return d;\n    if (url.searchParams.has('ensaio-lingua')) { const e = entrada(req, url, url.searchParams.get('ensaio-lingua').toUpperCase(), true); if (e) return e; } // ensaio pelo link secreto: /?ensaio-lingua=FR");

for (const re of [/export const ABERTURA = .*/, /const HASH = .*/, /export function teaser[\s\S]*?\n}/, /export function linguaDoVisitante[\s\S]*?\n}/, /export function desvioDeIdioma[\s\S]*?\n}/]) if (antes.match(re)[0] !== (s.match(re) || [])[0]) { console.error('PAREI: mudou o que não podia: ' + re); process.exit(1); }
fs.writeFileSync(path.join(AQUI, 'porteiro.js'), s); fs.writeFileSync(path.join(AQUI, 'porteiro-antes.js'), antes);
console.log('ok', s.length, 'bytes');
