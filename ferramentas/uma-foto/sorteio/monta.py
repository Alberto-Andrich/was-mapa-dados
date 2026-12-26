"""Gera entrada-1.1.0.js (10 cartões, de v1/uma-foto/entrada-1.0.2.json) e entrada-1.1.1.js (11, de caiaque-vs-lava/entrada-1.0.3.json).
O código sai da entrada 1.0.2, com as trocas abaixo; os cartões vão dentro do .js. Uso, na raiz: python3 -B ferramentas/uma-foto/sorteio/monta.py"""
import base64, hashlib, json, os
AQ = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.abspath(AQ + '../../..') + '/'
s = open(R + 'v1/uma-foto/entrada-1.0.2.js').read()
def troca(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
def bloco(ini, fim, novo):
    global s
    assert s.count(ini) == 1 and s.count(fim) == 1, (ini, fim); i = s.index(ini); s = s[:i] + novo + s[s.index(fim, i):]

bloco('/* uma-foto/entrada 1.0.0', '(function () {', '''/* uma-foto/entrada @V@ (26/12/2026): página de entrada "Uma foto, uma história" (/world/one-photo-one-story, 4 línguas).
   Monta cabeçalho e grade dentro de .pg-umafoto-section e só então esconde as listas antigas. Se algo falhar, a página antiga continua como estava.
   Novo na 1.1: a cada visita um destaque diferente em cima e o resto em ordem sorteada; os cartões vêm dentro deste arquivo, sem .json à parte.
   1.1.0 = 10 histórias; 1.1.1 = 11, com Caiaque vs Lava. O código é o mesmo. Desfazer: 1.0.2 (ou 1.0.3, se ela estiver no ar).
   Gerado por ferramentas/uma-foto/sorteio/monta.py. Teste: teste_sorteio.py, na mesma pasta. Nunca editar depois de publicado: fazer versão nova. */
''')
troca("var VERSAO = '1.0.2', W =", "var W =")
troca("  /* colunas por largura; a mesma tabela faz a grade e a conta do primeiro cartão */\n", "  /* máximo de cartões por linha em cada largura, sem contar o destaque, que ocupa a primeira linha inteira */\n")
troca("    N + ' .uf-l{margin-top:auto;", "    N + ' .uf-c:first-child .uf-h2{font-size:24px}',\n    N + ' .uf-l{margin-top:auto;")
bloco('  /* grade de cada faixa:', '  function el(t, c, x)', '''  /* quantos cartões vão em cada linha depois do destaque: nunca sobra vão, e as linhas mais cheias vêm antes (10 em 4 colunas = 4+3+3) */
  function linhas(resto, c) {
    var n = Math.ceil(resto / c), r = [];
    for (var i = 0; i < n; i++) r.push(Math.floor(resto / n) + (i < resto % n ? 1 : 0));
    return r;
  }
  /* cartão deitado (linha inteira): foto 3:2 ao lado do texto. A foto nunca muda de proporção, então nenhum assunto é cortado */
  function deitado(P, foto) { return P + '{flex-direction:row}' + P + ' .uf-f{width:' + foto + '%;align-self:center}' + P + ' .uf-b{justify-content:center;padding:16px 24px}' + P + ' .uf-l{margin-top:0}'; }
  function grade(total) {
    var G = N + ' .uf-grade', D = N + ' .uf-c:first-child';
    return FAIXAS.map(function (f) {
      var r = G + '{grid-template-columns:repeat(12,minmax(0,1fr))}' + D + '{grid-column:1/-1}', de = 2, so = '';
      linhas(total - 1, f.c).forEach(function (k) {
        var P = N + ' .uf-c:nth-child(n+' + de + '):nth-child(-n+' + (de + k - 1) + ')'; de += k;
        r += P + '{grid-column:span ' + 12 / k + '}'; if (k === 1) so += deitado(P, 50);
      });
      return '@media ' + f.q + '{' + r + '}' + (so ? '@media ' + f.q + ' and (min-width:768px){' + so + '}' : '');
    }).concat(
      '@media (min-width:768px){' + deitado(D, 60) + D + ' .uf-h2{font-size:26px}}',
      '@media (min-width:992px){' + D + ' .uf-b{padding:24px 32px}' + D + ' .uf-h2{font-size:32px}' + D + ' .uf-r{font-size:18px}}',
      '@media (min-width:1360px){' + D + ' .uf-f{width:50%}' + D + ' .uf-b{padding:24px 48px}}');
  }
  /* largura da foto de cada cartão, para o navegador baixar o tamanho certo */
  function tamanho(n, total) {
    if (!n) return '(min-width:1504px) 736px,(min-width:1360px) 49vw,(min-width:768px) 58vw,94vw';
    var v = FAIXAS.map(function (f) { var k, i = 0, a = linhas(total - 1, f.c), q = n; while (q > (k = a[i])) { q -= k; i++; } return k; });
    return '(min-width:1504px) ' + Math.round(1472 / v[2]) + 'px,(min-width:1360px) ' + Math.round(97 / v[2]) + 'vw,(min-width:992px) ' + Math.round(97 / v[1]) + 'vw,(min-width:600px) ' + Math.round(97 / v[0]) + 'vw,94vw';
  }

  /* ---- sorteio ---- */
  var VISTAS = 'wasUfVistas', ORDEM = 'wasUfOrdem'; /* localStorage: destaques já dados nesta volta; sessionStorage: a ordem que está na tela */
  function le(onde, k) { try { var v = JSON.parse(window[onde].getItem(k)); return Array.isArray(v) ? v : []; } catch (e) { return []; } }
  function grava(onde, k, v) { try { window[onde].setItem(k, JSON.stringify(v)); } catch (e) { /* sem armazenamento: fica o sorteio simples */ } }
  function acaso(n) { return Math.floor(Math.random() * n); }
  function embaralha(a) { for (var i = a.length - 1; i > 0; i--) { var j = acaso(i + 1), t = a[i]; a[i] = a[j]; a[j] = t; } return a; } /* Fisher-Yates */
  function voltou() { try { return performance.getEntriesByType('navigation')[0].type === 'back_forward'; } catch (e) { return false; } }

  function sorteia(itens) {
    var por = {}, todos = itens.map(function (x) { por[x.s] = x; return x.s; }), ha = function (s) { return todos.indexOf(s) >= 0; };
    /* botão Voltar: a mesma ordem que a pessoa viu, se as histórias ainda são as mesmas */
    var antes = voltou() ? le('sessionStorage', ORDEM) : [];
    if (antes.length === todos.length && todos.every(function (s) { return antes.indexOf(s) >= 0; })) return antes.map(function (s) { return por[s]; });
    /* destaque: sai de quem ainda não apareceu; quando todos já apareceram, começa outra volta sem repetir o último */
    var vistas = le('localStorage', VISTAS).filter(ha), livres = todos.filter(function (s) { return vistas.indexOf(s) < 0; });
    if (!livres.length) { var u = vistas[vistas.length - 1]; vistas = []; livres = todos.filter(function (s) { return s !== u || todos.length === 1; }); }
    var d = livres[acaso(livres.length)], ordem = [d].concat(embaralha(todos.filter(function (s) { return s !== d; })));
    grava('localStorage', VISTAS, vistas.concat(d)); grava('sessionStorage', ORDEM, ordem);
    return ordem.map(function (s) { return por[s]; });
  }

''')
troca('function foto(x, n) {', 'function foto(x, n, total) {')
troca("if (n > 1) i.loading = 'lazy'; else i.setAttribute('fetchpriority', 'high');", "if (n) i.loading = 'lazy'; else i.setAttribute('fetchpriority', 'high'); /* só o destaque tem pressa */")
a = s.index("      i.sizes = n ? "); s = s[:a] + "      i.sizes = tamanho(n, total);" + s[s.index('\n', a):]
troca('function cartao(x, n) {', 'function cartao(x, n, total) {'); troca('foto(x, n))', 'foto(x, n, total))')
troca('  function dados(itens) {', '  /* para os buscadores a lista fica sempre na ordem fixa dos cartões, não na sorteada */\n  function dados(itens) {')
troca('function monta(d) {', 'function monta() {'); troca('d.itens.filter(', 'ITENS.filter(')
troca('itens.forEach(function (x, n) { g.appendChild(cartao(x, n)); })', 'sorteia(itens).forEach(function (x, n) { g.appendChild(cartao(x, n, itens.length)); })')
a = s.index("    if (!document.querySelector('.pg-umafoto-section')) return;"); s = s[:a] + "    try { monta(); } catch (e) { console.warn('uma-foto', e); }\n  }" + s[s.index("\n  if (document.readyState"):]
troca("  function el(t, c, x)", "  /* cartões, na ordem fixa */\n  var ITENS = [\n@I@\n  ];\n\n  function el(t, c, x)")
for v, f in (('1.1.0', R + 'v1/uma-foto/entrada-1.0.2.json'), ('1.1.1', AQ + '../caiaque-vs-lava/entrada-1.0.3.json')):
    I = ',\n'.join('    ' + json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in json.load(open(f))['itens'])
    b = s.replace('@V@', v).replace('@I@', I).encode(); open(AQ + f'entrada-{v}.js', 'wb').write(b)
    print(v, len(b), 'sha384-' + base64.b64encode(hashlib.sha384(b).digest()).decode())
