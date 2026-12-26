// node teste-autores.mjs : regra do "e" entre autores, tirada dos dois arquivos. Com um arquivo da rota livros-bib-1.json (l=en) como argumento, conta os livros que mudam e lista os "e" que ficam: node teste-autores.mjs bib-en.json en
import fs from 'fs'; const V = '/home/claude/was-mapa-dados/v1/livros/';
const pega = f => { const t = fs.readFileSync(V + f, 'utf8'), i = t.indexOf("var E={en:'and'"), j = t.indexOf(f.startsWith('aut') ? 'var Q=' : 'function sorteia', i); return t.slice(i, j).trim(); };
const a = pega('perfil-livros-1.0.6.js'), b = pega('autores-lingua-1.0.0.js'); let ruim = 0;
const ok = (c, m) => { if (!c) ruim++; console.log(c ? 'ok   ' : 'FALHA', m); }; ok(a === b, 'a regra é a mesma nos dois arquivos');
const f = lg => new Function('LG', a + ';return aut')(lg);
if (process.argv[2]) { const lg = process.argv[3] || 'en', it = JSON.parse(fs.readFileSync(process.argv[2])).itens, g = f(lg), m = it.filter(x => g(x.a) !== x.a), r = it.filter(x => / e /.test(g(x.a)) && !(lg === 'es' && g(x.a) !== x.a)); console.log(it.length, 'livros;', m.length, 'mudam;', r.length, 'ficam com "e" (ver um a um)'); m.forEach(x => console.log('MUDA ', x.s, '|', x.a, '->', g(x.a))); r.forEach(x => console.log('FICA ', x.s, '|', g(x.a))); process.exit(); }
const T = [['Reinhold Messner e Thomas Hüetlin', 'Reinhold Messner and Thomas Hüetlin', 'Reinhold Messner y Thomas Hüetlin', 'Reinhold Messner et Thomas Hüetlin'],
  ['David Scott e Alexei Leonov', 'David Scott and Alexei Leonov', 'David Scott y Alexei Leonov', 'David Scott et Alexei Leonov'],
  ['Vera Komarkova e Irene Beardsley', 'Vera Komarkova and Irene Beardsley', 'Vera Komarkova e Irene Beardsley', 'Vera Komarkova et Irene Beardsley'],
  ['Jacques Cousteau e Yves Paccalet', 'Jacques Cousteau and Yves Paccalet', 'Jacques Cousteau e Yves Paccalet', 'Jacques Cousteau et Yves Paccalet'],
  ['Ana Lima e Hilda Reis', 'Ana Lima and Hilda Reis', 'Ana Lima e Hilda Reis', 'Ana Lima et Hilda Reis'], ['Ana Lima e Yolanda Reis', 'Ana Lima and Yolanda Reis', 'Ana Lima y Yolanda Reis', 'Ana Lima et Yolanda Reis'],
  ['Ana Lima, Rui Reis e Zé de Sá', 'Ana Lima, Rui Reis and Zé de Sá', 'Ana Lima, Rui Reis y Zé de Sá', 'Ana Lima, Rui Reis et Zé de Sá'],
  ['Paulo da Costa e Silva', ...Array(3).fill('Paulo da Costa e Silva')], ['Artur da Costa e Silva Neto', ...Array(3).fill('Artur da Costa e Silva Neto')],
  ['Ana Couto e Silva e Rui Reis', 'Ana Couto e Silva and Rui Reis', 'Ana Couto e Silva y Rui Reis', 'Ana Couto e Silva et Rui Reis'],
  ['Valeska Zanello e Ana Míriam Wuensch (ilustrações de Maria Clara Palma)', 'Valeska Zanello and Ana Míriam Wuensch (ilustrações de Maria Clara Palma)', 'Valeska Zanello y Ana Míriam Wuensch (ilustrações de Maria Clara Palma)', 'Valeska Zanello et Ana Míriam Wuensch (ilustrações de Maria Clara Palma)'],
  ['Agostinho Ika Muru e o povo Huni Kuin do Rio Jordão', ...Array(3).fill('Agostinho Ika Muru e o povo Huni Kuin do Rio Jordão')], ['Ana Lima e outros', 'Ana Lima and others', 'Ana Lima y otros', 'Ana Lima et autres'],
  ['Laurens van der Post e van der Berg', 'Laurens van der Post and van der Berg', 'Laurens van der Post y van der Berg', 'Laurens van der Post et van der Berg'], ['Percy Fawcett; org. Brian Fawcett', ...Array(3).fill('Percy Fawcett; org. Brian Fawcett')], ['', '', '', '']];
for (const [pt, ...r] of T) { ok(f('pt')(pt) === pt, 'pt ' + pt); ['en', 'es', 'fr'].forEach((l, i) => ok(f(l)(pt) === r[i] && f(l)(r[i]) === r[i], l + ' ' + f(l)(pt))); }
console.log(ruim ? ruim + ' FALHAS' : 'TUDO CERTO');
