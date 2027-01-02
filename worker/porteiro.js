// Porteiro do domínio oficial (22/12/2026). Até a abertura, todos veem só o teaser; quem tem o link secreto vê o site.
// Só age em worldadventuresociety.org, e só depois que a rota for ligada no painel do Cloudflare. Guia: ferramentas/robos/PORTEIRO.md
import TEASER from './teaser-html.js';
import ROBOTS from './robots.js';
import { POR_TEXTO, POR_FOTO } from './alts.js';
import { POR_DESTINO, FOTO_DESTINO } from './alts-destinos.js';
export const ABERTURA = Date.UTC(2026, 11, 31, 23, 59, 0); // 20h59 em Brasília
const OFICIAL = 'www.worldadventuresociety.org', RAIZ = 'worldadventuresociety.org';
const HASH = 'a50fde3d3c1ba2458b20425f12cba1f96f4a00ba3a36f1ef910417ae60bb1c10'; // SHA-256 da chave; a chave não fica no repositório
const LIXO = /^\/(wp-|wordpress|xmlrpc|cgi-bin|phpmyadmin|vendor\/|\.env|\.git|\.aws|\.vscode)|\.(php\d?|aspx?|jsp|cgi|env|sql|bak)$/i;
// Cópia para treino de IA e ferramentas comerciais de SEO: 403 na borda depois da abertura, sem chegar ao Webflow. Mesma lista do robots.txt.
// Buscadores (Google, Bing, DuckDuckGo, Yandex) e buscas de IA que citam o site (OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-User) passam.
const COPIA = /GPTBot|ClaudeBot|anthropic-ai|CCBot|Bytespider|meta-externalagent|FacebookBot|Amazonbot|cohere-ai|Diffbot|ImagesiftBot|Omgili|Timpibot|PetalBot|AhrefsBot|SemrushBot|MJ12bot|DotBot|DataForSeoBot|BLEXBot|ExaSearchBot|LinkupBot|ShapBot/i; // os três últimos: 1/1/2027, 15h54, com o sim do Alberto
// endereços do tradutor antigo (Weglot): vão para a mesma página no site novo
const ANTIGOS = { 'en.worldadventuresociety.org': '/en', 'pt.worldadventuresociety.org': '' };
const MEDICAO = '/v1/site/medicao-1.0.4.js';
const LINGUAS = ['en', 'es', 'fr'];
// Idioma pelo país do visitante (Alberto, 22/12/2026 19h49): fora destas listas, inglês
const PAIS = {};
'BR PT AO MZ CV GW ST TL'.split(' ').forEach(c => PAIS[c] = 'pt');
'ES AD MX AR CO CL PE VE EC GT CU BO DO HN PY SV NI CR PA UY PR GQ'.split(' ').forEach(c => PAIS[c] = 'es');
'FR MC GP MQ GF RE YT NC PF PM WF BL MF SN CI ML BF NE TG BJ GN CD CG GA CM TD CF DJ KM MG HT'.split(' ').forEach(c => PAIS[c] = 'fr');
// países com mais de uma língua: francês só se o aparelho estiver em francês; senão, inglês
const MISTO = new Set('BE CH LU CA MA DZ TN RW BI VU SC MU LB'.split(' '));
// 26/12/2026: a Inspeção de URL do Search Console, os outros leitores do Google e quem busca a pedido de um assistente também leem cada endereço como ele é
const ROBO = /Google-InspectionTool|GoogleOther|Google-CloudVertexBot|(?:ChatGPT|Claude|Perplexity)-User|bot\b|bot\/|crawl|spider|slurp|facebookexternalhit|whatsapp|telegram|preview|embedly|lighthouse/i;
export function linguaDoVisitante(req, pais) {
  const c = (req.headers.get('cookie') || '').match(/(?:^|;\s*)was_lg=(pt|en|es|fr)\b/);
  if (c) return c[1]; // quem escolheu nos botões fica com a escolha
  if (ROBO.test(req.headers.get('user-agent') || '')) return 'pt'; // buscadores e prévias leem cada endereço como ele é
  if (MISTO.has(pais)) return /^\s*fr\b/i.test(req.headers.get('accept-language') || '') ? 'fr' : 'en';
  return PAIS[pais] || 'en';
}
// só na entrada principal: devolve o desvio para a língua do visitante, ou null se for português
export function desvioDeIdioma(req, url, pais) {
  if (url.pathname !== '/') return null;
  const lg = linguaDoVisitante(req, pais);
  return lg === 'pt' ? null : vai('/' + lg + url.search, 302, { 'cache-control': 'private, no-store', vary: 'Cookie, Accept-Language, User-Agent' });
}
export const ehOficial = h => h === OFICIAL || h === RAIZ || h in ANTIGOS;

export async function confere(chave) {
  if (!chave || chave.length > 100) return false;
  const d = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(chave));
  return [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, '0')).join('') === HASH;
}
const texto = (t, status, h = {}) => new Response(t, { status, headers: { 'content-type': 'text/plain; charset=utf-8', ...h } });
const vai = (para, status, h = {}) => new Response(null, { status, headers: { location: para, 'cache-control': 'no-store', ...h } });

// a língua do teaser quando o caminho é uma das 4 páginas; senão, null
export function linguaDoTeaser(p) {
  if (p === '/') return 'pt';
  const m = p.match(/^\/(en|es|fr)\/?$/);
  return m ? m[1] : null;
}
export function teaser(req, lg, indexar, agora = Date.now()) {
  const resta = Math.max(0, Math.floor((ABERTURA - agora) / 1000));
  const h = { 'content-type': 'text/html; charset=utf-8', 'content-language': lg === 'pt' ? 'pt-BR' : lg, 'cache-control': 'public, max-age=' + Math.min(60, resta), 'x-content-type-options': 'nosniff', 'referrer-policy': 'strict-origin-when-cross-origin', 'x-frame-options': 'SAMEORIGIN' };
  if (lg === 'pt') h['cache-control'] = 'private, no-cache'; // a entrada depende do visitante
  if (!indexar) h['x-robots-tag'] = 'noindex, nofollow';
  return new Response(req.method === 'HEAD' ? null : TEASER[lg].replace('%ROBOTS%', indexar ? 'index, follow, max-image-preview:large' : 'noindex, nofollow'), { headers: h });
}

// ===== SEO da abertura, 26/12/2026. Guia e como desfazer: ferramentas/seo-2026-12-26/LEIA.md =====
// 1) hreflang: true = o porteiro liga as 4 línguas entre si, só na página que não trouxer hreflang do Webflow.
const HREFLANG = false;
// 2) Língua na entrada depois da abertura (Alberto, 25/12/2026, 23h10): true = quem chega de fora em / vai para a língua falada no país; país sem nenhuma das 4, inglês. O menu 3.60 tem de estar no ar antes. Guia: LINGUA-POR-PAIS.md
const ENTRADA = true;
// Listas do SITE, separadas das do teaser (PAIS e MISTO, lá em cima), que não mudam. Fora delas: inglês.
const PAIS_SITE = {};
'BR PT AO MZ CV GW ST TL'.split(' ').forEach(c => PAIS_SITE[c] = 'pt');
'ES AD MX AR CO CL PE VE EC GT CU BO DO HN PY SV NI CR PA UY'.split(' ').forEach(c => PAIS_SITE[c] = 'es');
'FR MC LU GP MQ GF RE YT NC PF PM WF BL MF TF HT SN CI ML BF NE TG BJ GN CD CG GA CF TD DJ KM MG MA DZ TN MR LB'.split(' ').forEach(c => PAIS_SITE[c] = 'fr'); // MA DZ TN MR LB: francês por decisão do Alberto, 26/12/2026, 07h16
// países com mais de uma das nossas línguas: o aparelho escolhe entre elas; sem sinal, vale a primeira, a mais falada ali
const DUAS = { CA: ['en', 'fr'], CH: ['en', 'fr'], BE: ['fr', 'en'], PR: ['es', 'en'], GQ: ['es', 'fr', 'pt'], CM: ['fr', 'en'], BI: ['fr', 'en'], MU: ['fr', 'en'], RW: ['en', 'fr'], SC: ['en', 'fr'], VU: ['en', 'fr'] };
const doAparelho = (al, quais) => al.split(',').map((x, i) => { const [l, ...r] = x.trim().toLowerCase().split(';'), n = parseFloat((r.join(';').match(/q=([\d.]+)/) || [0, 1])[1]); return { l: l.split('-')[0], n, i }; })
  .filter(x => x.n > 0 && quais.includes(x.l)).sort((a, b) => b.n - a.n || a.i - b.i).map(x => x.l)[0] || quais[0];
