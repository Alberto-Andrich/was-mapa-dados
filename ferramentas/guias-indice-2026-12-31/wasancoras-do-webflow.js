/* COPIA SO PARA TESTE, nao publicar. Codigo de cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/6b0f0c9170a277be5f588020_wasancoras-1.0.0.js,
   transcrito do texto lido no navegador em 31/12/2026 (quebras de linha refeitas). NAO e igual a v1/site/wasancoras-1.0.0.js, apesar do nome. */
(function () { 'use strict';
var STOP = {}; 'the and dos das del los las des que com con para por pour les une sur aux was era its his her um uma una from with dans de do da em no na el la le of in on to a o e y et'.split(' ').forEach(function (w) { STOP[w] = 1; });
function toks(s) { return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9 ]+/g, ' ').split(' ').filter(function (w) { return w.length > 1 && !STOP[w]; }); }
function sim(a, b) { var n = 0; a.forEach(function (x) { for (var k = 0; k < b.length; k++) { var y = b[k]; if (x === y || (x.length >= 4 && y.length >= 4 && (x.indexOf(y.slice(0, 5)) === 0 || y.indexOf(x.slice(0, 5)) === 0))) { n++; break; } } }); return n; }
/* alinhamento em ordem: cada item do menu fica com um titulo; titulos podem sobrar */
function align(A, B) { var N = A.length, M = B.length, NEG = -1e9, best = [], bk = [], i, j;
for (i = 0; i <= N; i++) { best.push([]); bk.push([]); for (j = 0; j <= M; j++) { best[i].push(i === 0 ? 0 : NEG); bk[i].push(''); } }
for (i = 1; i <= N; i++) for (j = 1; j <= M; j++) { var m = best[i - 1][j - 1] > NEG ? best[i - 1][j - 1] + sim(A[i - 1], B[j - 1]) * 10 + 1 : NEG, s = best[i][j - 1]; if (m >= s) { best[i][j] = m; bk[i][j] = 'm'; } else { best[i][j] = s; bk[i][j] = 's'; } }
if (best[N][M] <= NEG / 2) return null; var res = []; i = N; j = M; while (i > 0) { if (bk[i][j] === 'm') { res[i - 1] = j - 1; i--; j--; } else j--; } return res; }
function run() { var links = Array.prototype.slice.call(document.querySelectorAll('a.dw-nav-a[href^="#"]')); if (!links.length) return;
var missing = links.some(function (a) { var id = a.getAttribute('href').slice(1); return id && !document.getElementById(id); }); if (!missing) return;
var h2s = Array.prototype.slice.call(document.querySelectorAll('h2.dw-h2')); if (h2s.length < links.length) return; /* estrutura diferente: nao arrisca */
var al = align(links.map(function (a) { return toks(a.textContent); }), h2s.map(function (h) { return toks(h.textContent); })); if (!al) return;
links.forEach(function (a, i) { var id = a.getAttribute('href').slice(1); if (!id || document.getElementById(id)) return; var h = h2s[al[i]]; if (!h) return; var sec = h.closest('.dw-section, .dw-alt, section') || h.parentElement; if (sec.id) { a.setAttribute('href', '#' + sec.id); return; } sec.id = id; });
if (location.hash && location.hash.length > 1) { var t = document.getElementById(decodeURIComponent(location.hash.slice(1))); if (t) setTimeout(function () { t.scrollIntoView(); }, 60); } }
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run(); })();
