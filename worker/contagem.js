/* WAS · Contagem própria de visitas (26/12/2026, pedido do Alberto às 22h21). Guia: ferramentas/painel-visitas-2026-12-26/LEIA.md
   Regras: (1) a página sai primeiro; a conta é feita depois, por trás, e qualquer falha aqui é engolida; (2) nada de IP, cookie, identificador ou
   endereço completo: só somas por hora; (3) robôs, equipe e gente em contas separadas. Desligar: LIGADA = false. */
export const LIGADA = true;
export const PAINEL = '/porta/painel', INSCRITO = '/porta/inscrito', VISTO = '/porta/visto', TEMPO = '/porta/tempo';
const LOTE_MS = 1000, MAX_CHAVES = 400, PRAZO_MS = 5000, DESCANSO_MS = 60000, MAX_VISTO_MIN = 600, MAX_TEMPO_MIN = 600;

const FALSO_ROBO = /Telegram-Android|\bCUBOT/gi; // navegador de dentro do Telegram e celulares Cubot são gente
const ROBO = /bot\b|bot\/|crawl|spider|slurp|facebookexternalhit|facebookcatalog|meta-external|whatsapp|telegram|preview|embedly|lighthouse|Google-InspectionTool|GoogleOther|Google-CloudVertexBot|(?:ChatGPT|Claude|Perplexity)-User|anthropic-ai|cohere-ai|Bytespider|Diffbot|Omgili|curl\/|wget|python|aiohttp|httpx|scrapy|go-http|java\/|okhttp|axios|node-fetch|undici|libwww|headless|phantom|puppeteer|playwright|selenium|postman|uptime|pingdom|statuscake|gtmetrix|pagespeed|scanner|monitor/i;
const NOMES = [[/Googlebot|Google-InspectionTool|GoogleOther|AdsBot|Mediapartners|Google-CloudVertexBot/i, 'Google'], [/bingbot|BingPreview|msnbot/i, 'Bing'], [/facebookexternalhit|facebookcatalog|meta-external|FacebookBot/i, 'Facebook e Instagram (Meta)'], [/whatsapp/i, 'WhatsApp (prévia do link)'], [/telegram/i, 'Telegram (prévia do link)'],
  [/linkedinbot/i, 'LinkedIn (prévia do link)'], [/twitterbot/i, 'X (prévia do link)'], [/GPTBot|OAI-SearchBot|ChatGPT-User/i, 'ChatGPT (OpenAI)'], [/Claude|anthropic/i, 'Claude (Anthropic)'], [/Perplexity/i, 'Perplexity'], [/applebot/i, 'Apple'], [/duckduck/i, 'DuckDuckGo'], [/yandex/i, 'Yandex'], [/petalbot/i, 'Petal (Huawei)'], [/bytespider/i, 'ByteDance'], [/amazonbot/i, 'Amazon'],
  [/ahrefs|semrush|mj12|dotbot|dataforseo|blexbot/i, 'Ferramentas de SEO'], [/uptime|pingdom|statuscake|gtmetrix|pagespeed|lighthouse|monitor/i, 'Testes e monitores'], [/curl|wget|python|aiohttp|httpx|scrapy|go-http|java\/|okhttp|axios|node-fetch|undici|libwww|headless|phantom|puppeteer|playwright|selenium|postman/i, 'Programas e scripts']];
// redes de servidores alugados: gente comum não navega dali. Fora da lista, de propósito: Cloudflare, Akamai e Fastly (Retransmissão Privada da Apple) e Google (VPN de celulares).
const SERVIDOR = /amazon|\baws\b|hetzner|\bovh|digitalocean|contabo|alibaba|tencent|huawei cloud|oracle|scaleway|vultr|choopa|leaseweb|microsoft|hostinger|ionos|godaddy/i;

