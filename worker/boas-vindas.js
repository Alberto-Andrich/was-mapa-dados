/* WAS · Boas-vindas da newsletter (1/1/2027). A inscrição do site chega pelo aviso (webhook) assinado do Webflow; o Worker põe a pessoa nas listas da Brevo e manda UM e-mail de boas-vindas.
   DESLIGADO enquanto faltar qualquer um destes: segredo BREVO_API_KEY, segredo WEBFLOW_GANCHO_SEGREDO, os números das listas aqui embaixo. Nenhuma chave entra neste arquivo: o repositório é público.
   Regras: (1) só vale aviso com a assinatura do Webflow, que já conferiu o reCAPTCHA; (2) um só e-mail de boas-vindas por endereço, para sempre; (3) quem cancelou antes NÃO volta sozinho: fica marcado em
   NOVO_PEDIDO para uma pessoa da WAS decidir; (4) Brevo fora do ar: a fila guarda e tenta de novo por 7 dias, e a inscrição continua no Webflow; (5) nada de nome ou e-mail nos registros.
   Desligar: apagar o segredo BREVO_API_KEY no painel da Cloudflare (Deploy). A fila espera. */
import EMAILS from './boas-vindas-html.js';
const LISTAS = { geral: 3, PT: 13, EN: 12, ES: 11, FR: 10 }; // números das listas na Brevo. Zero = ainda não existe = desligado
const SITE = '5c8fb586e1e6032286bcf1ef', FORMULARIO = 'Cadastrar Mailing', ORIGEM = 'Newsletter do portal';
const CASA = 'https://www.worldadventuresociety.org', API = 'https://api.brevo.com/v3', REMETENTE = { name: 'WAS Newsletter', email: 'news@worldadventuresociety.org' }, RESPOSTA = { name: 'World Adventure Society', email: 'contact@worldadventuresociety.org' };
const MINUTO = 60000, DIA = 86400000, VALIDADE = 2700000; // aviso de até 45 min: o Webflow tenta mais 3 vezes, de 10 em 10 min. Repetir um aviso velho não faz nada, porque cada endereço só recebe uma vez
const MAX_MIN = 10, MAX_DIA = 100, MAX_BASE = 3, MAX_PEDIDOS = 3, MAX_FILA = 2000, LOTE = 10, GUARDA = 7, GUARDA_SAIR = 30; // por minuto; por 24 h (sobram 200 dos 300 da Brevo); variações ana+1@, ana+2@ por 24 h; pedidos do mesmo endereço por 24 h; dias na fila
const ESPERAS = [1, 4, 30, 120, 360]; // minutos entre as tentativas; a última se repete
export const GANCHO = '/v1/newsletter/gancho', SAIR = '/v1/newsletter/sair';
export const ehBoasVindas = url => url.pathname === GANCHO || url.pathname === SAIR;

