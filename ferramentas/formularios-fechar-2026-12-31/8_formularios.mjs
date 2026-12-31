// Compara o porteiro de hoje (ANTES) com o remendado (DEPOIS), resposta por resposta. Sem rede.
// Uso: MF=<pasta do miniflare> ANTES=<raiz da cópia de hoje> DEPOIS=<raiz da cópia remendada> node 8_formularios.mjs
import fs from 'node:fs'; import { pathToFileURL } from 'node:url';
const carrega = async w => { process.env.WORKER = w + '/worker'; return import(pathToFileURL(w + '/ferramentas/ensaio-abertura-2026-12-27/base.mjs').href); };
const A = await carrega(process.env.ANTES), D = await carrega(process.env.DEPOIS), { H0, LGS, W, CHAVE, RAIZ, R, pagWebflow, placar } = A, { ok, fim } = placar();
// meio segundo e 30 s a mais: na virada exata do segundo, os dois pedidos podem cair em segundos diferentes (max-age 60 ou 59, cópia nova ou refazendo) sem o código mudar
const HORAS = Object.fromEntries(Object.entries(A.HORAS).map(([n, t]) => [n, t < H0 ? t + 500 : n.startsWith('1 h') ? t + 30000 : t]));
const idx = JSON.parse(fs.readFileSync(RAIZ + '/v1/busca/indice.json')).itens.map(x => x.p);
const NOVOS = ['register-contributor', 'submit-photo-gallery', 'upload-files', 'register-live', 'register-operating-partner'].map(x => '/contact/members-area/' + x);
const VELHOS = [...['cadastrar-colaborador', 'enviar-galeria-de-fotos', 'enviar-arquivos', 'cadastrar-live', 'cadastrar-parceiro-operacional', 'cadastrar-parceiro-institucional', 'cadastrar-membro-colaborador'].flatMap(x => ['/contact/members-area/' + x, '/contato/area-restrita/' + x]), '/contact/restrito/cadastro-de-lives', '/contato/restrito/cadastro-de-lives', '/contato/restrito/cadastrar-live'];
const FORM = [...NOVOS, ...VELHOS], DEST = '/contact/send-a-message';
const LIVRES = ['/contact/send-a-message', '/contact/mailing-list', '/contact/report-an-error', '/contact', '/contact/members-area', '/contato/enviar-mensagem', '/contato/cadastrar-mailing', '/contato/reportar-erro', '/contact/members-area/submit-content', '/contato/area-restrita/enviar-conteudo', '/contact/members-area/register-member', '/contact/members-area/register-benefit-company', '/world/partner-expeditions', '/mundo-was/expedicoes-parceiras', '/parceiros-institucionais/day-off', '/lives', '/content/photo-galleries', '/galerias/antarctica', '/about/who-we-are', '/register-live', '/upload-files', '/contact/members-area/register-live-x', '/world/upload-files', '/historico-de-atividades/edital-de-convocacao', '/checkout', '/nao-existe'];
ok('destino existe no índice', idx.includes(DEST)); ok('nenhum formulário no índice da busca', !FORM.some(p => idx.includes(p)));
const xml = '<?xml version="1.0"?><urlset>' + [...idx, ...LIVRES, ...FORM].flatMap(p => LGS.map(l => `<url><loc>${W}${l}${p === '/' && l ? '' : p}</loc></url>`)).join('\n') + '</urlset>';
const webflow = (q, u) => u.pathname === '/sitemap.xml' ? new R(xml, { headers: { 'content-type': 'application/xml' } }) : new R(pagWebflow(u.pathname), { headers: { 'content-type': 'text/html; charset=utf-8' } });
const a = await A.sobe({ webflow }), d = await D.sobe({ webflow }), ck = c => ({ h: { cookie: 'was_porta=' + c } });
const resumo = r => JSON.stringify([r.s, r.l, r.cc, r.rb, r.copia, r.ck, r.t]), conta = {};
const igual = async (g, p, t, o) => { const x = await a.pede(p, t, o), y = await d.pede(p, t, o); conta[g] = (conta[g] || 0) + 1; const m = ['s', 'l', 'cc', 'rb', 'copia', 'ck', 't'].filter(k => x[k] !== y[k]); ok(g + ' igual: ' + p, resumo(x) === resumo(y), m.map(k => k + ': ' + String(x[k]).slice(0, 60) + ' / ' + String(y[k]).slice(0, 60)).join('; ')); return y; };
const desvia = async (g, p, l, t, o) => { const x = await a.pede(p, t, o); d.idas.length = 0; const y = await d.pede(p, t, o); conta[g] = (conta[g] || 0) + 1;
  ok(g + ' hoje abre: ' + p, x.s === 200 && x.t.includes('PORTAL'), x.s); ok(g + ' desvia: ' + p, y.s === 302 && y.l === l + DEST && y.cc === 'no-store' && d.idas.length === 0 && !y.t, y.s + ' ' + y.l); };