// 1/1/2027: nome curto de quem se declara robô e não está na lista acima ("Outros"). Só letras, números, ponto e hífen, até 30; nunca o texto inteiro do navegador.
// Endereços, e-mails e números de IP saem antes; números de versão ou de série no fim também.
const COMUM = /^(mozilla|applewebkit|khtml|like|gecko|chrome|chromium|safari|firefox|version|mobile|compatible|windows|nt|win64|x64|wow64|linux|x11|android|macintosh|intel|mac|os|cpu|iphone|ipad|edg|opr|bot|crawler|spider|robot|crawl|preview|scanner|monitor|http|https|www|the|a|for|and|by|from|u|build|rv|trident|msie|en-us)$/i;
export function nomeCurto(ua) {
  const t = String(ua || '').slice(0, 500).replace(/\S*@\S*|\+?https?:\S*|\bwww\.\S*|\d{1,3}(?:\.\d{1,3}){3}/gi, ' ');
  const limpa = s => s.replace(/[-.]?v?\d[\d.]*$/i, '').slice(0, 30).replace(/^[-.]+|[-.]+$/g, '');
  const serve = s => s.length >= 2 && /^[A-Za-z]/.test(s) && !COMUM.test(s) && !/\d{5}|[0-9a-f]{12}/i.test(s);
  const l = (t.match(/[A-Za-z0-9.-]+/g) || []).slice(0, 80).map(limpa).filter(serve);
  return l.find(s => /bot|crawl|spider|scan|monitor|preview|fetch/i.test(s)) || l[0] || 'sem-nome';
}
const dimsRobo = (nome, req) => [['total', 'robo'], ['robo', nome], ...(nome === 'Outros' ? [['outro', nomeCurto(req.headers.get('user-agent'))]] : [])];

export function quem(req) {
  const h = n => req.headers.get(n) || '', ua = h('user-agent');
  if (!ua || ROBO.test(ua.replace(FALSO_ROBO, ''))) return ['robo', (NOMES.find(x => x[0].test(ua)) || [0, ua ? 'Outros' : 'Sem identificação'])[1]];
  const cromo = ua.match(/Chrome\/(\d+)/);
  if (!h('accept-language') || (cromo && +cromo[1] >= 90 && !h('sec-fetch-mode')) || SERVIDOR.test((req.cf && req.cf.asOrganization) || '')) return ['suspeito', ''];
  return ['gente', ''];
}

const SITES = [[/(^|\.)mail\.google\.|outlook\.|(^|\.)mail\.yahoo\.|com\.google\.android\.gm/, 'E-mail'], [/gemini\.google/, 'Gemini'], [/(^|\.)google\.[a-z.]+$|googlequicksearchbox/, 'Google'], [/(^|\.)bing\.com$/, 'Bing'], [/duckduckgo/, 'DuckDuckGo'], [/(^|\.)yahoo\./, 'Yahoo'], [/yandex/, 'Yandex'], [/ecosia/, 'Ecosia'],
  [/instagram/, 'Instagram'], [/(^|\.)facebook\.com$|fb\.me$|com\.facebook/, 'Facebook'], [/whatsapp|(^|\.)wa\.me$/, 'WhatsApp'], [/linkedin|lnkd\.in/, 'LinkedIn'], [/^t\.co$|(^|\.)twitter\.com$|(^|\.)x\.com$/, 'X'], [/youtube|youtu\.be/, 'YouTube'], [/^t\.me$|telegram/, 'Telegram'], [/tiktok/, 'TikTok'], [/pinterest/, 'Pinterest'], [/reddit/, 'Reddit'],
  [/chatgpt|openai/, 'ChatGPT'], [/perplexity/, 'Perplexity'], [/claude\.ai/, 'Claude'], [/wikipedia/, 'Wikipédia']];
