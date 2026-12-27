// Gera v1/series/listas-home-1.json: os 9 primeiros de Tribunal, Sobreviventes e Mistérios, nas 4 línguas, para a home não pedir as 3 páginas de entrada ao Webflow.
// Não lê o Webflow. Fontes, todas deste repositório: (1) v1/busca/indice.json diz o que está publicado; (2) as filas do CMS gravadas de verdade (commits "CMS gravar (gravar): ...") dizem título, frase, selo, foto e data;
// (3) v1/series/cards tem as histórias de sobrevivência que moram em /mishaps e entram na conta de /survivors.
// Uso: node gera_listas.mjs [--saida arquivo] [--confere https://www.worldadventuresociety.org]   Precisa do histórico do git (no Actions: fetch-depth 0). Guia: LEIA.md ao lado.
// Qualquer coisa estranha: sai com erro SEM gravar, e a lista que está no ar continua valendo.
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const opt = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const R = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..'), P = f => path.join(R, f), le = f => JSON.parse(fs.readFileSync(P(f), 'utf8'));
const PUBLICA = 'v1/series/listas-home-1.json', SAIDA = path.resolve(R, opt('--saida', PUBLICA)), CONFERE = (opt('--confere', '') || '').replace(/\/$/, '');
const LG = ['pt', 'en', 'es', 'fr'], LOC = { '64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr' };
const W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/', TOPO = 9;
const SER = {
  tribunal: { col: '6b2d948b7ca861adf8e627fd', pasta: '/court-of-history', selo: 'balanca', frase: 'frase-do-card', et: { empate: /^(empate|a tie|tie|égalité)/i, pende: /^(pende|tips|se inclina|penche)/i, todos: /^(quase todos|almost all|casi todos|presque tous)/i, criterio: /^(depende|depends|dépend)/i } },
  sobreviventes: { col: '6b2c800d7b43ded2a36bdc8b', pasta: '/survivors' },
  misterios: { col: '6b2c800ee0488ff0c5f956ec', pasta: '/unsolved-mysteries', selo: 'selo', et: { aberto: /^(em aberto|open|abierto|ouvert|non résolu)/i, quase: /^(quase|nearly|almost|casi|presque)/i, disputa: /^(em disputa|disputed|en disputa|contesté|débattu)/i } } };
