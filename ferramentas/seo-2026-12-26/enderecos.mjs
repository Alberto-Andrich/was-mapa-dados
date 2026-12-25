// Refaz ENDERECOS.md. Uso, na raiz: node ferramentas/seo-2026-12-26/enderecos.mjs tabela.json (a tabela sai de TABELA=... no seo_teste.mjs)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const t = JSON.parse(fs.readFileSync(process.argv[2])), S = new Map(JSON.parse(fs.readFileSync('v1/busca/indice.json')).itens.map(x => [x.p, x.l.pt[0].split(' | ')[0]]));
const bk = new Set(fs.readdirSync('backup-webflow/oficial-antigo-2026-12-22'));
let m = '# Os 52 endereços antigos, um a um (26/12/2026)\nCada um estava no mapa do site antigo, não existe no índice da busca de hoje e não tem regra que leve a uma página que exista. Todos os destinos existem no índice, nas 4 línguas. Vale também com /en, /es e /fr.\n\n"Cópia" diz se temos a página antiga guardada em `backup-webflow/oficial-antigo-2026-12-22`. Dos sem cópia só sabemos o endereço: o destino foi escolhido pelo nome.\n\n| Antigo | Vai para | Tipo | Cópia |\n|---|---|---|---|\n';
for (const [p, [s, d]] of Object.entries(t)) m += `| ${p} | ${d} (${S.get(d)}) | ${s} | ${bk.has(p.slice(1).replace(/\//g, '_') + '.gz') ? 'sim' : 'não'} |\n`;
fs.writeFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), 'ENDERECOS.md'), m); console.log(Object.keys(t).length, m.split('| sim |').length - 1);
