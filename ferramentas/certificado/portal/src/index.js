import { Cofre, emailOk } from './cofre.js';
import { inicio, certificado, naoHa } from './publica.js';
import { entrada, painel } from './painel.js';
import { FONTE, LOGO } from './arquivos.js';
import { LINGUAS } from './textos.js';
export { Cofre };

const OFICIAL = 'https://certificates.worldadventuresociety.org';
const bytes = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
const CAB = { 'x-robots-tag': 'noindex, nofollow, noarchive', 'referrer-policy': 'same-origin', 'x-content-type-options': 'nosniff', 'x-frame-options': 'DENY', 'strict-transport-security': 'max-age=31536000', 'cache-control': 'private, no-store' };
const CSP = "default-src 'none'; img-src 'self' blob:; font-src 'self'; style-src 'unsafe-inline'; connect-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'; script-src 'nonce-";
const pagina = (f, status = 200, mais = {}) => { const k = crypto.randomUUID(); return new Response(f(k), { status, headers: { ...CAB, 'content-type': 'text/html; charset=utf-8', 'content-security-policy': CSP + k + "'", ...mais } }); };
const js = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...CAB, 'content-type': 'application/json; charset=utf-8' } });
const vai = (l, mais = {}) => new Response(null, { status: 303, headers: { ...CAB, location: l, ...mais } });
const semAcento = s => s.normalize('NFD').replace(/[^\w\s-]/g, '').trim().replace(/\s+/g, '-');
const lingua = (req, url) => { const l = url.searchParams.get('l'); if (LINGUAS.includes(l)) return l; for (const x of (req.headers.get('accept-language') || '').toLowerCase().split(',')) { const k = x.trim().slice(0, 2); if (LINGUAS.includes(k)) return k; } return 'en'; };
// o certificado é uma imagem JPEG dentro do PDF: mostra a própria imagem, sem converter
function foto(pdf) { const b = new Uint8Array(pdf); let i = 0; while (i < b.length - 2 && !(b[i] === 0xff && b[i + 1] === 0xd8 && b[i + 2] === 0xff)) i++; let f = b.length - 2; while (f > i && !(b[f] === 0xff && b[f + 1] === 0xd9)) f--; return f > i ? b.slice(i, f + 2) : null; }
const doPdf = (a, baixar) => new Response(a.pdf, { headers: { ...CAB, 'content-type': 'application/pdf', 'content-length': String(a.pdf.byteLength), 'content-disposition': (baixar ? 'attachment' : 'inline') + `; filename="${/^\d/.test(a.n) ? 'WAS-Certificado-de-Gratidao-' : 'WAS-'}${a.n}-${semAcento(a.nome)}${a.assinado ? '-assinado' : ''}.pdf"` } });

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url), p = url.pathname, m = req.method, get = m === 'GET' || m === 'HEAD';
    if (p === '/fonte.woff2') return new Response(bytes(FONTE), { headers: { 'content-type': 'font/woff2', 'cache-control': 'public, max-age=31536000, immutable' } });
    if (p === '/logo.webp' || p === '/favicon.ico') return new Response(bytes(LOGO), { headers: { 'content-type': 'image/webp', 'cache-control': 'public, max-age=604800' } });
    if (p === '/robots.txt') return new Response('User-agent: *\nDisallow: /\n', { headers: { 'content-type': 'text/plain' } });
    const cofre = env.COFRE.get(env.COFRE.idFromName('certificados')), base = /\.workers\.dev$|^localhost$|^127\./.test(url.hostname) ? url.origin : OFICIAL;
    const ip = req.headers.get('cf-connecting-ip') || '-', daqui = req.headers.get('origin') === url.origin;
    try {
      if (p === '/' && get) return pagina(k => inicio(lingua(req, url), k));
      if (p === '/pedir' && m === 'POST') {
        if (!daqui) return js({ erro: 1 }, 403);
        const t = await req.text(); if (t.length > 3000) return js({ erro: 1 }, 413); const f = JSON.parse(t);
        if (!emailOk(String(f.email || '').trim()) || String(f.nome || '').trim().split(/\s+/).length < 2) return js({ erro: 1 }, 400);
        // resposta sempre igual e imediata: ninguém descobre por aqui quem está na lista
        if (!f.site) ctx.waitUntil(cofre.pede({ nome: f.nome, email: f.email, news: f.news === true, ip, lingua: String(f.l || '').slice(0, 2), base })); return js({ ok: 1 });
      }
      const c = p.match(/^\/c\/([a-z0-9]{18})(?:\/(pdf|original|imagem|abriu|corrigir))?$/);
      if (c) {
        const [, cod, parte] = c;
        if (!parte && get) { const v = await cofre.ve(cod); return v ? pagina(k => certificado(v, cod, k, url.searchParams.get('l'))) : pagina(k => naoHa(lingua(req, url), k), 404); }
        if ((parte === 'pdf' || parte === 'original') && get) { const a = await cofre.pega(cod, m === 'GET', parte === 'original' ? 'original' : ''); return a ? doPdf(a, true) : pagina(k => naoHa(lingua(req, url), k), 404); }
        if (parte === 'imagem' && get) { const a = await cofre.imagemDe(cod), i = a && (a.jpg || (a.pdf && foto(a.pdf))); return i ? new Response(i, { headers: { ...CAB, 'content-type': 'image/jpeg' } }) : js({ erro: 1 }, 404); }
        if (m === 'POST' && daqui && parte === 'abriu') { await cofre.abriu(cod); return js({ ok: 1 }); }
        if (m === 'POST' && daqui && parte === 'corrigir') { const t = await req.text(); if (t.length > 2000) return js({ erro: 1 }, 413); const f = JSON.parse(t), ok = await cofre.corrige({ codigo: cod, texto: f.texto, email: f.email, ip }); return js(ok ? { ok: 1 } : { erro: 1 }, ok ? 200 : 400); }
      }
      const e = p.match(/^\/entrada\/(estado|lista|conselho|enviado|avisado|pdf|assinado|imagem|mensagem)(?:\/([A-Z0-9-]{3,20}))?$/);
      if (e && m === ({ estado: 'GET', mensagem: 'GET', lista: 'POST', conselho: 'POST', enviado: 'POST', avisado: 'POST', pdf: 'PUT', assinado: 'PUT', imagem: 'PUT' })[e[1]]) {
        if (Number(req.headers.get('content-length')) > 2e6) return js({ erro: 'grande demais' }, 413);
        const k = (req.headers.get('authorization') || '').replace(/^Bearer /, ''); if (!/^[a-f0-9]{64}$/.test(k)) return js({ erro: 'chave errada' }, 401);
        const r = await cofre.entrada(k, e[1], e[2], m === 'POST' ? await req.json() : m === 'PUT' ? await req.arrayBuffer() : e[1] === 'mensagem' ? base : null); return js(r, r.erro ? r.st || 400 : 200);
      }
      if (p === '/painel' || p.startsWith('/painel/')) return await doPainel(req, env, cofre, url, p, m, daqui, base);
      return pagina(k => naoHa(lingua(req, url), k), 404);
    } catch (e) { console.error(e?.name || 'erro'); return m === 'POST' || m === 'PUT' ? js({ erro: /^\/(painel|entrada)/.test(p) ? String(e?.message || e).slice(0, 200) : 1 }, 400) : pagina(k => naoHa(lingua(req, url), k), 500); }
  }
};

