// Grava as páginas de espera (4 línguas, 3 textos) em HTML, para olhar num navegador. Uso: WORKER=/pasta/worker node telas.mjs /pasta/de/saida
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const { espera } = await import(pathToFileURL(path.join(process.env.WORKER, 'porteiro.js'))), O = process.argv[2]; fs.mkdirSync(O, { recursive: true });
for (const l of ['pt', 'en', 'es', 'fr']) for (const [n, segura, q] of [['festa', false, Date.UTC(2027, 0, 1, 1)], ['depois', false, Date.UTC(2027, 0, 3)], ['chave', true, Date.UTC(2027, 0, 1)]]) {
  const p = l === 'pt' ? '/lives' : '/' + l + '/lives'; fs.writeFileSync(path.join(O, n + '-' + l + '.html'), await espera(new Request('https://www.worldadventuresociety.org' + p), new URL('https://www.worldadventuresociety.org' + p), segura, q).text()); }
