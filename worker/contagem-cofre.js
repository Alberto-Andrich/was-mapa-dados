/* WAS · Cofre da contagem: um Durable Object com SQLite, dentro do próprio Worker. Guarda só somas por hora e a senha do painel embaralhada (PBKDF2).
   Não tem endereço na internet: só o Worker fala com ele. Guia: ferramentas/painel-visitas-2026-12-26/LEIA.md */
const GERACAO = 1; // esqueceu a senha? Somar 1 e subir: o painel volta a pedir para criar uma, só a quem tem o link secreto. Os números ficam.
const BRT = 3, SESSAO = 30 * 86400000, JANELA = 900000, MAX_TENTA = 20, MAX_INSCRITO_MIN = 60;
const LIMITE = { pagina: 3000, origem: 300, robo: 60, pais: 260, cidade: 400, aparelho: 5, lingua: 5, total: 20 }; // nomes diferentes por hora; o resto vira "outras"
const RANKING = 50, GUARDA_RANKING = 60000; // 28/12/2026: ranking de páginas. 7 dias, 30 dias e desde o início são refeitos no máximo uma vez por minuto
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const sha = async t => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)));
const aleatorio = n => btoa(String.fromCharCode(...crypto.getRandomValues(new Uint8Array(n)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=/g, '');
async function mistura(senha, sal) {
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(senha.normalize('NFC')), 'PBKDF2', false, ['deriveBits']);
  return hex(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: new TextEncoder().encode(sal), iterations: 100000 }, k, 256));
}
const igual = (a, b) => { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; };
const j = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json' } });
const diaDe = hora => new Date((hora - BRT) * 3600000).toISOString().slice(0, 10); // dia de Brasília

// 28/12/2026: junta [página, aberturas] num ranking. A página de espera e os endereços fora do padrão saem à parte, para não esconder as páginas de verdade
function ranking(pares) {
  let espera = 0, fora = 0, total = 0; const l = [];
  for (const [k, n] of pares) { if (k === 'teaser') { espera += n; continue; } total += n; if (k === 'outras') fora += n; else l.push({ k, n }); }
  l.sort((a, b) => b.n - a.n || (a.k < b.k ? -1 : 1));
  return { itens: l.slice(0, RANKING), quantos: l.length, total, espera, fora }; // total: sem a página de espera
}

export class ContagemWAS {
  constructor(state) {
    this.sql = state.storage.sql; this.guardado = null; this.inscritos = [0, 0]; this.podou = 0; this.bases = {}; this.longos = null;
    this.sql.exec('CREATE TABLE IF NOT EXISTS horas(hora INTEGER, dim TEXT, chave TEXT, n INTEGER NOT NULL, PRIMARY KEY(hora, dim, chave)) WITHOUT ROWID');
    this.sql.exec('CREATE TABLE IF NOT EXISTS minutos(t INTEGER PRIMARY KEY, paginas INTEGER NOT NULL, visitas INTEGER NOT NULL)');
    this.sql.exec('CREATE TABLE IF NOT EXISTS cfg(k TEXT PRIMARY KEY, v TEXT)');
    this.sql.exec('CREATE TABLE IF NOT EXISTS sessoes(h TEXT PRIMARY KEY, ate INTEGER)');
  }
  um(q, ...a) { return [...this.sql.exec(q, ...a)][0]; }
  cfg(k) { const r = this.um('SELECT v FROM cfg WHERE k=?', k); return r ? r.v : null; }
  grava(k, v) { this.sql.exec('INSERT INTO cfg(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v', k, String(v)); }
  mais(hora, dim, chave, n) {
    if (!this.um('SELECT 1 AS x FROM horas WHERE hora=? AND dim=? AND chave=?', hora, dim, chave) && this.um('SELECT COUNT(*) AS c FROM horas WHERE hora=? AND dim=?', hora, dim).c >= LIMITE[dim]) chave = 'outras';
    this.sql.exec('INSERT INTO horas(hora,dim,chave,n) VALUES(?,?,?,?) ON CONFLICT(hora,dim,chave) DO UPDATE SET n=n+excluded.n', hora, dim, chave, n);
  }
  tenta(agora) { // no máximo 20 tentativas de senha a cada 15 minutos, somando todo mundo
    const v = JSON.parse(this.cfg('tentativas') || '[]').filter(t => agora - t < JANELA); if (v.length >= MAX_TENTA) return false;
    v.push(agora); this.grava('tentativas', JSON.stringify(v)); return true;
  }
  async abre(agora) { const f = aleatorio(32); this.sql.exec('DELETE FROM sessoes WHERE ate<?', agora); this.sql.exec('INSERT INTO sessoes(h,ate) VALUES(?,?)', await sha(f), agora + SESSAO); return f; }
  async dentro(ficha, agora) { return !!ficha && !!this.senha() && !!this.um('SELECT 1 AS x FROM sessoes WHERE h=? AND ate>?', await sha(ficha), agora); }
  senha() { const s = JSON.parse(this.cfg('senha') || 'null'); return s && s.g === GERACAO ? s : null; }