const CAMPANHA = { ig: 'Instagram', instagram: 'Instagram', fb: 'Facebook', facebook: 'Facebook', whatsapp: 'WhatsApp', wa: 'WhatsApp', zap: 'WhatsApp', linkedin: 'LinkedIn', youtube: 'YouTube', google: 'Google', newsletter: 'Newsletter', brevo: 'Newsletter', email: 'E-mail', 'e-mail': 'E-mail', telegram: 'Telegram', chatgpt: 'ChatGPT', 'chatgpt.com': 'ChatGPT', x: 'X', twitter: 'X' };
const nossa = h => /(^|\.)worldadventuresociety\.org$/.test(h);
// null = já estava no site e clicou num link (não é uma visita nova)
export function deOnde(req, url) {
  const h = n => req.headers.get(n) || '', q = url.searchParams; let de = '';
  try { de = new URL(h('referer')).hostname.toLowerCase(); } catch (e) {}
  if (nossa(de) || h('sec-fetch-site') === 'same-origin') return null;
  const utm = (q.get('utm_source') || '').toLowerCase().trim();
  if (utm) { if (Object.hasOwn(CAMPANHA, utm)) return CAMPANHA[utm]; if (/^[a-z][a-z_-]{1,23}$/.test(utm)) return 'Campanha: ' + utm; } // sem números, ponto ou arroba: nunca guarda telefone nem e-mail
  if (q.has('gclid') || q.has('gbraid') || q.has('wbraid')) return 'Google Anúncios';
  if (de) { const s = SITES.find(x => x[0].test(de)); return s ? s[1] : /^[a-z0-9.-]{3,60}$/.test(de) && !/^[\d.]+$/.test(de) ? de.replace(/^www\./, '') : 'Outros sites'; }
  const ua = h('user-agent');
  if (/Instagram/.test(ua)) return 'Instagram'; if (/FBA[NV]/.test(ua)) return 'Facebook'; if (/LinkedInApp/.test(ua)) return 'LinkedIn';
  if (q.has('igsh') || q.has('igshid')) return 'Instagram'; if (q.has('fbclid')) return 'Facebook ou Instagram';
  return 'Direto ou WhatsApp';
}
export function aparelho(ua) {
  if (/iPad|Tablet|PlayBook|Silk(?!.*Mobile)|Android(?!.*Mobile)/i.test(ua)) return 'Tablet';
  return /Mobi|iPhone|iPod|Android/i.test(ua) ? 'Celular' : 'Computador';
}
export function lugar(url, teaser) {
  const m = url.pathname.match(/^\/(en|es|fr)(?=\/|$)/), p = url.pathname.slice(m ? 3 : 0).toLowerCase().replace(/\/+$/, '') || '/';
  return [m ? m[1] : 'pt', teaser ? 'teaser' : /^\/[a-z0-9\-_.\/]*$/.test(p) && p.length <= 120 ? p : 'outras'];
}

// 27/12/2026: cidade aproximada que a Cloudflare informa, só para somar: "Belo Horizonte|MG|BR". Nunca IP, latitude, longitude ou CEP. Sem cidade: '' e nada é contado
const limpo = (s, max) => [...String(s || '').normalize('NFC').replace(/[\p{C}\s|]+/gu, ' ').trim()].slice(0, max).join('').trim();
const paisDe = cf => { const p = String((cf && cf.country) || 'XX').toUpperCase(); return /^[A-Z][A-Z0-9]$/.test(p) ? p : 'XX'; };
export function cidadeDe(cf) {
  const nome = limpo(cf && cf.city, 50); if (!nome) return '';
  const pais = paisDe(cf), sigla = /^(BR|US|CA|AU)$/.test(pais) && /^[A-Z]{2,3}$/.test(cf.regionCode || ''); // nesses países a sigla do estado é conhecida; nos outros, o nome da região
  return nome + '|' + (sigla ? cf.regionCode : limpo(cf.region, 40)) + '|' + pais;
}

