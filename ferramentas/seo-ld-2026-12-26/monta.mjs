// Monta porteiro.js desta pasta a partir do worker/porteiro.js de hoje, por 4 trocas exatas (para se um trecho tiver mudado). Não toca em worker/.
// Uso, na raiz do repo: node ferramentas/seo-ld-2026-12-26/monta.mjs
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url)); let s = fs.readFileSync(process.argv[2] || 'worker/porteiro.js', 'utf8');
const troca = (a, b) => { const n = s.split(a).length - 1; if (n !== 1) { console.error('PAREI: trecho achado ' + n + ' vezes: ' + a); process.exit(1); } s = s.replace(a, () => b); };
if (s.includes('LD_FIXAS')) { console.error('PAREI: a mudança já está no porteiro'); process.exit(1); }
troca('const limpaLd = () =>', fs.readFileSync(path.join(AQUI, 'bloco.js'), 'utf8') + 'const limpaLd = ld =>');
troca("const n = b; b = ''; c.replace(new RegExp(FQ, 'i').test(n) ? ldSemFace(n) : n, { html: true });", "const n = b, s = new RegExp(FQ, 'i').test(n) ? ldSemFace(n) : n; b = ''; c.replace(ld ? ld.arruma(s) : s, { html: true });");
troca("    return new HTMLRewriter()\n      .on('link[rel=\"canonical\"]'", "    const ld = ldDaPagina(url);\n    return comLd(new HTMLRewriter(), ld)\n      .on('link[rel=\"canonical\"]'");
troca('limpaLd())', 'limpaLd(ld))');
fs.writeFileSync(path.join(AQUI, 'porteiro.js'), s); console.log('porteiro.js montado,', s.length, 'letras');
