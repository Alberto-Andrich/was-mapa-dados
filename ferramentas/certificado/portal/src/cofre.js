// O cofre: um Durable Object com banco próprio. Guarda nomes, PDFs, pedidos e o histórico. Nada disto passa pelo repositório.
import { DurableObject } from 'cloudflare:workers';
import { CARTAS, CARTA_CONSELHO, ZAP, PORTAL } from './textos.js';

const ABERTURA = Date.UTC(2026, 11, 31, 23, 59);
const LETRAS = 'abcdefghjkmnpqrstuvwxyz23456789';
const codigo = (t = 18) => [...crypto.getRandomValues(new Uint8Array(t * 2))].filter(b => b < 248).slice(0, t).map(b => LETRAS[b % 31]).join('').padEnd(t, 'w');
export const limpa = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
const dia = t => new Intl.DateTimeFormat('sv-SE', { timeZone: 'America/Sao_Paulo' }).format(new Date(t));
const corta = (s, n) => String(s ?? '').replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, '').trim().slice(0, n);
export const emailOk = e => /^[^\s@<>"',;:]+@[^\s@<>"',;:]+\.[a-z]{2,}$/i.test(e) && e.length <= 160;
const sha = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].map(b => b.toString(16).padStart(2, '0')).join('');
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const LIGA = new Set(['de', 'da', 'do', 'dos', 'das', 'e', 'von', 'van', 'del', 'la', 'jr', 'junior', 'filho', 'neto']);

// quem é: nome igual; ou todas as palavras de um nome dentro do outro, com o primeiro nome igual; e só se der UMA pessoa
export function acha(lista, escrito) {
  const q = limpa(escrito); if (!q) return null;
  const iguais = lista.filter(p => limpa(p.nome) === q); if (iguais.length === 1) return iguais[0].n;
  const pal = s => limpa(s).split(' ').filter(w => w.length > 1 && !LIGA.has(w)), a = pal(q); if (a.length < 2) return null;
  const c = lista.filter(p => { const b = pal(p.nome); if (b.length < 2 || a[0] !== b[0]) return false; const A = new Set(a), B = new Set(b); return a.every(w => B.has(w)) || b.every(w => A.has(w)); });
  return c.length === 1 ? c[0].n : null;
}

// Entrada automática: aqui fica só a impressão digital (SHA-256) da chave, que é aleatória, de 256 bits; a chave nunca entra no repositório
const ENTRADA = '665b02dc6c54319c4576941cb6b7c3137dd85148c6e3fba16c9d99c02e5954f9';