/* ---- fila na memória: os pedidos de cada segundo viram um envio só ---- */
let fila = null, falhas = 0, parada = 0, perdidas = 0;
const nova = () => ({ desde: 0, h: new Map(), m: new Map(), mc: new Map(), c: 0, t: 0, n: 0 }); // mc e c: só as páginas confirmadas. t: avisos de tempo
const espera = ms => new Promise(r => setTimeout(r, ms));
function poe(agora, dims, minuto, confirmada) {
  if (!fila) fila = nova();
  const hora = Math.floor(agora / 3600000);
  for (const [d, k] of dims) { const c = hora + '\t' + d + '\t' + k; if (fila.h.has(c)) fila.h.set(c, fila.h.get(c) + 1); else if (fila.h.size < MAX_CHAVES) fila.h.set(c, 1); }
  if (minuto) { const t = Math.floor(agora / 60000), mapa = confirmada ? fila.mc : fila.m, v = mapa.get(t) || [0, 0]; v[0]++; v[1] += minuto > 1 ? 1 : 0; mapa.set(t, v); }
  if (confirmada) fila.c++;
  fila.n++;
}
// avisos de tempo: [divisão, chave, quanto]. Entram inteiros ou não entram, para o tempo nunca ficar sem a página dele
function poeTempo(agora, dims) {
  if (!fila) fila = nova();
  if (fila.h.size + dims.length > MAX_CHAVES) return;
  const hora = Math.floor(agora / 3600000); for (const [d, k, q] of dims) { const c = hora + '\t' + d + '\t' + k; fila.h.set(c, (fila.h.get(c) || 0) + q); }
  fila.t++; fila.n++;
}
const cofre = env => env.CONTAS.get(env.CONTAS.idFromName('site'), { locationHint: 'enam' });
async function descarrega(env) {
  await espera(LOTE_MS);
  const f = fila; fila = null; if (!f || !f.n) return;
  const corpo = JSON.stringify({ v: 2, c: f.c, t: f.t, mc: [...f.mc].map(([t, v]) => [t, ...v]), h: [...f.h].map(([c, n]) => [...c.split('\t'), n]), m: [...f.m].map(([t, v]) => [t, ...v]), perdidas });
  const levadas = perdidas;
  try {
    const r = await Promise.race([cofre(env).fetch('https://cofre/soma', { method: 'POST', body: corpo }), espera(PRAZO_MS).then(() => { throw new Error('prazo'); })]);
    if (!r.ok) throw new Error('cofre ' + r.status);
    falhas = 0; perdidas -= levadas;
  } catch (e) { perdidas += f.n; if (++falhas >= 3) { parada = Date.now() + DESCANSO_MS; falhas = 0; } } // cofre fora do ar: descansa 1 minuto; o site nem percebe
}
function agenda(env, ctx, agora) {
  if (fila && (!fila.desde || agora - fila.desde > 10000)) { fila.desde = agora; ctx.waitUntil(descarrega(env).catch(() => {})); }
}

// Chamada pelo index.js DEPOIS de a resposta estar pronta. Não devolve nada, não espera nada e nunca lança erro.
export function contaVisita(req, url, resp, env, ctx, abertura, agora = Date.now()) {
  try {
    if (!LIGADA || !env || !env.CONTAS || !ctx || req.method !== 'GET' || agora < parada || url.pathname.startsWith('/porta/')) return;
    const h = n => req.headers.get(n) || '', tipo = resp.headers.get('content-type') || '', html = /^text\/html/i.test(tipo);
    if (/prefetch|prerender/i.test(h('sec-purpose') + h('purpose'))) return; // o navegador adivinhou; ninguém abriu
    const destino = h('sec-fetch-dest'); if (destino && destino !== 'document') return; // script, imagem ou quadro lendo a página
    if (!(resp.status === 200 && html) && !(resp.status === 304 && destino === 'document')) {
      if (resp.status === 403) poe(agora, dimsRobo(quem(req)[1] || 'Outros', req));
      else if (resp.status === 404 && /^text\/plain/i.test(tipo)) poe(agora, [['total', 'robo'], ['robo', 'Varredura de invasores']]);
      else return;
      return agenda(env, ctx, agora);
    }
    if (/(?:^|;\s*)was_porta=[^;]/.test(h('cookie'))) { poe(agora, [['total', 'equipe']]); return agenda(env, ctx, agora); } // quem entrou pelo link secreto
    const [tipoDe, nome] = quem(req);
    if (tipoDe === 'robo') poe(agora, dimsRobo(nome, req));
    else if (tipoDe === 'suspeito') poe(agora, [['total', 'suspeito']]);
    else {
      const [lingua, pagina] = lugar(url, agora < abertura), de = deOnde(req, url), dims = [['total', 'paginas'], ['pagina', pagina], ['lingua', lingua]];
      if (de) { dims.push(['total', 'visitas'], ['origem', de], ['pais', paisDe(req.cf)], ['aparelho', aparelho(h('user-agent'))]); const cidade = cidadeDe(req.cf); if (cidade) dims.push(['cidade', cidade]); }
      poe(agora, dims, de ? 2 : 1);
    }
    agenda(env, ctx, agora);
  } catch (e) { /* a contagem nunca atrapalha a página */ }
}

