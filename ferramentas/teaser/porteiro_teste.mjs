// Ensaio do porteiro sem rede. Uso: node porteiro_teste.mjs <chave>
import { porteiro, ABERTURA } from '../../worker/porteiro.js';
const K = process.argv[2]; let passou = 0, ruim = 0;
globalThis.fetch = async r => new Response('SITE', { headers: { 'cache-control': 'public, max-age=99' } });
const vai = async (u, o = {}, t = ABERTURA - 864e5) => { const r = new Request(u, { redirect: 'manual', ...o }); Object.defineProperty(r, 'cf', { value: { country: o.pais || 'BR' } }); return porteiro(r, new URL(u), t); };
const W = 'https://www.worldadventuresociety.org';
const ok = (n, c) => { c ? passou++ : (ruim++, console.log('FALHOU', n)); };
let r, t;
for (const [p, l, x] of [['/', 'pt-BR', 'A aventura vai ganhar'], ['/en', 'en', 'Adventure is getting'], ['/es/', 'es', 'un mundo nuevo'], ['/fr', 'fr', 'changer de monde']]) { r = await vai(W + p + '?fbclid=1'); t = await r.text(); ok('teaser ' + p, r.status === 200 && t.includes(`<html lang="${l}"`) && t.includes(x) && t.includes('index, follow') && !t.includes('noindex') && !t.includes('%ROBOTS%') && !t.includes('was-mirror')); }
r = await vai(W + '/aventureiros-e-exploradores/x'); ok('interna', r.status === 302 && r.headers.get('location') === '/');
r = await vai(W + '/en/library'); ok('interna en', r.headers.get('location') === '/en');
r = await vai('https://worldadventuresociety.org/en?a=1'); ok('raiz', r.status === 301 && r.headers.get('location') === W + '/en?a=1');
r = await vai('http://www.worldadventuresociety.org/fr'); ok('http', r.status === 301 && r.headers.get('location') === W + '/fr');
r = await vai('http://www.worldadventuresociety.org/.well-known/x'); ok('http certificado', await r.text() === 'SITE');
r = await vai(W + '/wp-login.php'); ok('lixo', r.status === 404);
r = await vai(W + '/.well-known/acme-challenge/x'); ok('certificado', await r.text() === 'SITE');
r = await vai(W + '/porta/errada'); ok('chave errada', r.status === 302 && !r.headers.get('set-cookie'));
r = await vai(W + '/porta/' + K); ok('chave certa', /was_porta=.+HttpOnly; Secure/.test(r.headers.get('set-cookie') || ''));
r = await vai(W + '/qualquer', { headers: { cookie: 'a=1; was_porta=' + K } }); ok('com cookie', await r.text() === 'SITE' && r.headers.get('cache-control') === 'private, no-store' && /noindex/.test(r.headers.get('x-robots-tag')));
r = await vai(W + '/', { headers: { cookie: 'was_porta=falso' } }); ok('cookie falso', (await r.text()).includes('wt-hero'));
r = await vai(W + '/', { method: 'POST', body: 'x' }); ok('post', r.status === 405);
r = await vai(W + '/', { method: 'HEAD' }); ok('head', r.status === 200 && await r.text() === '');
r = await vai(W + '/robots.txt'); ok('robots', (await r.text()).includes('Allow: /'));
r = await vai(W + '/sitemap.xml'); ok('sitemap', (await r.text()).split('<loc>').length === 5);
r = await vai(W + '/en', {}, ABERTURA - 1000); ok('1 s antes', (await r.text()).includes('wt-hero') && r.headers.get('cache-control') === 'public, max-age=1');
r = await vai(W + '/', {}, ABERTURA); ok('na hora', await r.text() === 'SITE');
r = await vai(W + '/library', {}, ABERTURA + 1); ok('depois', await r.text() === 'SITE');
for (const [pais, para, h] of [['BR', null], ['PT', null], ['AR', '/es'], ['ES', '/es'], ['FR', '/fr'], ['SN', '/fr'], ['US', '/en'], ['JP', '/en'], ['DE', '/en'], ['XX', '/en'], ['CH', '/fr', { 'accept-language': 'fr-CH,fr;q=0.9' }], ['CH', '/en', { 'accept-language': 'de-CH' }], ['US', null, { cookie: 'x=1; was_lg=pt' }], ['BR', '/en', { cookie: 'was_lg=en' }], ['US', null, { 'user-agent': 'Mozilla/5.0 (compatible; Googlebot/2.1)' }], ['US', null, { 'user-agent': 'WhatsApp/2.23' }]]) { r = await vai(W + '/?utm=a', { pais, headers: h || {} }); ok('idioma ' + pais + JSON.stringify(h || ''), para ? r.status === 302 && r.headers.get('location') === para + '?utm=a' : r.status === 200); }
r = await vai(W + '/fr', { pais: 'BR' }); ok('/fr do Brasil fica em francês', r.status === 200 && (await r.text()).includes('lang="fr"'));
r = await vai(W + '/', { pais: 'US', headers: { cookie: 'was_porta=' + K } }); ok('link secreto não desvia', await r.text() === 'SITE');
r = await vai(W + '/', { pais: 'US' }, ABERTURA); ok('depois da abertura não desvia', await r.text() === 'SITE');
r = await vai(W + '/es/temas/mergulho-em-caverna', {}, ABERTURA + 1); ok('tema vazio vai para a busca', r.status === 301 && r.headers.get('location') === '/es/search?query=mergulho%20em%20caverna');
r = await vai(W + '/temas-de-viagem', {}, ABERTURA + 1); ok('nome parecido não desvia', await r.text() === 'SITE');
{ const { limpaSitemap } = await import('../../worker/porteiro.js'); const u = x => `<url>\n<loc>https://www.worldadventuresociety.org${x}</loc>\n<xhtml:link rel="alternate" hreflang="en" href="https://www.worldadventuresociety.org/en${x}"/>\n</url>\n`;
  const s = limpaSitemap('<urlset>' + u('/a') + u('/temas/x') + u('/en/temas/y') + u('/membership/plans') + u('/destinations/temas') + '</urlset>'); ok('sitemap limpo', (s.match(/<loc>/g) || []).length === 2 && s.endsWith('</urlset>') && s.includes('/destinations/temas')); }
console.log('passou', passou, 'falhou', ruim);