  async fetch(req) {
    const rota = new URL(req.url).pathname.slice(1), agora = Date.now(); let c = {};
    try { c = await req.json(); } catch (e) {}
    if (rota === 'soma') return this.soma(c, agora);
    if (rota === 'inscrito') {
      const m = Math.floor(agora / 60000); if (this.inscritos[0] !== m) this.inscritos = [m, 0];
      if (++this.inscritos[1] <= MAX_INSCRITO_MIN) { this.desde(agora); this.mais(Math.floor(agora / 3600000), 'total', c.onde === 'teaser' ? 'inscrito-teaser' : 'inscrito-portal', 1); this.guardado = null; }
      return j({ ok: true });
    }
    if (rota === 'estado') return j({ temSenha: !!this.senha(), dentro: await this.dentro(c.ficha, agora) });
    if (rota === 'tenta') return j({ ok: this.tenta(agora) });
    if (rota === 'cria') {
      if (typeof c.senha !== 'string' || c.senha.length < 12) return j({ erro: 'curta' }, 400);
      const sal = aleatorio(16), m = await mistura(c.senha, sal); if (this.senha()) return j({ erro: 'já existe' }, 409); // conferida depois da mistura: duas pessoas ao mesmo tempo, só a primeira vale
      this.sql.exec('DELETE FROM sessoes'); this.grava('senha', JSON.stringify({ g: GERACAO, sal, m })); return j({ ficha: await this.abre(agora) });
    }
    if (rota === 'entra') {
      const s = this.senha(); if (!s) return j({ erro: 'sem senha' }, 409); if (!this.tenta(agora)) return j({ erro: 'espere' }, 429);
      if (!igual(await mistura(String(c.senha || ''), s.sal), s.m)) return j({ erro: 'errada' }, 401);
      this.grava('tentativas', '[]'); return j({ ficha: await this.abre(agora) });
    }
    if (rota === 'sai') { if (c.ficha) this.sql.exec('DELETE FROM sessoes WHERE h=?', await sha(c.ficha)); return j({ ok: true }); }
    if (rota === 'dados') { if (!(await this.dentro(c.ficha, agora))) return j({ erro: 'entre de novo' }, 401); return j(this.dados(c.dia, agora)); }
    return j({ erro: 'rota' }, 404);
  }
  desde(agora) { if (!this.temDesde) { if (!this.cfg('desde')) this.grava('desde', agora); this.temDesde = true; } }
  soma(c, agora) {
    const h0 = Math.floor(agora / 3600000); this.desde(agora);
    for (const [hora, dim, chave, n] of (c.h || []).slice(0, 500)) { const t = +hora, q = +n; if (Math.abs(t - h0) > 1 || !Object.hasOwn(LIMITE, dim) || !(q > 0)) continue; this.mais(t, dim, String(chave).slice(0, 120), Math.floor(q)); }
    for (const [t, p, v] of (c.m || []).slice(0, 10)) this.sql.exec('INSERT INTO minutos(t,paginas,visitas) VALUES(?,?,?) ON CONFLICT(t) DO UPDATE SET paginas=paginas+excluded.paginas, visitas=visitas+excluded.visitas', +t, +p, +v);
    if (+c.perdidas > 0) this.mais(h0, 'total', 'perdida', Math.floor(+c.perdidas));
    if (agora - this.podou > 3600000) { this.podou = agora; this.sql.exec('DELETE FROM minutos WHERE t<?', Math.floor(agora / 60000) - 2880); }
    return j({ ok: true });
  }
  // soma por página da hora `ini` até agora. soma() só aceita a hora atual e as vizinhas: as mais antigas não mudam mais, então ficam somadas na memória e só as últimas são lidas de novo
  paginas(nome, ini, agora) {
    const corte = Math.floor(agora / 3600000) - 1, junta = (m, a, z) => { for (const r of this.sql.exec("SELECT chave, SUM(n) AS n FROM horas WHERE dim='pagina' AND hora>=? AND hora<? GROUP BY chave", a, z)) m.set(r.chave, (m.get(r.chave) || 0) + r.n); return m; };
    let b = this.bases[nome]; if (!b || b.ini !== ini || b.ate > corte) b = this.bases[nome] = { ini, ate: ini, m: new Map() };
    if (corte > b.ate) { junta(b.m, b.ate, corte); b.ate = corte; }
    return junta(new Map(b.m), b.ate, 9e9);
  }
  rankings(hoje, h1, agora) { // h1: a meia-noite de hoje em Brasília
    const g = this.longos; if (g && g.hoje === hoje && agora - g.agora >= 0 && agora - g.agora < GUARDA_RANKING) return g;
    const r = (nome, ini) => ranking(this.paginas(nome, ini, agora));
    return this.longos = { agora, hoje, d7: r('d7', h1 - 24 * 6), d30: r('d30', h1 - 24 * 29), tudo: r('tudo', 0) };
  }
  dados(dia, agora) {
    const hoje = diaDe(Math.floor(agora / 3600000)); if (!/^\d{4}-\d\d-\d\d$/.test(dia || '') || isNaN(Date.parse(dia))) dia = hoje;
    if (this.guardado && this.guardado.dia === dia && agora - this.guardado.agora < 5000) return this.guardado; // várias abas abertas leem a mesma conta
    const ini = Date.parse(dia + 'T00:00:00Z') / 3600000 + BRT, fim = ini + 24;
    const totais = (a, b) => Object.fromEntries([...this.sql.exec("SELECT chave, SUM(n) AS n FROM horas WHERE dim='total' AND hora>=? AND hora<? GROUP BY chave", a, b)].map(r => [r.chave, r.n]));
    const horas = Array.from({ length: 24 }, () => ({ visitas: 0, paginas: 0, robos: 0 }));
    for (const r of this.sql.exec("SELECT hora, chave, n FROM horas WHERE dim='total' AND hora>=? AND hora<?", ini, fim)) { const o = horas[r.hora - ini]; if (r.chave === 'visitas' || r.chave === 'paginas') o[r.chave] = r.n; else if (r.chave === 'robo' || r.chave === 'suspeito') o.robos += r.n; }
    const topo = (d, n) => { const l = [...this.sql.exec('SELECT chave AS k, SUM(n) AS n FROM horas WHERE dim=? AND hora>=? AND hora<? GROUP BY chave ORDER BY 2 DESC, 1', d, ini, fim)]; return { itens: l.slice(0, n), resto: l.slice(n).reduce((s, x) => s + x.n, 0), quantos: l.length }; };
    const t0 = Math.floor(agora / 60000), min = new Map([...this.sql.exec('SELECT t, paginas, visitas FROM minutos WHERE t>?', t0 - 60)].map(r => [r.t, r]));
    const minutos = Array.from({ length: 60 }, (_, i) => { const t = t0 - 59 + i, r = min.get(t); return { t: t * 60000, paginas: r ? r.paginas : 0, visitas: r ? r.visitas : 0 }; });
    const h1 = Date.parse(hoje + 'T00:00:00Z') / 3600000 + BRT, dias = new Map(Array.from({ length: 14 }, (_, i) => [diaDe(h1 - 24 * (13 - i)), { visitas: 0, paginas: 0, inscritos: 0 }]));
    for (const r of this.sql.exec("SELECT hora, chave, n FROM horas WHERE dim='total' AND hora>=?", h1 - 24 * 13)) { const o = dias.get(diaDe(r.hora)); if (!o) continue; if (r.chave === 'visitas' || r.chave === 'paginas') o[r.chave] += r.n; else if (r.chave.startsWith('inscrito')) o.inscritos += r.n; }
    const doDia = this.sql.exec("SELECT chave, SUM(n) AS n FROM horas WHERE dim='pagina' AND hora>=? AND hora<? GROUP BY chave", ini, fim), longos = this.rankings(hoje, h1, agora);
    return this.guardado = { v: 1, agora, dia, hoje, desde: +this.cfg('desde') || null, total: totais(ini, fim), vespera: totais(ini - 24, ini), tudo: totais(0, 9e9), horas, minutos,
      dias: [...dias].map(([d, o]) => ({ dia: d, ...o })), topos: { pagina: topo('pagina', 12), pais: topo('pais', 10), cidade: topo('cidade', 12), lingua: topo('lingua', 4), origem: topo('origem', 10), aparelho: topo('aparelho', 3), robo: topo('robo', 8) },
      ranking: { dia: ranking([...doDia].map(r => [r.chave, r.n])), d7: longos.d7, d30: longos.d30, tudo: longos.tudo } };
  }
}