/* ---- 1/1/2027: visita confirmada. O navegador avisa depois de 2 segundos com a página à vista (v1/site/medicao-1.0.3.js). Robô que só baixa a página não avisa ----
   Chega: o caminho, o nome do site de origem e a marca da campanha. Fica: só a soma por hora, nas mesmas divisões da contagem de sempre, com "c-" na frente. */
let vistos = [0, 0];
function chegada(req, url, f, p, r) { // o aviso traz o caminho, o site de origem e a marca da campanha: mesma regra de origem da contagem de sempre
  const u = new URL(url.origin); u.pathname = p; f.delete('p'); f.delete('r'); u.search = f.toString();
  const veio = { headers: { get: n => n === 'referer' ? (/^[a-z0-9.-]{1,100}$/i.test(r) ? 'https://' + r + '/' : '') : n === 'sec-fetch-site' ? '' : req.headers.get(n) } };
  const [lingua, pagina] = lugar(u, false); return { lingua, pagina, de: deOnde(veio, u) };
}
export async function contaVisto(req, url, env, ctx, agora = Date.now()) {
  try {
    if (!LIGADA || !env || !env.CONTAS || !ctx || agora < parada || quem(req)[0] !== 'gente' || /(?:^|;\s*)was_porta=[^;]/.test(req.headers.get('cookie') || '')) return;
    if (+(req.headers.get('content-length') || 0) > 2000) return;
    const min = Math.floor(agora / 60000); if (vistos[0] !== min) vistos = [min, 0]; if (++vistos[1] > MAX_VISTO_MIN) return; // o cofre tem o mesmo teto, somando o mundo todo
    const corpo = await req.text(); if (corpo.length > 1500) return;
    const f = new URLSearchParams(corpo), p = f.get('p') || '', r = f.get('r') || ''; if (p[0] !== '/') return;
    const { lingua, pagina, de } = chegada(req, url, f, p, r), dims = [['total', 'c-paginas'], ['c-pagina', pagina], ['c-lingua', lingua]];
    if (de) { dims.push(['total', 'c-visitas'], ['c-origem', de], ['c-pais', paisDe(req.cf)], ['c-aparelho', aparelho(req.headers.get('user-agent') || '')]); const cidade = cidadeDe(req.cf); if (cidade) dims.push(['c-cidade', cidade]); }
    poe(agora, dims, de ? 2 : 1, true); agenda(env, ctx, agora);
  } catch (e) { /* idem */ }
}

/* ---- 1/1/2027: tempo de permanência. Ao esconder ou fechar a página, o navegador diz por quanto tempo ela ficou à vista e em uso (v1/site/medicao-1.0.4.js, bloco TEMPO) ----
   Chega: o mesmo do aviso de cima, mais "a" (milésimos já contados) e "t" (milésimos agora). Fica só a soma por hora, em divisões próprias, com "t-" na frente:
   t-pagina = páginas medidas; t-soma = segundos por página; t-total/visitas = chegadas de fora medidas; t-faixa = quantas páginas em cada faixa de tempo (e = entrou, s = saiu dela porque a pessoa voltou).
   Nenhum número liga uma página à outra: o tempo médio por visita é o tempo somado dividido pelas chegadas de fora. */
