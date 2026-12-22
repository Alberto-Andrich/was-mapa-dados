// Gera worker/teaser-html.js: a página do teaser inteira, nas 4 línguas, sem Webflow. Uso: node ferramentas/teaser/porteiro_html.mjs 3.1.0
import fs from 'node:fs';
const V = process.argv[2]; if (!V) throw new Error('diga a versão');
const W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/', O = 'https://www.worldadventuresociety.org';
let head = fs.readFileSync(`ferramentas/teaser/head-${V}.html`, 'utf8').replace(/<meta name="robots"[^>]*>\s*/, '');
const corpo = fs.readFileSync(`ferramentas/teaser/footer-${V}.html`, 'utf8');
const js = fs.readFileSync(`v1/teaser/teaser-${V}.js`, 'utf8');
const i = js.indexOf('var T={') + 6; let n = 0, k = i, q = '';
for (; k < js.length; k++) { const c = js[k]; if (q) { if (c === '\\') k++; else if (c === q) q = ''; continue; } if (c === '"' || c === "'") q = c; else if (c === '{') n++; else if (c === '}' && !--n) break; }
const T = new Function('return ' + js.slice(i, k + 1))();
const LG = ['pt', 'en', 'es', 'fr'], HL = ['pt-BR', 'en', 'es', 'fr'], OGL = ['pt_BR', 'en_US', 'es_ES', 'fr_FR'];
const TIT = ['A aventura vai ganhar um novo mundo', 'Adventure is getting a whole new world', 'La aventura va a tener un mundo nuevo', 'L’aventure va changer de monde'];
const DES = ['A WAS faz 10 anos e abre o seu novo portal em 31 de dezembro, às 23h59 UTC (20h59 em Brasília). Veja a contagem regressiva e o que vem por aí.',
  'WAS turns 10 and opens its new website on December 31, at 23:59 UTC. Watch the countdown and see what is coming.',
  'La WAS cumple 10 años y abre su nuevo portal el 31 de diciembre, a las 23:59 UTC. Sigue la cuenta regresiva y mira lo que viene.',
  'La WAS fête ses 10 ans et ouvre son nouveau portail le 31 décembre, à 23 h 59 UTC. Suivez le compte à rebours et découvrez ce qui arrive.'];
const OGD = ['O último minuto de uma década. O primeiro passo da próxima. O novo portal da World Adventure Society abre em 31 de dezembro, às 23h59 UTC.',
  'The last minute of a decade. The first step of the next. The new World Adventure Society website opens on December 31, at 23:59 UTC.',
  'El último minuto de una década. El primer paso de la próxima. El nuevo portal de la World Adventure Society abre el 31 de diciembre, a las 23:59 UTC.',
  'La dernière minute d’une décennie. Le premier pas de la suivante. Le nouveau portail de la World Adventure Society ouvre le 31 décembre, à 23 h 59 UTC.'];
const e = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const fr = s => s.replace(/ ([:;?!»])/g, '\u00a0$1').replace(/« /g, '«\u00a0');
const u = L => O + (L ? '/' + LG[L] : '/');
const alt = LG.map((l, L) => `<link rel="alternate" hreflang="${HL[L]}" href="${u(L)}">`).join('') + `<link rel="alternate" hreflang="x-default" href="${u(0)}">`;
const IMG = W + 'home/mapa-capa-v2-og-1200.jpg', LOGO = W + 'teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp';
// o que o CSS do Webflow dava de graça à página
const BASE = '<style>body{font-family:Lato,Arial,sans-serif}*{box-sizing:border-box}img{max-width:100%;vertical-align:middle;border:0}figure{margin:0}button,input{font:inherit;color:inherit}button{cursor:pointer}[hidden]{display:none!important}</style>';
// na hora da abertura, recarrega sozinho, espalhado em até 40 s; só no domínio oficial
const ABRE = "<script>(function(){if(!/(^|\\.)worldadventuresociety\\.org$/.test(location.hostname))return;var A=Date.UTC(2026,11,31,23,59,0),i=setInterval(function(){if(Date.now()>=A){clearInterval(i);setTimeout(function(){location.reload()},3000+Math.random()*37000)}},1000)})()</script>";
const saida = {};
LG.forEach((l, L) => {
  const faltam = [];
  const b = corpo.replace(/(<([a-z0-9]+)[^>]*\sdata-t="([a-z0-9]+)"[^>]*>)[^<]*(<\/\2>)/gi, (m, a, t, c, f) => { if (!T[c]) { faltam.push(c); return m; } return a + e(L === 3 ? fr(T[c][3]) : T[c][L]) + f; }).replace('<div id="wt" class="wt" lang="pt-BR">', `<div id="wt" class="wt" lang="${HL[L]}">`);
  if (faltam.length) console.log(l, 'sem texto:', faltam);
  const ld = { '@context': 'https://schema.org', '@graph': [{ '@type': 'Organization', '@id': O + '/#org', name: 'World Adventure Society', alternateName: 'WAS', url: O + '/', logo: LOGO }, { '@type': 'WebPage', url: u(L), name: TIT[L], description: DES[L], inLanguage: HL[L], isPartOf: { '@type': 'WebSite', name: 'World Adventure Society', url: O + '/' }, publisher: { '@id': O + '/#org' }, primaryImageOfPage: IMG }] };
  saida[l] = `<!DOCTYPE html><html lang="${HL[L]}" data-tema="escuro" data-wf-domain="www.worldadventuresociety.org" data-wf-site="5c8fb586e1e6032286bcf1ef"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>${e(TIT[L])} · World Adventure Society</title><meta name="description" content="${e(DES[L])}"><meta name="robots" content="%ROBOTS%"><meta name="theme-color" content="#000000"><link rel="canonical" href="${u(L)}">${alt}<link rel="icon" href="${LOGO}"><link rel="apple-touch-icon" href="${LOGO}"><meta property="og:type" content="website"><meta property="og:site_name" content="World Adventure Society"><meta property="og:locale" content="${OGL[L]}"><meta property="og:url" content="${u(L)}"><meta property="og:title" content="${e(TIT[L])}"><meta property="og:description" content="${e(OGD[L])}"><meta property="og:image" content="${IMG}"><meta property="og:image:width" content="1200"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">${JSON.stringify(ld).replace(/</g, '\\u003c')}</script>${BASE}${head}${ABRE}</head><body>${b}</body></html>`;
});
fs.writeFileSync('worker/teaser-html.js', `// Gerado por ferramentas/teaser/porteiro_html.mjs a partir do teaser ${V}. Não editar à mão.\nexport default ${JSON.stringify(saida)};\n`);
console.log(LG.map(l => l + ' ' + saida[l].length).join(', '));
