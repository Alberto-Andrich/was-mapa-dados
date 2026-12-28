// Gera v1/series/lista-encontros-home-1.json: as 9 histórias dos Encontros na home, nas 4 línguas, e o total do botão.
// Fontes, todas deste repositório: escolha.json (quais e em que ordem), worker/corpos.js (a versão que está no ar) e v1/series/encontros/entrada-<versão>-<língua>.html (título, resumo, selo, foto e total).
// Não lê o Webflow, não usa segredo e não precisa do histórico do git. Qualquer coisa estranha: sai com erro SEM gravar, e a lista que está no ar continua valendo.
// Uso, na raiz: node ferramentas/home-encontros-2026-12-28/gera_lista.mjs [--saida arquivo]
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url)), R = path.resolve(AQUI, '..', '..'), le = f => fs.readFileSync(path.join(R, f), 'utf8');
const i = process.argv.indexOf('--saida'), PUBLICA = 'v1/series/lista-encontros-home-1.json', SAIDA = path.resolve(R, i > 0 ? process.argv[i + 1] : PUBLICA);
const morre = m => { console.error('LISTA DOS ENCONTROS NÃO GERADA: ' + m); process.exit(1); };
const LG = ['pt', 'en', 'es', 'fr'];
const texto = h => String(h || '').replace(/<[^>]+>/g, '').replace(/&nbsp;/g, '\u00a0').replace(/&quot;/g, '"').replace(/&#(?:39|x27);/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/[ \n\t]+/g, ' ').trim();
// a mesma conta de frase do serie-home: a primeira frase do resumo, ou mais uma se ela for curta
function frase(r) { const p = String(r || '').split(/([.!?…]["”»’)]*)\s+(?=["“«‘(¿¡]*\s?[A-ZÀ-ÖØ-ÞŌʻ0-9])/); let o = '', i = 0; for (; i < p.length; i += 2) { o += (o ? ' ' : '') + p[i] + (p[i + 1] || ''); if (o.length > 54 && !/(^|[\s.(])([A-ZÀ-Þ]|Drª?|Dra|Sra?|Mrs?|Mme|Ste?|Sta|Mt|Cap|Capt)\.$/.test(o)) break; } return o; }

const VER = (le('worker/corpos.js').match(/encounters:\s*\['was-encontros',\s*'\/v1\/series\/encontros\/',\s*'([\d.]+)'\]/) || [])[1];
if (!VER) morre('não achei a versão dos Encontros em worker/corpos.js');
const nove = JSON.parse(fs.readFileSync(path.join(AQUI, 'escolha.json'), 'utf8')).nove;
if (nove.length !== 9 || new Set(nove).size !== 9) morre('escolha.json precisa de 9 histórias diferentes');

const E = LG.map(l => { // cartões da página de entrada, por língua
  const h = le(`v1/series/encontros/entrada-${VER}-${l}.html`), M = new Map(), pre = l === 'pt' ? '' : '/' + l;
  for (const a of h.match(/<a class="ds-card"[\s\S]*?<\/a>/g) || []) {
    const g = r => (a.match(r) || [])[1] || '', s = g(/data-slug="([\w-]+)"/); if (!s) continue;
    if (g(/href="([^"]+)"/) !== `${pre}/encounters/${s}`) morre(`${s} ${l}: endereço diferente do esperado`);
    M.set(s, { n: texto(g(/dw-card-h">([\s\S]*?)<\/h3>/)), r: texto(g(/dw-card-p">([\s\S]*?)<\/p>/)), t: texto(g(/class="sr-selo en-t\d"[^>]*>([\s\S]*?)<\/span>/)), k: g(/class="sr-selo (en-t\d)"/), f: g(/<img[^>]* src="[^"]*\/v1\/([\w./%-]+\.webp)"/) });
  }
  return M;
});
const n = E.map(m => m.size); if (new Set(n).size > 1) morre('o total muda de uma língua para outra: ' + n.join('/'));
if (fs.existsSync(path.join(R, PUBLICA)) && n[0] < JSON.parse(le(PUBLICA)).c.encontros.n[0] * 0.8) morre('a série encolheu para ' + n[0]);

const L = nove.map((s, j) => {
  const x = E.map((m, q) => m.get(s) || morre(`${s} não está na entrada ${VER} em ${LG[q]}`)), fr = x.map(y => frase(y.r));
  x.forEach((y, q) => { if (!y.n || !fr[q] || !y.t) morre(`${s} ${LG[q]}: falta título, frase ou selo`); });
  if (new Set(x.map(y => y.k)).size > 1) morre(s + ': selo diferente entre as línguas');
  const f = x[0].f; if (!f || !fs.existsSync(path.join(R, 'v1', decodeURIComponent(f)))) morre(`${s}: sem foto (${f || 'vazia'})`); // vale para as 9: nenhuma fica sem imagem se subir para o alto
  return { s, f, n: x.map(y => y.n), fr, t: x.map(y => y.t), k: x[0].k };
});
const C = { encontros: { n, o: [nove.map((s, j) => j)], L } };
if (fs.existsSync(SAIDA) && JSON.stringify(JSON.parse(fs.readFileSync(SAIDA, 'utf8')).c) === JSON.stringify(C)) { console.log('nada mudou'); process.exit(0); }
fs.writeFileSync(SAIDA, JSON.stringify({ v: 1, entrada: VER, c: C }));
console.log(path.relative(R, SAIDA), fs.statSync(SAIDA).size, 'bytes; entrada', VER, '; total', n.join('/'), '\n  ' + L.map(x => x.n[0]).join('\n  '));