const FINS = ['', '/', '?utm_source=ig', '/?x=1&y=2'];
try {
  for (const [n, t] of Object.entries(HORAS)) for (const l of LGS) {
    if (t < H0) { // antes da abertura: tudo igual, para o público e com valor FALSO no link secreto
      for (const p of [...FORM, ...LIVRES, '/', '/sitemap.xml', '/robots.txt', '/rss.xml']) for (const f of FINS) for (const o of [undefined, ck('valor-falso')]) await igual('antes da abertura', (l + p).replace(/(.)\/$/, '$1') + f, t, o);
      const u = l + FORM[0]; const r = await d.pede(u, t); ok('antes: teaser na língua ' + l, r.s === 302 && r.l === (l || '/'));
    } else for (const p of FORM) for (const f of FINS) { await desvia('depois da abertura', l + p + f, l, t); await desvia('depois, link secreto falso', l + p + f, l, t, ck('valor-falso')); }
    if (t >= H0) for (const p of LIVRES) for (const f of FINS) await igual('depois, não pode mudar', l + p + f, t);
  }
  for (const h of ['/porta/valor-falso', '/porta/', '/porta/sair']) for (const t of Object.values(HORAS)) await igual('endereço do link secreto, valor falso', h, t);
  // link secreto aceito (chave de ensaio inventada, não a verdadeira): o dono vê antes da hora o que o público verá
  for (const l of LGS) { for (const p of FORM) await desvia('ensaio com chave aceita, antes da hora', l + p, l, H0 - 60000, ck(CHAVE)); for (const p of LIVRES) await igual('ensaio com chave aceita, não muda', l + p, H0 - 60000, ck(CHAVE)); }
  for (const p of idx) for (const l of LGS) await igual('todas as páginas do índice', l + (p === '/' && l ? '' : p), H0 + 60000);
  for (const m of ['HEAD', 'POST']) for (const l of LGS) { const y = await d.pede(l + FORM[0], H0 + 60000, { m }); ok(m + ' desvia', y.s === 302 && y.l === l + DEST, y.s); await igual(m + ' no destino', l + DEST, H0 + 60000, { m }); }
  for (const l of LGS) { const y = await d.pede(l + DEST, H0 + 60000); ok('destino abre, sem corrente ' + l, y.s === 200 && y.t.includes('PORTAL ' + l + DEST)); await igual('RSS', l + '/rss.xml', H0 + 60000); }
  await igual('robots', '/robots.txt', H0 + 60000);
  const loc = r => [...r.t.matchAll(/<loc>([^<]+)/g)].map(m => m[1].slice(W.length)), x = loc(await a.pede('/sitemap.xml', H0 + 60000)), y = new Set(loc(await d.pede('/sitemap.xml', H0 + 60000))), saiu = x.filter(p => !y.has(p));
  ok('mapa do site: só saem os formulários', saiu.length === FORM.length * 4 && saiu.every(p => FORM.includes(p.replace(/^\/(en|es|fr)(?=\/)/, ''))) && y.size === new Set(x).size - saiu.length, saiu.length); console.log('mapa do site (de mentira):', x.length, 'antes,', y.size, 'depois; saíram', saiu.length);
  const furos = []; for (const p of ['/Contact/Members-Area/Register-Live', '/contact/members-area//register-live', '//contact/members-area/register-live', '/contact/members-area/register%2Dlive', '/EN/contact/members-area/register-live']) if ((await d.pede(p, H0 + 60000)).s === 200) furos.push(p); console.log('escritas esquisitas que ainda chegam ao Webflow:', furos.join(' ') || 'nenhuma');
} finally { await a.mf.dispose(); await d.mf.dispose(); }
console.log('comparações por grupo:', JSON.stringify(conta, null, 1)); process.exitCode = fim('formulários') ? 1 : 0;
