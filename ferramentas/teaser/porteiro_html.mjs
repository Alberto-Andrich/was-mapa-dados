// Gera worker/teaser-html.js: a página do teaser inteira, nas 4 línguas, sem Webflow. Uso: node ferramentas/teaser/porteiro_html.mjs 3.1.0
import fs from 'node:fs';
const V = process.argv[2]; if (!V) throw new Error('diga a versão');
const W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/', O = 'https://www.worldadventuresociety.org';
let head = fs.readFileSync(`ferramentas/teaser/head-${V}.html`, 'utf8').replace(/<meta name="robots"[^>]*>\s*/, '');
const corpo = fs.readFileSync(`ferramentas/teaser/footer-${V}.html`, 'utf8');
const js = fs.readFileSync(`v1/teaser/teaser-${V}.js`, 'utf8');
if ((js.match(/\bALVO\s*=[^=]/g) || []).length !== 1) throw new Error('ALVO (data da abertura) definido mais de uma vez: a contagem viraria NaN');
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
// Medição (22/12/2026): GA4 só depois do "Aceitar" do visitante. GA vazio = nada é incluído. Código dado pelo Alberto; é público.
const GA = 'WAS_GA' in process.env ? process.env.WAS_GA : 'G-XGVYVG8CFB'; // fluxo "Site WAS", 22/12/2026; WAS_GA='' tira a medição
if (GA && !/^G-[A-Z0-9]{6,14}$/.test(GA)) throw new Error('código do GA estranho: ' + GA);
const CK = [['Usamos cookies do Google Analytics para saber quantas pessoas visitam esta página e de onde vêm. Só com a sua autorização.', 'Aceitar', 'Recusar', 'Cookies'],
  ['We use Google Analytics cookies to learn how many people visit this page and where they come from. Only with your permission.', 'Accept', 'Decline', 'Cookies'],
  ['Usamos cookies de Google Analytics para saber cuántas personas visitan esta página y de dónde vienen. Solo con tu autorización.', 'Aceptar', 'Rechazar', 'Cookies'],
  ['Nous utilisons des cookies Google Analytics pour savoir combien de personnes visitent cette page et d’où elles viennent. Uniquement avec votre accord.', 'Accepter', 'Refuser', 'Cookies']];
