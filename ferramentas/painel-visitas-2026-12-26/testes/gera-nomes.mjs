// Nomes das páginas para o ranking do painel: tira de v1/busca/indice.json só {caminho: título em português}, sem os sufixos do site.
// Rodar de novo sempre que o índice da busca mudar; página sem nome aparece pelo endereço. Uso: node ferramentas/painel-visitas-2026-12-26/testes/gera-nomes.mjs
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const R = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../..');
const SUFIXO = /\s*[|·]\s*(?:[^|·]*\b(?:WAS|World Adventure Society)\b[^|·]*|Grandes exploradores|Grande reportagem)$/;
const limpa = t => { t = String(t || '').replace(/\s+/g, ' ').trim(); for (let a; (a = t.replace(SUFIXO, '').trim()) && a !== t;) t = a; return t; };
const nomes = { '/': 'Página inicial', '/search': 'Busca do site' };
for (const { p, l } of JSON.parse(fs.readFileSync(path.join(R, 'v1/busca/indice.json'), 'utf8')).itens) {
  const k = p.toLowerCase().replace(/\/+$/, '') || '/', t = limpa(l && l.pt && l.pt[0]); // o mesmo formato de endereço que worker/contagem.js guarda
  if (t && !Object.hasOwn(nomes, k)) nomes[k] = t;
}
const saida = path.join(R, 'v1/painel/nomes-1.0.0.json'); fs.mkdirSync(path.dirname(saida), { recursive: true });
fs.writeFileSync(saida, JSON.stringify(nomes) + '\n'); console.log(Object.keys(nomes).length + ' nomes, ' + fs.statSync(saida).size + ' bytes');