export const FAIXAS = [5, 10, 15, 20, 30, 45, 60, 90, 120, 180, 240, 300, 420, 600, 900, 1200]; // segundos; a última faixa vai até 30 minutos
const TEMPO_MIN = 1000, TEMPO_MAX = 1800000, faixa = s => { const i = FAIXAS.findIndex(x => s < x); return i < 0 ? FAIXAS.length : i; };
let tempos = [0, 0], repetidos = [0, new Set(), new Set()];
// o mesmo aviso duas vezes (a rede repetiu o envio): o texto é igual até no milésimo. Guarda os textos de 1 a 2 minutos, só na memória, sem dizer de quem são
function repetido(corpo, min) {
  if (repetidos[0] !== min) repetidos = [min, new Set(), repetidos[0] === min - 1 ? repetidos[1] : new Set()];
  if (repetidos[1].has(corpo) || repetidos[2].has(corpo)) return true; repetidos[1].add(corpo); return false;
}
export async function contaTempo(req, url, env, ctx, agora = Date.now()) {
  try {
    if (!LIGADA || !env || !env.CONTAS || !ctx || agora < parada || quem(req)[0] !== 'gente' || /(?:^|;\s*)was_porta=[^;]/.test(req.headers.get('cookie') || '')) return;
    if (+(req.headers.get('content-length') || 0) > 2000) return;
    const min = Math.floor(agora / 60000); if (tempos[0] !== min) tempos = [min, 0]; if (++tempos[1] > MAX_TEMPO_MIN) return; // o cofre tem o mesmo teto, somando o mundo todo
    const corpo = await req.text(); if (corpo.length > 1500) return;
    const f = new URLSearchParams(corpo), p = f.get('p') || '', r = f.get('r') || '', num = k => /^\d{1,7}$/.test(f.get(k) || '') ? +f.get(k) : NaN, a = num('a'), t = num('t');
    if (p[0] !== '/' || !(t <= TEMPO_MAX && a >= 0 && t - a >= TEMPO_MIN) || repetido(corpo, min)) return;
    f.delete('a'); f.delete('t'); const { pagina, de } = chegada(req, url, f, p, r), antes = Math.round(a / 1000), seg = Math.round(t / 1000), dims = [['t-soma', pagina, seg - antes]];
    if (!a) { dims.push(['t-pagina', pagina, 1], ['t-faixa', 'e' + faixa(seg), 1]); if (de) dims.push(['t-total', 'visitas', 1]); }
    else if (faixa(antes) !== faixa(seg)) dims.push(['t-faixa', 's' + faixa(antes), 1], ['t-faixa', 'e' + faixa(seg), 1]); // a pessoa voltou à página: muda de faixa, sem contar de novo
    poeTempo(agora, dims); agenda(env, ctx, agora);
  } catch (e) { /* idem */ }
}

/* ---- rotas do painel e dos avisos ---- */
const ROTAS = new Set([PAINEL, PAINEL + '/', PAINEL + '/dados.json', PAINEL + '/sair', INSCRITO, VISTO, TEMPO]);
const ATALHO = PAINEL + '/entrar/'; // 27/12/2026: um toque só. Abre o painel já reconhecendo o link secreto, no navegador em que a pessoa está
export const ehDoPainel = url => (ROTAS.has(url.pathname) || url.pathname.startsWith(ATALHO)) && url.hostname === 'www.worldadventuresociety.org' && url.protocol === 'https:'; // sem www ou http: o porteiro leva ao endereço certo
const SEGURO = { 'cache-control': 'private, no-store', 'x-robots-tag': 'noindex, nofollow', 'x-content-type-options': 'nosniff', 'x-frame-options': 'DENY', 'referrer-policy': 'same-origin' };
const js = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...SEGURO, 'content-type': 'application/json; charset=utf-8' } });
const pagina = (html, status = 200) => { const n = crypto.randomUUID().replace(/-/g, ''); return new Response(html.replace(/<(script|style)>/g, `<$1 nonce="${n}">`), { status, headers: { ...SEGURO, 'content-type': 'text/html; charset=utf-8', 'content-security-policy': `default-src 'none'; script-src 'nonce-${n}'; style-src 'nonce-${n}'; connect-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'` } }); };
const daqui = (req, url) => { const o = req.headers.get('origin'); return o ? o === url.origin : req.headers.get('sec-fetch-site') === 'same-origin'; };
// aceita o link inteiro, só o código, com espaço, aspas ou texto em volta
const chaveDe = s => { s = String(s || '').slice(0, 500); const m = s.match(/\/porta\/(?:painel\/entrar\/)?(?!painel)([A-Za-z0-9_-]{8,100})/) || s.match(/([A-Za-z0-9_-]{20,100})/); return m ? m[1] : s.trim(); };
const COOKIE = 'was_painel';
const biscoito = (v, s) => `${COOKIE}=${v}; Path=${PAINEL}; Max-Age=${s}; HttpOnly; Secure; SameSite=Lax`;

