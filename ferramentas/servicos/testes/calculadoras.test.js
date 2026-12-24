/* Leitura dos números e resultados das 3 calculadoras, nas 4 línguas, mais os dados novos de saúde, emergência e plano.
   uso: node ferramentas/servicos/testes/calculadoras.test.js [versão]  (padrão 1.0.1) */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), R = path.join(__dirname, '../../../v1/');
const V = process.argv[2] || '1.0.1';
const janela = {}, cx = { window: janela, location: { pathname: '/', origin: 'https://x' }, document: { readyState: 'loading', addEventListener() { } }, console };
vm.runInNewContext(fs.readFileSync(R + `calculadoras/calculadoras-${V}.js`, 'utf8'), cx);
const A = janela.__wasCalcApi, LG = ['pt', 'en', 'es', 'fr']; let n = 0, mal = 0;
function ok(nome, c, extra) { n++; if (!c) { mal++; console.log('FALHOU', nome, extra === undefined ? '' : extra); } }
const txt = h => h.replace(/<[^>]+>/g, ' ').replace(/&#39;/g, "'").replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').trim();
const li = h => (h.match(/<li>/g) || []).length;
A.lingua(0);

/* ---------- 1. leitura: [tipo, escrito, valor ou null = dúvida] ---------- */
const L = [
  ['m', '3650', 3650], ['m', '3.650', 3650], ['m', '3,650', 3650], ['m', '3 650', 3650], ['m', '3\u00a0650', 3650], ['m', '3\u202f650', 3650], ['m', "3'650", 3650], ['m', '3’650', 3650],
  ['m', '3.650 m', 3650], ['m', '3650m', 3650], ['m', '3,650 metres', 3650], ['m', '3 650 mètres', 3650], ['m', '3.650 msnm', 3650], ['m', ' 3650 ', 3650], ['m', '３６５０', 3650],
  ['m', '3.650,5', 3651], ['m', '3,650.4', 3650], ['m', '3650,5', 3651], ['m', '3650.0', 3650], ['m', '1.200', 1200], ['m', '12.000', 12000], ['m', '0', 0], ['m', '500', 500], ['m', '-400', -400],
  ['m', '3,5', null], ['m', '3.5', null], ['m', '3.65', null], ['m', '3,65', null], ['m', '36.50', null], ['m', '3 65', null], ['m', '36 50', null], ['m', '3.6500', null], ['m', '0.650', null], ['m', '03650', null], ['m', '3.650.5', null], ['m', '3,650,5', null],
  ['m', '3650-3700', null], ['m', '~3650', null], ['m', '3650 ft', null], ['m', '3,65 km', null], ['m', '12000 pés', null], ['m', '3e3', null], ['m', 'abc', null], ['m', '3650 m!', null], ['m', '.650', null], ['m', '3650.', null], ['m', '3650/3700', null],
  ['km', '12', 12], ['km', '3,5', 3.5], ['km', '3.5', 3.5], ['km', '12,75', 12.75], ['km', '12.5 km', 12.5], ['km', '12 quilômetros', 12], ['km', '1.200', null], ['km', '1,200', null], ['km', '3 650', null], ['km', '12 m', null], ['km', '-3', null], ['km', '1.200,5', null],
  ['h', '6', 6], ['h', '6,5', 6.5], ['h', '6.5 h', 6.5], ['h', '6h30', 6.5], ['h', '6:30', 6.5], ['h', '6 h 30 min', 6.5], ['h', '6.500', null], ['h', '6h75', null],
  ['n', '2', 2], ['n', '2 pessoas', 2], ['n', '1,5', null], ['n', '-2', null], ['n', '1.000', null]
];
L.forEach(([t, s, v]) => { const r = A.ler(s, t); ok(`ler ${t} "${s}"`, v === null ? r.e === 'duvida' && r.v === undefined : r.v === v, JSON.stringify(r)); });
['', '   ', '\u00a0', null, undefined].forEach(s => ok(`vazio ${JSON.stringify(s)}`, A.ler(s, 'm').e === 'vazio'));

/* ---------- 2. faixa de cada campo ---------- */
[['a1', '3650', 1], ['a1', '4', 0], ['a1', '36', 0], ['a1', '0', 0], ['a1', '99', 0], ['a1', '100', 1], ['a1', '8.849', 1], ['a1', '9.000', 0], ['a1', '36500', 0], ['a1', '365.000', 0], ['a1', '-400', 0],
 ['a0', '0', 1], ['a0', '-400', 1], ['a0', '', 0], ['a0', '5.500', 1], ['a0', '5600', 0], ['a0', '3,5', 0],
 ['su', '0', 1], ['su', '1.200', 1], ['su', '1', 0], ['su', '1,2', 0], ['su', '', 0], ['su', '13000', 0], ['de', '1.200', 1], ['de', '5', 0],
 ['km', '0', 0], ['km', '20', 1], ['km', '301', 0], ['km', '1.200', 0], ['ho', '0', 0], ['ho', '16', 1], ['ho', '17', 0], ['pe', '0', 0], ['pe', '51', 0], ['pe', '50', 1]
].forEach(([id, s, bom]) => { const r = A.vale(id, s); ok(`vale ${id} "${s}"`, bom ? !r.msg && typeof r.v === 'number' : !!r.msg && r.v === undefined, JSON.stringify(r)); });

/* ---------- 3. aclimatação ---------- */
const S = { nao: ['não precisa', 'no stopover', 'no hace falta', 'pas d’étape'], cuid: ['com cuidado', 'with care', 'con cuidado', 'avec prudence'], exp: ['expedição', 'expedition', 'expedición', 'expédition'], dia: ['dia muito longo', 'very long day', 'día muy largo', 'très longue journée'], ndia: ['Não cabe em um dia', 'does not fit in one day', 'No cabe en un día', 'ne tient pas en une journée'], hora: ['10h às 16h', '10 am and 4 pm', '10 a 16 h', '10 h et 16 h'], gra: ['grávidas', 'pregnant', 'embarazadas', 'enceintes'], conf: ['confirme antes', 'check beforehand', 'confirma antes', 'vérifiez à l’avance'] };
LG.forEach((g, i) => {
  A.lingua(i); const t = (...a) => txt(A.alt(...a)), x = (id, s) => A.vale(id, s).v;
  ok(`${g} 500→3650: 4 noites`, li(A.alt(500, 3650)) === 4, t(500, 3650));
  ['3650', '3.650', '3,650', '3 650', '3.650 m'].forEach(s => ok(`${g} "${s}" = 3650`, A.alt(x('a0', '500'), x('a1', s)) === A.alt(500, 3650)));
  ok(`${g} duas noites na faixa`, A.noites(500, 3650).slice(0, 2).every(z => z[1] === 2) && t(500, 3650).split(A.X.entre[i]).length >= 3);
  ok(`${g} Cusco 4ª noite`, li(A.alt(0, 3350)) === 4); ok(`${g} 5000: 9 noites`, li(A.alt(0, 5000)) === 9, t(0, 5000));
  ok(`${g} 2.450-2.750 com cuidado`, [2450, 2600, 2750].every(d => t(500, d).toLowerCase().includes(S.cuid[i]) && !t(500, d).toLowerCase().includes(S.nao[i])), t(500, 2600));
  ok(`${g} só abaixo de 2.450 diz que não precisa`, t(500, 2449).toLowerCase().includes(S.nao[i])); 
  for (let d = 2450; d <= 8800; d += 50) for (const s of [0, 1000, 2449, 2450, 2700, 3000, 4000]) if (t(s, d).toLowerCase().includes(S.nao[i])) { ok(`${g} ${s}→${d} nunca “não precisa”`, false); }
  ok(`${g} 6.000 é expedição, sem noites`, t(500, x('a1', '6.000')).includes(S.exp[i]) && !li(A.alt(500, 6000)));
  ok(`${g} mais alto antes: sem conta falsa`, t(4000, 3650).includes(txt(A.X.r32[i])));
  ok(`${g} viagem direta sempre que há 2+ noites`, [[500, 3650], [3000, 4000]].every(a => t(...a).includes(txt(A.X.voo[i]).slice(0, 30))));
  ok(`${g} mostra a altitude lida`, /3[.,  ]650 m/.test(t(500, 3650)), t(500, 3650));
  /* nenhuma subida passa de 500 m por noite acima de 2.750 m */
  let bem = true; for (let s = 0; s <= 5400; s += 130) for (let d = 2800; d <= 5500; d += 90) if (d > s) { const o = A.noites(s, d); let a = s; o.forEach((z, k) => { if (z[0] - a > 500 && z[0] > 2750) bem = false; a = z[0]; }); if (o[o.length - 1][0] !== d) bem = false; }
  ok(`${g} máximo de 500 m por noite`, bem);

  /* ---------- 4. trilha ---------- */
  const r = (...a) => txt(A.trilha(...a));
  ok(`${g} 20 km e 1.200 m: 12 h 15 min`, r(20, x('su', '1.200'), x('de', '1,200'), 0, '08:00').includes('12 h 15 min'), r(20, 1200, 1200, 0, '08:00'));
  ok(`${g} dia longo avisa`, r(12, 600, 600, 2, '08:00').includes(S.dia[i]) && r(12, 600, 600, 2, '08:00').includes('13 h 20 min'), r(12, 600, 600, 2, '08:00'));
  ok(`${g} dia curto não assusta`, !r(8, 200, 200, 0, '08:00').includes(S.dia[i]));
  ok(`${g} 300 km: divida, sem hora de chegada`, r(300, 0, 0, 0, '08:00').includes(S.ndia[i]) && !r(300, 0, 0, 0, '08:00').includes(txt(A.X.r1d[i])));
  ok(`${g} sem hora de saída funciona`, r(12, 600, 600, 0, '').length > 20);
  ok(`${g} aviso fixo da trilha`, A.X.f1[i].includes(S.hora[i].replace(/ /g, ' ')) );

  /* ---------- 5. água ---------- */
  const w = (...a) => txt(A.agua(...a));
  ok(`${g} 6 h fresco 3 L`, /\b3 L/.test(w(6, 1, 0)), w(6, 1, 0)); ok(`${g} 6 h quente 4,5 L`, /4[.,]5 L/.test(w(6, 1, 1))); ok(`${g} 6 h muito quente 6 L`, /\b6 L/.test(w(6, 1, 2)));
  [1, 2].forEach(c => ok(`${g} calor ${c}: horas, grupo de risco e confirmar a água`, [S.hora, S.gra, S.conf].every(z => w(6, 1, c).includes(z[i])), w(6, 1, c)));
  ok(`${g} calor não sugere levar menos`, !w(6, 1, 2).includes(txt(A.X.r2d[i]))); ok(`${g} 2 pessoas somam`, /\b12 L/.test(w(6, 2, 2)));

  /* ---------- 6. textos ---------- */
  const tudo = Object.values(A.X).flatMap(a => Array.isArray(a[0]) ? a.map(z => z[2]) : [a[2]]).join(' '); if (i === 3) [A.alt(500, 3650), A.agua(6, 2, 2), A.trilha(12, 600, 600, 2, '08:00'), A.vale('a1', '3,5').msg].forEach(h => ok('fr espaço fixo', !/ [:;?!»]/.test(h.replace(/<[^>]+>/g, '')), h));
  if (i === 2) ok('es com tú', !/\b(usted|pida|llame|beba|lleve|elija|escriba|compruebe|revise)\b/i.test(tudo));
});
Object.entries(A.X).forEach(([k, a]) => { const f = Array.isArray(a[0]) ? a : [a]; ok(`4 línguas: ${k}`, f.every(z => z.length >= 4 && z.slice(0, 4).every(s => typeof s === 'string' && s.trim()))); });

/* ---------- 7. dados novos ---------- */
const J = p => JSON.parse(fs.readFileSync(R + p, 'utf8')), G = J('saude/guias-2.json'), P2 = J('emergencia/paises-2.json').paises, P = J('emergencia/paises-3.json').paises, TE = J('plano/telefones-2.json').p;
const l4 = (o, p) => { if (o && typeof o === 'object') { if ('pt' in o) { ok(`4 línguas ${p}`, LG.every(g => typeof o[g] === 'string' && o[g].trim())); ok(`fr espaço fixo ${p}`, !/ [:;?!»]/.test(o.fr), o.fr); } else Object.keys(o).forEach(k => l4(o[k], p + '.' + k)); } };
const es = JSON.stringify([G, ['ca', 'ye', 'es', 'pt', 'it'].map(k => P[k].obs)], (k, v) => k === 'pt' || k === 'en' || k === 'fr' ? undefined : v); ok('es com tú nos dados', !/\b(usted|su seguro|llame|pida|beba|lleve|elija|lave|vaya|prepare|consulte)\b/i.test(es));
l4(G, 'guias-2'); ok('8 guias', G.guias.length === 8); ok('guia da raiva', G.guias.some(g => g.id === 'mordida-raiva'));
G.guias.forEach(g => { ok(`data do guia ${g.id}`, g.conferido === g.fontes.map(f => f.conferido).sort()[0]); ok(`tem alerta e fonte ${g.id}`, g.alerta.length && g.fontes.length); });
const mud = Object.keys(P).filter(k => JSON.stringify(P[k]).replace(/\u00a0/g, ' ') !== JSON.stringify(P2[k]).replace(/\u00a0/g, ' ')).sort().join();
ok('só 6 países mudaram', mud === 'ca,es,it,pt,tr,ye', mud); ok('243 países', Object.keys(P).length === 243);
ok('Canadá', P.ca.resgate_mar.length === 5 && P.ca.resgate_mar[1] === '1 800 563 2444' && P.ca.rotulos.resgate_mar.length === 5 && P.ca.rotulos.resgate_mar[1].pt === 'Terra Nova e Labrador');
ok('Iêmen', P.ye.ambulancia.join() === '191,199'); ok('Turquia', P.tr.resgate_mar === '112'); ok('112 primeiro', P.es.resgate_mar[0] === '112' && P.pt.resgate_mar[0] === '112' && P.it.resgate_montanha[0] === '112');
ok('plano = emergência', Object.keys(P).every(k => JSON.stringify(TE[k].slice(4, 10)) === JSON.stringify(['geral', 'policia', 'resgate_montanha', 'resgate_mar', 'ambulancia', 'bombeiros'].map(c => P[k][c]))));
console.log(`${n - mal} de ${n} testes certos`); process.exit(mal ? 1 : 0);