const medir = L => !GA ? '' : `<style>.ck{position:fixed;left:16px;right:16px;bottom:16px;z-index:60;max-width:620px;margin:0 auto;padding:16px 18px;background:#11161d;color:#e6e6e6;border:1px solid #262d37;border-top:4px solid #b90000;border-radius:6px;font:400 15px/1.5 Lato,Arial,sans-serif;box-shadow:0 10px 40px rgba(0,0,0,.6)}.ck p{margin:0 0 12px}.ck div{display:flex;gap:10px;flex-wrap:wrap}.ck button{flex:1 1 120px;min-height:44px;padding:8px 18px;border:1px solid #6b7480;border-radius:4px;background:#1b222b;color:#fff;font:700 15px Lato,Arial,sans-serif;cursor:pointer}.ck button:hover{border-color:#fff}.ck button:focus-visible{outline:3px solid #fff;outline-offset:2px}.ckl{display:block;margin:18px auto 0;padding:10px;background:none;border:0;color:#9aa3ad;font:400 13px Lato,Arial,sans-serif;text-decoration:underline;cursor:pointer}</style><script>(function(){var ID='${GA}',T=${JSON.stringify(CK[L])},K='was_ck',on=false;
function le(){try{return localStorage.getItem(K)}catch(e){return null}}function gr(v){try{localStorage.setItem(K,v)}catch(e){}}
function liga(){if(on)return;on=true;if(!/(^|\\.)worldadventuresociety\\.org$|\\.test$/.test(location.hostname))return; window['ga-disable-'+ID]=false;window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});gtag('js',new Date());gtag('config',ID,{content_group:'teaser'});var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;document.head.appendChild(s)}
function desliga(){window['ga-disable-'+ID]=true;on=false;document.cookie.split(';').forEach(function(c){var n=c.split('=')[0].trim();if(/^_ga/.test(n))['','; domain=.worldadventuresociety.org','; domain='+location.hostname].forEach(function(d){document.cookie=n+'=; Max-Age=0; path=/'+d})})}
function pede(){if(document.querySelector('.ck'))return;var d=document.createElement('section');d.className='ck';d.setAttribute('aria-label',T[3]);d.innerHTML='<p></p><div><button type="button"></button><button type="button"></button></div>';d.querySelector('p').textContent=T[0];var b=d.querySelectorAll('button');b[0].textContent=T[2];b[1].textContent=T[1];b[0].onclick=function(){gr('0');desliga();d.remove()};b[1].onclick=function(){gr('1');liga();d.remove()};document.body.appendChild(d)}
function ev(n,p){if(on&&window.gtag)gtag('event',n,p||{})}
var v=le();if(v==='1')liga();else if(v!=='0')pede();
var f=document.querySelector('.wt-foot');if(f){var l=document.createElement('button');l.type='button';l.className='ckl';l.textContent=T[3];l.onclick=pede;f.parentNode.appendChild(l)}
var ok=document.querySelector('.wt-fok');if(ok){var ja=0;new MutationObserver(function(){if(!ok.hidden&&!ja){ja=1;try{navigator.sendBeacon('/porta/inscrito','teaser')}catch(e){}ev('generate_lead',{form_name:'avise-me',lead_source:'teaser'})}}).observe(ok,{attributes:true,attributeFilter:['hidden']})}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('#wt-share a,#wt-share button');if(a)ev('share',{method:a.textContent.trim(),content_type:'teaser'})})})()</script>`;
// guarda a língua escolhida nos botões (cookie de funcionamento, 30 dias), para a entrada não desviar de volta
const LINGUA = "<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.wt-lg a[hreflang]');if(a)document.cookie='was_lg='+a.getAttribute('hreflang').slice(0,2)+'; path=/; max-age=2592000; SameSite=Lax'},true)</script>";
const saida = {};
LG.forEach((l, L) => {
  const faltam = [];
  const b = corpo.replace(/(<([a-z0-9]+)[^>]*\sdata-t="([a-z0-9]+)"[^>]*>)[^<]*(<\/\2>)/gi, (m, a, t, c, f) => { if (!T[c]) { faltam.push(c); return m; } return a + e(L === 3 ? fr(T[c][3]) : T[c][L]) + f; }).replace('<div id="wt" class="wt" lang="pt-BR">', `<div id="wt" class="wt" lang="${HL[L]}">`);
  if (faltam.length) console.log(l, 'sem texto:', faltam);
  const ld = { '@context': 'https://schema.org', '@graph': [{ '@type': 'Organization', '@id': O + '/#org', name: 'World Adventure Society', alternateName: 'WAS', url: O + '/', logo: LOGO }, { '@type': 'WebPage', url: u(L), name: TIT[L], description: DES[L], inLanguage: HL[L], isPartOf: { '@type': 'WebSite', name: 'World Adventure Society', url: O + '/' }, publisher: { '@id': O + '/#org' }, primaryImageOfPage: IMG }] };
  saida[l] = `<!DOCTYPE html><html lang="${HL[L]}" data-tema="escuro" data-wf-domain="www.worldadventuresociety.org" data-wf-site="5c8fb586e1e6032286bcf1ef"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>${e(TIT[L])} · World Adventure Society</title><meta name="description" content="${e(DES[L])}"><meta name="robots" content="%ROBOTS%"><meta name="theme-color" content="#000000"><link rel="canonical" href="${u(L)}">${alt}<link rel="icon" href="${LOGO}"><link rel="apple-touch-icon" href="${LOGO}"><meta property="og:type" content="website"><meta property="og:site_name" content="World Adventure Society"><meta property="og:locale" content="${OGL[L]}"><meta property="og:url" content="${u(L)}"><meta property="og:title" content="${e(TIT[L])}"><meta property="og:description" content="${e(OGD[L])}"><meta property="og:image" content="${IMG}"><meta property="og:image:width" content="1200"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">${JSON.stringify(ld).replace(/</g, '\\u003c')}</script>${BASE}${head}${ABRE}</head><body>${b}${LINGUA}${medir(L)}</body></html>`;
});
fs.writeFileSync('worker/teaser-html.js', `// Gerado por ferramentas/teaser/porteiro_html.mjs a partir do teaser ${V}. Não editar à mão.\nexport default ${JSON.stringify(saida)};\n`);
console.log(LG.map(l => l + ' ' + saida[l].length).join(', '));