// confere: a função do porteiro que confirma o link secreto. html: a página do painel. entrada: a página de senha.
export async function painel(req, url, env, { confere, html, entrada, ctx }) {
  const p = url.pathname.replace(/\/$/, '');
  try {
    if (p.startsWith(ATALHO)) {
      const k = p.slice(ATALHO.length), ok = req.method === 'GET' && await confere(k);
      return new Response(null, { status: 303, headers: { ...SEGURO, 'referrer-policy': 'no-referrer', location: PAINEL, ...(ok ? { 'set-cookie': `was_porta=${k}; Path=/; Max-Age=1209600; HttpOnly; Secure; SameSite=Lax` } : {}) } });
    }
    if (p === VISTO || p === TEMPO) {
      if (req.method !== 'POST') return new Response(null, { status: 405, headers: { ...SEGURO, allow: 'POST' } });
      if (!daqui(req, url)) return new Response(null, { status: 403, headers: SEGURO });
      await (p === VISTO ? contaVisto : contaTempo)(req, url, env, ctx); return new Response(null, { status: 204, headers: SEGURO }); // só lê o aviso; não espera o cofre
    }
    if (!env.CONTAS) return p === INSCRITO ? new Response(null, { status: 204 }) : js({ erro: 'contagem desligada' }, 503);
    const pede = (rota, corpo) => cofre(env).fetch('https://cofre/' + rota, { method: 'POST', body: JSON.stringify(corpo || {}) });
    if (p === INSCRITO) {
      if (req.method === 'POST' && daqui(req, url) && quem(req)[0] === 'gente') { const t = (await req.text()).slice(0, 20); await pede('inscrito', { onde: t === 'teaser' ? 'teaser' : 'portal' }); }
      return new Response(null, { status: 204, headers: SEGURO });
    }
    const c = (req.headers.get('cookie') || ''), ficha = (c.match(/(?:^|;\s*)was_painel=([A-Za-z0-9_-]{20,80})/) || [])[1] || '';
    const porta = (c.match(/(?:^|;\s*)was_porta=([^;]{1,100})/) || [])[1] || '';
    if (p === PAINEL + '/dados.json') {
      if (req.method !== 'GET') return js({ erro: 'método' }, 405);
      const r = await pede('dados', { ficha, dia: url.searchParams.get('dia') || '' });
      return js(await r.json(), r.status);
    }
    if (p === PAINEL + '/sair') { if (req.method === 'POST' && daqui(req, url)) await pede('sai', { ficha }); return new Response(null, { status: 303, headers: { ...SEGURO, location: PAINEL, 'set-cookie': biscoito('', 0) } }); }
    const estado = await (await pede('estado', { ficha })).json(), veioDoLink = !!porta && await confere(porta);
    if (req.method === 'POST') {
      if (!daqui(req, url)) return js({ erro: 'origem' }, 403);
      const f = new URLSearchParams((await req.text()).slice(0, 2000)), senha = f.get('senha') || '';
      let r;
      if (estado.temSenha) r = await pede('entra', { senha });
      else {
        if (senha !== (f.get('outra') || '')) return pagina(entrada({ criar: true, veioDoLink, aviso: 'As duas senhas estão diferentes. Escreva de novo.' }), 400);
        if (senha.length < 12) return pagina(entrada({ criar: true, veioDoLink, aviso: 'A senha precisa de pelo menos 12 letras. Uma frase curta serve bem.' }), 400);
        const livre = await (await pede('tenta')).json(); // limite de tentativas também para a chave do link
        const pode = livre.ok && (veioDoLink || await confere(chaveDe(f.get('chave'))));
        if (!pode) return pagina(entrada({ criar: true, veioDoLink, aviso: livre.ok ? 'Abra primeiro o seu link secreto neste aparelho, ou cole o link no campo abaixo.' : 'Muitas tentativas. Espere 15 minutos.' }), livre.ok ? 403 : 429);
        r = await pede('cria', { senha });
      }
      const j = await r.json();
      if (!j.ficha) return pagina(entrada({ criar: !estado.temSenha, veioDoLink, aviso: r.status === 429 ? 'Muitas tentativas. Espere 15 minutos.' : 'Senha errada. Tente de novo.' }), r.status);
      return new Response(null, { status: 303, headers: { ...SEGURO, location: PAINEL, 'set-cookie': biscoito(j.ficha, 2592000) } });
    }
    if (req.method !== 'GET') return js({ erro: 'método' }, 405);
    return pagina(estado.dentro ? html.replace('data-modo="exemplo"', 'data-modo="real"') : entrada({ criar: !estado.temSenha, veioDoLink }));
  } catch (e) { return p === INSCRITO ? new Response(null, { status: 204 }) : js({ erro: 'painel fora do ar por um momento' }, 503); }
}