export const linguaDoPais = (pais, al = '') => Object.hasOwn(DUAS, pais) ? doAparelho(al, DUAS[pais]) : Object.hasOwn(PAIS_SITE, pais) ? PAIS_SITE[pais] : 'en';
// Páginas que o índice da busca só achou em português: ficam sem hreflang até alguém conferir as outras línguas. Conferida: tirar o nome daqui.
const SO_PT = /^\/historias\/(?:de-volta-as-origens-da-terra|nos-trilhos-da-vida|onca-pintada)$/;
// 1/1/2027, pedidos do Alberto (18h15 e 18h28): imagem de compartilhamento que toma o lugar da que está no Webflow
const B_OG = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/', CAPAS_OG = { '/world/where-is-the-end-of-the-world': B_OG + 'reportagens/fim-do-mundo/og-1.0.4.jpg', '/contact/mailing-list': B_OG + 'newsletter/og-newsletter-1.0.0.jpg', '/world/conservation-and-preservation': B_OG + 'reportagens/conservar-preservar/og-1.0.1.jpg' };
const CSS_NOVOS = [['fim-do-mundo-1.0.3.css', 'fim-do-mundo-1.0.4.css'], ['conservar-preservar-1.0.0.css', 'conservar-preservar-1.0.1.css'], ['everest-sem-oxigenio-1.0.0.css', 'everest-sem-oxigenio-1.0.1.css']]; // capa nova de Conservar; cumes inteiros no Everest
const capaOg = url => CAPAS_OG[url.pathname.replace(/^\/(?:en|es|fr)(?=\/)/, '').replace(/\/+$/, '')];
const FOTO_PADRAO = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-og-1200.jpg'; // página sem foto de compartilhamento
const CAPA_GALERIA = { 'leonardo-papini': 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/lp-02-arco-iris-na-trindade-1600.webp', 'thistlegorm': 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Descendiendo_al_Thistlegorm-cor-was-1600.webp' }; // 27/12/2026: galerias sem campo de imagem no CMS
// páginas de sistema e de uso interno: fora do mapa do site e sem hreflang
const SEM_MAPA = /^(?:\/(?:en|es|fr))?\/(?:departamentos|especialidades-do-staff|site-styles|product|checkout|order-confirmation|paypal-checkout|search|reframe|photo-sheet-internal|folha-de-fotos-uso-interno|places-data|dados-lugares|em-breve-[a-z0-9]+|401|404|world\/explorers-and-adventurers)(?:\/|$)/;
// 3) Fichas da equipe que só têm o nome (Alberto, 26/12/2026, 07h16): abertas às pessoas, fora do Google e do mapa do site.
// A ficha ganhou texto? Apagar o nome dela desta lista e subir: volta ao mapa e à busca. Mais nada. Quais já podem sair: node ferramentas/seo-2026-12-26/porteiro/fichas.mjs
const SO_NOME = new Set('adalberto-nunes-da-silva adson-lins alan-de-paula alcides-falanghe ale-dupont alessandra-andrich alessandro-venturini alex-benacon alex-mildenberger alexandre-socci allan-piccinin amandio-palhares amanha-andrich anazelia-tedesco babu-sunuwar barbara-moraes baruc-venditto bruno-vargas cai-yinzhou camila-mata carol-oliveira charles-sampaio chicco-mattos cristian-dimitrius cristiano-muller daniel-rosa daniela-carneiro danilo-ferrero deepak-patidar ed ed-bergsteiger eduardo-nery elias-maio eric-henderson erwan-philippe fabiana-senna fatih-cakaci fernanda-paiva fernando-barros flavio-munaretto-amaral fred-furtado geraldo-wilton glauco-fattore gonzalo-sayavedra goyo-lopez-solares hadi-akkouh haroldo-castro helio-araujo helton-laufer helton-nogas henrique-saldanha hudson-lima ingrid-decker iversen-boscoli jaime-rios jan-pollak janair-siqueira jean-baptiste-gerberon jefferson-costa jiajian-koh jim-davis-almeida jorge-hirose joselle-pinheiro juca-ygarape julio-lobo junia-belfort jyothi-rongala karina-haldrea karina-oliani karol-meyer katia-valadares keli-crixtina kelson-rodrigues ken-surritte krushnaa-patil lemuel-araujo lilian-del-gaudio liz-parkinson lucio-flavo-marini-adorno luiz-trivelatto luzivan-russo-de-oliveira magno-souza magnus-olzon maka marcela-lins marcela-tenorio marcelo-batista-serra marcio-prates marco-brotto marco-brotto-2 marcos-henrique-mascarenhas marcus-delacqua marlon-macarini matias-ola matt-maynard matt-traver mauricio-oliveira melissa-jones michel-zylberberg mike-oshea mila-mikhanovskaia milton-nogueira musa-ibrahim nadine-moosdorf nora-audra odimar-lopez pablo-casado pamela-salinas pati-antunes patricia-almeida paulo-renato-de-carvalho-dias pemba-sherpa priscilla-swellen puana-queiroz rafael-balestieri raj-tamang rangel-andrade reinaldo-figueiredo renata-de-oliveira richard-rasmussen rob-flood rodrigo-yaitul romina-cultrera sandro-abreu sanjib-raj-khanal saulo-giordane sergio-franco sergio-franco-2 sergio-jimenez shafraz-naeem silvio-martins simba-munyambo sonia-paz stella-kleinrath stephanie-vidigal sunil-sharma swellen-fraga sylvio-gomes tania-brotto-haddad tatiana-zanardi tenzin-jamtsho tereza-romero thais-tovar thiago-salles tiago-santa-ritta tim-druett unluer-kocan valter-patrial vanessa-coslop veri-bressane veronica-penido vicente-albanez vitor-braga volker-braun walbert-alcoforado wilfredo-yaconis wuilder-copa'.split(' '));
// rede de proteção (terceira leitura, 26/12/2026): se uma das peças novas falhar, a página sai como saía antes delas
const rede = (f, senao) => { try { return f(); } catch (e) { return senao; } };
const soNome = p => rede(() => { const m = p.match(/^(?:\/(?:en|es|fr))?\/staff\/([^\/]+)\/?$/i); return !!m && SO_NOME.has(m[1].toLowerCase()); }, false);
const marcaFicha = (r, p) => rede(() => { if (r.status !== 200 || !soNome(p)) return r; const s = new Response(r.body, r); s.headers.set('x-robots-tag', 'noindex, follow'); return s; }, r);
const etiquetasDeLingua = url => {
  const b = url.pathname.replace(/^\/(?:en|es|fr)(?=\/|$)/, '').replace(/\/+$/, '');
  if (SO_PT.test(b) || SEM_MAPA.test(b)) return '';
  const u = l => ('https://' + OFICIAL + ((l === 'pt' ? '' : '/' + l) + b || '/')).replace(/[<>"]/g, encodeURIComponent).replace(/&/g, '&amp;');
  // x-default: para quem não fala nenhuma das 4. Nas páginas de dentro, inglês; na entrada, / quando ela escolhe a língua sozinha
  return ['pt', ...LINGUAS].map(l => [l, u(l)]).concat([['x-default', !b && ENTRADA ? u('pt') : u('en')]]).map(([l, h]) => '<link rel="alternate" hreflang="' + l + '" href="' + h + '">').join('');
};
// Entrada depois da abertura. Ordem: robô e pedido sem língua (o Googlebot não manda) leem / em português; clique dentro do site nunca é desviado; depois vale a escolha do menu (was_lg) e, sem ela, a língua do país.
export function linguaDaEntrada(req, pais) {
  const h = n => req.headers.get(n) || '', al = h('accept-language');
  if (ROBO.test(h('user-agent').replace(/Telegram-Android|\bCUBOT/gi, '')) || !al) return 'pt'; // o navegador de dentro do Telegram e os celulares Cubot são gente, não robô
  if (h('sec-fetch-mode') && h('sec-fetch-mode') !== 'navigate') return 'pt'; // script lendo a página, não uma pessoa chegando
  let de = ''; try { de = new URL(h('referer')).hostname; } catch (e) {}
  if (h('sec-fetch-site') === 'same-origin' || ehOficial(de)) return 'pt'; // já estava no site e clicou num link para /
  const c = h('cookie').match(/(?:^|;\s*)was_lg=(pt|en|es|fr)(?:;|$)/); if (c) return c[1];
  return linguaDoPais(pais, al);
}
const naEntrada = (req, url) => url.pathname === '/' && (req.method === 'GET' || req.method === 'HEAD');
export function entrada(req, url, pais, ligada = ENTRADA) {
  if (!ligada || !naEntrada(req, url)) return null;
  const lg = rede(() => linguaDaEntrada(req, pais), 'pt');
  return lg === 'pt' ? null : vai('/' + lg + url.search, 302, { 'cache-control': 'private, no-store', vary: 'Cookie, Accept-Language, User-Agent, Referer, Sec-Fetch-Site' });
}
// a página / passa a depender de quem chega: o navegador não a guarda (a cópia na borda continua, uma por endereço)
export function soDele(r, req, url, ligada = ENTRADA) {
  if (!ligada || !naEntrada(req, url)) return r;
  return rede(() => { const s = new Response(r.body, r); s.headers.set('cache-control', 'private, no-cache'); return s; }, r);
}

// Páginas do portal: acrescenta o canonical (se faltar) e a medição com aviso de cookies. Se algo falhar, a página segue como veio.
const VAZIO = { element(e) { if (!(e.getAttribute('content') || '').trim()) e.remove(); } };
// 24/12/2026: nas listas (Sobreviventes, Mistérios, Perrengues...), o Webflow escreve o link do cartão sem o fim do endereço; o script corrige na tela, e aqui corrigimos no código, para o buscador.
const LISTAS = /^(?:\/(?:en|es|fr))?\/(?:survivors|unsolved-mysteries|mishaps|accidental-discoveries)$/;
const CARTAO = { element(e) { const h = (e.getAttribute('href') || '').replace(/\/$/, ''), s = e.getAttribute('data-slug') || ''; if (LISTAS.test(h) && /^[a-z0-9-]+$/.test(s)) { e.setAttribute('href', h + '/' + s); e.removeAttribute('aria-current'); } } };
// 25/12/2026: o H1 da home e do mapa sai do Webflow em português nas 4 línguas (está num código embutido; o script traduz só na tela). Aqui o buscador já recebe na língua da página.
const H1 = { capa: { en: "World Adventure Society: the Adventure Map, with parks, great summits, diving, treks, long trails, the poles, crossings, bike, off-road, expeditions and whales", es: "World Adventure Society: el Mapa de la aventura, con parques, grandes cumbres, buceo, trekkings, grandes senderos, polos, travesías, bici, off-road, expediciones y ballenas", fr: "World Adventure Society : la Carte de l’aventure, avec parcs, grands sommets, plongée, treks, grands sentiers, pôles, traversées, vélo, tout-terrain, expéditions et baleines" },
  mapa: { en: "World Adventure Map: national parks, protected areas, great summits and whales", es: "Mapa de la aventura en el mundo: parques nacionales, áreas protegidas, grandes cumbres y ballenas", fr: "Carte de l’aventure dans le monde : parcs nationaux, aires protégées, grands sommets et baleines" } };
const titulo = (k, url) => ({ element(e) { const m = url.pathname.match(/^\/(en|es|fr)(?:\/|$)/); if (m) e.setInnerContent(H1[k][m[1]]); } });
// 25/12/2026: texto alternativo na língua da página (worker/alts.js, gerado por ferramentas/alts/gerar.py). Gravar "alt" no CMS recria a foto no Webflow; aqui nada muda lá.
const altDaFoto = url => { const g = (url.pathname.match(/^\/(en|es|fr)(?:\/|$)/) || [])[1] || 'pt'; return { element(e) {
  const a = (e.getAttribute('alt') || '').trim();
  if (a && a.length < 250) { const n = Object.hasOwn(POR_TEXTO, a) && POR_TEXTO[a][g]; if (n) e.setAttribute('alt', n); return; } // 250 ou mais: o modelo das histórias põe o texto inteiro no alt
  for (const id of (e.getAttribute('src') || '').match(/[0-9a-f]{24}/g) || []) if (Object.hasOwn(POR_FOTO, id)) { e.setAttribute('alt', POR_FOTO[id][g]); return; } else if (!a && Object.hasOwn(FOTO_DESTINO, id)) { e.setAttribute('alt', POR_DESTINO[FOTO_DESTINO[id]][g]); return; }
  if (a && (e.getAttribute('class') || '').includes('cpg-umafoto')) e.setAttribute('alt', ''); // foto de história sem descrição pronta: o título ao lado já diz o que é
} }; };
// ===== Decisões do Alberto, 25/12/2026, 19h37. Guia e como desfazer: ferramentas/decisoes-2026-12-25/LEIA.md =====
// 1) Histórias de "Uma foto, uma história" fora do ar até ficarem certas: vão para a página da série. Voltar uma: tirar o nome daqui.
const RETIDAS = 'um-amigo-na-fronteira';
// 2) Ferramenta de roteiros escondida (endereço novo e os antigos em português): vai para Rotas e caminhos. Voltar: ROTEIROS = null.
const ROTEIROS = 'itineraries|roteiros';
// 3) Facebook antigo: com FACEBOOK vazio, o ícone sai do rodapé e dos dados estruturados. Página nova: escrever o endereço dela aqui, e o ícone volta.
const FACEBOOK = '';
// 4) Guias no Google: 'desligado' = como hoje; 'brando' = só os liberados no mapa do site; 'firme' = os outros também com noindex, follow.
//    Com a lista vazia nada liga, para um engano não esconder todos. LIBERADOS: o fim do endereço (/destinations/petra -> petra), um por linha. Vale nas 4 línguas.
const GUIAS = 'desligado';
const LIBERADOS = new Set(`
`.split(/\s+/).filter(Boolean));

const HIST_FORA = new RegExp('^(/(?:en|es|fr))?/historias/(?:' + RETIDAS + ')/?$'), LINK_HIST = new RegExp('/historias/(?:' + RETIDAS + ')/?(?:[?#]|$)');
const ROT_FORA = ROTEIROS ? new RegExp('^(/(?:en|es|fr))?/(?:world|mundo-was)/(?:' + ROTEIROS + ')/?$') : /^\b$/, LINK_ROT = ROTEIROS ? new RegExp('/(?:world|mundo-was)/(?:' + ROTEIROS + ')/?(?:[?#]|$)') : /^\b$/;
const semRetidas = p => { let m = p.match(HIST_FORA); if (m) return vai((m[1] || '') + '/world/one-photo-one-story', 302, { 'cache-control': 'no-store' }); m = p.match(ROT_FORA); return m ? vai((m[1] || '') + '/world/routes-and-trails', 302, { 'cache-control': 'no-store' }) : null; };
const GUIA = /^(?:\/(?:en|es|fr))?\/destinations\/([^\/]+)\/?$/;
const guiaRetido = p => { const m = p.match(GUIA); return !!m && LIBERADOS.size > 0 && !LIBERADOS.has(m[1]); };
const marcaGuia = (r, p) => { if (GUIAS !== 'firme' || r.status !== 200 || !guiaRetido(p)) return r; const s = new Response(r.body, r); s.headers.set('x-robots-tag', 'noindex, follow'); return s; };
// links das páginas: história retida e ícone do Facebook saem; roteiros sai de menu e rodapé, e no resto passa a apontar para Rotas e caminhos
const TIRA_HIST = { element(e) { if (LINK_HIST.test(e.getAttribute('href') || '')) e.remove(); } };
const TIRA_ROT = { element(e) { if (LINK_ROT.test(e.getAttribute('href') || '')) e.remove(); } };
const MUDA_ROT = { element(e) { const h = e.getAttribute('href') || ''; if (LINK_ROT.test(h)) e.setAttribute('href', h.replace(/\/(?:world|mundo-was)\/[^?#]*/, '/world/routes-and-trails')); } };
const FACE = 'https?:\\\\?/\\\\?/(?:[a-z-]+\\.)?facebook\\.com\\\\?/worldadventuresociety\\\\?/?', EH_FACE = new RegExp('^' + FACE + '(?:[?#]|$)', 'i');
const TROCA_FACE = { element(e) { if (!EH_FACE.test(e.getAttribute('href') || '')) return; if (FACEBOOK) e.setAttribute('href', FACEBOOK); else if (/icon/i.test(e.getAttribute('class') || '')) e.remove(); else e.removeAndKeepContent(); } };
const q = s => new RegExp(s, 'gi'), FQ = '"' + FACE + '"';
const ldSemFace = x => FACEBOOK ? x.replace(q(FQ), () => JSON.stringify(FACEBOOK)) : x.replace(q('("sameAs"\\s*:\\s*)' + FQ), '$1[]').replace(q(',\\s*' + FQ), '').replace(q(FQ + '\\s*,?\\s*'), '');
// ===== Dados estruturados (JSON-LD) das páginas fixas, 26/12/2026. Guia e como desfazer: ferramentas/seo-ld-2026-12-26/LEIA.md =====
// As páginas fixas trazem endereços antigos e, em en, es e fr, o texto em português. Aqui saem com o endereço de hoje e com o título e a descrição da própria página.
// Páginas do CMS (destinos, exploradores, histórias...) não passam por aqui. Desligar: LD_FIXAS = null.
const LD_FIXAS = /^(?:\/(en|es|fr))?(\/(?:(?:world|about|content)\/[a-z0-9-]+|radar))\/?$/;
// endereço antigo -> atual, pelas regras 301 do Webflow (redirects-2026-12-21-leva5.csv), já no destino final. Endereço que não está aqui fica como veio.
const LD_ENDERECOS = new Map();
const ldPares = (antiga, nova, lista) => lista.trim().split(/\s+/).forEach(x => { const [a, b] = x.split('>'); LD_ENDERECOS.set(antiga + a, nova + (b || a)); });
ldPares('/mundo-was/', '/world/', `antarctica auroras brejoes-connection cambridge-bay castles costa-rica inuit northeast-greenland northwest-passage pantanal socotra yellowstone
  a-saga-da-aeropostale>aeropostale a-saga-da-navegacao-portuguesa>portuguese-navigators astrofotografia>astrophotography aventura-na-educacao>adventure-in-education continentes>continents
  destaque-do-dia>highlight-of-the-day expedicoes>expeditions expedicoes-historicas>historic-expeditions expedicoes-parceiras>partner-expeditions exploradores-e-aventureiros>explorers-and-adventurers
  herois-invisiveis>unsung-heroes incendios-do-pantanal-2020>pantanal-fires-2020 joias-vivas-da-costa-rica>living-jewels-of-costa-rica mapa-da-aventura>adventure-map morcegos>bats mundo-por-terra>world-by-land
  navios-da-ciencia>science-ships o-salto>the-leap previsao-do-tempo>weather risco-calculado>calculated-risk rota-polar>polar-route rotas-e-caminhos>routes-and-trails territorios-de-aventura>adventure-territories
  uma-foto-uma-historia>one-photo-one-story grandes-exploradores>great-explorers grandes-exploradores-aviacao>great-explorers-aviation grandes-exploradores-ciencia>great-explorers-science
  grandes-exploradores-cavernas-e-mundo-subterraneo>great-explorers-caves-and-underground grandes-exploradores-desertos-e-grandes-travessias>great-explorers-deserts-and-great-crossings
  grandes-exploradores-espaco-e-estratosfera>great-explorers-space-and-stratosphere grandes-exploradores-montanhas>great-explorers-mountains grandes-exploradores-polos>great-explorers-poles
  grandes-exploradores-oceanos-e-navegacao>great-explorers-oceans-and-navigation grandes-exploradores-rios-e-grandes-descidas>great-explorers-rivers-and-great-descents
  grandes-exploradores-selvas-e-florestas-tropicais>great-explorers-jungles-and-rainforests grandes-exploradores-sertao-e-povos-indigenas>great-explorers-backlands-and-indigenous-peoples`);
// 29 páginas de parques que viraram guias (backup-webflow/paginas-parques-antigas-2026-12-15/de-para.json)
ldPares('/mundo-was/', '/destinations/', `parque-nacional-banff>banff-national-park parque-nacional-canaima>canaima-national-park parque-nacional-corcovado>corcovado-national-park
  parque-nacional-da-chapada-diamantina>chapada-diamantina-national-park parque-nacional-da-chapada-dos-veadeiros>chapada-dos-veadeiros-national-park parque-nacional-da-serra-da-capivara>serra-da-capivara-national-park
  parque-nacional-de-etosha>etosha-national-park parque-nacional-de-sarek>sarek-national-park parque-nacional-de-yellowstone>yellowstone-national-park parque-nacional-de-yosemite>yosemite-national-park
  parque-nacional-del-manu>manu-national-park parque-nacional-do-grand-canyon>grand-canyon-national-park parque-nacional-do-iguacu>iguazu-national-park parque-nacional-do-itatiaia>itatiaia-national-park
  parque-nacional-do-kilimanjaro>kilimanjaro-national-park parque-nacional-do-nordeste-da-groenlandia>northeast-greenland-national-park parque-nacional-do-pantanal-matogrossense>pantanal-matogrossense-national-park
  parque-nacional-do-serengeti>serengeti-national-park parque-nacional-dos-lagos-de-plitvice>plitvice-lakes-national-park parque-nacional-dos-lencois-maranhenses>lencois-maranhenses-national-park
  parque-nacional-e-reserva-denali>denali-national-park-and-preserve parque-nacional-galapagos>galapagos-national-park parque-nacional-kruger>kruger-national-park parque-nacional-los-glaciares>los-glaciares-national-park
  parque-nacional-marinho-de-fernando-de-noronha>fernando-de-noronha-marine-national-park parque-nacional-sagarmatha>sagarmatha-national-park parque-nacional-torres-del-paine>torres-del-paine-national-park
  parque-nacional-vatnajokull>vatnajokull-national-park reserva-de-caca-de-moremi>moremi-game-reserve`);
ldPares('/sobre-a-was/', '/about/', 'conhecendo-a-was>meet-the-was historico-de-atividades>activity-history linha-do-tempo>timeline o-que-fazemos>what-we-do onde-estamos>where-we-are palavra-do-presidente>presidents-message quem-somos>who-we-are');
ldPares('/conteudo/', '/content/', 'audios>audio documentos>documents filmoteca>film-library galerias-de-fotos>photo-galleries jornais-e-revistas>newspapers-and-magazines literatura-recomendada>library mapas>maps');
ldPares('/explorers/', '/explorers/', 'harper-and-stuck>hudson-stuck hillary-and-tenzing>edmund-hillary lewis-and-clark>meriwether-lewis nain-singh-and-kintup>nain-singh susi-and-chuma>james-chuma');
ldPares('/aventureiros-e-exploradores/', '/aventureiros-e-exploradores/', 'igor-belly>igor-bely');
// nomes soltos em português que não são o título da página: [en, es, fr]
const LD_NOMES = new Map(Object.entries({
  'Início': ['Home', 'Inicio', 'Accueil'], 'A WAS': ['The WAS', 'La WAS', 'La WAS'], 'Sobre a WAS': ['About the WAS', 'Sobre la WAS', 'À propos de la WAS'],
  'Grandes exploradores': ['Great explorers', 'Grandes exploradores', 'Grands explorateurs'], 'Territórios de Aventura': ['Adventure Territories', 'Territorios de Aventura', 'Territoires d’aventure'], 'Expedições': ['Expeditions', 'Expediciones', 'Expéditions'],
  'Pantanal: o pulso das águas': ['Pantanal: the pulse of the waters', 'Pantanal: el pulso de las aguas', 'Pantanal : le pouls des eaux'], 'Fundador e presidente': ['Founder and president', 'Fundador y presidente', 'Fondateur et président'],
  'Brasil': ['Brazil', 'Brasil', 'Brésil'], 'São Paulo, Brasil': ['São Paulo, Brazil', 'São Paulo, Brasil', 'São Paulo, Brésil'], 'Canadá': ['Canada', 'Canadá', 'Canada'], 'Estados Unidos': ['United States', 'Estados Unidos', 'États-Unis'],
  'Groenlândia': ['Greenland', 'Groenlandia', 'Groenland'], 'Iêmen': ['Yemen', 'Yemen', 'Yémen'], 'Iacútia': ['Yakutia', 'Yakutia', 'Iakoutie'], 'Corredor de Wakhan': ['Wakhan Corridor', 'Corredor de Wakán', 'Corridor du Wakhan'],
  'Cordilheira dos Andes': ['Andes', 'Cordillera de los Andes', 'Cordillère des Andes'], 'Patagônia': ['Patagonia', 'Patagonia', 'Patagonie'], 'Antártica': ['Antarctica', 'Antártida', 'Antarctique'],
  'Passagem Noroeste': ['Northwest Passage', 'Paso del Noroeste', 'Passage du Nord-Ouest'], 'Pantanal Mato-Grossense': ['Pantanal', 'Pantanal', 'Pantanal'], 'Parque Nacional de Yellowstone': ['Yellowstone National Park', 'Parque Nacional de Yellowstone', 'Parc national de Yellowstone'],
  'Parque Nacional do Nordeste da Groenlândia': ['Northeast Greenland National Park', 'Parque Nacional del Noreste de Groenlandia', 'Parc national du Nord-Est du Groenland'], 'Incêndios no Pantanal em 2020': ['2020 Pantanal fires', 'Incendios en el Pantanal en 2020', 'Incendies au Pantanal en 2020'],
  'Infante D. Henrique': ['Prince Henry the Navigator', 'Enrique el Navegante', 'Henri le Navigateur'], 'Fernão de Magalhães': ['Ferdinand Magellan', 'Fernando de Magallanes', 'Fernand de Magellan'], 'Caiaque extremo': ['Extreme kayaking', 'Kayak extremo', 'Kayak extrême'],
  'Parques nacionais e áreas protegidas do mundo': ['National parks and protected areas of the world', 'Parques nacionales y áreas protegidas del mundo', 'Parcs nationaux et aires protégées du monde'],
  'Biodiversidade': ['Biodiversity', 'Biodiversidad', 'Biodiversité'], 'Anfíbios': ['Amphibians', 'Anfibios', 'Amphibiens'], 'Aves': ['Birds', 'Aves', 'Oiseaux'], 'Borboletas': ['Butterflies', 'Mariposas', 'Papillons'],
}));
const LD_CASA = /^https?:\/\/(?:(?:www\.)?worldadventuresociety\.org|was-mirror\.webflow\.io)(?=[\/?#]|$)/i, LD_PT = /^pt(?:-|$)/i;
const ldTexto = s => s.replace(/&(?:#(\d{1,7})|#x([0-9a-f]{1,6})|(amp|lt|gt|quot|apos|nbsp));/gi, (m, d, x, n) => n ? { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ' }[n.toLowerCase()] : String.fromCodePoint(d ? +d : parseInt(x, 16))).replace(/[ \t\r\n]+/g, ' ').trim(); // os espaços duros do francês ficam
function ldArruma(bloco, lg, aqui, titulo, descricao) {
  const o = JSON.parse(bloco); if (!o || typeof o !== 'object') return bloco;
  const nos = Array.isArray(o['@graph']) ? o['@graph'] : [o], sou = nos.filter(n => n && LD_PT.test(n.inLanguage));
  const i = LINGUAS.indexOf(lg), traduz = i >= 0 && !!titulo && sou.length > 0; // sem título lido, ou bloco já na língua certa: só os endereços
  const caminho = u => { const m = typeof u === 'string' && u.match(LD_CASA); return m ? u.slice(m[0].length).replace(/[?#].*$/, '').replace(/\/+$/, '').replace(/^\/(?:en|es|fr)(?=\/|$)/, '') : null; };
  const link = (u, k) => { const m = u.match(LD_CASA); if (!m) return u;
    const [, p, fim] = u.slice(m[0].length).match(/^([^?#]*)([\s\S]*)$/), l = (p.match(/^\/(en|es|fr)(?=\/|$)/) || [''])[0], b = p.slice(l.length).replace(/\/+$/, ''), novo = LD_ENDERECOS.get(b) || b;
    if (!b) return 'https://' + OFICIAL + (traduz && !l && k === 'item' ? '/' + lg : p) + fim; // a raiz é o endereço da WAS; só na trilha ela é a página de entrada da língua
    return 'https://' + OFICIAL + (l || (traduz ? '/' + lg : '')) + novo + fim; };
  const meus = new Set(sou.flatMap(n => [n.headline, n.name]).filter(x => typeof x === 'string')); // o título em português, onde quer que ele se repita
  if (traduz) for (const n of sou) { for (const k of ['headline', 'name']) if (k in n) n[k] = titulo; if ('description' in n) { if (descricao) n.description = descricao; else delete n.description; } delete n.keywords; n.inLanguage = lg; }
  const nome = s => meus.has(s) ? titulo : LD_NOMES.has(s) ? LD_NOMES.get(s)[i] : s;
  const anda = (x, k) => {
    if (typeof x === 'string') { if (LD_CASA.test(x)) return link(x, k); if (aqui === '/world/world-by-land') x = x.replace(/\b301(?=[.,\s]?(?:mil|000)\b)/g, '302'); return traduz && /^(?:name|headline|about|jobTitle|foundingLocation)$/.test(k) ? nome(x) : x; } // 302 mil km: Alberto, 26/12/2026, 18h04
    if (Array.isArray(x)) return x.map(y => anda(y, k));
    if (!x || typeof x !== 'object') return x;
    if (x['@type'] === 'BreadcrumbList' && Array.isArray(x.itemListElement)) {
      const v = x.itemListElement.filter(y => !y || !['/mundo-was', '/world'].includes(caminho(y.item))); // "Mundo WAS" não tem página: um passo que abria em erro
      if (v.length < x.itemListElement.length) v.forEach((y, n) => { if (y && 'position' in y) y.position = n + 1; });
      if (traduz) for (const y of v) { const c = y && caminho(y.item); if (c && (LD_ENDERECOS.get(c) || c) === aqui) y.name = titulo; }
      x.itemListElement = v;
    }
    if (traduz) for (const c of ['hasPart', 'itemListElement']) if (Array.isArray(x[c]) && x['@type'] !== 'BreadcrumbList') { // listas de páginas: o endereço basta; o nome estava em português
      x[c] = x[c].filter(y => y && y.url); x[c].forEach(y => { delete y.name; delete y.headline; }); }
    for (const c of Object.keys(x)) { x[c] = anda(x[c], c); if (traduz && c === 'mainEntity' && x[c] && Array.isArray(x[c].itemListElement) && !x[c].itemListElement.length) delete x[c]; }
    return x;
  };
  const antes = JSON.stringify(JSON.parse(bloco)), depois = JSON.stringify(anda(o, ''));
  return antes === depois ? bloco : depois.replace(/</g, '\\u003c');
}
// lê o título e a descrição quando passam (vêm antes no <head>) e conserta o bloco. Só guarda na memória esses dois textos e o próprio bloco. Se algo falhar, o bloco sai como veio.
const ldDaPagina = url => rede(() => {
  const m = LD_FIXAS && url.pathname.match(LD_FIXAS); if (!m) return null;
  let t = '', lido = false, d = '';
  return { lingua: !!m[1],
    titulo: { text(c) { if (lido) return; t += c.text; if (c.lastInTextNode) lido = true; } }, descricao: { element(e) { d = d || e.getAttribute('content') || ''; } },
    arruma: s => rede(() => ldArruma(s, m[1] || '', m[2], ldTexto(t).replace(/\s*\|\s*(?:WAS )?World Adventure Society$/i, ''), ldTexto(d)), s) };
}, null);
const comLd = (w, ld) => ld && ld.lingua ? w.on('head > title', ld.titulo).on('meta[name="description"]', ld.descricao) : w;
const limpaLd = ld => { let b = ''; return { text(c) { b += c.text; if (!c.lastInTextNode) return c.remove(); const n = b, s = new RegExp(FQ, 'i').test(n) ? ldSemFace(n) : n; b = ''; c.replace(ld ? ld.arruma(s) : s, { html: true }); } }; };
// nas listas de histórias (página da série, autores e fim de cada história), sai o cartão inteiro, com o texto antigo que ele traz. Lê a página duas vezes, por isso só nelas.
const COM_CARTOES = /^(?:\/(?:en|es|fr))?\/(?:world\/one-photo-one-story|autores\/[^\/]+|historias\/[^\/]+)\/?$/;
export async function semCartoes(r, url) {
  if (!COM_CARTOES.test(url.pathname) || typeof HTMLRewriter === 'undefined' || r.status !== 200 || !/^text\/html/i.test(r.headers.get('content-type') || '')) return r;
  try {
    const t = await r.clone().text(), fora = new Set(), pilha = []; let n = 0, k = 0;
    if (!new RegExp('/historias/(?:' + RETIDAS + ')').test(t)) return r;
    await new HTMLRewriter()
      .on('.w-dyn-item', { element(e) { pilha.push(n++); e.onEndTag(() => { pilha.pop(); }); } })
      .on('a[href*="/historias/"]', { element(e) { if (pilha.length && LINK_HIST.test(e.getAttribute('href'))) fora.add(pilha[pilha.length - 1]); } })
      .transform(new Response(t)).text();
    return new HTMLRewriter().on('.w-dyn-item', { element(e) { if (fora.has(k++)) e.remove(); } }).transform(r);
  } catch (e) { return r; }
}

// 28/12/2026, 16h12, pedido do Alberto: Flávio Leão é explorador da WAS, mas o perfil dele mora na coleção dos Grandes exploradores (/explorers/). O cartão entra aqui, na ordem do alfabeto. Mais alguém: outra linha. Desfazer: esvaziar a lista.
const CARTOES_A_MAIS = [['Flávio Leão', '/explorers/flavio-leao', 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/6b13f1a925a2f752e609a1c3_6b13f023d289021ffbb566a5_flavio-leao-retrato-960.webp']];
const PG_EXPLORADORES = /^(?:\/(en|es|fr))?\/world\/explorers-and-adventurers\/?$/;
export const comCartoes = (t, lingua) => {
  for (const [nome, end, foto] of CARTOES_A_MAIS) {
    const chave = x => x.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(), itens = [...t.matchAll(/<div role="listitem" class="pg-avex-item w-dyn-item">[\s\S]*?class="pg-avex-avexdiv-nome">([^<]*)<\/div><\/a><\/div>/g)];
    if (!itens.length || t.includes('href="' + lingua + end + '"')) continue;
    const cartao = '<div role="listitem" class="pg-avex-item w-dyn-item"><a href="' + lingua + end + '" class="pg-avex-link w-inline-block"><div style="background-image:url(&quot;' + foto + '&quot;)" class="pg-avex-img"></div><div class="pg-avex-avexdiv-nome">' + nome + '</div></a></div>';
    const antes = itens.find(m => chave(m[1]) > chave(nome)), u = itens[itens.length - 1], onde = antes ? antes.index : u.index + u[0].length;
    t = t.slice(0, onde) + cartao + t.slice(onde);
  }
  return t;
};
// 31/12/2026, 18h06, pedido do Alberto: a lista de exploradores da WAS sai do ar e a página vira "Nosso time, em breve". Nada apagado; os perfis continuam. Voltar: TIME_EM_BREVE = false (e menu-3.81.js, e o índice da busca).
const TIME_EM_BREVE = true;
const TIME_TXT = {
  pt: ['Exploradores da WAS', 'Em breve', 'Estamos preparando a página dos exploradores da WAS.'],
  en: ['WAS explorers', 'Coming soon', 'We are preparing the WAS explorers page.'],
  es: ['Exploradores de la WAS', 'Próximamente', 'Estamos preparando la página de los exploradores de la WAS.'],
  fr: ['Explorateurs de la WAS', 'Bientôt', 'Nous préparons la page des explorateurs de la WAS.'],
};
const emBreve = (r, l) => { const [t, b, x] = TIME_TXT[l], poe = v => ({ element(e) { e.setAttribute('content', v); } });
  return new HTMLRewriter().on('title', { element(e) { e.setInnerContent(t + ' | World Adventure Society'); } }).on('.pg-avex-head-title', { element(e) { e.setInnerContent(t); } })
    .on('meta[name="description"], meta[property="og:description"], meta[property="twitter:description"]', poe(x)).on('meta[property="og:title"], meta[property="twitter:title"]', poe(t + ' | World Adventure Society'))
    .on('.pg-avex-wrapper', { element(e) { e.setInnerContent('<div style="padding:32px 0 96px;max-width:680px;font-family:Lato,system-ui,sans-serif;color:inherit"><p style="margin:0 0 12px;font:700 32px/1.25 Montserrat,system-ui,sans-serif;color:inherit">' + b + '</p><p style="margin:0;font-size:18px;line-height:1.6;color:inherit">' + x + '</p></div>', { html: true }); } })
    .on('head', { element(e) { e.append('<meta name="robots" content="noindex, follow">', { html: true }); } }).transform(r); };
export async function maisCartoes(r, url) {
  const m = url.pathname.match(PG_EXPLORADORES);
  if (!m || r.status !== 200 || !/^text\/html/i.test(r.headers.get('content-type') || '')) return r;
  if (TIME_EM_BREVE) return emBreve(r, m[1] || 'pt');
  const copia = r.clone();
  try { const h = new Headers(r.headers); h.delete('content-length'); h.delete('content-encoding'); return new Response(comCartoes(await r.text(), m[1] ? '/' + m[1] : ''), { status: r.status, headers: h }); } catch (e) { return copia; }
}

// 26/12/2026: retratos novos servidos pelo Worker no lugar da foto do CMS (nada novo no CDN do Webflow). Chave: id do arquivo no campo "foto" do aventureiro. Desfazer: apagar a linha.
const RETRATOS = { '6b0958f0403e40f0086938cc': 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/lp-retrato', '6b32b75f48b51d207023a639': 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/joao-allievi-retrato' }; // Leonardo Papini, João Allievi (28/12/2026)
const poeRetrato = (e, atr, t) => { const v = e.getAttribute(atr) || ''; for (const id in RETRATOS) if (v.includes(id)) { e.setAttribute(atr, v.replace(new RegExp('https?://[^\\s"\')&]*' + id + '[^\\s"\')&]*', 'g'), RETRATOS[id] + t)); return true; } return false; };
const RETRATO_FUNDO = { element(e) { poeRetrato(e, 'style', '-960.webp'); } }, RETRATO_META = { element(e) { poeRetrato(e, 'content', '-1600.webp'); } }, RETRATO_IMG = { element(e) { if (poeRetrato(e, 'src', '-960.webp')) { e.removeAttribute('srcset'); e.removeAttribute('sizes'); } } };

// 31/12/2026, pedido do jurídico: formulários do Webflow desligados na abertura. O formulário continua no código, escondido (os scripts da página o procuram), e no lugar aparece o e-mail da WAS. Religar: SEM_FORM = false.
const SEM_FORM = true, FORM_EMAIL = 'contact@worldadventuresociety.org';
const NEWSLETTER = /^(?:\/(?:en|es|fr))?\/contact\/mailing-list\/?$/, INSCRICAO = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/newsletter/inscricao-1.0.5.js';
const FORM_TXT = {
  pt: ['Este formulário ainda não está aberto', 'Enquanto isso, escreva para a WAS:'],
  en: ['This form is not open yet', 'In the meantime, write to WAS:'],
  es: ['Este formulario aún no está abierto', 'Mientras tanto, escribe a la WAS:'],
  fr: ['Ce formulaire n’est pas encore ouvert', 'En attendant, écrivez à la WAS :'],
};
const FORM_CSS = (s => '<style>' + s + '{box-sizing:border-box;margin:0;padding:24px 16px;border:1px solid #6b7480;border-radius:6px;background:#0b0f14!important;color:#e6e6e6!important;font:400 17px/1.5 Lato,system-ui,sans-serif;text-align:center}' + s + ' p{margin:0 0 8px;padding:0;font:inherit;color:inherit!important}' + s + ' strong{font:700 20px/1.35 Montserrat,system-ui,sans-serif;color:inherit!important}' + s + ' a{display:inline-flex;align-items:center;min-height:44px;color:#8fc1ff!important;font-weight:700;text-decoration:underline;overflow-wrap:anywhere}' + s + ' a:focus-visible{outline:3px solid currentColor;outline-offset:2px}'
  + 'html[data-tema="claro"] ' + s + '{background:#fff!important;color:#1b222b!important}html[data-tema="claro"] ' + s + ' a{color:#0b57a4!important}</style>')('.was-sem-form.was-sem-form.was-sem-form');
const semForm = url => ({ element(e) {
  if (!SEM_FORM) return;
  const t = FORM_TXT[(url.pathname.match(/^\/(en|es|fr)(?:\/|$)/) || [])[1] || 'pt'];
  if (NEWSLETTER.test(url.pathname)) { // 1/1/2027, pedido do Alberto: a inscrição na newsletter volta, com as caixas de aceite do jurídico
    e.before('<div id="was-insc"><noscript><p>' + t[1] + ' <a href="mailto:' + FORM_EMAIL + '">' + FORM_EMAIL + '</a></p></noscript></div><script defer src="' + INSCRICAO + '"></script>', { html: true });
    return e.setAttribute('style', 'display:none!important');
  }
  e.before(FORM_CSS + '<div class="was-sem-form"><p><strong>' + t[0] + '</strong></p><p>' + t[1] + '</p><a href="mailto:' + FORM_EMAIL + '">' + FORM_EMAIL + '</a></div>', { html: true });
  e.setAttribute('style', 'display:none!important');
} });

export function completa(r, url, ensaio, rss) {
  if (typeof HTMLRewriter === 'undefined' || r.status !== 200 || !/^text\/html/i.test(r.headers.get('content-type') || '')) return r;
  try {
    const ficha = soNome(url.pathname); let tem = false, foto = false, linguas = false, outro = false; // outro: o Webflow aponta outro endereço como o principal, ou pede para não indexar
    const canon = 'https://' + OFICIAL + (url.pathname.replace(/\/+$/, '') || '/').replace(/[<>"]/g, encodeURIComponent);
    const ld = ldDaPagina(url);
    return comLd(new HTMLRewriter(), ld)
      .on('link[rel="canonical"]', { element(e) { tem = true; if ((e.getAttribute('href') || '').replace(/\/+$/, '') !== canon.replace(/\/+$/, '')) outro = true; } })
      .on('link[type="application/rss+xml"]', { element(e) { if (rss) e.remove(); } }).on('link[rel="alternate"][hreflang]', { element() { linguas = true; } }).on('meta[name="robots"]', { element(e) { if (ficha) e.remove(); else if (/noindex/i.test(e.getAttribute('content') || '')) outro = true; } })
      .on('meta[property="og:image"]', { element(e) { const c = capaOg(url); if (c) { if (foto) e.remove(); else { foto = true; e.setAttribute('content', c); } } else if ((e.getAttribute('content') || '').trim()) foto = true; else e.remove(); } }).on('meta[name="twitter:image"]', { element(e) { const c = capaOg(url); if (c) e.setAttribute('content', c); } }).on('link[rel="stylesheet"][href*="/v1/reportagens/"]', { element(e) { const v = e.getAttribute('href') || ''; for (const [de, para] of CSS_NOVOS) if (v.includes(de)) e.setAttribute('href', v.replace(de, para)); } }).on('meta[property="twitter:image"]', VAZIO).on('[style*="6b0958f0403e40f0086938cc"]', RETRATO_FUNDO).on('img[src*="6b0958f0403e40f0086938cc"]', RETRATO_IMG).on('meta[content*="6b0958f0403e40f0086938cc"]', RETRATO_META).on('[style*="6b32b75f48b51d207023a639"]', RETRATO_FUNDO).on('img[src*="6b32b75f48b51d207023a639"]', RETRATO_IMG).on('meta[content*="6b32b75f48b51d207023a639"]', RETRATO_META).on('a[data-slug]', CARTAO).on('a[href*="/historias/"]', TIRA_HIST).on('a[href*="/aventureiros-e-exploradores/"], a[href*="/explorers/"], a[href*="/autores/"]', TIRA_PERFIL).on('a.ds-card[href*="weiss-afeganistao"]', { element(e) { e.remove(); } }).on('script[src*="/v1/"]', TROCA_SCRIPT)
      // 31/12/2026, 19h24, pedido do Alberto: "Outros exploradores e aventureiros" desligado, só escondido (o título continua no código: o "Continue a aventura" se guia por ele). Religar: apagar esta linha
      .on('.cpg-explorers-outros-title, .cpg-explorers-outros-wrapper, .cpg-explorers-container > a.was-button-default', { element(e) { if (/\/aventureiros-e-exploradores\//.test(url.pathname)) e.setAttribute('style', 'display:none!important'); } }).on('#quem-sao .dw-h3, #quem-sao .dw-cards', { element(e) { if (POLAR.test(url.pathname)) e.remove(); } }).on('#mapa .dw-cap-txt', { element(e) { const m = url.pathname.match(POLAR); if (m) e.setInnerContent(POLAR_CAP[m[1] || 'pt']); } })
      .on('nav a[href*="itineraries"], nav a[href*="roteiros"], footer a[href*="itineraries"], footer a[href*="roteiros"], [class*="menu"] a[href*="itineraries"], [class*="menu"] a[href*="roteiros"], [class*="footer"] a[href*="itineraries"], [class*="footer"] a[href*="roteiros"]', TIRA_ROT).on('a[href*="itineraries"], a[href*="roteiros"]', MUDA_ROT) // esta ordem: a segunda troca o endereço
      .on('a[href*="facebook.com/worldadventuresociety" i]', TROCA_FACE).on('script[type="application/ld+json"]', limpaLd(ld)) // 24/12/2026: o Webflow escreve uma etiqueta vazia antes da nossa, e a prévia podia sair sem foto
      .on('a[data-was-rss]', { element(e) { if (!rss) { e.remove(); return; } const m = url.pathname.match(/^\/(en|es|fr)(?:\/|$)/); e.setAttribute('href', (m ? '/' + m[1] : '') + '/rss.xml'); } }) // 26/12/2026: ícone do RSS no rodapé leva ao da língua da página; com o RSS desligado, o ícone some
      .on('form[id^="wf-form-"]', semForm(url)).on('img', altDaFoto(url)).on('.wascapa h1.so-leitor', titulo('capa', url)).on('.wasmapa h1.so-leitor', titulo('mapa', url))
      .on('head', { element(e) { e.onEndTag(f => { if (!tem) f.before('<link rel="canonical" href="' + canon.replace(/&/g, '&amp;') + '">', { html: true }); if (ficha) f.before('<meta name="robots" content="noindex, follow">', { html: true }); if (HREFLANG && !linguas && !outro && !ficha) f.before(rede(() => etiquetasDeLingua(url), ''), { html: true }); if (rss) f.before(rede(() => rss.etiqueta(url), ''), { html: true }); if (!foto) f.before('<meta property="og:image" content="' + (CAPA_GALERIA[(url.pathname.match(/\/galerias\/([^\/]+)\/?$/) || [])[1]] || FOTO_PADRAO) + '">', { html: true }); f.before('<script defer src="' + MEDICAO + '"' + (ensaio ? ' data-ensaio' : '') + '></script>', { html: true }); }); } })
      .transform(r);
  } catch (e) { return r; }
}

// 31/12/2026, 19h22, pedido do Alberto (orientação do jurídico): 18 fotos em reserva. Nada apagado no Webflow; só não saem no site oficial. Voltar uma foto: tirar o número dela daqui. Guia: ferramentas/fotos-reserva-2026-12-31/LEIA.md
const LEVES = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/';
const FOTOS_FORA = ['6b098c8c05f96e428b8e605f', '6b079e0dde5e590d946a96a2', '6b079e0f4b33e63d6337adb5', '6b081acb5ea55ff62a56027b', '6b081abe77092e30f79d5ea3', '64c3d345e6f4de1947619a0c', '6b07938f108d502d2576c1ab', '6b148e09736d1228e5579e54', '6b148e09ed8b0ebd24b0542b', '6b148e09acb9c4a48177c700', '6b149e1f05451a15d1347b58',
  '6b079372362fbccf3951862b', '6b148e08e97c595fca1f6791', '6b148e085aeb351dd3821df6', '6b149e1f16668ccd7385aacc', '6b148e09ed8b0ebd24b0544f', '6b148e089950f09dfb665c5e']; // 2ª leva, 19h45: outras com menores reconhecíveis. sai a figura inteira, com a legenda
const FOTO_ITEM = ['6b1034c5c5e2d50a35b78df9', '6b1034c5c5e2d50a35b78dff'], FOTO_CARTAO = ['6b0991578f8abec10b6a27bf', '6b13f919f60a88937161d222']; // galeria (sai o item) e cartão (sai só a foto)
const FOTOS_TROCA = { '64e63d5a1a6ee6c0554b572e': '6b08707daf8603712b0c9084_5d4f34cda53fc78dbca93e75_aa_20170603_124603-960.webp', '64e3b34ad24e0870e5ef1c26': '64fa230dea0a8bbd1f082a5a_aa_20050421_103243-Enhanced-NR__16x9_-960.webp', '64e3b4eca395dd52e8caa386': '5d4f3c17a53fc7f043a95253_aa_20180429_184438-960.webp', '6b148e085aeb351dd3821dc5': '6b148e08f1dd4db8d2ea0aa5_fs-trek-1600.webp' };
const TEM_FOTO = new RegExp([...FOTOS_FORA, ...FOTO_ITEM, ...FOTO_CARTAO, ...Object.keys(FOTOS_TROCA)].join('|'));
const TREK = { pt: ['Na foto de abertura, treinamento de líderes de montanha em Ogwen, no País de Gales, 2007. Foto: ', 'via'], en: ['In the opening photo, mountain leader training at Ogwen, Wales, 2007. Photo: ', 'via'], es: ['En la foto de apertura, formación de líderes de montaña en Ogwen, Gales, 2007. Foto: ', 'vía'], fr: ['Sur la photo d’ouverture, formation d’encadrants de montagne à Ogwen, au pays de Galles, en 2007. Photo : ', 'via'] };
export const tiraFotos = (t, lingua) => {
  const corta = (id, ab, fe) => { for (let n = 0; n < 9; n++) { const i = t.indexOf(id), a = i < 0 ? -1 : t.lastIndexOf(ab, i), f = a < 0 ? -1 : t.indexOf(fe, i); if (f < 0 || i - a > 3000 || f - i > 5000) return; t = t.slice(0, a) + t.slice(fe === '</figure>' ? f + 9 : f); } };
  for (const id of FOTOS_FORA) corta(id, '<figure', '</figure>');
  for (const id of FOTO_ITEM) corta(id, '<div role="listitem"', '<div role="listitem"');
  t = t.replace(new RegExp('<img\\b[^>]*(?:' + FOTO_CARTAO.join('|') + ')[^>]*>', 'g'), '').replace(/<div class="dw-grid2"><\/div>/g, '');
  for (const id in FOTOS_TROCA) t = t.replace(new RegExp('<img\\b[^>]*' + id + '[^>]*>', 'g'), m => m.replace(/ (?:srcset|sizes|data-orig|data-leve|onerror)="[^"]*"/g, '').replace(/ alt="[^"]*"/, ' alt=""')).replace(new RegExp('https?://[^\\s"\')(&]*' + id + '[^\\s"\'&]*?\\.(?:webp|jpe?g|png)', 'g'), LEVES + FOTOS_TROCA[id]);
  if (t.includes('mc-abertura-cap') && t.includes(FOTOS_TROCA['6b148e085aeb351dd3821dc5'])) { const x = TREK[lingua] || TREK.pt; t = t.replace(/(<p\b[^>]*mc-abertura-cap[^>]*>)[\s\S]*?<\/p>/, (m, a) => a + x[0] + 'Adrian Trendall, CC BY-SA 3.0, ' + x[1] + ' <a href="https://commons.wikimedia.org/wiki/File:Ogwen_Cottage_Mountain_Leader.jpg" rel="noopener" class="dw-link" target="_blank">Wikimedia Commons</a>.</p>').replace(/\*-0\.1674\)/g, '*-0.09)'); }
  return t.replace('</head>', '<style>.dw-grid2>:only-child,.dw-grid2r>:only-child{grid-column:1/-1;max-width:760px}</style></head>');
};
// 31/12/2026, 23h: nomes de script que o embed da home carrega de dentro do texto (o TROCA_SCRIPT só vê src=). Linha do tempo com foto em todos os marcos.
const EMBUTIDOS = [["F='linha-do-tempo-1.10.4.js'", "F='linha-do-tempo-1.10.7.js'"]];
export async function semFotos(r, url) {
  if (r.status !== 200 || !/^text\/html/i.test(r.headers.get('content-type') || '')) return r;
  const copia = r.clone();
  try { let t = await r.text(); const semLt = t; for (const [de, para] of EMBUTIDOS) t = t.split(de).join(para); if (t === semLt && !TEM_FOTO.test(t)) return copia; const h = new Headers(r.headers); h.delete('content-length'); h.delete('content-encoding'); return new Response(tiraFotos(t, (url.pathname.match(/^\/(en|es|fr)(?:\/|$)/) || [])[1] || 'pt'), { status: 200, headers: h }); } catch (e) { return copia; }
}

// 25/12/2026: páginas cujo título na tela não era H1. O próprio título visível vira H1 (mesmo texto, mesma língua, mesmas classes). Se a página já tiver um H1, nada muda. Guia: ferramentas/robos/H1-4-PAGINAS.md
// /world/itineraries fica de fora: a página é desenhada inteira por script no navegador, não há título no código.
const SEM_H1 = {
  '/downloads/was-logo': { h1: 'h2.dlds-item-txt' },
  '/world/explorers-and-adventurers': { h1: '.pg-avex-head-div .pg-avex-head-title' },
  '/about/activity-history': { h1: '.pg-historico-header-div', partes: '.pg-historico-header-div .pg-historico-head-txt1, .pg-historico-header-div .pg-historico-head-txt2' }, // título em dois blocos; dentro de H1 eles viram span
};
const AUTOR_H1 = { h1: '.cpg-autores-autordiv .cpg-autores-galerias-title' }; // página de autor: o nome da pessoa
// O H1 padrão do site é vermelho, 96 px e com margem. Esta regra o zera, ganha de "h1" e perde para qualquer classe, então valem as classes do título.
const ESTILO_H1 = '<style>html h1:where([data-was-h1]){margin:0;font:inherit;color:inherit;letter-spacing:inherit;text-transform:inherit}html span:where([data-was-h1p]){display:block}</style>';
export async function umH1(r, url) {
  const p = url.pathname.replace(/^\/(?:en|es|fr)(?=\/)/, '').replace(/\/+$/, ''), alvo = SEM_H1[p] || (/^\/autores\/[^/]+$/.test(p) ? AUTOR_H1 : null);
  if (!alvo || typeof HTMLRewriter === 'undefined' || r.status !== 200 || !/^text\/html/i.test(r.headers.get('content-type') || '')) return r;
  try {
    const t = (await r.clone().text()).replace(/<!--[\s\S]*?-->|<(script|style|template|noscript)\b[\s\S]*?<\/\1\s*>/gi, '');
    if (/<h1[\s>]/i.test(t)) return r;
    let feito = false;
    const w = new HTMLRewriter()
      .on('head', { element(e) { e.append(ESTILO_H1, { html: true }); } })
      .on(alvo.h1, { element(e) { if (feito) return; feito = true; e.tagName = 'h1'; e.setAttribute('data-was-h1', ''); e.removeAttribute('role'); e.removeAttribute('aria-level'); } });
    if (alvo.partes) w.on(alvo.partes, { element(e) { e.tagName = 'span'; e.setAttribute('data-was-h1p', ''); e.removeAttribute('role'); e.removeAttribute('aria-level'); e.after(' '); } });
    return w.transform(r);
  } catch (e) { return r; }
}

// 23/12/2026, pedido do Alberto: páginas de apoio, doação e associação fora do ar até a WAS regularizar os papéis. Desfazer: apagar APOIO e as 2 linhas que o usam.
const APOIO = /^(\/(?:en|es|fr))?\/(?:membership|membros|members|miembros|membres|planos-de-associacao|contact\/members-area\/register-(?:member|benefit-company))(?:\/|$)/;
const semApoio = p => { const m = p.match(APOIO); return m ? vai((m[1] || '') + '/about/meet-the-was', 302, { 'cache-control': 'no-store' }) : null; };

// 25/12/2026, pedido do Alberto: reportagem Huni Kuin fora do ar até ser refeita; quem chega nela vai para Expedições. Desfazer: ferramentas/huni-kuin-fora/CORTAR.md
const FORA = /^(\/(?:en|es|fr))?\/(?:world|mundo-was)\/huni-kuin\/?$/;
// 29/12/2026, pedido do Alberto (28/12, 23h31): estas reportagens ficam só no espelho até o especialista ler; no site oficial, quem chega vai para as Grandes reportagens. Liberar: tirar o endereço da lista (vazia: /^\b$/).
const EM_LEITURA = /^(\/(?:en|es|fr))?\/(?:world|mundo-was)\/(?:from-the-first-elements-to-the-stars|the-origin-of-life|the-great-extinctions|languages-in-contact|physics-and-mathematics-of-travel|the-exploration-of-space)\/?$/;
const semFora = p => { const e = p.match(EM_LEITURA); if (e) return vai((e[1] || '') + '/world/adventure-territories', 302, { 'cache-control': 'no-store' }); const m = p.match(FORA); return m ? vai((m[1] || '') + '/world/expeditions', 302, { 'cache-control': 'no-store' }) : null; };

// 25/12/2026, pedido do Alberto: os 29 textos do blog antigo ficam fora do site por enquanto; quem chega vai para a página inicial. Desfazer: backup-webflow/textos-gerais-fora-2026-12-25/LEIA.md
const GERAIS = /^(\/(?:en|es|fr))?\/conteudo-geral\/[^\/]+\/?$/;
const semGerais = p => { const m = p.match(GERAIS); return m ? vai(m[1] || '/', 302, { 'cache-control': 'no-store' }) : null; };

// 23/12/2026: as 90 páginas /temas/... do site antigo estão vazias. Quem chega nelas vai para a busca do mesmo tema, e elas saem do mapa do site.
const VAZIA = /^(\/(?:en|es|fr))?\/temas\/([a-z0-9-]+)\/?$/;
const semVazia = p => { const m = p.match(VAZIA); return m ? vai((m[1] || '') + '/search?query=' + encodeURIComponent(m[2].replace(/-/g, ' ')), 301, { 'cache-control': 'public, max-age=3600' }) : null; };
// 26/12/2026: endereços do site antigo que não têm página nem regra no Webflow. Conferidos um a um: ferramentas/seo-2026-12-26/ENDERECOS.md
// 301 = a mesma página com outro nome. 302 = a mais próxima, enquanto não se decide se a antiga volta.
const GENTE = '/aventureiros-e-exploradores/';
const VELHOS = [
  [/^galerias\/al-andrich-(a-beleza-oculta-da-natureza|santorini)$/, m => '/galerias/alberto-andrich-' + m[1], 301],
  [/^(?:videos\/(?:alexandre-socci-kaiak(?:-no-vulcao-kilauea)?|teaser-do-programa-kaiak)|galerias-de-videos\/alexandre-socci-videos)$/, () => GENTE + 'alexandre-socci'],
  [/^(?:videos\/arthur-simoes-e-a-volta-ao-mundo-de-bicicleta|galerias-de-videos\/arthur-simoes-videos)$/, () => GENTE + 'arthur-simoes'],
  [/^(?:videos\/canyoning-ou-canionismo-por-sanner-moraes|galerias-de-videos\/sanner-moraes-videos)$/, () => GENTE + 'sanner-moraes'],
  [/^(?:videos\/mundo-por-terra-[a-z0-9-]+|galerias-de-videos\/mundo-por-terra-videos)$/, () => GENTE + 'roy-rudnick-e-michelle-weiss'],
  [/^galerias-de-videos\/(al-andrich|marcos-palhares|valter-patrial)-videos$/, m => GENTE + m[1]],
  [/^waslives\/(de-bicicleta-no-tajiquistao|nos-himalaias-de-bicicleta|observando-baleias|na-natureza-selvagem-do-alaska)(?:-parte-\d)?$/, m => '/lives#' + { d: '2020-05-22-isra', n: '2020-06-15-olintoerafaela', o: '2020-06-04-danibaleia', a: '2020-06-26-sobrevivernoalaska' }[/alaska/.test(m[1]) ? 'a' : m[1][0]]],
  [/^(?:waslives(?:\/[a-z0-9-]+)?|(?:conteudo|content)\/(?:canal-was|was-channel))$/, () => '/lives'],
  [/^(?:videos|galerias-de-videos|canal-was)(?:\/[a-z0-9-]+)?$/, () => '/content/film-library'],
  [/^(?:conteudo|content)\/(?:autores|authors)$/, () => '/world/one-photo-one-story'],
  [/^aventureiros-e-exploradores\/marlon-macarini$/, () => '/autores/marlon-macarini'],
  [/^aventureiros-e-exploradores\/(?:bruno-vargas|sabrina-marmirolli-paschoal|thiago-salles|tiago-santa-ritta)$/, () => '/world/explorers-and-adventurers'],
];
const semVelhos = p => rede(() => { const m = p.match(/^(\/(?:en|es|fr))?\/([a-z0-9-]+(?:\/[a-z0-9-]+)?)\/?$/); if (!m) return null; for (const [re, para, status] of VELHOS) { const v = m[2].match(re); if (v) return vai((m[1] || '') + para(v), status || 302, { 'cache-control': 'public, max-age=3600' }); } return null; }, null);
// 26/12/2026, 22h21, pedido do Alberto: no lançamento só ficam os perfis completos. Estes ficam fora do ar (texto guardado no CMS): quem chega é desviado, e somem do mapa do site, do RSS e dos cartões e links das páginas.
// O perfil ficou completo? Apagar a linha dele e subir. Todos de volta: deixar a lista vazia, {}. Guia: ferramentas/perfis-lancamento-2026-12-26/ESCONDER.md
const PERFIS_FORA = new Map(Object.entries({
  'aventureiros-e-exploradores/karina-oliani': '/world/explorers-and-adventurers',
  'staff/karina-oliani': '/world/explorers-and-adventurers',   // 27/12/2026, 20h17: ficha escondida a pedido do Alberto
  'aventureiros-e-exploradores/maximo-kausch': '/world/explorers-and-adventurers',
  'aventureiros-e-exploradores/max-fercondini': '/world/explorers-and-adventurers',
  'aventureiros-e-exploradores/alcides-falanghe-e-tatiana-zanardi': '/world/explorers-and-adventurers',   // 28/12/2026, pedido do Alberto: esta linha e as 7 seguintes não ficam no lançamento
  'aventureiros-e-exploradores/allan-piccinin': '/world/explorers-and-adventurers',
  'aventureiros-e-exploradores/alvanir-jornada-oliveira': '/world/explorers-and-adventurers',
  'aventureiros-e-exploradores/carolina-schrappe': '/world/explorers-and-adventurers',
  'aventureiros-e-exploradores/fernando-barros': '/world/explorers-and-adventurers',
  'aventureiros-e-exploradores/gustavo-ziller': '/world/explorers-and-adventurers',
  'aventureiros-e-exploradores/liz-parkinson': '/world/explorers-and-adventurers',
  'aventureiros-e-exploradores/madhusudan-deepak-patidar': '/world/explorers-and-adventurers',
  'autores/allan-piccinin': '/world/one-photo-one-story',   // 28/12/2026, 20h35, pedido do Alberto: quatro páginas de autor fora do ar (a página de autores será refeita). Voltar: apagar as linhas
  'autores/alvanir-jornada-oliveira': '/world/one-photo-one-story',
  'autores/fernando-barros': '/world/one-photo-one-story',
  'autores/tatiana-zanardi': '/world/one-photo-one-story',
  'explorers/igor-bely': '/aventureiros-e-exploradores/igor-bely',   // 28/12/2026, pedido do Alberto: ficam só em Exploradores WAS; os links das páginas passam a levar ao perfil da WAS
  'explorers/beto-pandiani': '/aventureiros-e-exploradores/beto-pandiani',
  'explorers/oleg-and-sophie-belly': '/aventureiros-e-exploradores/igor-bely',   // 29/12/2026, decisão do Alberto: perfil fora por enquanto
}));
// 27/12/2026, 23h20, pedido do Alberto: todas as páginas de staff e de parceiros institucionais fora do ar (guardadas no CMS, em rascunho; cópia particular com ele). Algumas podem voltar: para voltar uma família, tirar o nome dela daqui; para uma página só, pôr uma exceção, ex.: /^(?:staff|parceiros-institucionais\/(?!day-off$))/i
const FAMILIAS_FORA = /^(?:staff|parceiros-institucionais)\//i;
const perfilFora = h => { const m = /^(?:https?:\/\/(?:www\.)?worldadventuresociety\.org)?(\/(?:en|es|fr))?\/((?:aventureiros-e-exploradores|explorers|staff|parceiros-institucionais|autores)\/[^\/?#]+)\/?(?:[?#]|$)/i.exec(h || ''), d = m && (PERFIS_FORA.get(m[2].toLowerCase()) || (FAMILIAS_FORA.test(m[2]) && '/about/who-we-are')); return d ? (m[1] || '') + d : null; };
const semPerfis = p => rede(() => { const d = perfilFora(p); return d ? vai(d, 302, { 'cache-control': 'no-store' }) : null; }, null);
// 31/12/2026, 19h05 e 19h08, pedidos do Alberto: Rota Polar só com a Rota Polar (sai "As expedições de Beto Pandiani" e o mapa perde as outras travessias) e o destaque "Em volta de Baffin" fixo à esquerda no Plantão da Home. Os dois scripts novos entram por aqui; no Webflow continuam os antigos. Guia: ferramentas/rota-polar-e-plantao-2026-12-31/LEIA.md
const POLAR = /^(?:\/(en|es|fr))?\/world\/polar-route\/?$/;
const POLAR_CAP = {
  pt: 'A viagem do Igloo em 2022, com as datas conhecidas. Mapa: World Adventure Society, base Natural Earth (domínio público). Traçado aproximado, feito a partir das paradas relatadas pelos velejadores.',
  en: "The Igloo's 2022 voyage, with the known dates. Map: World Adventure Society, base from Natural Earth (public domain). Approximate track, drawn from the stops reported by the sailors.",
  es: 'El viaje del Igloo en 2022, con las fechas conocidas. Mapa: World Adventure Society, base Natural Earth (dominio público). Trazado aproximado, hecho a partir de las paradas relatadas por los navegantes.',
  fr: 'Le voyage de l’Igloo en 2022, avec les dates connues. Carte : World Adventure Society, fond Natural Earth (domaine public). Tracé approximatif, établi d’après les escales racontées par les navigateurs.',
};
const SCRIPTS_NOVOS = [['mini-mapa-reportagens-v8.js', 'mini-mapa-reportagens-v9.js', 'sha384-+agRXJ5gW4pee+kvGPoNWHV7tFY+IkaIDrKatSgzr+1h+akRQgtUXKr+lWSfv75j'], ['home-plantao-1.0.11.js', 'home-plantao-1.0.12.js', 'sha384-tHlkxEicSMz0b5UC4wdPI16nOwnFo/DMt5rs+gQuxHEbF1Qw1dvuAU2lOyr19IpU'],
  // 31/12/2026, 19h21 e 19h22: Mapa só no modo geográfico; fotos em reserva fora dos mosaicos
  ['globo-tempo-1.8.8.js', 'globo-tempo-1.8.9.js', 'sha384-40TvIgtkHrRV5s4wwHZYazz45Oyv1VjPDr5iNq0e4fXQdS3+Pw2eFxEJprwtUMi4'],
  ['mapa-tutorial-2.0.1.js', 'mapa-tutorial-2.0.2.js', 'sha384-PxV2G1/BZacCzcFqGIV1N6gh2N/qkqMbLcg61ZOWkaBQTgNzg6T2dm/CVaJB9sGI'],
  ['linha-do-tempo-1.10.4.js', 'linha-do-tempo-1.10.7.js', 'sha384-L36EW5nbk+fmN6MBDtUCHpZbTe86JGsvXsOuoNDznucEeeo+RN9v5uRnZV14yYTM'],
  ['wasmosaico-1.0.9.js', 'wasmosaico-1.0.11.js', 'sha384-A71+Lw3m77S16DclltJgklLrkhJUgSrEFAeVvOy8iCSE6Fyg+uozbv6rzlH4eeOU'],
  ['wasmosaicolivros-1.2.51.js', 'wasmosaicolivros-1.2.52.js', 'sha384-NSVVAl4dNhP1gSsJFZVuQPTcgMKDLuSl5N2GSA1HVAgts1CJH8A4ibjNqSmXMc+4'],
  ['perfil-livros-1.0.9.js', 'perfil-livros-1.0.10.js', 'sha384-aBgzFJEfZlc0WNDV7lLlECyFPju6HWIolC8KXlD1f4SYaMCKtU7vZDXVCMQd4xDR'],
  ['perfil-livros-explorador-1.0.6.js', 'perfil-livros-explorador-1.0.7.js', 'sha384-sAe+oxF//koO7jl03pXUL3mA4e5minRXCyCn5K+Z4TJTPoCfIsOMaAHCh+zqoJw1'],
  ['reportagem-livros-1.0.5.js', 'reportagem-livros-1.0.6.js', 'sha384-EgSgF3pClUhgL+1vsZZPWiQfNmFpme/WgNIjqtwwwQQAK4ptexk+kPAAwKu5fLC6'],
  ['bib-complemento-1.0.5.js', 'bib-complemento-1.0.6.js', 'sha384-mAPBRXole/BVKiyQgWuHb70J6T6SMtYu5WObXUhOTUNo+8wJArAqiSGh3uwIsAfL'],
  ['menu-3.88.js', 'menu-3.96.js', ''],
  ['menu-3.95.js', 'menu-3.96.js', ''],
  ['home-registrados-1.0.2.js', 'home-registrados-1.0.3.js', 'sha384-JpqCUcjjnRgua7yiKSgJWr6Y95ufUnVF39ejgPpztUTAeXhy6ZEyBHyEh3+EKMUL'],
  ['destinos-atlas-1.0.44.js', 'destinos-atlas-1.0.54.js', ''],
  ['recordes-1.0.3.js', 'recordes-1.0.5.js', 'sha384-slH+EvTENxCRjHb1SNogbpU2Rx1oVOeSV0hHCTZnUkEI9arYE9EsHdGutwbdF25s'],
  ['gehomerodizio5-2.2.0.js', 'gehomerodizio5-2.3.1.js', 'sha384-kaB/s06KHhIUUEd2r+72EatmM9v7an8rjk3WhJImC/RmlNEh2hpxXadum4LiC0mp'],
  ['rodizio-capas-2.6.0.js', 'rodizio-capas-2.8.4.js', ''],
  ['radar-home-1.0.15.js', 'radar-home-1.0.17.js', 'sha384-/yZ5bJiSiZsAEPUKQoRZZn4Y7ydsEaAv9aoB/WEPcizEPYGaQE2dYpSMGate6h0y']];
const TROCA_SCRIPT = { element(e) { const v = e.getAttribute('src') || ''; for (const [de, para, i] of SCRIPTS_NOVOS) if (v.includes(de)) { e.setAttribute('src', v.replace(de, para)); if (e.getAttribute('integrity')) e.setAttribute('integrity', i); } } };
const TIRA_PERFIL = { element(e) { const d = perfilFora(e.getAttribute('href')); if (!d) return; if (d.includes('/aventureiros-e-exploradores/')) e.setAttribute('href', d); else if (/card-link|btn/.test(e.getAttribute('class') || '')) e.remove(); else e.removeAndKeepContent(); } };
// fim de PERFIS_FORA
// 26/12/2026: páginas de modelo e de teste que ainda abriam (loja com checkout pedindo CPF, departamentos em construção, teaser antigo). Desvio provisório; desfazer: esvaziar FECHADAS. /contact/members-area espera resposta do Alberto.
const FECHADAS = [
  [/^(?:product|category|checkout|paypal-checkout|order-confirmation|site-styles|reframe|em-breve-[a-z0-9]+)(?:\/|$)/, ''],
  [/^(?:departamentos|especialidades-do-staff)(?:\/|$)/, '/about/who-we-are'],
  [/^(?:staff|parceiros-institucionais)\/?$/, '/about/who-we-are'], // 27/12/2026: ver FAMILIAS_FORA
  [/^(?:contact|contato)\/(?:members-area|area-restrita|restrito)\/(?:register-(?:contributor|live|operating-partner)|submit-photo-gallery|upload-files|cadastrar-(?:colaborador|membro-colaborador|live|parceiro-(?:operacional|institucional))|cadastro-de-lives|enviar-(?:galeria-de-fotos|arquivos))(?:\/|$)/, '/contact/send-a-message'], // 31/12/2026: cinco formulários antigos (colaborador, galeria, arquivos, live, parceiro). Voltar: apagar esta linha
  [/^galerias\/roy-rudnick-e-michelle-weiss-afeganistao(?:\/|$)/, '/content/photo-galleries'], // 31/12/2026, 17h38, ok do Alberto: em reserva, nada apagado. Voltar: ferramentas/galeria-afeganistao-reserva-2026-12-31/LEIA.md
  [/^historico-de-atividades\/edital-de-convocacao(?:\/|$)/, '/about/activity-history'], // 26/12/2026, 18h04, pedido do Alberto: convocação de 2022 fora do site; o texto fica guardado no CMS, em rascunho
];
const semFechadas = p => rede(() => { const m = p.match(/^(\/(?:en|es|fr))?\/(.+)$/); if (!m) return null; for (const [re, para] of FECHADAS) if (re.test(m[2])) return vai((m[1] || '') + para || '/', 302, { 'cache-control': 'no-store' }); return null; }, null);
const caminho = u => { try { return new URL(u).pathname; } catch (e) { return ''; } };
// o que não pode aparecer no mapa do site nem no RSS (worker/rss.js)
export const escondida = p => !!semPerfis(p) || SEM_MAPA.test(p) || soNome(p) || !!semVelhos(p) || !!semFechadas(p) || VAZIA.test(p) || APOIO.test(p) || FORA.test(p) || EM_LEITURA.test(p) || GERAIS.test(p) || HIST_FORA.test(p) || ROT_FORA.test(p) || (GUIAS !== 'desligado' && guiaRetido(p));
export const limpaSitemap = x => x.replace(/<url>[\s\S]*?<\/url>\s*/g, b => escondida(caminho((b.match(/<loc>\s*([^<\s]+)/) || [])[1])) ? '' : b);
// 1/1/2027 (porteiro 41): o mapa do site também fica guardado, por até 1 hora. Fica o texto como veio do Webflow; o corte das páginas escondidas é feito a cada entrega, então uma lista mudada aqui vale na hora.
const MAPA = 'https://' + OFICIAL + '/sitemap.xml', MAPA_VALE = 3600000;
async function sitemap(req, ctx, agora = Date.now(), cofre = globalThis.caches && caches.default, mundo = null) {
  const entrega = x => new Response(limpaSitemap(x), { headers: { 'content-type': 'application/xml; charset=utf-8', 'cache-control': 'public, max-age=3600' } });
  const poe = (x, hora) => cofre.put(new Request(MAPA), new Response(x, { headers: { 'content-type': 'application/xml; charset=utf-8', 'cache-control': 'public, s-maxage=' + SOCORRO, 'x-was-hora': String(hora) } }));
  const tras = f => { const p = Promise.resolve().then(f).catch(() => {}); if (ctx && ctx.waitUntil) ctx.waitUntil(p); return p; };
  let velha = null, r; if (!mundo) cofre = null; // cópia única desligada: tudo como no porteiro 40
  if (cofre) try {
    const c = await cofre.match(new Request(MAPA)); if (c) { velha = await c.text(); if (agora - Number(c.headers.get('x-was-hora')) < MAPA_VALE) return entrega(velha); }
    const m = await mundo.le(MAPA, false, agora); if (m && m.resp) { const x = await m.resp.text(); if (agora - m.hora < MAPA_VALE) { tras(() => poe(x, m.hora)); return entrega(x); } velha = velha || x; }
  } catch (e) {}
  try { r = await fetch(cofre ? new Request(MAPA, { headers: { 'user-agent': req.headers.get('user-agent') || 'WAS', accept: 'application/xml,*/*', 'accept-encoding': 'br, gzip' }, redirect: 'manual' }) : req); } catch (e) {}
  if (!r || r.status >= 500 || r.status === 429) return velha ? entrega(velha) : texto('503', 503, { 'cache-control': 'no-store', 'retry-after': '120' });
  if (r.status !== 200) return r;
  const x = await r.text();
  if (cofre && x.includes('<urlset')) { tras(() => poe(x, agora)); tras(() => mundo.guarda(MAPA, agora, new Response(x, { headers: { 'content-type': 'application/xml; charset=utf-8' } }))); }
  return entrega(x);
}
// Cópia das páginas na borda da Cloudflare (23/12/2026, missão tráfego): o visitante recebe a cópia guardada e o Webflow só é consultado de novo a cada 10 minutos por página.
// Se o Webflow cair, a última cópia boa (até 7 dias) continua no ar. Buscas, formulários e outros métodos passam direto. Resposta diz x-was-copia: nova | guardada | socorro | direto.
const VALE = 600, SOCORRO = 604800;
// Cópia vencida há menos de 1 hora: o visitante a recebe na hora e o Webflow é consultado por trás (x-was-copia: refazendo). Webflow sem resposta em 10 s conta como fora do ar.
const FOLGA = 3600, PRAZO = 10000, REFAZENDO = new Map();
const noPrazo = f => { let t; return Promise.race([f, new Promise((_, nao) => { t = setTimeout(() => nao(new Error('prazo')), PRAZO); })]).finally(() => clearTimeout(t)); };
// 1/1/2027, 15h50: a mesma lista de robôs do painel de visitas (contagem.js), só para a cópia de até 24 horas. Antes ficavam de fora programas que se dizem navegador comum (2.207 páginas hoje).
const PROGRAMA = /bot\b|bot\/|crawl|spider|slurp|facebookexternalhit|facebookcatalog|meta-external|whatsapp|telegram|preview|embedly|lighthouse|Google-InspectionTool|GoogleOther|Google-CloudVertexBot|(?:ChatGPT|Claude|Perplexity)-User|anthropic-ai|cohere-ai|Bytespider|Diffbot|Omgili|curl\/|wget|python|aiohttp|httpx|scrapy|go-http|java\/|okhttp|axios|node-fetch|undici|libwww|headless|phantom|puppeteer|playwright|selenium|postman|uptime|pingdom|statuscake|gtmetrix|pagespeed|scanner|monitor/i;
const RASTRO = /^(utm_\w+|fbclid|gclid|gbraid|wbraid|msclkid|igsh|igshid|mc_cid|mc_eid|_gl|ref_src|ensaio-cache)$/i; // marcas de campanha não criam cópia nova
const marca = (r, como) => { const s = new Response(r.body, r); s.headers.set('x-was-copia', como); s.headers.delete('x-was-hora'); if (como !== 'direto') s.headers.set('cache-control', 'public, max-age=60'); return s; };
// 1/1/2027 (porteiro 41): cópia única para o mundo inteiro (mundo = worker/cofre-paginas.js). Ordem: cópia da cidade, cópia do mundo, Webflow. Sem ela (mundo = null), tudo como no porteiro 40.
// Gente: nada muda no prazo. Só recebe do mundo cópia com menos de 10 minutos. Duas exceções, sem bloquear ninguém: navegador suspeito (o mesmo do painel de visitas) aceita até 6 horas, e rede apressada (muitas páginas diferentes em 5 minutos), até 24.
const DE_SUSPEITO = 21600, DE_APRESSADA = 86400;
export async function pagina(req, url, ctx, agora = Date.now(), cofre = globalThis.caches && caches.default, mundo = null) {
  if (!cofre || req.method !== 'GET' || /^\/(?:(?:en|es|fr)\/)?search(?:\/|$)/.test(url.pathname) || /^\/(?:\.|v1\/)/.test(url.pathname)) return fetch(req);
  const limpa = new URL(url); limpa.hash = ''; [...limpa.searchParams.keys()].forEach(k => RASTRO.test(k) && limpa.searchParams.delete(k));
  if (limpa.search) return fetch(req); // outros parâmetros: não guarda, para ninguém encher o cofre
  let velha;
  try { velha = await cofre.match(new Request(limpa.href)); } catch (e) { return fetch(req); }
  const idade = velha ? agora - Number(velha.headers.get('x-was-hora')) : Infinity;
  // 1/1/2027 (missão tráfego, com o sim do Alberto às 11h40): robô aceita cópia mais velha. Google e Bing, até 6 horas; os outros, até 24. Gente continua com 10 minutos. Desfazer: tirar o trecho "robo ?" da conta de aceita, abaixo.
  // o navegador de dentro do Telegram e os celulares Cubot são gente, não robô
  const ua = (req.headers.get('user-agent') || '').replace(/Telegram-Android|\bCUBOT/gi, ''), robo = ROBO.test(ua) || PROGRAMA.test(ua), suspeito = !!mundo && !robo && rede(() => mundo.suspeito(req), false);
  const aceita = (robo ? (/googlebot|bingbot|google-inspection/i.test(ua) ? 21600 : 86400) : suspeito ? DE_SUSPEITO : VALE) * 1000, conta = !robo && !suspeito;
  if (idade < aceita) return marca(velha, 'guardada');
  if (idade < FOLGA * 1000 && ctx && ctx.waitUntil) {
    if (!(agora - REFAZENDO.get(limpa.href) < 30000)) { // um pedido por vez para cada página
      if (REFAZENDO.size > 500) REFAZENDO.clear();
      REFAZENDO.set(limpa.href, agora); ctx.waitUntil((async () => {
        const m = mundo && await mundo.le(limpa.href, conta, agora);
        if (m && m.resp && agora - m.hora < VALE * 1000) return guardaLocal(m.resp, limpa, m.hora, cofre); // outra cidade acabou de buscar
        if (m && m.apressada) return; // rede apressada não faz o Webflow trabalhar; a próxima pessoa de outra rede renova
        await daOrigem(req, limpa, agora, cofre, null, ctx, mundo);
      })().catch(() => {}));
    }
    return marca(velha, 'refazendo');
  }
  const m = mundo && await mundo.le(limpa.href, conta, agora).catch(() => null);
  if (m) {
    const ate = m.apressada ? Math.max(aceita, DE_APRESSADA * 1000) : aceita, dela = m.resp ? agora - m.hora : Infinity;
    if (dela < idade) { // a do mundo é mais nova que a da cidade
      if (dela < ate) { const p = guardaLocal(m.resp.clone(), limpa, m.hora, cofre); if (ctx && ctx.waitUntil) ctx.waitUntil(p); else await p; return marca(m.resp, 'mundo'); }
      velha = m.resp; // velha demais para mostrar, mas serve de socorro se o Webflow cair
    } else if (idade < ate) return marca(velha, 'guardada');
  }
  return daOrigem(req, limpa, agora, cofre, velha, ctx, mundo);
}
function guardaLocal(r, limpa, hora, cofre) { // a cópia da cidade leva a hora em que a página saiu do Webflow, não a hora em que chegou aqui. Guardada aberta (sem content-encoding): a Cloudflare comprime de novo na entrega
  const g = new Response(r.body, r); ['set-cookie', 'vary', 'age', 'expires', 'content-encoding', 'content-length'].forEach(h => g.headers.delete(h));
  g.headers.set('cache-control', 'public, s-maxage=' + SOCORRO); g.headers.set('x-was-hora', String(hora));
  return Promise.resolve(cofre.put(new Request(limpa.href), g)).catch(() => {});
}
function guardaCopia(r, limpa, agora, cofre, mundo) { // só página boa em HTML; devolve null quando não é caso de guardar
  if (r.status !== 200 || !/^text\/html/i.test(r.headers.get('content-type') || '')) return null;
  return Promise.all([guardaLocal(r.clone(), limpa, agora, cofre), mundo ? mundo.guarda(limpa.href, agora, r.clone()).catch(() => {}) : null]);
}
// pede comprimido às claras (a Cloudflare já faria): é o que conta na banda do Webflow
async function daOrigem(req, limpa, agora, cofre, velha, ctx, mundo) {
  const vem = fetch(new Request(limpa.href, { headers: { 'user-agent': req.headers.get('user-agent') || 'WAS', accept: 'text/html,*/*', 'accept-encoding': 'br, gzip' }, redirect: 'manual' }));
  let r;
  try { r = await noPrazo(vem); }
  catch (e) {
    if (ctx && ctx.waitUntil) ctx.waitUntil(vem.then(x => guardaCopia(x, limpa, agora, cofre, mundo)).catch(() => {})); // chegou tarde: ninguém ficou esperando, mas a próxima tentativa já encontra a cópia
    if (velha) return marca(velha, 'socorro'); throw e;
  }
  if ((r.status >= 500 || r.status === 429) && velha) return marca(velha, 'socorro');
  const poe = guardaCopia(r, limpa, agora, cofre, mundo); if (!poe) return r;
  if (ctx && ctx.waitUntil) ctx.waitUntil(poe); else await poe;
  return marca(r, 'nova');
}

// Página de espera nas 4 línguas (proteção da abertura, 28/12/2026). Aparece em dois casos: (1) o Webflow falhou, recusou ou demorou e não há cópia guardada da página; (2) a chave WAS_SEGURAR está ligada depois da hora da abertura.
// 503 + Retry-After + no-store: nada fica guardado, e o Google ignora o conteúdo e volta depois. NÃO pôr noindex aqui: são os endereços de verdade do portal. Guia: ferramentas/protecao-abertura-2026-12-28/LEIA.md
// Ordem: língua, título, texto da inauguração, texto depois da festa, título e texto da chave, botão.
const ESPERA = {
  en: ['en', 'We are so glad you came!', 'Many people are arriving at the same time for the opening of our portal, and this page could not open just now. You can leave it here: it keeps trying on its own.', 'This page could not open just now. Sometimes many people arrive at the same time. You can leave it here: it keeps trying on its own.', 'We are making the final adjustments', 'The World Adventure Society portal opens as soon as everything is ready. You can leave this page here: it keeps trying on its own.', 'Try now'],
  pt: ['pt-BR', 'Que bom que você veio!', 'Muita gente está chegando ao mesmo tempo para a inauguração do portal, e esta página não conseguiu abrir agora. Pode deixá-la aqui: ela tenta de novo sozinha.', 'Esta página não conseguiu abrir agora. Às vezes, muita gente chega ao mesmo tempo. Pode deixá-la aqui: ela tenta de novo sozinha.', 'Estamos nos últimos ajustes', 'O portal da World Adventure Society abre assim que tudo estiver pronto. Pode deixar esta página aqui: ela tenta de novo sozinha.', 'Tentar agora'],
  es: ['es', '¡Qué alegría recibir tu visita!', 'Mucha gente está llegando al mismo tiempo a la inauguración del portal, y esta página no pudo abrirse ahora. Puedes dejarla aquí: vuelve a intentarlo sola.', 'Esta página no pudo abrirse ahora. A veces, mucha gente llega al mismo tiempo. Puedes dejarla aquí: vuelve a intentarlo sola.', 'Estamos con los últimos ajustes', 'El portal de la World Adventure Society abre en cuanto todo esté listo. Puedes dejar esta página aquí: vuelve a intentarlo sola.', 'Intentar ahora'],
  fr: ['fr', 'Quel plaisir de vous accueillir !', 'Beaucoup de monde arrive en même temps pour l’inauguration du portail, et cette page n’a pas pu s’ouvrir. Vous pouvez la laisser ici : elle réessaie toute seule.', 'Cette page n’a pas pu s’ouvrir. Parfois, beaucoup de monde arrive en même temps. Vous pouvez la laisser ici : elle réessaie toute seule.', 'Nous faisons les derniers réglages', 'Le portail de la World Adventure Society ouvre dès que tout est prêt. Vous pouvez laisser cette page ici : elle réessaie toute seule.', 'Réessayer'],
};
const FIM_DA_FESTA = Date.UTC(2027, 0, 2, 3, 0, 0); // 2/1/2027, 0h de Brasília: daqui em diante o texto não fala em inauguração
const LOGO_ESPERA = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp';
// Cada nova tentativa espera mais, num segundo sorteado: 10 a 20 s, 20 a 40, 40 a 80, 80 a 160 e, daí em diante, 90 a 180 s. A conta recomeça depois de 10 minutos sem ver esta página.
const TENTA = "(function(){var K='was_espera',n=0,t=Date.now();try{var s=JSON.parse(sessionStorage.getItem(K)||'{}');if(t-s.t<6e5)n=s.n;sessionStorage.setItem(K,JSON.stringify({n:n+1,t:t}))}catch(e){}var m=Math.min(180,20*Math.pow(2,n));setTimeout(function(){location.reload()},(m+Math.random()*m)*500)})()";
const TEMA_ESPERA = "try{var v=localStorage.getItem('wasTema');if(v==='claro'||v==='escuro')document.documentElement.setAttribute('data-tema',v)}catch(e){}"; // quem já escolheu claro ou escuro no portal
const CLARO = 'background:#f7f5f0;color:#1b222b';
export function espera(req, url, segura = false, agora = Date.now()) {
  const t = ESPERA[(url.pathname.match(/^\/(en|es|fr)(?:\/|$)/) || [])[1] || 'pt'], tit = t[segura ? 4 : 1], txt = t[segura ? 5 : agora < FIM_DA_FESTA ? 2 : 3];
  const h = '<!doctype html><html lang="' + t[0] + '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + tit + ' · World Adventure Society</title><meta name="color-scheme" content="dark light"><script>' + TEMA_ESPERA + '</script><noscript><meta http-equiv="refresh" content="' + (45 + Math.floor(Math.random() * 60)) + '"></noscript>'
    + '<style>html{background:#0b1017;color:#e6e6e6}body{margin:0;min-height:100vh;display:grid;place-items:center;font:400 18px/1.6 Lato,"Helvetica Neue",Arial,sans-serif;text-align:center}main{max-width:560px;padding:32px 24px;box-sizing:border-box}img{width:128px;height:128px}h1,p{text-wrap:balance}h1{font-size:30px;line-height:1.25;margin:24px 0 12px}p{margin:0 0 28px}a{display:inline-block;padding:13px 28px;border-radius:4px;background:#b90000;color:#fff;font-weight:700;text-decoration:none;user-select:none;-webkit-user-select:none}a:hover{background:#8a140c}a:focus-visible{outline:3px solid currentColor;outline-offset:3px}'
    + '@media(prefers-color-scheme:light){html:not([data-tema=escuro]){' + CLARO + '}}html[data-tema=claro]{' + CLARO + '}</style></head>'
    + '<body class="was-espera"><main><img src="' + LOGO_ESPERA + '" alt="World Adventure Society" width="128" height="128"><h1>' + tit + '</h1><p>' + txt + '</p><a href="">' + t[6] + '</a></main><script>' + TENTA + '</script></body></html>';
  return new Response(req.method === 'HEAD' ? null : h, { status: 503, headers: { 'content-type': 'text/html; charset=utf-8', 'content-language': t[0], 'cache-control': 'no-store', 'retry-after': '60', 'x-content-type-options': 'nosniff' } });
}

// rss: o módulo worker/rss.js, que o index.js entrega. Sem ele, tudo funciona como antes do RSS.
// segura: a chave WAS_SEGURAR da Cloudflare (Settings > Variables and Secrets, tipo Secret, valor 1). Ligada, o portal NÃO abre na hora; se já abriu, dá lugar à página de espera. O link secreto continua mostrando o portal. Apagar a chave: abre.
export async function porteiro(req, url, agora = Date.now(), ctx, rss, segura = false, mundo = null) {
  const p = url.pathname;
  if (p.startsWith('/.well-known/')) return fetch(req); // renovação do certificado do Webflow
  if (LIXO.test(p)) return texto('404', 404, { 'cache-control': 'public, max-age=86400' }); // varredura de robô: nem chega ao Webflow
  if (url.hostname in ANTIGOS) return vai('https://' + OFICIAL + ((ANTIGOS[url.hostname] + p).replace(/\/+$/, '') || '/') + url.search, 301, { 'cache-control': 'public, max-age=3600' });
  if (url.protocol === 'http:') return vai('https://' + OFICIAL + p + url.search, 301, { 'cache-control': 'public, max-age=3600' });
  if (url.hostname === RAIZ) return vai('https://' + OFICIAL + p + url.search, 301, { 'cache-control': 'public, max-age=3600' });
  if (agora >= ABERTURA && !segura) {
    if (p.startsWith('/porta/')) return vai('/', 302); // quem guardou o link secreto cai no portal, e a chave não segue para o Webflow
    if (p === '/robots.txt') return texto(ROBOTS, 200, { 'cache-control': 'public, max-age=3600' });
    if (COPIA.test(req.headers.get('user-agent') || '')) return texto('403', 403, { 'cache-control': 'no-store' });
    if (p === '/sitemap.xml' && req.method === 'GET') return sitemap(req, ctx, undefined, undefined, mundo);
    const feed = rss && rede(() => rss.responde(req, url, escondida), null); if (feed) return feed;
    const d = entrada(req, url, req.cf && req.cf.country) || semApoio(p) || semFora(p) || semGerais(p) || semRetidas(p) || semVazia(p) || semPerfis(p) || semFechadas(p) || semVelhos(p); if (d) return d;
    let veio; try { veio = await pagina(req, url, ctx, undefined, undefined, mundo); } catch (e) {}
    if (!veio || veio.status >= 500 || veio.status === 429) return espera(req, url, false, agora); // sem resposta boa e sem cópia guardada
    return soDele(marcaFicha(marcaGuia(completa(await maisCartoes(await semCartoes(await umH1(await semFotos(veio, url), url), url), url), url, false, rss), p), p), req, url);
  }

  if (p === '/porta/sair') return vai('/', 302, { 'set-cookie': 'was_porta=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax' });
  if (p.startsWith('/porta/')) {
    const k = p.slice(7).replace(/\/$/, '');
    if (!(await confere(k))) return vai('/', 302);
    return vai('/', 302, { 'set-cookie': `was_porta=${k}; Path=/; Max-Age=1209600; HttpOnly; Secure; SameSite=Lax`, 'referrer-policy': 'no-referrer' });
  }
  const c = (req.headers.get('cookie') || '').match(/(?:^|;\s*)was_porta=([^;]+)/);
  if (c && await confere(c[1])) {
    const feed = rss && rede(() => rss.responde(req, url, escondida, true), null); if (feed) return feed; // ensaio do RSS
    const d = semApoio(p) || semFora(p) || semGerais(p) || semRetidas(p) || semVazia(p) || semPerfis(p) || semFechadas(p) || semVelhos(p); if (d) return d;
    const en = url.searchParams.get('ensaio-lingua'), e = entrada(req, url, en ? en.toUpperCase() : req.cf && req.cf.country, ENTRADA || !!en); if (e) return e; // o link secreto já abre como o site vai abrir; /?ensaio-lingua=FR finge outro país
    const r = completa(await maisCartoes(await semCartoes(await umH1(await semFotos(url.searchParams.has('ensaio-cache') ? await pagina(req, url, ctx) : await fetch(req), url), url), url), url), url, true, rss), s = new Response(r.body, r);
    s.headers.set('x-robots-tag', 'noindex, nofollow');
    s.headers.set('cache-control', 'private, no-store');
    return s;
  }

  if (req.method !== 'GET' && req.method !== 'HEAD') return texto('405', 405, { allow: 'GET, HEAD' });
  if (p === '/robots.txt') return texto('User-agent: *\nAllow: /\n\nSitemap: https://' + OFICIAL + '/sitemap.xml\n', 200, { 'cache-control': 'public, max-age=600' });
  if (segura && agora >= ABERTURA) return entrada(req, url, req.cf && req.cf.country) || espera(req, url, true); // em / quem chega de fora vai para a sua língua, como no portal
  if (p === '/sitemap.xml') return new Response('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ['/', ...LINGUAS.map(l => '/' + l)].map(x => `<url><loc>https://${OFICIAL}${x}</loc></url>`).join('') + '</urlset>\n', { headers: { 'content-type': 'application/xml; charset=utf-8', 'cache-control': 'public, max-age=600' } });
  if (p === '/favicon.ico') return vai('https://was-mapa-dados.albertoandrich.workers.dev/v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp', 302, { 'cache-control': 'public, max-age=86400' });
  const lg = linguaDoTeaser(p);
  if (lg) return desvioDeIdioma(req, url, req.cf && req.cf.country) || teaser(req, lg, true, agora);
  // qualquer outra página: volta ao teaser na mesma língua. 302 = provisório, para o Google não esquecer os endereços
  const m = p.match(/^\/(en|es|fr)\//);
  return vai(m ? '/' + m[1] : '/', 302);
}
