// Leva o painel.html para worker/painel-html.js (o aplicar.mjs já foi usado e não roda de novo). Uso: node ferramentas/painel-visitas-2026-12-26/testes/gera-painel.mjs
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const A = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
fs.writeFileSync(path.join(A, '../../worker/painel-html.js'), '// Gerado por ferramentas/painel-visitas-2026-12-26/testes/gera-painel.mjs a partir de painel.html. Não editar aqui.\nexport default ' + JSON.stringify(fs.readFileSync(path.join(A, 'painel.html'), 'utf8')) + ';\n');
