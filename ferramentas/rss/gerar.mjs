// Gera worker/rss-dados.js (até 40 itens, 4 línguas) a partir do índice da busca. Roda no GitHub Actions, dentro de busca-indice.yml, logo depois do índice. Não lê o Webflow nem a rede.
// Uso: node ferramentas/rss/gerar.mjs [--repo <raiz>]    Guia: ferramentas/rss-2026-12-26/LEIA.md
// Datas: datas.json. Página nova no índice ganha como data a hora em que a busca a viu pela primeira vez (roda a cada 3 horas). d = null: página antiga sem data confiável, fica fora.
// Qualquer coisa estranha: sai com erro sem gravar nada, e o RSS que está no ar continua.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath, pathToFileURL } from 'node:url';
const k = process.argv.indexOf('--repo'), R = path.resolve(k > 0 ? process.argv[k + 1] : path.join(path.dirname(fileURLToPath(import.meta.url)), '..', '..'));
const P = (...a) => path.join(R, ...a), le = f => JSON.parse(fs.readFileSync(P(f), 'utf8')), LG = ['pt', 'en', 'es', 'fr'];
const DATAS = 'ferramentas/rss/datas.json', SAIDA = 'worker/rss-dados.js';
const MAX = 40, TETO = { guia: 12, explorador: 10, reportagem: 8, historia: 10, galeria: 5, filme: 5 }; // teto por assunto: um dia com 100 guias novos não expulsa o resto
const TIPO = { destinations: 'guia', explorers: 'explorador', world: 'reportagem', 'news-features': 'reportagem', historias: 'historia', 'historic-expeditions': 'historia', mishaps: 'historia', 'accidental-discoveries': 'historia', survivors: 'historia', 'unsolved-mysteries': 'historia', 'court-of-history': 'historia', 'duel-of-ideas': 'historia', encounters: 'historia', galerias: 'galeria', films: 'filme' };
// páginas de lista e ferramentas dentro de /world: não são reportagens
const LISTA = /^\/world\/(?:adventure-map|adventure-territories|expeditions|partner-expeditions|explorers-and-adventurers|great-explorers(?:-.*)?|highlight-of-the-day|historic-expeditions|one-photo-one-story|routes-and-trails|unsung-heroes|itineraries)$/;
const morre = m => { console.error('RSS não gerado: ' + m); process.exit(1); };

