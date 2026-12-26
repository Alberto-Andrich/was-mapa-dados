// Tabela ESPERADA: país -> língua, escrita à parte do porteiro, para o teste comparar os dois. Percentuais: Unicode CLDR 49.1.0 (territoryInfo), em paises-cldr.json.
// Uso, na raiz do repo: node ferramentas/seo-2026-12-26/lingua/dados.mjs  (refaz TABELA.md e confere as regras)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url));
export const CLDR = JSON.parse(fs.readFileSync(path.join(AQUI, 'paises-cldr.json')));
const L = s => s.trim().split(/\s+/);
export const PT = L('AO BR CV GW MZ PT ST TL');
export const ES = L('AD AR BO CL CO CR CU DO EC ES GT HN MX NI PA PE PY SV UY VE');
export const FR = L('BF BJ BL CD CF CG CI DJ DZ FR GA GF GN GP HT KM LB LU MA MC MF MG ML MQ MR NC NE PF PM RE SN TD TF TG TN WF YT');
export const DUAS = { BE: 'fr en', BI: 'fr en', CA: 'en fr', CH: 'en fr', CM: 'fr en', GQ: 'es fr pt', MU: 'fr en', PR: 'es en', RW: 'en fr', SC: 'en fr', VU: 'en fr' }; // a primeira vale sem sinal do aparelho
export const espera = c => DUAS[c] ? { duas: DUAS[c].split(' ') } : { lg: PT.includes(c) ? 'pt' : ES.includes(c) ? 'es' : FR.includes(c) ? 'fr' : 'en' };
export const FORA_ISO = { XK: 'Kosovo (código usado na prática, fora da ISO)', T1: 'rede Tor', XX: 'país desconhecido' };
// onde a escolha não é a língua com maior percentual no CLDR entre as nossas quatro, e por quê
export const EXCECAO = { SC: 'inglês é a língua do governo e do comércio', LB: 'decisão do Alberto, 26/12/2026 (quase empate: en 40, fr 38)', BE: 'a OIF conta 76% de francófonos, e o inglês não é oficial', CW: 'espanhol de 4%, só isso no CLDR; não é oficial', SY: 'francês de 6%, só isso no CLDR; não é oficial' };
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const nome = { pt: 'português', en: 'inglês', es: 'espanhol', fr: 'francês' }; let ruim = 0; const linhas = [];
  for (const [c, d] of Object.entries(CLDR)) {
    const e = espera(c), lg = e.lg || e.duas[0], v = Object.entries(d.p).sort((a, b) => b[1] - a[1]);
    if (v.length && v[0][0] !== lg && !EXCECAO[c]) { ruim++; console.log('CONFERIR', c, d.n, 'dado', lg, 'maior no CLDR', v); }
    if (!v.length && lg !== 'en' ) { ruim++; console.log('SEM DADO', c, d.n, lg); }
    linhas.push(`| ${c} | ${d.n} | ${e.duas ? '**aparelho**: ' + e.duas.map(x => nome[x]).join(' ou ') + ' (sem sinal: ' + nome[lg] + ')' : nome[lg]} | ${v.map(([l, p]) => l + ' ' + (p < 1 ? '<1' : Math.round(p)) + (d.o.includes(l) ? ' oficial' : '')).join(', ') || 'sem dado'} |`);
  }
  for (const [c, n] of Object.entries(FORA_ISO)) linhas.push(`| ${c} | ${n} | inglês | fora da ISO |`);
  const conta = { pt: PT.length, es: ES.length, fr: FR.length, aparelho: Object.keys(DUAS).length }; conta.en = Object.keys(CLDR).length - Object.values(conta).reduce((a, b) => a + b);
  fs.writeFileSync(path.join(AQUI, 'TABELA.md'), `# Todos os países e a língua em que o site abre\nGerada por \`dados.mjs\`. Códigos ISO 3166-1: ${Object.keys(CLDR).length}. Português ${conta.pt}, espanhol ${conta.es}, francês ${conta.fr}, aparelho decide ${conta.aparelho}, inglês ${conta.en}. A última coluna é o percentual da população que usa cada uma das nossas quatro línguas, segundo o Unicode CLDR 49.1.0; "oficial" é a marca do CLDR, que tem erros (ver LINGUA-POR-PAIS.md).\n\n| Código | País | Abre em | Nossas línguas ali (%) |\n|---|---|---|---|\n${linhas.join('\n')}\n`);
  console.log(JSON.stringify(conta), 'a conferir', ruim); process.exit(ruim ? 1 : 0);
}
