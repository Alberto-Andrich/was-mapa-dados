// Monta as cópias propostas (worker/porteiro.js, worker/index.js, busca-indice.yml) a partir dos arquivos de HOJE, por trocas exatas; para se um trecho tiver mudado.
// Uso, na raiz do repo: node ferramentas/rss-2026-12-26/monta.mjs            (só escreve nesta pasta)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url));
const faz = (de, para, trocas) => { let s = fs.readFileSync(de, 'utf8'); for (const [a, b] of trocas) { const n = s.split(a).length - 1; if (n !== 1) { console.error('PAREI em ' + de + ': trecho achado ' + n + ' vezes: ' + a.slice(0, 90)); process.exit(1); } s = s.replace(a, () => b); } fs.writeFileSync(path.join(AQUI, para), s); };
faz('worker/porteiro.js', 'worker/porteiro.js', [
  ["export function completa(r, url, ensaio) {", "export function completa(r, url, ensaio, rss) {"],
  [".on('link[rel=\"alternate\"][hreflang]',", ".on('link[type=\"application/rss+xml\"]', { element(e) { if (rss) e.remove(); } }).on('link[rel=\"alternate\"][hreflang]',"],
  ["if (!foto) f.before('<meta property=\"og:image\"", "if (rss) f.before(rede(() => rss.etiqueta(url), ''), { html: true }); if (!foto) f.before('<meta property=\"og:image\""],
  ["export const limpaSitemap = x => x.replace(/<url>[\\s\\S]*?<\\/url>\\s*/g, b => { const p = caminho((b.match(/<loc>\\s*([^<\\s]+)/) || [])[1]); return SEM_MAPA.test(p)", "// o que não pode aparecer no mapa do site nem no RSS (worker/rss.js)\nexport const escondida = p => SEM_MAPA.test(p)"],
  ["(GUIAS !== 'desligado' && guiaRetido(p)) ? '' : b; });", "(GUIAS !== 'desligado' && guiaRetido(p));\nexport const limpaSitemap = x => x.replace(/<url>[\\s\\S]*?<\\/url>\\s*/g, b => escondida(caminho((b.match(/<loc>\\s*([^<\\s]+)/) || [])[1])) ? '' : b);"],
  ["export async function porteiro(req, url, agora = Date.now(), ctx) {", "// rss: o módulo worker/rss.js, que o index.js entrega. Sem ele, tudo funciona como antes do RSS.\nexport async function porteiro(req, url, agora = Date.now(), ctx, rss) {"],
  ["    if (p === '/sitemap.xml' && req.method === 'GET') return sitemap(req);\n", "    if (p === '/sitemap.xml' && req.method === 'GET') return sitemap(req);\n    const feed = rss && rede(() => rss.responde(req, url, escondida), null); if (feed) return feed;\n"],
  ["ctx), url), url), url, false), p), p), req, url);", "ctx), url), url), url, false, rss), p), p), req, url);"],
  ["  if (c && await confere(c[1])) {\n", "  if (c && await confere(c[1])) {\n    const feed = rss && rede(() => rss.responde(req, url, escondida, true), null); if (feed) return feed; // ensaio do RSS\n"],
  [": await fetch(req), url), url), url, true), s = ", ": await fetch(req), url), url), url, true, rss), s = "],
]);
faz('worker/index.js', 'worker/index.js', [
  ["import { altDestino } from './alts-destinos.js';\n", "import { altDestino } from './alts-destinos.js';\nimport * as rss from './rss.js'; // 26/12/2026: RSS nas 4 línguas, ferramentas/rss-2026-12-26/LEIA.md\n"],
  ["return porteiro(req, url, Date.now(), ctx);", "return porteiro(req, url, Date.now(), ctx, rss);"],
]);
faz('.github/workflows/busca-indice.yml', 'busca-indice.yml', [
  ["            cp /tmp/busca/indice.json /tmp/busca/faltas.json v1/busca/\n            git add v1/busca\n", "            cp /tmp/busca/indice.json /tmp/busca/faltas.json v1/busca/\n            # 26/12/2026: RSS nas 4 línguas (ferramentas/rss-2026-12-26/LEIA.md). Se falhar, a busca sai do mesmo jeito e o RSS fica como estava.\n            node ferramentas/rss/gerar.mjs || { echo '::warning::RSS não gerado'; git checkout -q -- worker/rss-dados.js ferramentas/rss/datas.json; }\n            git add v1/busca worker/rss-dados.js ferramentas/rss/datas.json\n"],
]);
console.log('cópias montadas');
