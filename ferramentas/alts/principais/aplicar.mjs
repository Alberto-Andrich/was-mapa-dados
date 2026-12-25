// PROPOSTA (25/12/2026): liga os alts de alts.json à lista da home e às páginas. Escreve só na pasta de saída; não toca em worker/ nem em v1/.
// Uso: node ferramentas/alts/principais/aplicar.mjs /tmp/saida   -> cria alts-destinos.js, index.js, porteiro.js e destinos-atlas-1.0.40.js para conferir e copiar.
// Cada troca exige achar o trecho exatamente uma vez: se o arquivo de origem mudou, para com erro em vez de aplicar pela metade.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url)), RAIZ = path.resolve(AQUI, '../../..'), SAI = process.argv[2];
if (!SAI) throw new Error('diga a pasta de saída');
fs.mkdirSync(SAI, { recursive: true });
const D = JSON.parse(fs.readFileSync(AQUI + '/alts.json', 'utf8'));
const troca = (arq, pares) => { let t = fs.readFileSync(path.join(RAIZ, arq), 'utf8'); for (const [de, para] of pares) { if (t.split(de).length !== 2) throw new Error(arq + ': trecho não encontrado uma única vez: ' + de.slice(0, 80)); t = t.replace(de, () => para); } return t; };
const salva = (n, t) => { fs.writeFileSync(path.join(SAI, n), t); console.log(n, t.length); };

// 1. Dados: alt por slug, e o id da foto do CMS (os 2 ids do nome do arquivo; o segundo é o mesmo em todas as línguas) -> slug
const alt = {}, foto = {};
for (const [s, v] of Object.entries(D)) { alt[s] = { pt: v.pt, en: v.en, es: v.es, fr: v.fr }; if (v.cms) for (const id of v.cms.match(/[0-9a-f]{24}/g)) foto[id] = s; }
salva('alts-destinos.js', `// GERADO por ferramentas/alts/principais/aplicar.mjs a partir de alts.json. Não editar à mão.
export const POR_DESTINO = ${JSON.stringify(alt, null, 0).replace(/\},"/g, '},\n"')};
// foto principal que ainda está no CMS -> destino
export const FOTO_DESTINO = ${JSON.stringify(foto)};
// Alt do destino: só quando o CMS não tem foto (a home usa a foto do Worker, tabela FOTOW) ou quando a foto do CMS é a mesma que foi descrita. Foto trocada: devolve vazio.
export const altDestino = (slug, url, lg) => Object.hasOwn(POR_DESTINO, slug) && (!url || (url.match(/[0-9a-f]{24}/g) || []).some(id => FOTO_DESTINO[id] === slug)) ? POR_DESTINO[slug][lg] || '' : '';
`);
// 2. Lista da home. A chave da cópia guardada muda (c=2 -> c=3) para a lista nova valer na hora.
salva('index.js', troca('worker/index.js', [
  ["import { POR_TEXTO } from './alts.js';", "import { altDestino } from './alts-destinos.js';\nimport { POR_TEXTO } from './alts.js';"],
  ["alt: (POR_TEXTO[fo.alt] && POR_TEXTO[fo.alt][lg]) || fo.alt || f.name || '' };\n  }).filter(x => x.s && x.n) };\n}", "alt: (POR_TEXTO[fo.alt] && POR_TEXTO[fo.alt][lg]) || fo.alt || altDestino(f.slug, fo.url, lg) || f.name || '' };\n  }).filter(x => x.s && x.n) };\n}"],
  ["ROTA_DEST + '?c=2&l='", "ROTA_DEST + '?c=3&l='"],
]));
// 3. Páginas do site: foto principal do CMS sem alt
salva('porteiro.js', troca('worker/porteiro.js', [
  ["import { POR_TEXTO, POR_FOTO } from './alts.js';", "import { POR_TEXTO, POR_FOTO } from './alts.js';\nimport { POR_DESTINO, FOTO_DESTINO } from './alts-destinos.js';"],
  ["if (Object.hasOwn(POR_FOTO, id)) { e.setAttribute('alt', POR_FOTO[id][g]); return; }", "if (Object.hasOwn(POR_FOTO, id)) { e.setAttribute('alt', POR_FOTO[id][g]); return; } else if (!a && Object.hasOwn(FOTO_DESTINO, id)) { e.setAttribute('alt', POR_DESTINO[FOTO_DESTINO[id]][g]); return; }"],
]));
// 4. Script da home: usa o alt que veio na lista (já na língua) também para as fotos da tabela FOTOW
salva('destinos-atlas-1.0.40.js', "/* destinos-atlas-1.0.40 (25/12/2026) = 1.0.39 + descrição da foto nas 4 línguas, vinda da lista do Worker (campo alt); sem ela, tudo como na 1.0.39. Desfazer: rodapé da Home de volta para destinos-atlas-1.0.39.js. */\n" + troca('v1/home/destinos-atlas-1.0.39.js', [
  ["  function prep(it){\n", "  var ALTD={};function leAlts(D){(D||[]).forEach(function(d){if(d.s&&d.alt&&d.alt!==d.n)ALTD[d.s]=d.alt})}\n  leAlts(window.WAS_DEST_EXTRA);\n  function poeAlt(im,s){if(im&&s&&ALTD[s]&&(!im.getAttribute('alt')||(FOTOW[s]&&im.getAttribute('src')===FOTOW[s][0])))im.setAttribute('alt',ALTD[s])}\n  function prep(it){\n"],
  ["im.setAttribute('alt',LGx==='pt'?FOTOW[s][1]:txt(it,'.dst-nome'));}\n", "im.setAttribute('alt',LGx==='pt'?FOTOW[s][1]:txt(it,'.dst-nome'));}\n    poeAlt(im,s);\n"],
  ["window.__wasDestTarde=function(D){var n=addExtra(D);if(!n.length)return;", "window.__wasDestTarde=function(D){leAlts(D);items.forEach(function(it){var a=it.querySelector('.dst-link'),im=it.querySelector('.dst-foto'),s=a&&a.getAttribute('data-slug');if(im&&s&&ALTD[s]&&(!im.getAttribute('alt')||(FOTOW[s]&&(im.getAttribute('data-orig')||im.getAttribute('src'))===FOTOW[s][0])))im.setAttribute('alt',ALTD[s])});var n=addExtra(D);if(!n.length)return;"],
]));