export class Cofre extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env); this.sql = ctx.storage.sql; this.freio = new Map(); this.erros = [];
    this.sql.exec(`CREATE TABLE IF NOT EXISTS pessoa(n TEXT PRIMARY KEY, nome TEXT, lingua TEXT, apelido TEXT, mem INT DEFAULT 0, lista INT DEFAULT 2, porque TEXT, codigo TEXT UNIQUE, email TEXT, fone TEXT, news TEXT, avisado INT, canal TEXT, abriu INT, baixou INT, vezes INT DEFAULT 0, mandado INT, nota TEXT, pdf INT, corrigido INT);
      CREATE TABLE IF NOT EXISTS arquivo(n TEXT PRIMARY KEY, pdf BLOB);
      CREATE TABLE IF NOT EXISTS pedido(id INTEGER PRIMARY KEY AUTOINCREMENT, t INT, tipo TEXT, n TEXT, nome TEXT, email TEXT, texto TEXT, estado TEXT, motivo TEXT, lingua TEXT, news INT DEFAULT 0, fim INT);
      CREATE TABLE IF NOT EXISTS historia(id INTEGER PRIMARY KEY AUTOINCREMENT, t INT, n TEXT, o TEXT, d TEXT);
      CREATE TABLE IF NOT EXISTS sessao(h TEXT PRIMARY KEY, fim INT);
      CREATE TABLE IF NOT EXISTS ajuste(k TEXT PRIMARY KEY, v TEXT);
      CREATE TABLE IF NOT EXISTS correio(d TEXT PRIMARY KEY, q INT);`);
    if (!this.um("SELECT 1 x FROM pragma_table_info('pessoa') WHERE name='trava'")) this.sql.exec('ALTER TABLE pessoa ADD COLUMN trava INT DEFAULT 0'); // 27/12/2026: envio bloqueado, pessoa por pessoa
    // 28/12/2026: conselhos. g = sigla do conselho ('' = Gratidão); o PDF assinado e a imagem de prévia ficam em tabelas próprias
    if (!this.um("SELECT 1 x FROM pragma_table_info('pessoa') WHERE name='g'")) this.sql.exec("ALTER TABLE pessoa ADD COLUMN g TEXT DEFAULT ''; ALTER TABLE pessoa ADD COLUMN assinado INT;");
    if (!this.um("SELECT 1 x FROM pragma_table_info('pessoa') WHERE name='enviado'")) this.sql.exec('ALTER TABLE pessoa ADD COLUMN enviado INT'); // conselhos: o Alberto mandou o certificado por e-mail, da caixa dele; guarda o dia da anotação
    this.sql.exec('CREATE TABLE IF NOT EXISTS assinado(n TEXT PRIMARY KEY, pdf BLOB); CREATE TABLE IF NOT EXISTS imagem(n TEXT PRIMARY KEY, jpg BLOB); CREATE TABLE IF NOT EXISTS conselho(g TEXT PRIMARY KEY, nomes TEXT);');
  }
  um(q, ...a) { return this.sql.exec(q, ...a).toArray()[0] || null; }
  conta(n, o, d = '') { this.sql.exec('INSERT INTO historia(t,n,o,d) VALUES(?,?,?,?)', Date.now(), n, o, d); }
  ajuste(k, p) { const r = this.um('SELECT v FROM ajuste WHERE k=?', k); return r ? r.v : p; }
  limite() { return Number(this.ajuste('limite', '290')); }
  hoje() { return this.um('SELECT q FROM correio WHERE d=?', dia(Date.now()))?.q || 0; }
  // freio simples, só na memória: nada de endereço de visitante guardado
  passa(k, max, ms) { const t = Date.now(), v = (this.freio.get(k) || []).filter(x => t - x < ms); if (v.length >= max) return false; v.push(t); this.freio.set(k, v); if (this.freio.size > 5000) this.freio.clear(); return true; }

  // ---------- entrada do painel ----------
  async entra(senha) {
    const t = Date.now(); this.erros = this.erros.filter(x => t - x < 9e5);
    if (this.erros.length >= 8) return { erro: 'espera' };
    const certa = this.env.SENHA_PAINEL; if (!certa) return { erro: 'semSenha' };
    if (await sha('p' + senha) !== await sha('p' + certa)) { this.erros.push(t); return { erro: 'senha' }; }
    const f = codigo(40); this.sql.exec('DELETE FROM sessao WHERE fim<?', t); this.sql.exec('INSERT INTO sessao VALUES(?,?)', await sha(f + certa), t + 2592e6); return { ficha: f };
  }
  async vale(f) { if (!f || !this.env.SENHA_PAINEL) return false; const r = this.um('SELECT fim FROM sessao WHERE h=?', await sha(f + this.env.SENHA_PAINEL)); return !!r && r.fim > Date.now(); }
  async sai(f) { this.sql.exec('DELETE FROM sessao WHERE h=?', await sha(f + this.env.SENHA_PAINEL)); }

  // ---------- entrada automática (só funciona com o interruptor do painel ligado) ----------
  // põe e troca nome e PDF; não vê e-mail nem telefone, não envia nada, não apaga nada
  async entrada(k, oque, n, x) {
    if (this.ajuste('entrada', '') !== '1') return { erro: 'entrada automática desligada no painel', st: 403 };
    if (await sha(String(k || '')) !== ENTRADA) return { erro: 'chave errada', st: 401 };
    if (oque === 'lista') return this.importa((Array.isArray(x) ? x : []).map(({ n, nome, lingua, apelido, mem, lista, porque }) => ({ n, nome, lingua, apelido, mem, lista, porque })));
    if (oque === 'pdf' || oque === 'assinado') return this.guardaPdf(n, x, oque === 'assinado');
    if (oque === 'imagem') return this.guardaImagem(n, x); if (oque === 'conselho') return this.criaConselho(x);
    if (oque === 'enviado') { let q = 0; for (const i of Array.isArray(x) ? x.slice(0, 500) : []) if (this.um("SELECT 1 x FROM pessoa WHERE n=? AND g<>'' AND enviado IS NULL", String(i))) { this.muda(String(i), 'enviado', true); q++; } return { marcados: q }; }
    if (oque === 'avisado') { let q = 0; for (const i of Array.isArray(x) ? x.slice(0, 500) : []) if (this.um("SELECT 1 x FROM pessoa WHERE n=? AND g='' AND avisado IS NULL", String(i))) { this.muda(String(i), 'avisado', 'mensagem'); q++; } return { marcados: q }; }
    if (oque === 'mensagem') return this.mensagem(n, x); // 28/12/2026: o Alberto pede no chat a mensagem de uma pessoa
    return { pessoas: this.sql.exec('SELECT n,nome,lingua,lista,g,pdf IS NOT NULL pdf,assinado IS NOT NULL assinado,enviado IS NOT NULL enviado,mem,trava,avisado IS NOT NULL avisado,abriu IS NOT NULL abriu,baixou IS NOT NULL baixou FROM pessoa ORDER BY n').toArray(), correcoes: this.sql.exec("SELECT id,n,nome,texto,t FROM pedido WHERE tipo='nome' AND estado='aberto' ORDER BY id").toArray() };
  }

  mensagem(n, base) {
    const p = this.um('SELECT nome,apelido,lingua,codigo,mem,trava,pdf,g FROM pessoa WHERE n=?', n); if (!p) return { erro: 'número fora da lista', st: 404 };
    if (p.trava) return { erro: 'envio bloqueado para esta pessoa' }; if (!p.pdf) return { erro: 'falta o PDF' };
    const link = base + '/c/' + p.codigo; return { nome: p.nome, mem: p.mem, link, texto: (this.ajuste('zap-' + (p.g ? 'c-' : '') + p.lingua, '') || ZAP[(p.g ? 'c-' : '') + p.lingua]).replaceAll('[conselho]', this.nomeConselho(p.g, p.lingua)).replaceAll('[nome]', p.apelido || p.nome.split(' ')[0]).replaceAll('[link]', link).replaceAll('[portal]', PORTAL[p.lingua][Date.now() >= ABERTURA ? 1 : 0]) };
  }

  // ---------- conselhos ----------
  nomeConselho(g, l) { const c = g && this.um('SELECT nomes FROM conselho WHERE g=?', g); if (!c) return ''; const x = JSON.parse(c.nomes); return x[l] || x.en || x.pt; }
  criaConselho(x) {
    const g = String(x?.g || ''), o = {}; if (!/^[A-Z]{2,4}$/.test(g)) return { erro: 'sigla do conselho errada' }; for (const l of ['pt', 'en', 'es', 'fr']) o[l] = corta(x[l], 80);
    if (!o.pt || !o.en || !o.es) return { erro: 'falta o nome do conselho em pt, en ou es' };
    this.sql.exec('INSERT INTO conselho VALUES(?,?) ON CONFLICT(g) DO UPDATE SET nomes=excluded.nomes', g, JSON.stringify(o)); return { ok: true };
  }
  guardaImagem(n, b) {
    if (!this.um('SELECT 1 x FROM pessoa WHERE n=?', n)) return { erro: 'o número ' + n + ' não está na lista' }; const c = new Uint8Array(b, 0, 2); if (c[0] !== 0xff || c[1] !== 0xd8) return { erro: 'não é JPEG' };
    if (b.byteLength > 1e6) return { erro: 'imagem grande demais' }; this.sql.exec('INSERT INTO imagem VALUES(?,?) ON CONFLICT(n) DO UPDATE SET jpg=excluded.jpg', n, b); return { ok: true };
  }
  imagem(n) { return this.um('SELECT jpg FROM imagem WHERE n=?', n)?.jpg || null; }
  // a assinatura só vale para a versão atual: se o original mudou depois, falta assinar de novo
  valeAssinado(p) { return !!p.assinado && !(p.corrigido > p.assinado); }

  // ---------- página pública ----------
  async pede({ nome, email, news, ip, lingua, base }) {
    nome = corta(nome, 90); email = corta(email, 160).toLowerCase();
    if (!nome || !emailOk(email)) return;
    if (!this.passa('i' + ip, 12, 36e5) || !this.passa('e' + email, 4, 864e5) || !this.passa('todos', 400, 36e5)) return;
    const t = Date.now(), n = acha(this.sql.exec("SELECT n,nome FROM pessoa WHERE g=''").toArray(), nome), p = n && this.um('SELECT * FROM pessoa WHERE n=?', n);
    let motivo = '';
    if (!p) motivo = 'nome não achado'; else if (p.mem) motivo = 'In Memoriam'; else if (p.trava) motivo = 'envio bloqueado para esta pessoa'; else if (p.email && p.email !== email) motivo = 'outro e-mail já cadastrado'; else if (!p.pdf) motivo = 'falta o PDF';
    const id = this.um('INSERT INTO pedido(t,tipo,n,nome,email,estado,motivo,lingua,news) VALUES(?,?,?,?,?,?,?,?,?) RETURNING id', t, 'busca', n, nome, email, motivo ? 'conferir' : 'enviando', motivo, lingua, news ? 1 : 0).id;
    if (motivo) return;
    this.conta(n, 'pediu pelo site', email); await this.entrega(id, n, email, news, base);
  }
  async entrega(id, n, email, news, base) {
    const antes = this.um('SELECT email FROM pessoa WHERE n=?', n)?.email ?? null;
    this.sql.exec('UPDATE pessoa SET email=?, news=CASE WHEN ? THEN ? ELSE news END WHERE n=?', email, news ? 1 : 0, dia(Date.now()), n);
    const r = await this.manda(n, 'link', base);
    if (!r.ok) this.sql.exec('UPDATE pessoa SET email=? WHERE n=? AND email=?', antes, n, email); // não entregou: o endereço não fica preso à pessoa
    this.sql.exec('UPDATE pedido SET n=?,estado=?,motivo=?,fim=? WHERE id=?', n, r.ok ? 'entregue' : 'conferir', r.ok ? '' : r.erro, r.ok ? Date.now() : null, id); return r;
  }
  ve(c) { const p = this.um('SELECT n,nome,lingua,mem,pdf,g,assinado,corrigido FROM pessoa WHERE codigo=?', c); if (p) { p.vale = this.valeAssinado(p); p.conselho = p.g ? JSON.parse(this.um('SELECT nomes FROM conselho WHERE g=?', p.g)?.nomes || '{}') : null; } return p; }
  abriu(c) { const p = this.um('SELECT n,abriu FROM pessoa WHERE codigo=?', c); if (p && !p.abriu) { this.sql.exec('UPDATE pessoa SET abriu=? WHERE n=?', Date.now(), p.n); this.conta(p.n, 'abriu o link'); } }
  imagemDe(c) { const p = this.um('SELECT n FROM pessoa WHERE codigo=?', c); return p && { jpg: this.imagem(p.n), pdf: this.arquivo(p.n)?.pdf }; }
  pega(c, conta, qual = '') {
    const p = this.um('SELECT n,nome,pdf,assinado,corrigido FROM pessoa WHERE codigo=?', c); if (!p || !p.pdf) return null;
    if (conta && this.passa('b' + p.n, 1, 6e4)) { const t = Date.now(); this.sql.exec('UPDATE pessoa SET baixou=?, vezes=vezes+1, abriu=COALESCE(abriu,?) WHERE n=?', t, t, p.n); this.conta(p.n, 'baixou'); }
    return this.arquivo(p.n, !qual && this.valeAssinado(p) ? 'assinado' : '');
  }
  arquivo(n, qual) { const s = qual === 'assinado', p = this.um('SELECT nome FROM pessoa WHERE n=?', n), a = this.um(s ? 'SELECT pdf FROM assinado WHERE n=?' : 'SELECT pdf FROM arquivo WHERE n=?', n); return p && a ? { nome: p.nome, n, pdf: a.pdf, assinado: s } : null; }
  corrige({ codigo: c, texto, email, ip }) {
    const p = this.um('SELECT n,nome,email FROM pessoa WHERE codigo=?', c); texto = corta(texto, 200); email = corta(email, 160).toLowerCase();
    if (!p || !texto || (email && !emailOk(email)) || !this.passa('c' + p.n, 5, 864e5) || !this.passa('i' + ip, 12, 36e5)) return false;
    this.sql.exec('INSERT INTO pedido(t,tipo,n,nome,email,texto,estado) VALUES(?,?,?,?,?,?,?)', Date.now(), 'nome', p.n, p.nome, email || p.email || '', texto, 'aberto');
    if (email && !p.email) this.sql.exec('UPDATE pessoa SET email=? WHERE n=?', email, p.n);
    this.conta(p.n, 'pediu correção', texto); return true;
  }

  // ---------- correio (Brevo) ----------
  async manda(n, tipo, base) {
    const p = this.um('SELECT * FROM pessoa WHERE n=?', n);
    if (p?.trava) return { erro: 'o envio para esta pessoa está bloqueado' };
    if (!p?.email) return { erro: 'sem e-mail' }; if (p.mem) return { erro: 'In Memoriam: entregue à família pessoalmente' }; if (!p.pdf) return { erro: 'falta o PDF' };
    if (!this.env.BREVO_API_KEY) return { erro: 'falta a chave da Brevo na Cloudflare' };
    if (this.hoje() >= this.limite()) return { erro: 'limite de e-mails de hoje', cheio: true };
    const d = dia(Date.now()); this.sql.exec('INSERT INTO correio VALUES(?,1) ON CONFLICT(d) DO UPDATE SET q=q+1', d); // reserva a vaga antes de esperar a rede
    const cj = this.nomeConselho(p.g, p.lingua), c = (tipo === 'link' && p.g ? CARTA_CONSELHO : CARTAS[tipo])[p.lingua].map(s => s.replaceAll('[conselho]', cj)), nome = p.apelido || p.nome.split(' ')[0], link = base + '/c/' + p.codigo, tr = s => s.replace('[nome]', nome);
    const html = `<!doctype html><html><body style="margin:0;background:#eef1f6;font-family:Arial,Helvetica,sans-serif;color:#0a1122"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:24px 12px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;background:#ffffff"><tr><td style="background:#0a1122;color:#ffffff;padding:22px 28px;font-size:18px;font-weight:bold;border-bottom:5px solid #aa0c0c">World Adventure Society</td></tr><tr><td style="padding:28px;font-size:16px;line-height:1.55"><p style="margin:0 0 14px;font-size:20px;font-weight:bold">${esc(tr(c[1]))}</p><p style="margin:0 0 24px">${esc(c[2])}</p><p style="margin:0 0 24px"><a href="${link}" style="display:inline-block;background:#aa0c0c;color:#ffffff;text-decoration:none;font-weight:bold;padding:14px 22px;border-radius:6px">${esc(c[3])}</a></p><p style="margin:0 0 10px">${esc(c[4])}</p><p style="margin:0;font-size:14px;word-break:break-all"><a href="${link}" style="color:#aa0c0c">${link}</a></p></td></tr><tr><td style="padding:18px 28px;font-size:13px;line-height:1.5;color:#525c6e;border-top:1px solid #cfd5df">${esc(c[5])}</td></tr></table></td></tr></table></body></html>`;
    let erro = '';
    try {
      const r = await fetch((this.env.BREVO_URL || 'https://api.brevo.com') + '/v3/smtp/email', { method: 'POST', signal: AbortSignal.timeout(15000), headers: { 'api-key': this.env.BREVO_API_KEY, 'content-type': 'application/json', accept: 'application/json' },
        body: JSON.stringify({ sender: { name: 'World Adventure Society', email: this.ajuste('remetente', 'news@worldadventuresociety.org') }, to: [{ email: p.email, name: p.nome }], subject: c[0], htmlContent: html, textContent: `${tr(c[1])}\n\n${c[2]}\n\n${link}\n\n${c[4]}\n\n${c[5]}`, tags: ['certificado'] }) });
      if (!r.ok) erro = 'a Brevo recusou (' + r.status + ')';
    } catch (e) { erro = 'a Brevo não respondeu'; }
    if (erro) { this.sql.exec('UPDATE correio SET q=q-1 WHERE d=?', d); this.conta(n, 'e-mail falhou', erro); return { erro }; }
    const t = Date.now(); this.sql.exec('UPDATE pessoa SET mandado=?, avisado=COALESCE(avisado,?), canal=COALESCE(canal,?) WHERE n=?', t, t, 'e-mail', n); this.conta(n, tipo === 'link' ? 'e-mail enviado' : 'e-mail da correção enviado', p.email); return { ok: true };
  }

  // ---------- painel ----------
  estado(base) {
    const aberto = Date.now() >= ABERTURA ? 1 : 0;
    return { agora: Date.now(), base, conselhos: this.sql.exec('SELECT g,nomes FROM conselho ORDER BY rowid').toArray().map(c => ({ g: c.g, ...JSON.parse(c.nomes) })), hoje: this.hoje(), limite: this.limite(), entrada: this.ajuste('entrada', '') === '1', brevo: !!this.env.BREVO_API_KEY, remetente: this.ajuste('remetente', 'news@worldadventuresociety.org'),
      zap: Object.fromEntries(Object.keys(ZAP).map(k => [k, this.ajuste('zap-' + k, '') || ZAP[k]])), portal: Object.fromEntries(Object.entries(PORTAL).map(([k, v]) => [k, v[aberto]])),
      pessoas: this.sql.exec('SELECT * FROM pessoa ORDER BY n').toArray(), pedidos: this.sql.exec('SELECT * FROM pedido ORDER BY id DESC LIMIT 2000').toArray(), historia: this.sql.exec('SELECT * FROM historia ORDER BY id DESC LIMIT 300').toArray() };
  }
  historiaDe(n) { return this.sql.exec('SELECT t,o,d FROM historia WHERE n=? ORDER BY id DESC LIMIT 100', n).toArray(); }
  // importar não apaga nada: atualiza nome, língua e apelido; lista, telefone, e-mail e registros de quem já está ficam como estão
  importa(l) {
    if (!Array.isArray(l) || !l.length || l.length > 5000) throw new Error('arquivo vazio ou errado');
    const v = l.map(p => ({ n: String(p.n || '').trim(), nome: corta(p.nome, 120), lingua: ['pt', 'en', 'es'].includes(p.lingua) ? p.lingua : 'pt', apelido: corta(p.apelido, 60), mem: p.mem ? 1 : 0, lista: p.lista === 1 ? 1 : 2, porque: corta(p.porque, 200), avisado: Number(p.avisado) || null, email: emailOk(String(p.email || '')) ? String(p.email).toLowerCase() : null }));
    for (const p of v) p.g = (p.n.match(/^([A-Z]{2,4})-\d{4}-\d{3,5}$/) || [])[1] || '';
    const ruim = v.find(p => !(p.g ? this.nomeConselho(p.g, 'pt') : /^\d{3,5}$/.test(p.n)) || Number(p.n.split('-').pop()) === 13 || !p.nome); if (ruim) throw new Error('linha com número ou nome errado: ' + (ruim.n || '?'));
    if (new Set(v.map(p => p.n)).size !== v.length) throw new Error('há número repetido no arquivo');
    let novos = 0, mudou = 0;
    this.ctx.storage.transactionSync(() => { for (const p of v) {
      const a = this.um('SELECT nome,lingua,apelido,mem FROM pessoa WHERE n=?', p.n);
      if (!a) { this.sql.exec('INSERT INTO pessoa(g,n,nome,lingua,apelido,mem,lista,porque,codigo,avisado,canal,email) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)', p.g, p.n, p.nome, p.lingua, p.apelido, p.mem, p.lista, p.porque, codigo(), p.avisado, p.avisado ? 'WhatsApp' : null, p.email); novos++; }
      // o que o Alberto mudou no painel vale mais: apelido vazio no arquivo não apaga o dele; língua só muda se o arquivo trouxer outra que não o padrão
      if (a) { p.apelido = p.apelido || a.apelido; if (p.lingua === 'pt' && a.lingua !== 'pt') p.lingua = a.lingua; }
      if (a && (a.nome !== p.nome || a.lingua !== p.lingua || a.apelido !== p.apelido || a.mem !== p.mem)) { this.sql.exec('UPDATE pessoa SET nome=?,lingua=?,apelido=?,mem=? WHERE n=?', p.nome, p.lingua, p.apelido, p.mem, p.n); if (a.nome !== p.nome) this.conta(p.n, 'nome mudou', a.nome + ' → ' + p.nome); mudou++; }
    } }); return { novos, mudou };
  }
  guardaPdf(n, b, ass = false) {
    const tab = ass ? 'assinado' : 'arquivo';
    const p = this.um('SELECT n,pdf FROM pessoa WHERE n=?', n); if (!p) return { erro: 'o número ' + n + ' não está na lista' };
    if (new TextDecoder().decode(new Uint8Array(b, 0, 5)) !== '%PDF-') return { erro: 'não é um PDF' }; if (b.byteLength > 19e5) return { erro: 'PDF grande demais (limite: 1,9 MB)' };
    if (ass && !p.pdf) return { erro: 'mande antes o original do ' + n };
    if (ass && !new TextDecoder('latin1').decode(b).includes('/ByteRange')) return { erro: 'este PDF não tem assinatura digital' };
    const antes = this.um('SELECT pdf FROM ' + tab + ' WHERE n=?', n)?.pdf;
    if (antes && antes.byteLength === b.byteLength) { const x = new Uint8Array(antes), y = new Uint8Array(b); let i = 0; while (i < x.length && x[i] === y[i]) i++; if (i === x.length) return { ok: true, igual: true }; }
    const t = Date.now(); this.sql.exec('INSERT INTO ' + tab + ' VALUES(?,?) ON CONFLICT(n) DO UPDATE SET pdf=excluded.pdf', n, b); if (ass) { this.sql.exec('UPDATE pessoa SET assinado=? WHERE n=?', t, n); this.conta(n, antes ? 'PDF assinado trocado' : 'PDF assinado guardado'); return { ok: true, trocou: !!antes }; }
    if (antes) this.sql.exec('DELETE FROM imagem WHERE n=?', n); // a prévia era da versão antiga
    this.sql.exec('UPDATE pessoa SET pdf=?, corrigido=CASE WHEN ? THEN ? ELSE corrigido END WHERE n=?', t, antes ? 1 : 0, t, n);
    this.conta(n, antes ? 'PDF trocado' : 'PDF guardado'); return { ok: true, trocou: !!antes };
  }
  muda(n, k, v) {
    const p = this.um('SELECT n FROM pessoa WHERE n=?', n); if (!p) throw new Error('pessoa não achada');
    const t = Date.now();
    if (k === 'email') { v = corta(v, 160).toLowerCase(); if (v && !emailOk(v)) throw new Error('e-mail incompleto'); this.sql.exec('UPDATE pessoa SET email=? WHERE n=?', v || null, n); }
    else if (k === 'fone') this.sql.exec('UPDATE pessoa SET fone=? WHERE n=?', corta(v, 30) || null, n);
    else if (k === 'apelido') this.sql.exec('UPDATE pessoa SET apelido=? WHERE n=?', corta(v, 60), n);
    else if (k === 'nota') this.sql.exec('UPDATE pessoa SET nota=? WHERE n=?', corta(v, 400) || null, n);
    else if (k === 'lingua' && ['pt', 'en', 'es'].includes(v)) this.sql.exec('UPDATE pessoa SET lingua=? WHERE n=?', v, n);
    else if (k === 'lista' && [1, 2].includes(Number(v))) { this.sql.exec('UPDATE pessoa SET lista=? WHERE n=?', Number(v), n); this.conta(n, 'foi para a lista ' + v); }
    else if (k === 'trava') { this.sql.exec('UPDATE pessoa SET trava=? WHERE n=?', v ? 1 : 0, n); this.conta(n, v ? 'envio bloqueado' : 'envio liberado'); }
    else if (k === 'enviado') { this.sql.exec('UPDATE pessoa SET enviado=? WHERE n=?', v ? t : null, n); this.conta(n, v ? 'anotado: certificado enviado por e-mail' : 'marca de e-mail enviado tirada'); }
    else if (k === 'avisado') { this.sql.exec('UPDATE pessoa SET avisado=?,canal=? WHERE n=?', v ? t : null, v ? v === 'mensagem' ? 'mensagem' : 'WhatsApp' : null, n); this.conta(n, v ? v === 'mensagem' ? 'avisado por mensagem copiada' : 'avisado por WhatsApp' : 'marca de aviso tirada'); }
    else throw new Error('campo desconhecido');
  }
  async resolve(id, como, n, base) {
    const p = this.um('SELECT * FROM pedido WHERE id=?', id); if (!p) throw new Error('pedido não achado');
    if (como === 'entregar') { const q = this.um('SELECT mem,trava FROM pessoa WHERE n=?', n); if (!q) throw new Error('escolha a pessoa'); if (q.mem) throw new Error('In Memoriam: entregue à família pessoalmente'); if (q.trava) throw new Error('o envio para esta pessoa está bloqueado'); return this.entrega(id, n, p.email, p.news, base); }
    if (como === 'feito') this.sql.exec("UPDATE pedido SET estado='resolvido',fim=? WHERE id=?", Date.now(), id);
    else if (como === 'reabrir') this.sql.exec("UPDATE pedido SET estado=?,fim=NULL WHERE id=?", p.tipo === 'nome' ? 'aberto' : 'conferir', id);
    else if (como === 'recusar') this.sql.exec("UPDATE pedido SET estado='recusado',fim=? WHERE id=?", Date.now(), id);
    else throw new Error('ação desconhecida'); return { ok: true };
  }
  ajusta(k, v) {
    if (/^zap-((c-)?(pt|en|es)|geral)$/.test(k)) v = String(v || '').slice(0, 4000);
    else if (k === 'limite') { v = String(Math.max(0, Math.min(100000, Math.round(Number(v)) || 0))); }
    else if (k === 'entrada') v = v ? '1' : '';
    else if (k === 'remetente') { v = corta(v, 160).toLowerCase(); if (!/^[^\s@]+@worldadventuresociety\.org$/.test(v)) throw new Error('use um endereço @worldadventuresociety.org'); }
    else throw new Error('ajuste desconhecido');
    this.sql.exec('INSERT INTO ajuste VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v', k, v);
  }
  // atende um pedido de apagar dados: tira contato e pedidos; o certificado fica
  esquece(n) { this.sql.exec('UPDATE pessoa SET email=NULL,fone=NULL,news=NULL WHERE n=?', n); this.sql.exec('DELETE FROM pedido WHERE n=?', n); this.sql.exec("UPDATE historia SET d='' WHERE n=? AND o IN ('pediu pelo site','e-mail enviado','e-mail da correção enviado')", n); this.conta(n, 'dados de contato apagados'); }
}