const LINGUAS = ['PT', 'EN', 'ES', 'FR'], cod = new TextEncoder();
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
async function hmac(chave, texto) { const k = await crypto.subtle.importKey('raw', cod.encode(chave), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']); return hex(await crypto.subtle.sign('HMAC', k, cod.encode(texto))); }
const diaDe = iso => new Date(iso).toLocaleDateString('sv-SE', { timeZone: 'America/Sao_Paulo' }); // AAAA-MM-DD no dia de Brasília: às 21h18 de 1/1 em Brasília já é 2/1 em UTC
const igual = (a, b) => { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; };
const j = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' } });
const segredo = (env, k) => String(env[k] || '').trim();
const ligado = env => !!(env.BOASVINDAS && segredo(env, 'BREVO_API_KEY') && segredo(env, 'WEBFLOW_GANCHO_SEGREDO') && Object.values(LISTAS).every(n => n > 0));
const cofre = (env, rota, c) => env.BOASVINDAS.get(env.BOASVINDAS.idFromName('newsletter')).fetch('https://cofre/' + rota, { method: 'POST', body: JSON.stringify(c) });

/* ---- limpeza do que veio do formulário ---- */
export function emailCerto(x) {
  const e = String(x == null ? '' : x).trim().toLowerCase();
  if (e.length > 200 || !/^[a-z0-9!#$%&'*+/=?^_`{|}~-]+(\.[a-z0-9!#$%&'*+/=?^_`{|}~-]+)*@([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{0,61}[a-z0-9]$/.test(e)) return '';
  return e.indexOf('@') > 64 ? '' : e;
}
// nome só com letras, espaço, hífen, apóstrofo e ponto de abreviação. Qualquer outra coisa (endereço, número, código) é jogada fora: ninguém usa o nosso e-mail para mandar recado a terceiros
export const nomeCerto = x => { const n = String(x == null ? '' : x).normalize('NFC').replace(/\s+/g, ' ').trim(); return n.length <= 40 && /^\p{L}[\p{L}\p{M}'’-]*\.?( \p{L}[\p{L}\p{M}'’-]*\.?){0,4}$/u.test(n) ? n : ''; };
const base = e => { const [u, d] = e.split('@'), g = d === 'gmail.com' || d === 'googlemail.com', s = u.split('+')[0]; return (g ? s.replace(/\./g, '') : s) + '@' + (g ? 'gmail.com' : d); };
const versaoCerta = v => /^NEWSLETTER-\d{4}-\d\d(-(PT|EN|ES|FR))?$/.test(v);
export function linguaCerta(idioma, versao) { const i = String(idioma || '').trim().toUpperCase(); return LINGUAS.includes(i) ? i : (String(versao || '').match(/-(PT|EN|ES|FR)$/) || [])[1] || 'EN'; } // sem idioma: a língua da página em que a pessoa aceitou; sem nada: inglês, como no resto do site

/* ---- rotas ---- */
export async function boasVindas(req, url, env) {
  if (url.pathname === SAIR) return sair(req, url, env);
  if (req.method !== 'POST') return j({ erro: 'só POST' }, 405);
  if (!ligado(env)) return j({ erro: 'desligado' }, 503);
  if (+(req.headers.get('content-length') || 0) > 30000) return j({ erro: 'grande' }, 413);
  const corpo = await req.text(); if (corpo.length > 30000) return j({ erro: 'grande' }, 413);
  const t = req.headers.get('x-webflow-timestamp') || '', a = (req.headers.get('x-webflow-signature') || '').toLowerCase(), idade = Date.now() - Number(t);
  if (!/^\d{13}$/.test(t) || !/^[0-9a-f]{64}$/.test(a) || idade > VALIDADE || idade < -300000) return j({ erro: 'assinatura' }, 401);
  const chave = segredo(env, 'WEBFLOW_GANCHO_SEGREDO'); let c = null; try { c = JSON.parse(corpo); } catch (e) {}
  if (!igual(await hmac(chave, t + ':' + corpo), a) && !(c && igual(await hmac(chave, t + ':' + JSON.stringify(c)), a))) return j({ erro: 'assinatura' }, 401); // a documentação assina o JSON refeito; aceita as duas formas
  const p = c && c.payload, d = p && p.data;
  if (!d || typeof d !== 'object' || c.triggerType !== 'form_submission' || p.siteId !== SITE || p.name !== FORMULARIO || d.Origem !== ORIGEM) return j({ ok: true, ignorado: 'outro formulário' });
  const versao = String(d['Versão do texto'] || '').trim(); if (String(d['Autorização']) !== 'true' || !versaoCerta(versao)) return j({ ok: true, ignorado: 'sem aceite' });
  const email = emailCerto(d['E-mail']); if (!email) return j({ ok: true, ignorado: 'e-mail' });
  const q = Date.parse(p.submittedAt), quando = new Date(q > 0 && Math.abs(Date.now() - q) < DIA ? q : Date.now()).toISOString();
  const r = await cofre(env, 'entra', { email, base: base(email), nome: nomeCerto(d.Nome), sobre: nomeCerto(d.Sobrenome), lingua: linguaCerta(d.Idioma, versao), versao, quando });
  return r.ok ? j(await r.json()) : j({ erro: 'fila' }, 503); // 503: o Webflow tenta de novo
}

/* ---- cancelar: o link do e-mail abre uma página com um botão. Só o botão cancela, porque antivírus e caixas de e-mail abrem os links sozinhos ---- */
const S = {
  PT: ['pt-BR', '', 'Cancelar a newsletter da WAS', 'Quer parar de receber a newsletter da World Adventure Society neste endereço?', 'Cancelar a inscrição', 'Inscrição cancelada', 'Você não vai mais receber a nossa newsletter. Obrigado pela companhia até aqui.', 'Este link não funcionou', 'O link está incompleto ou é antigo. Escreva para contact@worldadventuresociety.org e nós cancelamos para você.', 'Ir ao portal'],
  EN: ['en', '/en', 'Unsubscribe from the WAS newsletter', 'Would you like to stop receiving the World Adventure Society newsletter at this address?', 'Unsubscribe', 'You are unsubscribed', 'You will no longer receive our newsletter. Thank you for travelling with us this far.', 'This link did not work', 'The link is incomplete or out of date. Write to contact@worldadventuresociety.org and we will unsubscribe you.', 'Go to the website'],
  ES: ['es', '/es', 'Cancelar el boletín de la WAS', '¿Quieres dejar de recibir el boletín de la World Adventure Society en esta dirección?', 'Cancelar la suscripción', 'Suscripción cancelada', 'Ya no recibirás nuestro boletín. Gracias por acompañarnos hasta aquí.', 'Este enlace no funcionó', 'El enlace está incompleto o es antiguo. Escribe a contact@worldadventuresociety.org y lo cancelamos por ti.', 'Ir al portal'],
  FR: ['fr', '/fr', 'Se désinscrire de la newsletter de la WAS', 'Voulez-vous ne plus recevoir la newsletter de la World Adventure Society à cette adresse\u00a0?', 'Me désinscrire', 'Désinscription enregistrée', 'Vous ne recevrez plus notre newsletter. Merci de nous avoir accompagnés jusqu’ici.', 'Ce lien n’a pas fonctionné', 'Le lien est incomplet ou trop ancien. Écrivez à contact@worldadventuresociety.org et nous vous désinscrirons.', 'Aller sur le portail']
};
function tela(l, titulo, texto, botao, status = 200) {
  const s = S[l], n = crypto.randomUUID().replace(/-/g, '');
  const h = `<!doctype html><html lang="${s[0]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark"><title>${titulo} · WAS</title><style nonce="${n}">:root{color-scheme:light dark}*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;padding:16px;background:#f0efec;color:#333;font:17px/1.55 Arial,Helvetica,sans-serif}main{width:100%;max-width:560px;padding:32px;background:#fff;border-top:5px solid #b90000}small{font-size:15px;font-weight:700}h1{margin:18px 0 12px;font-size:27px;line-height:1.25;color:#1a1d21}p{margin:0 0 24px;overflow-wrap:break-word}form{margin:0 0 20px}button{min-height:48px;padding:13px 28px;border:0;border-radius:4px;background:#b90000;color:#fff;font:700 17px/1.3 Arial,Helvetica,sans-serif;cursor:pointer}a{color:#a80000}:focus-visible{outline:3px solid #0b57a4;outline-offset:3px}@media(max-width:520px){main{padding:24px 20px}}@media(prefers-color-scheme:dark){body{background:#0b0e12;color:#dfe3e8}main{background:#161b22}h1{color:#fff}a{color:#ff9d94}:focus-visible{outline-color:#8fc1ff}}</style></head><body><main><small>World Adventure Society</small><h1>${titulo}</h1><p>${texto}</p>${botao ? `<form method="post"><button type="submit">${botao}</button></form>` : ''}<a href="${CASA}${s[1]}">${s[9]}</a></main></body></html>`;
  return new Response(h, { status, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'private, no-store', 'x-robots-tag': 'noindex, nofollow', 'referrer-policy': 'no-referrer', 'x-content-type-options': 'nosniff', 'x-frame-options': 'DENY', 'content-security-policy': `default-src 'none'; style-src 'nonce-${n}'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'` } });
}
async function sair(req, url, env) {
  const c = url.searchParams.get('c') || '', m = c.match(/^(\d{1,15})-(PT|EN|ES|FR)-[0-9a-f]{40}$/), l = m ? m[2] : 'EN', s = S[l];
  if (!['GET', 'HEAD', 'POST'].includes(req.method)) return j({ erro: 'método' }, 405);
  const ruim = () => tela(l, s[7], s[8], '', 400); if (!m || !env.BOASVINDAS) return ruim();
  const r = await cofre(env, req.method === 'POST' ? 'sai' : 'confere', { c }); if (r.status === 400) return ruim(); if (!r.ok) return tela(l, s[7], s[8], '', 503);
  return req.method === 'POST' ? tela(l, s[5], s[6], '') : tela(l, s[2], s[3], s[4]);
}

/* ---- o cofre: fila, limites e quem já recebeu. Só o Worker fala com ele. O endereço fica escrito só enquanto está na fila; depois resta um código embaralhado, que não volta a ser e-mail ---- */
class Falha extends Error { constructor(status, codigo) { super('brevo ' + status); this.status = status; this.codigo = codigo; } }
export class BoasVindasWAS {
  constructor(state, env) {
    this.env = env; this.st = state.storage; this.sql = state.storage.sql;
    this.sql.exec('CREATE TABLE IF NOT EXISTS cfg(k TEXT PRIMARY KEY, v TEXT)');
    this.sql.exec('CREATE TABLE IF NOT EXISTS pessoas(h TEXT PRIMARY KEY, b TEXT, recebeu INTEGER NOT NULL DEFAULT 0, t INTEGER NOT NULL, desde INTEGER NOT NULL, n INTEGER NOT NULL) WITHOUT ROWID');
    this.sql.exec('CREATE INDEX IF NOT EXISTS por_base ON pessoas(b, t)');
    this.sql.exec('CREATE TABLE IF NOT EXISTS fila(id INTEGER PRIMARY KEY AUTOINCREMENT, h TEXT, tipo TEXT NOT NULL, dados TEXT NOT NULL, passo INTEGER NOT NULL DEFAULT 1, tentou INTEGER NOT NULL DEFAULT 0, quando INTEGER NOT NULL, desde INTEGER NOT NULL)');
    this.sql.exec('CREATE TABLE IF NOT EXISTS envios(t INTEGER NOT NULL)');
  }
  um(q, ...a) { return [...this.sql.exec(q, ...a)][0]; }
  sal() { let r = this.um("SELECT v FROM cfg WHERE k='sal'"); if (!r) { r = { v: hex(crypto.getRandomValues(new Uint8Array(32))) }; this.sql.exec("INSERT INTO cfg(k,v) VALUES('sal',?)", r.v); } return r.v; } // nasce aqui e nunca sai daqui
  async link(id, l) { return `${CASA}${SAIR}?c=${id}-${l}-${(await hmac(this.sal(), 'sair:' + id + '-' + l)).slice(0, 40)}`; }
  async doLink(c) { const m = String(c || '').match(/^(\d{1,15})-(PT|EN|ES|FR)-([0-9a-f]{40})$/); return m && igual((await hmac(this.sal(), 'sair:' + m[1] + '-' + m[2])).slice(0, 40), m[3]) ? +m[1] : 0; }
  async acorda(t) { const a = await this.st.getAlarm(); if (a === null || a > t) await this.st.setAlarm(t); }

  async fetch(req) {
    const rota = new URL(req.url).pathname.slice(1), c = await req.json(), agora = Date.now();
    if (rota === 'entra') return this.entra(c, agora);
    const id = await this.doLink(c.c); if (!id) return j({ erro: 'link' }, 400);
    if (rota === 'confere') return j({ ok: true });
    if (rota === 'sai') { // tenta já; se a Brevo não responder, a fila insiste por 30 dias
      try { await this.cancela(id); } catch (e) { if (!this.um("SELECT 1 AS x FROM fila WHERE tipo='sair' AND dados=?", String(id))) this.sql.exec("INSERT INTO fila(tipo,dados,quando,desde) VALUES('sair',?,?,?)", String(id), agora + MINUTO, agora); await this.acorda(agora + MINUTO); }
      return j({ ok: true });
    }
    return j({ erro: 'rota' }, 404);
  }
  async entra(c, agora) {
    const h = await hmac(this.sal(), 'e:' + c.email), b = await hmac(this.sal(), 'b:' + c.base), dados = JSON.stringify({ email: c.email, nome: c.nome, sobre: c.sobre, lingua: c.lingua, versao: c.versao, quando: c.quando });
    // daqui até o INSERT não há espera: dois avisos ao mesmo tempo não passam juntos
    const na = this.um("SELECT id, passo FROM fila WHERE h=?", h); if (na) { if (na.passo === 1) this.sql.exec('UPDATE fila SET dados=? WHERE id=?', dados, na.id); return j({ ok: true, repetido: true }); } // ainda na fila: vale a última língua escolhida
    const p = this.um('SELECT recebeu, t, desde, n FROM pessoas WHERE h=?', h), novo = !p || agora - p.desde > DIA;
    if (!novo && p.n >= MAX_PEDIDOS) return j({ ok: true, repetido: true });
    if (!p && this.um('SELECT COUNT(*) AS n FROM pessoas WHERE b=? AND t>?', b, agora - DIA).n >= MAX_BASE) return j({ ok: true, ignorado: 'variações demais' });
    if (this.um('SELECT COUNT(*) AS n FROM fila').n >= MAX_FILA) return j({ erro: 'fila cheia' }, 503);
    this.sql.exec('INSERT INTO pessoas(h,b,t,desde,n) VALUES(?,?,?,?,1) ON CONFLICT(h) DO UPDATE SET desde=?, n=?', h, b, agora, agora, novo ? agora : p.desde, novo ? 1 : p.n + 1);
    this.sql.exec("INSERT INTO fila(h,tipo,dados,quando,desde) VALUES(?,'pessoa',?,?,?)", h, dados, agora, agora);
    await this.acorda(agora); return j({ ok: true });
  }

  async alarm() {
    if (!segredo(this.env, 'BREVO_API_KEY')) { await this.st.setAlarm(Date.now() + 60 * MINUTO); return; } // desligado com gente na fila: espera
    for (const x of [...this.sql.exec('SELECT * FROM fila WHERE quando<=? ORDER BY quando, id LIMIT ?', Date.now(), LOTE)]) {
      try {
        const depois = x.tipo === 'sair' ? await this.cancela(+x.dados) : await this.atende(x);
        if (depois) this.sql.exec('UPDATE fila SET quando=? WHERE id=?', depois, x.id); else this.sql.exec('DELETE FROM fila WHERE id=?', x.id);
      } catch (e) {
        const s = e instanceof Falha ? e.status : 0, velho = Date.now() - x.desde > (x.tipo === 'sair' ? GUARDA_SAIR : GUARDA) * DIA;
        console.log('boas-vindas: falhou', x.tipo, 'resposta', s, e instanceof Falha ? e.codigo : e.name, 'tentativa', x.tentou + 1); // sem nome nem e-mail
        if (velho || (s === 400 && x.tentou >= 2)) this.sql.exec('DELETE FROM fila WHERE id=?', x.id); // desiste e apaga os dados; a inscrição continua no Webflow
        else this.sql.exec('UPDATE fila SET tentou=tentou+1, quando=? WHERE id=?', Date.now() + ESPERAS[Math.min(x.tentou, ESPERAS.length - 1)] * MINUTO, x.id);
      }
    }
    this.sql.exec('DELETE FROM envios WHERE t<?', Date.now() - DIA);
    const r = this.um('SELECT MIN(quando) AS q FROM fila'); if (r && r.q !== null) await this.st.setAlarm(Math.max(r.q, Date.now() + MINUTO / 12)); // no máximo um lote a cada 5 segundos
  }

  async brevo(metodo, caminho, corpo) {
    const r = await fetch(API + caminho, { method: metodo, headers: { 'api-key': segredo(this.env, 'BREVO_API_KEY'), accept: 'application/json', ...(corpo ? { 'content-type': 'application/json' } : {}) }, body: corpo ? JSON.stringify(corpo) : undefined, signal: AbortSignal.timeout(10000) });
    const t = await r.text(); let o = {}; try { o = JSON.parse(t); } catch (e) {}
    if (!r.ok) throw new Falha(r.status, String(o.code || '').replace(/[^A-Za-z_ ]/g, '').slice(0, 40)); return o;
  }
  async cancela(id) { try { await this.brevo('PUT', `/contacts/${id}?identifierType=contact_id`, { emailBlacklisted: true }); } catch (e) { if (e.status !== 404) throw e; } } // 404: o contato já foi apagado

  // devolve a hora de tentar de novo, ou nada quando acabou
  async atende(x) {
    const d = JSON.parse(x.dados), dia = diaDe(d.quando), alvo = '/contacts/' + encodeURIComponent(d.email) + '?identifierType=email_id';
    const campos = { LINGUA: d.lingua, ORIGEM: 'Newsletter do site', DATA_AUTORIZACAO: dia, TEXTO_AUTORIZACAO: d.versao };
    let ja = null; try { ja = await this.brevo('GET', alvo); } catch (e) { if (e.status !== 404) throw e; }
    if (ja && ja.emailBlacklisted) { // cancelou, reclamou ou o endereço voltou: não entra em lista nem recebe. Só fica o pedido, para uma pessoa decidir
      await this.brevo('PUT', `/contacts/${+ja.id}?identifierType=contact_id`, { attributes: { NOVO_PEDIDO: dia } }); return;
    }
    let id = ja && +ja.id;
    if (x.passo === 1) {
      const listas = [LISTAS.geral, LISTAS[d.lingua]];
      if (!ja) id = +(await this.brevo('POST', '/contacts', { email: d.email, listIds: listas, updateEnabled: false, attributes: { ...campos, ...(d.nome && { FIRSTNAME: d.nome }), ...(d.sobre && { LASTNAME: d.sobre }) } })).id;
      else {
        const a = ja.attributes || {}, outras = LINGUAS.filter(l => l !== d.lingua && (ja.listIds || []).includes(LISTAS[l])).map(l => LISTAS[l]); // trocou de língua: sai da anterior. Quem está em várias (a equipe) fica em todas
        await this.brevo('PUT', `/contacts/${id}?identifierType=contact_id`, { listIds: listas, ...(outras.length === 1 && { unlinkListIds: outras }), attributes: { ...campos, ...(d.nome && !a.FIRSTNAME && { FIRSTNAME: d.nome }), ...(d.sobre && !a.LASTNAME && { LASTNAME: d.sobre }) } }); // nome que já existe não é trocado por um formulário
      }
      this.sql.exec('UPDATE fila SET passo=2 WHERE id=?', x.id);
    }
    if (this.um('SELECT recebeu FROM pessoas WHERE h=?', x.h).recebeu) return;
    if (!(id > 0)) throw new Falha(0, 'sem id');
    const agora = Date.now(), conta = ms => this.um('SELECT COUNT(*) AS n, MIN(t) AS t FROM envios WHERE t>?', agora - ms);
    const m = conta(MINUTO), h = conta(DIA); if (h.n >= MAX_DIA) return h.t + DIA + 1000; if (m.n >= MAX_MIN) return m.t + MINUTO + 50;
    const E = EMAILS[d.lingua], link = await this.link(id, d.lingua), ola = d.nome ? E.ola.replace('%', () => d.nome) : E.oi, pronto = t => t.replace('{{ saudacao }}', () => ola).replace('{{ sair }}', () => link);
    const u = x.h; // mesma chave em toda repetição: se a resposta se perdeu no caminho, a Brevo não manda duas vezes
    try {
      await this.brevo('POST', '/smtp/email', { sender: REMETENTE, replyTo: RESPOSTA, to: [{ email: d.email }], subject: E.assunto, htmlContent: pronto(E.html), textContent: pronto(E.txt), tags: ['boas-vindas', 'boas-vindas-' + d.lingua.toLowerCase()],
        headers: { IdempotencyKey: `${u.slice(0, 8)}-${u.slice(8, 12)}-4${u.slice(13, 16)}-a${u.slice(17, 20)}-${u.slice(20, 32)}` } });
    } catch (e) { if (e.codigo !== 'duplicate_request' && e.codigo !== 'Request already processed') throw e; }
    this.sql.exec('INSERT INTO envios(t) VALUES(?)', agora); this.sql.exec('UPDATE pessoas SET recebeu=1 WHERE h=?', x.h);
  }
}