const { escondida } = await import(pathToFileURL(P('worker/porteiro.js')).href); if (typeof escondida !== 'function') morre('porteiro sem a função escondida');
// lugares que a WAS desaconselha: a mesma lista que os tira de "Quando ir"
const nao = (fs.readFileSync(P('ferramentas/servicos/quando/coleta.py'), 'utf8').match(/^FORA=set\('([^']+)'\.split/m) || [])[1]; if (!nao) morre('não achei a lista FORA em quando/coleta.py');
const NAO = new Set(nao.split(' '));
const ind = le('v1/busca/indice.json'), datas = le(DATAS), agora = new Date(ind.gerado); if (isNaN(agora) || !Array.isArray(ind.itens)) morre('índice estranho');
const hoje = new Set(ind.itens.map(i => i.p)), novas = ind.itens.filter(i => !Object.hasOwn(datas, i.p));
if (novas.length > 150) morre(novas.length + ' páginas novas de uma vez: conferir antes');
const sumiram = Object.keys(datas).filter(p => !hoje.has(p));
for (const i of novas) { // endereço trocado (mesma pasta e mesmo título de uma página que sumiu): herda a data
  const antes = sumiram.find(p => datas[p].n && datas[p].n === i.l.pt[0] && p.split('/')[1] === i.p.split('/')[1]);
  datas[i.p] = antes ? { d: datas[antes].d, de: datas[antes].de } : { d: agora.toISOString().replace(/\.\d+Z$/, 'Z'), de: 'busca' };
}
for (const i of ind.itens) if (i.l.pt) datas[i.p].n = i.l.pt[0]; // título guardado, para reconhecer a troca de endereço

const titulo = t => t.replace(/\s*[|·]\s*(?:World Adventure Society|WAS World Adventure Society|WAS|Radar WAS|WAS Radar|Galerias de fotos WAS|WAS Photo Galleries|[^|·]*\bWAS\b[^|·]*|Grande reportagem|Feature story|Gran reportaje|Grand reportage)\s*$/i, '').trim();
const corta = (t, n) => { t = t.replace(/\s+/g, ' ').trim(); if (t.length <= n) return t; return t.slice(0, n - 1).replace(/\s+\S*$/, '').replace(/[\s,;:.]+$/, '') + '…'; };
const TIPOARQ = { webp: 'image/webp', jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png' };
// imagem só do nosso Worker, com o tamanho real do arquivo; foto que só existe no Webflow não entra (não gastar o tráfego dele)
function imagem(u) {
  if (!u) return null; let f, m = u.match(/^https:\/\/was-mapa-dados\.albertoandrich\.workers\.dev\/(v1\/[^?#]+)$/);
  try {
    if (m) { f = [decodeURIComponent(m[1]).replace(/-1600\.webp$/, '-800.webp'), decodeURIComponent(m[1])]; }
    else { const b = decodeURIComponent(u.split('?')[0].split('/').pop()).replace(/\.[A-Za-z0-9]+$/, '').replace(/[^A-Za-z0-9_-]/g, '_'); f = ['v1/leves/' + b + '-960.webp', 'v1/leves/' + b + '-1600.webp']; }
  } catch (e) { return null; }
  f = f.find(a => !a.includes('..') && fs.existsSync(P(a)) && fs.statSync(P(a)).size > 0); const t = f && TIPOARQ[f.split('.').pop().toLowerCase()];
  return t ? ['https://was-mapa-dados.albertoandrich.workers.dev/' + f.split('/').map(encodeURIComponent).join('/'), fs.statSync(P(f)).size, t] : null;
}
const fora = {}, conta = m => { fora[m] = (fora[m] || 0) + 1; }, bons = [];
for (const i of ind.itens) {
  const [, s, slug, mais] = i.p.split('/'), t = TIPO[s]; if (!t || !slug || mais || LISTA.test(i.p)) continue;
  if (!datas[i.p].d) { conta('sem data'); continue; }
  if (new Date(datas[i.p].d) > agora) { conta('data no futuro'); continue; }
  if (LG.some(l => escondida((l === 'pt' ? '' : '/' + l) + i.p))) { conta('escondida pelo porteiro'); continue; }
  if (s === 'destinations' && NAO.has(slug)) { conta('lugar desaconselhado'); continue; }
  if (!LG.every(l => i.l[l] && i.l[l][0] && i.l[l][1])) { conta('falta uma língua, título ou resumo'); continue; }
  if (LG.slice(1).some(l => i.l[l][1] === i.l.pt[1])) { conta('resumo ainda em português'); continue; }
  bons.push({ p: i.p, t, d: datas[i.p].d, l: Object.fromEntries(LG.map(l => [l, [titulo(i.l[l][0]) || i.l[l][0], corta(i.l[l][1], 300)]])), i: imagem(i.i) });
}
// mesma hora: ordem misturada, mas sempre a mesma, para não sair uma seção inteira em ordem alfabética
const mist = p => { let h = 5381; for (const c of p) h = (h * 33 ^ c.charCodeAt(0)) >>> 0; return h; };
bons.sort((a, b) => b.d.localeCompare(a.d) || mist(a.p) - mist(b.p) || a.p.localeCompare(b.p)); const n = {};
const itens = bons.filter(b => (n[b.t] = (n[b.t] || 0) + 1) <= TETO[b.t]).slice(0, MAX);
if (itens.length < 10) morre('só ' + itens.length + ' itens');
let antes = null; try { antes = (await import(pathToFileURL(P(SAIDA)).href)).default; } catch (e) {}
const igual = antes && JSON.stringify(antes.itens) === JSON.stringify(itens); // nada mudou: mantém a hora, para os leitores não baixarem de novo
const grava = (f, t) => { if (fs.existsSync(P(f)) && fs.readFileSync(P(f), 'utf8') === t) return; fs.writeFileSync(P(f) + '.novo', t); fs.renameSync(P(f) + '.novo', P(f)); };
if (!igual) grava(SAIDA, '// Escrito por ferramentas/rss/gerar.mjs. Não editar à mão.\nexport default ' + JSON.stringify({ gerado: ind.gerado, itens }).replace(/"p":/g, '\n"p":') + ';\n');
grava(DATAS, '{\n' + Object.keys(datas).sort().map(p => JSON.stringify(p) + ':' + JSON.stringify(datas[p])).join(',\n') + '\n}\n');
console.log(JSON.stringify({ itens: itens.length, mudou: !igual, novas: novas.length, por: itens.reduce((o, i) => (o[i.t] = (o[i.t] || 0) + 1, o), {}), semFoto: itens.filter(i => !i.i).length, fora }));