async function doPainel(req, env, cofre, url, p, m, daqui, base) {
  const nome = url.protocol === 'https:' ? '__Host-was_certificados' : 'was_certificados';
  const ficha = ((req.headers.get('cookie') || '').match(new RegExp('(?:^|;\\s*)' + nome + '=([a-z0-9]{40})')) || [])[1];
  const biscoito = (v, s) => `${nome}=${v}; Path=/; Max-Age=${s}; HttpOnly; SameSite=Strict${url.protocol === 'https:' ? '; Secure' : ''}`;
  if (m !== 'GET' && !daqui) return js({ erro: 'pedido de fora da página' }, 403);
  if (p === '/painel/entrar' && m === 'POST') { const f = new URLSearchParams((await req.text()).slice(0, 1000)), r = await cofre.entra(f.get('senha') || ''); return r.ficha ? vai('/painel', { 'set-cookie': biscoito(r.ficha, 2592000) }) : pagina(k => entrada(r.erro, k), 401); }
  if (!await cofre.vale(ficha)) return p === '/painel' && m === 'GET' ? pagina(k => entrada(env.SENHA_PAINEL ? '' : 'semSenha', k)) : js({ erro: 'entre de novo no painel' }, 401);
  if (p === '/painel' && m === 'GET') return pagina(k => painel(k));
  if (p === '/painel/sair' && m === 'POST') { await cofre.sai(ficha); return vai('/painel', { 'set-cookie': biscoito('', 0) }); }
  if (p === '/painel/dados' && m === 'GET') return js(await cofre.estado(base));
  let x;
  if ((x = p.match(/^\/painel\/(pdf|assinado)\/([A-Z0-9-]{3,20})$/))) {
    if (m === 'GET') { const a = await cofre.arquivo(x[2], x[1]); return a ? doPdf(a, false) : js({ erro: 'sem PDF' }, 404); }
    if (m === 'PUT') { if (Number(req.headers.get('content-length')) > 2e6) return js({ erro: 'PDF grande demais (limite: 1,9 MB)' }, 413); const r = await cofre.guardaPdf(x[2], await req.arrayBuffer(), x[1] === 'assinado'); return js(r, r.erro ? 400 : 200); }
  }
  // prévia do certificado no painel: não conta como visita da pessoa
  if ((x = p.match(/^\/painel\/imagem\/([A-Z0-9-]{3,20})$/)) && m === 'GET') { const g = await cofre.imagem(x[1]), a = g || await cofre.arquivo(x[1]), i = g || (a && foto(a.pdf)); return i ? new Response(i, { headers: { ...CAB, 'content-type': 'image/jpeg' } }) : js({ erro: 'sem PDF' }, 404); }
  if (p === '/painel/faz' && m === 'POST') {
    const f = await req.json();
    if (f.a === 'importa') return js(await cofre.importa(f.l));
    if (f.a === 'muda') { await cofre.muda(f.n, f.k, f.v); return js({ ok: 1 }); }
    if (f.a === 'email') return js(await cofre.manda(f.n, f.tipo === 'corrigido' ? 'corrigido' : 'link', base));
    if (f.a === 'resolve') return js(await cofre.resolve(f.id, f.como, f.n, base));
    if (f.a === 'ajusta') { await cofre.ajusta(f.k, f.v); return js({ ok: 1 }); }
    if (f.a === 'esquece') { await cofre.esquece(f.n); return js({ ok: 1 }); }
    if (f.a === 'historia') return js(await cofre.historiaDe(f.n));
  }
  return js({ erro: 'não existe' }, 404);
}