const morre = m => { console.error('LISTAS NÃO GERADAS: ' + m); process.exit(1); }, aviso = m => console.error('aviso: ' + m);
const limpa = s => String(s || '').replace(/\s+/g, ' ').trim();
// a mesma conta de frase da home (ferramentas/home/src/serie36.js): primeira frase do resumo, ou mais uma se ela for curta
function frase(r) { const p = String(r || '').split(/([.!?…]["”»’)]*)\s+(?=["“«‘(¿¡]*\s?[A-ZÀ-ÖØ-ÞŌʻ0-9])/); let o = '', i = 0; for (; i < p.length; i += 2) { o += (o ? ' ' : '') + p[i] + (p[i + 1] || ''); if (o.length > 54 && !/(^|[\s.(])([A-ZÀ-Þ]|Drª?|Dra|Sra?|Mrs?|Mme|Ste?|Sta|Mt|Cap|Capt)\.$/.test(o)) break; } return o; }
const git = (...a) => execFileSync('git', a, { cwd: R, encoding: 'utf8', maxBuffer: 1 << 28 });

/* 1. estado do CMS: aplica as filas na ordem em que foram gravadas */
if (git('rev-parse', '--is-shallow-repository').trim() === 'true') morre('o git veio sem histórico (falta fetch-depth: 0)');
const NOSSA = new Set(Object.values(SER).map(s => s.col)), CMS = {}; let filas = 0;
for (const l of git('log', '--reverse', '--author-date-order', '--grep=^CMS gravar (gravar): ', '--format=%H %s').trim().split('\n')) {
  const m = l.match(/^(\w+) CMS gravar \(gravar\): (\S+\.json)$/); if (!m) continue;
  if (fs.existsSync(P(m[2]))) { try { if (!NOSSA.has(le(m[2]).colecao)) continue; } catch (e) { /* lê a do commit */ } } // pelo arquivo de hoje já se sabe a coleção: não busca centenas de filas antigas
  let d; try { d = JSON.parse(git('show', m[1] + ':' + m[2])); } catch (e) { continue; }
  if (!NOSSA.has(d.colecao) || !Array.isArray(d.itens)) continue; filas++;
  for (const it of d.itens) { const lg = LOC[it.cmsLocaleId]; if (!lg) continue; const c = CMS[it.id] = CMS[it.id] || { col: d.colecao, l: {} }, f = { ...(it.fieldData || {}) }; delete f.corpo; c.l[lg] = { ...(c.l[lg] || {}), ...f }; }
}
if (filas < 5) morre('só ' + filas + ' filas das três séries no histórico');
const DO = {}; for (const c of Object.values(CMS)) for (const lg of LG) { const s = c.l[lg] && c.l[lg].slug || c.l.pt && c.l.pt.slug; if (s) (DO[c.col + s] = DO[c.col + s] || {})[lg] = c.l[lg]; }

/* 2. o que está publicado, pelo índice da busca */
const ind = le('v1/busca/indice.json'), PAG = new Map(ind.itens.map(i => [i.p, i])), antes = fs.existsSync(P(PUBLICA)) ? le(PUBLICA) : null;
const cards = fs.readdirSync(P('v1/series/cards')).filter(f => f.endsWith('-800.webp')).map(f => f.slice(0, -9));
const conhecido = new Set(antes ? Object.entries(antes.c).flatMap(([c, x]) => x.L.map(i => c + i.s)) : []);
async function some(p) { if (!CONFERE) return false; try { const r = await fetch(CONFERE + p, { method: 'HEAD', redirect: 'manual', signal: AbortSignal.timeout(20000) }); return r.status === 404 || r.status === 410; } catch (e) { return false; } } // só história nova: no espelho e ainda não no oficial

const C = {};
for (const [c, S] of Object.entries(SER)) {
  const slugs = [...PAG.keys()].filter(p => p.startsWith(S.pasta + '/')).map(p => p.slice(S.pasta.length + 1)).filter(s => /^[\w-]+$/.test(s)); let L = [];
  for (const s of slugs) {
    const pg = PAG.get(S.pasta + '/' + s), d = DO[S.col + s] || {}, pt = d.pt || {}, x = { s, d: pt['atualizado-em'] || '', n: [], fr: [], t: [], dl: [] };
    if (!d.pt) aviso(c + '/' + s + ': não está nas filas; uso o título e a descrição da busca, no fim da lista');
    for (const lg of LG) {
      const f = d[lg] || {}, b = pg.l[lg]; if (!b) { x.n.push(''); x.fr.push(''); x.t.push(''); x.dl.push(''); continue; } // não publicada nesta língua
      const n = limpa(f.name || b[2] || b[0]), h = limpa(b[2]); if (f.name && h && h !== n) aviso(`${c}/${s} ${lg}: título da fila «${n}» e da página «${h}»`);
      x.n.push(n); x.fr.push(S.frase ? limpa(f[S.frase]) || frase(limpa(f.resumo || b[1])) : frase(limpa(f.resumo || b[1]))); x.t.push(S.selo ? limpa(f[S.selo]) : ''); x.dl.push(f['atualizado-em'] || x.d);
    }
    if (S.et && x.t[0]) { const ks = x.t.map(t => Object.keys(S.et).find(q => S.et[q].test(t)) || ''); if (new Set(ks.filter((k, i) => x.t[i])).size > 1) aviso(`${c}/${s}: selo diferente entre as línguas (${x.t.join(' / ')})`); x.k = ks; }
    const u = pt['foto-de-compartilhamento-worker'] || pg.i || '', m = u.match(/\/v1\/([\w./%-]+)\.webp$/); x.f = m ? m[1].replace(/-1600$/, '-800') + '.webp' : '';
    if (x.f && !fs.existsSync(P('v1/' + decodeURIComponent(x.f)))) { aviso(`${c}/${s}: sem a foto v1/${x.f}`); x.f = ''; }
    if (!conhecido.has(c + s) && antes && await some(S.pasta + '/' + s)) { aviso(`${c}/${s}: ainda não está em ${CONFERE}; fica para a próxima rodada`); continue; }
    L.push(x);
  }
  // a ordem da página: "Atualizado em", do mais novo para o mais velho, e depois o nome (por língua)
  const O = LG.map((lg, i) => L.map((x, j) => j).filter(j => L[j].n[i]).sort((a, b) => (L[b].dl[i] || '').localeCompare(L[a].dl[i] || '') || L[a].n[i].localeCompare(L[b].n[i], lg)));
  const extra = c === 'sobreviventes' ? cards.filter(s => PAG.has('/mishaps/' + s)) : [], nl = LG.map((lg, i) => O[i].length + extra.filter(s => PAG.get('/mishaps/' + s).l[lg]).length);
  O.forEach((o, i) => { if (o.length < TOPO) morre(`${c} em ${LG[i]}: só ${o.length} histórias`); o.length = TOPO; });
  const usa = [...new Set(O.flat())]; L = usa.map(j => L[j]);
  C[c] = { n: nl, o: O.map(o => o.map(j => usa.indexOf(j))), L: L.map(x => { const r = { s: x.s, f: x.f, n: x.n, fr: x.fr }; if (S.selo) { r.t = x.t; r.k = (x.k || []).find(Boolean) || ''; } return r; }) };
  if (C[c].o.every(o => String(o) === String(C[c].o[0]))) C[c].o = [C[c].o[0]]; // igual nas 4 línguas: uma vez só
  for (const x of C[c].L) for (const [i, lg] of LG.entries()) if (x.n[i] && !x.fr[i]) aviso(`${c}/${x.s} ${lg}: sem frase`);
  if (antes && antes.c[c] && nl[0] < antes.c[c].n[0] * 0.8) morre(`${c} encolheu de ${antes.c[c].n[0]} para ${nl[0]}`);
}
const novo = { v: 1, gerado: ind.gerado.slice(0, 19) + 'Z', c: C };
if (antes && JSON.stringify(antes.c) === JSON.stringify(C) && SAIDA === P(PUBLICA)) { console.log('nada mudou'); process.exit(0); }
fs.writeFileSync(SAIDA, JSON.stringify(novo));
for (const [c, x] of Object.entries(C)) console.log(c, 'total', x.n.join('/'), 'ordem', x.o.length === 1 ? 'igual nas 4 línguas' : 'por língua', '\n  ' + x.o[0].map(j => x.L[j].n[0]).join('\n  '));
console.log(path.relative(R, SAIDA), fs.statSync(SAIDA).size, 'bytes;', filas, 'filas lidas');
