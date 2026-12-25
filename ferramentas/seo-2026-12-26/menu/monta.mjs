// menu-3.60 = 3.59 + grava a língua escolhida no menu. Uso, na raiz do repo: node ferramentas/seo-2026-12-26/menu/monta.mjs
import fs from 'node:fs'; import { createHash } from 'node:crypto'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const s = fs.readFileSync('v1/menu/menu-3.59.js', 'utf8');
const topo = "/* menu-3.60 (26/12/2026): = 3.59 + grava a língua que a pessoa escolhe no menu (barra e gaveta do celular), no mesmo cookie do teaser (was_lg, 30 dias). Só no clique, sem dado pessoal. Nada muda na tela. Precisa estar no ar antes de ligar ENTRADA no porteiro. Guia: ferramentas/seo-2026-12-26/LEIA.md. Desfazer: menu-3.59.js. */\n";
const fim = "(function(){function g(e){var a=e.target&&e.target.closest&&e.target.closest('.wn-lang a[hreflang],.wn-lg a[hreflang]'),m=a&&/^(pt|en|es|fr)/.exec(a.getAttribute('hreflang')||'');if(m)document.cookie='was_lg='+m[1]+'; path=/; max-age=2592000; SameSite=Lax'}document.addEventListener('click',g,true);document.addEventListener('auxclick',g,true)})();\n";
const n = topo + s + (s.endsWith('\n') ? '' : '\n') + fim;
fs.writeFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), 'menu-3.60.js'), n);
console.log('sha384-' + createHash('sha384').update(n).digest('base64'), n.length);