const FOLHA = 'body{margin:0;min-height:100vh;display:grid;place-items:center;background:#f7f5f0;color:#1b222b;font:400 17px/1.5 Lato,"Helvetica Neue",Arial,sans-serif;padding:16px;box-sizing:border-box}main{width:100%;max-width:420px;background:#fff;border:1px solid #d9d3c6;border-top:4px solid #b90000;border-radius:8px;padding:28px 24px;box-sizing:border-box}h1{font-size:24px;line-height:1.25;margin:0 0 8px}p{margin:0 0 18px}label{display:block;font-weight:700;margin:0 0 16px}input{display:block;width:100%;box-sizing:border-box;margin-top:6px;min-height:48px;padding:8px 12px;font:inherit;border:1px solid #6b7480;border-radius:4px;background:#fff;color:inherit}input[hidden]{display:none}button{width:100%;min-height:48px;border:0;border-radius:4px;background:#b90000;color:#fff;font:700 17px Lato,Arial,sans-serif;cursor:pointer;user-select:none;-webkit-user-select:none}button:hover{background:#8f0000}:focus-visible{outline:3px solid #b90000;outline-offset:2px}.aviso{border-left:4px solid #b90000;padding:8px 12px;background:#fbeaea;color:#5c0000}@media(prefers-color-scheme:dark){body{background:#080b0f;color:#e6e6e6}main{background:#11161d;border-color:#2b333e;border-top-color:#d43a3a}input{background:#0b1017;border-color:#7b8592}.aviso{background:#2a1214;color:#ffc9c9}:focus-visible{outline-color:#ff6b6b}}';
export const entrada = ({ criar, veioDoLink, aviso }) => '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Visitas do site · WAS</title><style>' + FOLHA + '</style></head><body><main><h1>' + (criar ? 'Crie a senha do painel' : 'Visitas do site') + '</h1><p>' + (criar ? 'Só na primeira vez. Escolha uma frase que só você saiba, com 12 letras ou mais, e guarde no aparelho.' : 'Escreva a senha do painel.') + '</p>'
  + (aviso ? '<p class="aviso" role="alert">' + aviso + '</p>' : '') + '<form method="post" action="' + PAINEL + '">'
  + (criar && !veioDoLink ? '<label>O seu link secreto do site<input name="chave" type="text" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" inputmode="url" placeholder="https://www.worldadventuresociety.org/porta/…" required></label>' : '')
  + '<input type="text" name="username" value="painel-was" autocomplete="username" hidden><label>Senha<input name="senha" type="password" minlength="' + (criar ? 12 : 1) + '" maxlength="200" autocomplete="' + (criar ? 'new' : 'current') + '-password" required></label>'
  + (criar ? '<label>Repita a senha<input name="outra" type="password" minlength="12" maxlength="200" autocomplete="new-password" required></label>' : '') + '<button>' + (criar ? 'Criar e entrar' : 'Entrar') + '</button></form></main></body></html>';
