/* WAS · Reenquadrar fotos 1.0.11 (21/12/2026, chat "WAS Inicial 64"; pedido do Alberto de 20/12): alças tipo Lightroom na moldura da foto em ajuste, no lugar das duas barras. Alças das BORDAS (meio de cada lado) = zoom, a partir do centro do quadro; alças das QUINAS (setas curvas, fora dos cantos) = rotação de −15° a +15° em volta do centro, com zoom mínimo automático (só em fotos <img>; em fundo CSS as quinas somem). Os botões − + ↺ ↻ e os números continuam para ajuste fino; arrastar o miolo continua movendo, pinça e roda continuam com zoom. Desfazer: voltar o rodapé da página /reenquadrar para 1.0.10. */
/* WAS · Reenquadrar fotos 1.0.10 (20/12/2026, Alberto 18h01: ao recarregar, voltava sempre para a página do ?p= com que a ferramenta foi aberta): a cada página aberta no quadro, o endereço da própria ferramenta passa a ?p=<página atual> (history.replaceState), e recarregar fica na mesma página. 1.0.9 (20/12/2026, pedidos do Alberto 17h29): sem reCAPTCHA (aparecia 1 ou 2 vezes e depois sumia): "Salvar pedido" guarda o pedido na lista e copia, para colar na conversa com o Claude; cada pedido da lista tem botão × para apagar; controle de ROTAÇÃO (−15° a +15°) para endireitar horizonte, com zoom mínimo automático para não aparecer canto vazio (só em fotos <img>; fundos em CSS não giram). O pedido leva depois.rot (graus, + = horário). 1.0.8 (20/12/2026, Alberto 17h10: a caixa "Não sou um robô" não aparece no Chrome dele): a caixa acompanha o painel enquanto a confirmação está aberta (antes ficava parada onde estava no primeiro instante, e podia cair fora da tela); se ela não carregar em 5 s, ou se ele tocar em "A caixa não apareceu?", o pedido fica guardado em Pedidos e é copiado para colar na conversa com o Claude. 1.0.7 (20/12/2026, pedido do Alberto 17h09: navegar por dentro da ferramenta sem trocar de modo; no modo Escolher foto, um toque numa foto abre o ajuste e um toque num link sem foto leva à página; botões, abas e menus do site funcionam; botões ← → de voltar e avançar; no painel, "Abrir o link" quando a foto é um link). 1.0.6 (20/12/2026: tocar fora da foto em ajuste cancela o ajuste). 1.0.5 (20/12/2026: botão "Limpar lista" nos Pedidos). 1.0.4 (20/12/2026: a caixa do reCAPTCHA aparece por cima do painel). 1.0.3 (20/12/2026: ao salvar, confirmação no painel com "Só neste lugar / Em todo o site" e o reCAPTCHA do formulário para marcar; pedidos do Alberto 15h41). 1.0.2 (20/12/2026: botão "Copiar todos" na lista de Pedidos). 1.0.1 (17/12/2026): a ferramenta e as camadas de ajuste levam a classe
   tema-escuro, que o script do tema do site deixa de lado (antes, no tema claro, ele repintava os botões
   e o painel); a dica "Toque na foto" passa para baixo, longe do menu do site.
   1.0.0 (16/12/2026; pedido do Alberto às 23h17)
   Ferramenta interna da página escondida /reenquadrar do espelho (was-mirror.webflow.io).
   1. Abre qualquer página do site num quadro (mesma origem), com o layout real, na largura escolhida.
   2. No modo "Escolher foto", um toque numa foto (img ou imagem de fundo) abre o ajuste: arrastar move a
      foto dentro do quadro dela; pinça, roda do mouse ou a barra dão zoom. A própria página mostra o
      resultado na hora; a parte da foto que fica de fora aparece esmaecida em volta do quadro.
   3. "Salvar pedido" grava o pedido no formulário "Contato do Site" desta página (a mensagem começa por
      [REENQUADRAR v1] e traz um JSON). O Claude lê os pedidos pela API do Webflow e aplica.
   Só funciona em *.webflow.io; no domínio oficial não faz nada.
   ?teste=1 no endereço da página: não envia nada, mostra na tela o pedido que seria enviado.
   Documentação: repo was-mapa-dados, v1/reenquadrar/LEIA.md. */
(function () {
  'use strict';
  if (window.__rqIniciado) return;
  window.__rqIniciado = true;

  var V = '1.0.11';
  var ESPELHO = /\.webflow\.io$/i.test(location.hostname);
  var TESTE = /[?&]teste=1(&|$)/.test(location.search);
  var ZMAX = 4;
  var P_IMG = ['object-fit', 'object-position', 'transform', 'transform-origin', 'clip-path', '-webkit-clip-path', 'transition'];
  var P_BG = ['background-size', 'background-position', 'transition'];

  var LS = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };
  function $(s, r) { return (r || document).querySelector(s); }
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function num(v) { var n = parseFloat(v); return isFinite(n) ? n : 0; }
  function f1(n) { return String(Math.round(n * 10) / 10); }
  function r4(n) { return Math.round(n * 10000) / 10000; }
  function pct(n) { return (Math.round(n * 100000) / 1000) + '%'; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function hora(d) { d = d || new Date(); var h = d.getHours(), m = d.getMinutes(); return (h < 10 ? '0' : '') + h + 'h' + (m < 10 ? '0' : '') + m; }
  function dia(d) { d = d || new Date(); return d.getDate() + '/' + (d.getMonth() + 1); }
  function rid() { return Math.random().toString(36).slice(2, 8); }

  /* ---------- estilos da ferramenta (página de fora) ---------- */
  var CSS_APP = [
    '#rq-app{position:fixed;left:0;top:0;right:0;bottom:0;z-index:2147483600;display:flex;flex-direction:column;background:#0b0f14;color:#e9edf2;font:15px/1.4 Lato,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%;text-align:left}',
    '#rq-app *{box-sizing:border-box}',
    '#rq-app button,#rq-app input,#rq-app output{font:inherit;color:inherit;margin:0}',
    '#rq-app [hidden]{display:none!important}',
    '#rq-top{flex:none;padding:8px 10px;background:#11161d;border-bottom:1px solid #263040;display:flex;flex-direction:column;gap:8px}',
    '#rq-app .rq-l{display:flex;align-items:center;gap:8px;min-width:0}',
    '#rq-app .rq-wrap{flex-wrap:wrap}',
    '#rq-app .rq-sp{flex:1}',
    '#rq-app .rq-tt{font:700 15px/1.2 Montserrat,system-ui,sans-serif;letter-spacing:.02em;color:#fff}',
    '#rq-app .rq-tag{font-size:11px;line-height:1;padding:4px 6px;border-radius:4px;background:#b90000;color:#fff;text-transform:uppercase;letter-spacing:.06em}',
    '#rq-app .rq-tag.rq-t2{background:#2a6df4}',
    '#rq-end{flex:1;min-width:0;height:40px;padding:0 10px;border:1px solid #3a4350;border-radius:8px;background:#0b0f14;color:#fff;font-size:16px}',
    '#rq-app .rq-b{height:40px;padding:0 14px;border:1px solid #3a4350;border-radius:8px;background:#1a212b;color:#e9edf2;cursor:pointer;white-space:nowrap;line-height:38px}',
    '#rq-app .rq-b:disabled{opacity:.5;cursor:default}',
    '#rq-app .rq-mini{height:32px;line-height:30px;padding:0 10px;font-size:13px}',
    '#rq-app .rq-q{width:44px;padding:0;font-size:22px;text-align:center}',
    '#rq-app .rq-pri{background:#b90000;border-color:#b90000;color:#fff;font-weight:700}',
    '#rq-app .rq-seg{display:inline-flex;border:1px solid #3a4350;border-radius:8px;overflow:hidden;flex:none}',
    '#rq-app .rq-seg button{height:34px;padding:0 10px;border:0;background:transparent;color:#cfd5db;cursor:pointer;font-size:13px}',
    '#rq-app .rq-seg button+button{border-left:1px solid #3a4350}',
    '#rq-app .rq-seg button.on{background:#e9edf2;color:#0b0f14;font-weight:700}',
    '#rq-palco{flex:1;position:relative;overflow:hidden;background:#05070a}',
    '#rq-escala{position:absolute;left:0;top:0;transform-origin:0 0}',
    '#rq-if{display:block;border:0;background:#fff;width:100%;height:100%}',
    '#rq-dica{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);background:rgba(17,22,29,.92);color:#fff;border:1px solid #3a4350;border-radius:20px;padding:6px 14px;font-size:14px;pointer-events:none;white-space:nowrap;max-width:94%;overflow:hidden;text-overflow:ellipsis}',
    '#rq-painel{position:absolute;left:0;right:0;bottom:0;padding:10px;background:rgba(17,22,29,.97);border-top:1px solid #263040;display:flex;flex-direction:column;gap:8px;z-index:3}',
    '#rq-app .rq-info{font-size:13px;color:#cfd5db;justify-content:space-between}',
    '#rq-nome{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0}',
    '#rq-num{flex:none;font-variant-numeric:tabular-nums;color:#fff}',
    '#rq-nota{font-size:13px;color:#ffcf70}',
    '#rq-conf{display:flex;flex-direction:column;gap:8px;padding:8px 0 0;border-top:1px solid #263040}',
    '#rq-conf[hidden]{display:none}',
    '#rq-app .rq-l[hidden]{display:none!important}',
    '#rq-conf .rq-ct{font-size:14px;color:#fff;font-weight:700}',
    '#rq-conf .rq-cr{font-size:13px;color:#cfd5db}',
    '#rq-cap-slot{width:304px;height:78px;max-width:100%}',
    '#rq-cap-slot[hidden]{display:none}',
    '#rq-z,#rq-r{display:none!important}','.rq-dz{flex:1;min-width:0;font-size:12px;line-height:1.3;color:#cfd5db;padding:0 4px}',
    '#rq-zv,#rq-rv{flex:none;width:52px;text-align:right;font-variant-numeric:tabular-nums}','#rq-r{flex:1;min-width:0;height:40px;accent-color:#2a6df4}','#rq-rot-l.off{opacity:.45;pointer-events:none}','#rq-ol .rq-x{margin-left:6px;min-width:30px;padding:0 8px}',
    '#rq-obs{flex:1;min-width:160px;height:34px;padding:0 10px;border:1px solid #3a4350;border-radius:8px;background:#0b0f14;color:#fff;font-size:16px}',
    '#rq-app .rq-acoes{justify-content:flex-end}','#rq-app .rq-nav{flex:none;min-width:40px;padding:0 10px;font-size:18px}',
    '#rq-app .rq-acoes .rq-pri{flex:1;max-width:260px}',
    '#rq-lista{position:absolute;right:8px;top:8px;width:min(560px,calc(100% - 16px));max-height:70%;overflow:auto;background:#11161d;border:1px solid #3a4350;border-radius:10px;padding:10px;z-index:4;box-shadow:0 10px 30px rgba(0,0,0,.5)}',
    '#rq-ol{margin:8px 0 0;padding:0 0 0 20px;font-size:13px;color:#cfd5db}',
    '#rq-ol li{margin:0 0 8px}',
    '#rq-ol .ok{color:#7ddc8a}#rq-ol .er{color:#ff8a80}',
    '#rq-app .rq-pq{font-size:12px;color:#9aa3ad;margin:6px 0 0}',
    '#rq-teste{position:absolute;left:8px;right:8px;top:8px;max-height:60%;overflow:auto;background:#000;color:#9fe;border:1px solid #2a6df4;border-radius:8px;padding:10px;font:12px/1.4 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap;word-break:break-all;z-index:5;margin:0}',
    '#rq-toast{position:fixed;left:50%;top:12px;transform:translateX(-50%) translateY(-140%);transition:transform .25s;background:#fff;color:#0b0f14;border-radius:22px;padding:8px 16px;font-size:14px;font-weight:700;z-index:2147483601;box-shadow:0 6px 20px rgba(0,0,0,.4);max-width:92%;text-align:center}',
    '#rq-toast.on{transform:translateX(-50%) translateY(0)}',
    '#rq-fora{margin:auto;max-width:520px;padding:24px;font-size:16px;line-height:1.5;color:#cfd5db}',
    '@media (max-width:520px){#rq-app .rq-seg button{padding:0 8px;font-size:12px}}'
  ].join('\n');

  /* ---------- estilos injetados na página do quadro ---------- */
  var LINHA = 'rgba(255,255,255,.55)';
  var CSS_IF = [
    '.rq-hover{outline:3px solid #ff3b30!important;outline-offset:-3px!important;cursor:crosshair!important}',
    '#rq-camada{position:fixed;z-index:2147483646;touch-action:none;cursor:grab;box-shadow:0 0 0 3px #ff3b30,0 0 0 4px rgba(0,0,0,.55);' +
      'background-image:linear-gradient(to right,transparent calc(33.333% - 1px),' + LINHA + ' calc(33.333% - 1px),' + LINHA + ' 33.333%,transparent 33.333%,transparent calc(66.666% - 1px),' + LINHA + ' calc(66.666% - 1px),' + LINHA + ' 66.666%,transparent 66.666%),' +
      'linear-gradient(to bottom,transparent calc(33.333% - 1px),' + LINHA + ' calc(33.333% - 1px),' + LINHA + ' 33.333%,transparent 33.333%,transparent calc(66.666% - 1px),' + LINHA + ' calc(66.666% - 1px),' + LINHA + ' 66.666%,transparent 66.666%);' +
      '-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}',
    '#rq-camada.rq-arr{cursor:grabbing}','#rq-camada .rq-al{position:absolute;z-index:3;box-sizing:border-box;touch-action:none;background:#fff;border:2px solid #ff3b30;border-radius:4px;box-shadow:0 0 0 1px rgba(0,0,0,.65),0 2px 6px rgba(0,0,0,.45)}','#rq-camada .rq-al::before{content:"";position:absolute;inset:-12px}','#rq-camada .rq-al[data-h=n],#rq-camada .rq-al[data-h=s]{left:50%;width:44px;height:12px;margin-left:-22px;cursor:ns-resize}','#rq-camada .rq-al[data-h=n]{top:-7px}#rq-camada .rq-al[data-h=s]{bottom:-7px}','#rq-camada .rq-al[data-h=e],#rq-camada .rq-al[data-h=w]{top:50%;width:12px;height:44px;margin-top:-22px;cursor:ew-resize}','#rq-camada .rq-al[data-h=e]{right:-7px}#rq-camada .rq-al[data-h=w]{left:-7px}','#rq-camada .rq-ar{position:absolute;z-index:3;width:30px;height:30px;border-radius:50%;background:#2a6df4;color:#fff;border:2px solid #fff;box-shadow:0 0 0 1px rgba(0,0,0,.65),0 2px 6px rgba(0,0,0,.45);font:700 17px/26px system-ui,sans-serif;text-align:center;cursor:alias;touch-action:none;box-sizing:border-box}','#rq-camada .rq-ar::before{content:"";position:absolute;inset:-10px}','#rq-camada .rq-ar[data-h=nw]{left:-26px;top:-26px}#rq-camada .rq-ar[data-h=ne]{right:-26px;top:-26px}#rq-camada .rq-ar[data-h=se]{right:-26px;bottom:-26px}#rq-camada .rq-ar[data-h=sw]{left:-26px;bottom:-26px}','#rq-camada.rq-semrot .rq-ar{display:none}',
    '#rq-fantasma{position:fixed;z-index:2147483645;pointer-events:none;opacity:.42;max-width:none!important;max-height:none!important;min-width:0!important;min-height:0!important;margin:0!important;padding:0!important;border:0!important;transform:none!important;object-fit:fill!important;filter:none!important}'
  ].join('\n');

  /* ---------- estado ---------- */
  var app, palco, escala, ifr, endInput, painel, dica, toastEl, listaEl;
  var iWin = null, iDoc = null;
  var modo = 'escolher';
  var larg = LS.get('rq-larg', 0);
  var onde = 'aqui';
  var sel = null;           // foto em ajuste
  var camada = null, fantasma = null;
  var hoverEl = null;
  var pedidos = LS.get('rq-pedidos', []);
  var toastT = null;

  function toast(msg, ms) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.classList.add('on');
    clearTimeout(toastT);
    toastT = setTimeout(function () { toastEl.classList.remove('on'); }, ms || 3200);
  }

  /* ---------- montagem da página ---------- */
  function montar() {
    var st = document.createElement('style');
    st.id = 'rq-estilo';
    st.textContent = CSS_APP;
    document.head.appendChild(st);
    app = document.createElement('div');
    app.id = 'rq-app';
    app.className = 'tema-escuro';
    if (!ESPELHO) {
      app.innerHTML = '<div id="rq-fora"><b>Ferramenta interna.</b><br>Esta página só funciona no espelho do site (was-mirror.webflow.io).</div>';
      document.body.appendChild(app);
      return false;
    }
    app.innerHTML =
      '<header id="rq-top">' +
        '<div class="rq-l"><span class="rq-tt">Reenquadrar fotos</span><span class="rq-tag">espelho</span>' + (TESTE ? '<span class="rq-tag rq-t2">teste</span>' : '') +
        '<span class="rq-sp"></span><button type="button" class="rq-b rq-mini" id="rq-lista-b">Pedidos <b id="rq-n">0</b></button></div>' +
        '<form id="rq-ir" class="rq-l" autocomplete="off"><button type="button" class="rq-b rq-nav" id="rq-volta" aria-label="Voltar" title="Voltar">←</button><button type="button" class="rq-b rq-nav" id="rq-avanca" aria-label="Avançar" title="Avançar">→</button><input id="rq-end" type="text" inputmode="url" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="go" placeholder="Endereço da página, ex.: /mundo-was/auroras" aria-label="Endereço da página"><button class="rq-b" type="submit">Abrir</button></form>' +
        '<div class="rq-l rq-wrap">' +
          '<div class="rq-seg" id="rq-larg" role="group" aria-label="Largura da página"><button type="button" data-w="0">Este aparelho</button><button type="button" data-w="390">Celular</button><button type="button" data-w="820">Tablet</button><button type="button" data-w="1440">Computador</button></div>' +
          '<div class="rq-seg" id="rq-modo" role="group" aria-label="Modo"><button type="button" data-m="escolher" class="on">Escolher foto</button><button type="button" data-m="navegar">Navegar</button></div>' +
        '</div>' +
      '</header>' +
      '<main id="rq-palco">' +
        '<div id="rq-escala"><iframe id="rq-if" title="Página do site"></iframe></div>' +
        '<div id="rq-dica">Toque na foto que quer reenquadrar</div>' +
        '<section id="rq-painel" hidden>' +
          '<div class="rq-l rq-info"><span id="rq-nome"></span><span id="rq-num"></span></div>' +
          '<div id="rq-nota" hidden></div>' +
          '<div class="rq-l"><button type="button" class="rq-b rq-q" id="rq-menos" aria-label="Menos zoom">\u2212</button><span class="rq-dz">Arraste as alças das bordas da moldura</span><input id="rq-z" type="range" min="100" max="' + (ZMAX * 100) + '" step="1" value="100" aria-label="Zoom"><button type="button" class="rq-b rq-q" id="rq-mais" aria-label="Mais zoom">+</button><output id="rq-zv">100%</output></div>' +
          '<div class="rq-l" id="rq-rot-l"><button type="button" class="rq-b rq-q" id="rq-rmenos" aria-label="Girar para a esquerda" title="Girar 0,5° para a esquerda">\u21ba</button><span class="rq-dz">Arraste as setas dos cantos da moldura</span><input id="rq-r" type="range" min="-150" max="150" step="1" value="0" aria-label="Rotação"><button type="button" class="rq-b rq-q" id="rq-rmais" aria-label="Girar para a direita" title="Girar 0,5° para a direita">\u21bb</button><output id="rq-rv">0°</output></div>' +
          '<div class="rq-l rq-wrap"><div class="rq-seg" id="rq-onde" role="group" aria-label="Onde aplicar"><button type="button" data-a="aqui" class="on">Só neste lugar</button><button type="button" data-a="site">Em todo o site</button></div><input id="rq-obs" type="text" maxlength="300" placeholder="Observação (opcional)"></div>' +
          '<div class="rq-l rq-acoes"><button type="button" class="rq-b" id="rq-orig">Original</button><button type="button" class="rq-b" id="rq-canc">Cancelar</button><button type="button" class="rq-b" id="rq-link" hidden>Abrir o link →</button><button type="button" class="rq-b rq-pri" id="rq-salv">Salvar pedido</button></div>' +
          '<div id="rq-conf" hidden><span class="rq-ct">Confirme o pedido</span><span class="rq-cr" id="rq-resumo"></span>' +
          '<div class="rq-l rq-wrap"><span class="rq-cr">Aplicar:</span><div class="rq-seg" id="rq-onde2" role="group" aria-label="Onde aplicar"><button type="button" data-a="aqui">Só neste lugar</button><button type="button" data-a="site">Em todo o site</button></div></div>' +
          '<span class="rq-cr" id="rq-cap-txt" hidden>Marque “Não sou um robô” e toque em Enviar.</span><div id="rq-cap-slot" hidden></div><div class="rq-l" id="rq-semcap-l" hidden><button type="button" class="rq-b rq-mini" id="rq-semcap">A caixa não apareceu? Guardar e copiar o pedido</button></div>' +
          '<div class="rq-l rq-acoes"><button type="button" class="rq-b" id="rq-voltar">Voltar</button><button type="button" class="rq-b rq-pri" id="rq-enviar">Enviar pedido</button></div></div>' +
        '</section>' +
        '<div id="rq-lista" hidden><div class="rq-l"><b>Pedidos salvos neste aparelho</b><span class="rq-sp"></span><button type="button" class="rq-b rq-mini rq-pri" id="rq-copiar-todos">Copiar todos</button><button type="button" class="rq-b rq-mini" id="rq-limpar">Limpar lista</button><button type="button" class="rq-b rq-mini" id="rq-lista-x">Fechar</button></div><ol id="rq-ol"></ol><p class="rq-pq">Cole os pedidos na conversa com o Claude. Apague (×) os que já mandou. Esta lista fica só neste aparelho.</p></div>' +
        '<pre id="rq-teste" hidden></pre>' +
      '</main>' +
      '<div id="rq-toast" role="status" aria-live="polite"></div>';
    document.body.appendChild(app);
    palco = $('#rq-palco'); escala = $('#rq-escala'); ifr = $('#rq-if'); endInput = $('#rq-end');
    painel = $('#rq-painel'); dica = $('#rq-dica'); toastEl = $('#rq-toast'); listaEl = $('#rq-lista');
    return true;
  }

  /* ---------- largura e escala do quadro ---------- */
  function marcarSeg(grupo, attr, valor) {
    [].forEach.call(grupo.querySelectorAll('button'), function (b) { b.classList.toggle('on', b.getAttribute(attr) === String(valor)); });
  }
  function ajustarEscala() {
    var W = palco.clientWidth, H = palco.clientHeight;
    if (!W || !H) return;
    if (!larg || larg <= W) {
      var w = larg || W;
      escala.style.transform = 'none';
      escala.style.width = w + 'px';
      escala.style.height = H + 'px';
      escala.style.left = Math.max(0, Math.round((W - w) / 2)) + 'px';
      escala.__k = 1;
    } else {
      var k = W / larg;
      escala.style.transform = 'scale(' + k + ')';
      escala.style.width = larg + 'px';
      escala.style.height = (H / k) + 'px';
      escala.style.left = '0px';
      escala.__k = k;
    }
  }

  /* ---------- navegação no quadro ---------- */
  function normalizar(v) {
    v = (v || '').trim();
    if (!v) return '/';
    var p;
    try { var u = new URL(v, location.origin); p = u.pathname + u.search + u.hash; } catch (e) { p = v.charAt(0) === '/' ? v : '/' + v; }
    if (p.split(/[?#]/)[0].replace(/\/+$/, '') === location.pathname.replace(/\/+$/, '')) return '/';
    return p;
  }
  function abrir(v) {
    if (sel) cancelar();
    var p = normalizar(v);
    endInput.value = p;
    LS.set('rq-ultima', p);
    ifr.src = p;
  }
  function aoCarregar() {
    sel = null; camada = null; fantasma = null; hoverEl = null;
    painel.hidden = true;
    var w, d;
    try { w = ifr.contentWindow; d = w.document; if (!d || !d.documentElement) throw 0; } catch (e) { iWin = iDoc = null; toast('Esta página é de fora do site; a ferramenta só ajusta fotos do site.', 4000); atualizarDica(); return; }
    if (w.location.host !== location.host) { iWin = iDoc = null; toast('Esta página é de fora do site.', 3500); atualizarDica(); return; }
    iWin = w; iDoc = d;
    endInput.value = w.location.pathname + w.location.search + w.location.hash;
    LS.set('rq-ultima', endInput.value);
    try { var qs = new URLSearchParams(location.search); qs.set('p', endInput.value); history.replaceState(null, '', location.pathname + '?' + qs.toString().replace(/%2F/gi, '/')); } catch (x) {}
    var st = d.createElement('style'); st.id = 'rq-estilo-if'; st.textContent = CSS_IF; (d.head || d.documentElement).appendChild(st);
    w.addEventListener('click', aoClicarIf, true);
    w.addEventListener('pointermove', aoMoverIf, true);
    w.addEventListener('scroll', agendar, true);
    w.addEventListener('resize', agendar);
    atualizarDica();
  }
  var agendado = false;
  function agendar() { if (agendado || !sel) return; agendado = true; (iWin || window).requestAnimationFrame(function () { agendado = false; posicionar(); }); }
  setInterval(function () { if (sel) posicionar(); }, 400);

  function atualizarDica() {
    if (!iDoc) { dica.hidden = false; dica.textContent = 'Abra uma página do site'; return; }
    if (modo === 'navegar') { dica.hidden = false; dica.textContent = 'Modo navegar: os links funcionam'; return; }
    dica.hidden = !!sel;
    dica.textContent = 'Toque numa foto para reenquadrar · links e botões funcionam';
  }

  var linkSel = '';
  function irLink(a, ev) {
    var h = a.getAttribute('href') || '';
    if (!h || h.charAt(0) === '#' || /^(javascript|mailto|tel):/i.test(h)) return;
    var u; try { u = new URL(a.href, iWin.location.href); } catch (e) { return; }
    if (u.host !== location.host) { if (ev) { ev.preventDefault(); ev.stopImmediatePropagation(); } toast('Este link é de fora do site.'); return; }
    if (ev) { ev.preventDefault(); ev.stopImmediatePropagation(); }
    if (u.pathname.replace(/\/+$/, '') === location.pathname.replace(/\/+$/, '')) return;
    iWin.location.href = u.href;
  }
  function aoClicarIf(ev) {
    var a;
    if (modo === 'navegar') {
      a = ev.target && ev.target.closest ? ev.target.closest('a[href]') : null;
      if (a && /^(_top|_parent|_blank)$/i.test(a.getAttribute('target') || '')) {
        var u; try { u = new URL(a.href, iWin.location.href); } catch (e) { return; }
        if (u.host === location.host) { ev.preventDefault(); ev.stopImmediatePropagation(); iWin.location.href = u.href; }
      }
      return;
    }
    if (camada && (ev.target === camada || camada.contains(ev.target))) return;
    if (sel) { ev.preventDefault(); ev.stopImmediatePropagation(); cancelar(); toast('Ajuste cancelado (toque fora da foto).'); return; }
    a = ev.target && ev.target.closest ? ev.target.closest('a[href]') : null;
    var c = candidato(ev.clientX, ev.clientY);
    if (!c) {
      /* 1.0.7: sem foto aqui, o clique segue para o site: links levam à página, botões e menus funcionam */
      if (a) irLink(a, ev);
      return;
    }
    ev.preventDefault();
    ev.stopImmediatePropagation();
    linkSel = a ? a.href : '';
    selecionar(c);
  }
  function aoMoverIf(ev) {
    if (modo !== 'escolher' || sel || ev.pointerType !== 'mouse' || !iDoc) return;
    var c = candidato(ev.clientX, ev.clientY), e = c ? c.el : null;
    if (e !== hoverEl) {
      if (hoverEl) hoverEl.classList.remove('rq-hover');
      hoverEl = e;
      if (e) e.classList.add('rq-hover');
    }
  }
  function tirarHover() { if (hoverEl) { hoverEl.classList.remove('rq-hover'); hoverEl = null; } }

  /* ---------- achar a foto sob o dedo ---------- */
  function partir(s) {
    var out = [], prof = 0, ini = 0;
    for (var i = 0; i < s.length; i++) {
      var ch = s.charAt(i);
      if (ch === '(') prof++;
      else if (ch === ')') prof--;
      else if (ch === ',' && !prof) { out.push(s.slice(ini, i).trim()); ini = i + 1; }
    }
    out.push(s.slice(ini).trim());
    return out;
  }
  function listaN(s, n) { var l = partir(s || ''), out = []; for (var i = 0; i < n; i++) out.push(l[i % l.length]); return out; }
  function testar(e) {
    if (!e || e.nodeType !== 1) return null;
    if (e.id === 'rq-camada' || e.id === 'rq-fantasma') return null;
    var cs = iWin.getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none' || num(cs.opacity) === 0) return null;
    if (e.clientWidth < 40 || e.clientHeight < 30) return null;
    if (e.tagName === 'IMG') {
      var src = e.currentSrc || e.src || '';
      if (!src || /\.svg(\?|#|$)/i.test(src) || /^data:/i.test(src)) return null;
      return { el: e, tipo: 'img', url: src };
    }
    var bg = cs.backgroundImage;
    if (!bg || bg === 'none' || bg.indexOf('url(') < 0) return null;
    var cam = partir(bg);
    for (var i = 0; i < cam.length; i++) {
      var m = /^url\((['"]?)(.*)\1\)$/.exec(cam[i]);
      if (m) {
        if (/\.svg(\?|#|$)/i.test(m[2]) || /^data:/i.test(m[2])) return null;
        if (cs.backgroundAttachment === 'fixed') return null;
        return { el: e, tipo: 'fundo', url: m[2], camada: i, n: cam.length };
      }
    }
    return null;
  }
  function candidato(x, y) {
    var lista = iDoc.elementsFromPoint ? iDoc.elementsFromPoint(x, y) : [iDoc.elementFromPoint(x, y)];
    for (var i = 0; i < lista.length; i++) {
      var e = lista[i];
      if (!e || e === iDoc.documentElement || e === iDoc.body) continue;
      var c = testar(e);
      if (c) return c;
    }
    /* fotos com pointer-events:none não aparecem acima: procura nas imagens da página */
    var melhor = null, area = Infinity, imgs = iDoc.images;
    for (var j = 0; j < imgs.length; j++) {
      var r = imgs[j].getBoundingClientRect();
      if (x >= r.left && x <= r.right && y >= r.top && y <= r.bottom) {
        var c2 = testar(imgs[j]);
        if (c2 && r.width * r.height < area) { area = r.width * r.height; melhor = c2; }
      }
    }
    return melhor;
  }
  function tamanhoReal(url) {
    return new Promise(function (ok) {
      var im = new Image(), t = setTimeout(function () { ok(null); }, 10000);
      im.onload = function () { clearTimeout(t); ok(im.naturalWidth && im.naturalHeight ? [im.naturalWidth, im.naturalHeight] : null); };
      im.onerror = function () { clearTimeout(t); ok(null); };
      im.src = url;
    });
  }

  /* ---------- geometria ---------- */
  function medir(st) {
    var e = st.el, cs = iWin.getComputedStyle(e), r;
    if (st.zAp > 1.0005 || st.rAp) {
      /* 1.0.9: mede o quadro sem o nosso zoom/giro */
      var tv = e.style.getPropertyValue('transform'), tp = e.style.getPropertyPriority('transform');
      e.style.setProperty('transform', st.tBase && st.tBase !== 'none' ? st.tBase : 'none', 'important');
      r = e.getBoundingClientRect();
      e.style.setProperty('transform', tv, tp);
    } else r = e.getBoundingClientRect();
    var x = r.left, y = r.top;
    var bl = num(cs.borderLeftWidth), bt = num(cs.borderTopWidth);
    if (st.tipo === 'img') {
      var pl = num(cs.paddingLeft), pt = num(cs.paddingTop), pr = num(cs.paddingRight), pb = num(cs.paddingBottom);
      return { x: x + bl + pl, y: y + bt + pt, w: e.clientWidth - pl - pr, h: e.clientHeight - pt - pb };
    }
    return { x: x + bl, y: y + bt, w: e.clientWidth, h: e.clientHeight };
  }
  function geo(st) {
    var s = Math.max(st.bw / st.iw, st.bh / st.ih) * st.z, W = st.iw * s, H = st.ih * s;
    return { s: s, W: W, H: H, dx: (st.bw - W) * st.px, dy: (st.bh - H) * st.py };
  }
  function lerPos(pos, folgaX, folgaY) {
    var p = String(pos || '50% 50%').trim().split(/\s+/);
    if (p.length === 1) p.push('50%');
    function um(v, folga) {
      if (/%$/.test(v)) return clamp(num(v) / 100, 0, 1);
      if (/px$/.test(v)) return Math.abs(folga) > 0.5 ? clamp(num(v) / folga, 0, 1) : 0.5;
      if (v === 'left' || v === 'top') return 0;
      if (v === 'right' || v === 'bottom') return 1;
      return 0.5;
    }
    return [um(p[0], folgaX), um(p[1], folgaY)];
  }
  function mover(ddx, ddy) {
    var st = sel, g = geo(st), fx = st.bw - g.W, fy = st.bh - g.H;
    if (fx < -0.5) st.px = clamp((g.dx + ddx) / fx, 0, 1);
    if (fy < -0.5) st.py = clamp((g.dy + ddy) / fy, 0, 1);
    aplicar();
  }
  function zoomEm(z, cx, cy) {
    var st = sel, g = geo(st);
    var ix = (cx - g.dx) / g.s, iy = (cy - g.dy) / g.s;
    st.z = clamp(z, zMinRot(st, st.r || 0), ZMAX);
    var g2 = geo(st), fx = st.bw - g2.W, fy = st.bh - g2.H;
    var dx = clamp(cx - ix * g2.s, fx, 0), dy = clamp(cy - iy * g2.s, fy, 0);
    if (fx < -0.5) st.px = clamp(dx / fx, 0, 1);
    if (fy < -0.5) st.py = clamp(dy / fy, 0, 1);
    aplicar();
  }

  /* ---------- estilos na foto real ---------- */
  function guardar(e, props) { var o = {}; props.forEach(function (p) { o[p] = [e.style.getPropertyValue(p), e.style.getPropertyPriority(p)]; }); return o; }
  function restaurar(e, o, so) {
    (so || Object.keys(o)).forEach(function (p) { e.style.removeProperty(p); if (o[p] && o[p][0]) e.style.setProperty(p, o[p][0], o[p][1]); });
  }
  function setI(e, p, v) { e.style.setProperty(p, v, 'important'); }
  /* 1.0.9: rotação. Pontos do quadro levados ao espaço local da foto (inverso de: origem O, escala z, giro r) */
  function rotPts(st, z, r) {
    var e = st.el, ew = e.offsetWidth || st.bw, eh = e.offsetHeight || st.bh;
    var ox = st.px * ew, oy = st.py * eh, a = -r * Math.PI / 180, c = Math.cos(a), s2 = Math.sin(a);
    return [[0, 0], [ew, 0], [ew, eh], [0, eh]].map(function (p) {
      var x = p[0] - ox, y = p[1] - oy;
      return [ox + (x * c - y * s2) / z, oy + (x * s2 + y * c) / z];
    }).concat([[ew, eh]]);
  }
  function cobre(st, z, r) {
    var pts = rotPts(st, z, r), ew = pts[4][0], eh = pts[4][1];
    for (var i = 0; i < 4; i++) { var p = pts[i]; if (p[0] < -0.5 || p[1] < -0.5 || p[0] > ew + 0.5 || p[1] > eh + 0.5) return false; }
    return true;
  }
  function zMinRot(st, r) {
    if (!r || st.tipo !== 'img') return 1;
    var z = 1; while (z < ZMAX && !cobre(st, z, r)) z *= 1.004;
    return Math.min(z, ZMAX);
  }
  function aplicar() {
    var st = sel, e = st.el;
    st.mexeu = true;
    setI(e, 'transition', 'none');
    if (st.tipo === 'img') {
      var X = f1(st.px * 100) + '%', Y = f1(st.py * 100) + '%';
      setI(e, 'object-fit', 'cover');
      setI(e, 'object-position', X + ' ' + Y);
      var rr = st.r || 0;
      if (rr) { var zm = zMinRot(st, rr); if (st.z < zm) st.z = zm; }
      if (st.z > 1.0005 || rr) {
        setI(e, 'transform-origin', X + ' ' + Y);
        setI(e, 'transform', (st.tBase && st.tBase !== 'none' ? st.tBase + ' ' : '') + (rr ? 'rotate(' + rr.toFixed(2) + 'deg) ' : '') + 'scale(' + st.z.toFixed(4) + ')');
        var ins;
        if (rr) { ins = 'polygon(' + rotPts(st, st.z, rr).slice(0, 4).map(function (p) { return (Math.round(p[0] * 10) / 10) + 'px ' + (Math.round(p[1] * 10) / 10) + 'px'; }).join(',') + ')'; }
        else { var k = 1 - 1 / st.z; ins = 'inset(' + pct(st.py * k) + ' ' + pct((1 - st.px) * k) + ' ' + pct((1 - st.py) * k) + ' ' + pct(st.px * k) + ')'; }
        setI(e, 'clip-path', ins);
        setI(e, '-webkit-clip-path', ins);
        st.zAp = Math.max(st.z, 1.001); st.pxAp = st.px; st.pyAp = st.py; st.rAp = rr;
      } else {
        restaurar(e, st.orig, ['transform', 'transform-origin', 'clip-path', '-webkit-clip-path']);
        st.zAp = 0; st.rAp = 0;
      }
    } else {
      var g = geo(st), sz = st.sizes.slice(), ps = st.poss.slice();
      sz[st.camada] = (Math.round(g.W * 100) / 100) + 'px ' + (Math.round(g.H * 100) / 100) + 'px';
      ps[st.camada] = (Math.round(g.dx * 100) / 100) + 'px ' + (Math.round(g.dy * 100) / 100) + 'px';
      setI(e, 'background-size', sz.join(', '));
      setI(e, 'background-position', ps.join(', '));
    }
    posicionar();
    numeros();
  }

  /* ---------- camada de gestos e foto esmaecida ---------- */
  function montarCamadas() {
    var d = iDoc;
    fantasma = d.createElement('img');
    fantasma.id = 'rq-fantasma';
    fantasma.className = 'tema-escuro';
    fantasma.alt = '';
    fantasma.decoding = 'async';
    fantasma.src = sel.url;
    camada = d.createElement('div');
    camada.id = 'rq-camada';
    camada.className = 'tema-escuro';
    camada.setAttribute('aria-label', 'Arraste para mover a foto; use dois dedos para zoom');
    d.documentElement.appendChild(fantasma);
    d.documentElement.appendChild(camada);
    /* 1.0.11: alças tipo Lightroom */
    if (sel.tipo !== 'img') camada.classList.add('rq-semrot');
    ['n', 'e', 's', 'w', 'nw', 'ne', 'se', 'sw'].forEach(function (h) {
      var a = d.createElement('div');
      a.className = h.length === 1 ? 'rq-al' : 'rq-ar';
      a.setAttribute('data-h', h);
      a.title = h.length === 1 ? 'Arraste para dar zoom' : 'Arraste para girar';
      if (h.length === 2) a.textContent = (h === 'nw' || h === 'se') ? '\u21bb' : '\u21ba';
      var ini = null;
      function centro() { var q = medir(sel); return { x: q.x + sel.bw / 2, y: q.y + sel.bh / 2 }; }
      a.addEventListener('pointerdown', function (ev) {
        if (!sel) return;
        ev.preventDefault(); ev.stopPropagation();
        try { a.setPointerCapture(ev.pointerId); } catch (x) {}
        var c = centro();
        ini = { c: c, z: sel.z, r: sel.r || 0,
          d: Math.max(12, h === 'e' || h === 'w' ? Math.abs(ev.clientX - c.x) : Math.abs(ev.clientY - c.y)),
          ang: Math.atan2(ev.clientY - c.y, ev.clientX - c.x) };
        camada.classList.add('rq-arr');
      });
      a.addEventListener('pointermove', function (ev) {
        if (!ini || !sel) return;
        ev.preventDefault(); ev.stopPropagation();
        if (h.length === 1) {
          var d1 = Math.max(12, h === 'e' || h === 'w' ? Math.abs(ev.clientX - ini.c.x) : Math.abs(ev.clientY - ini.c.y));
          zoomEm(ini.z * d1 / ini.d, sel.bw / 2, sel.bh / 2);
        } else if (sel.tipo === 'img') {
          var da = Math.atan2(ev.clientY - ini.c.y, ev.clientX - ini.c.x) - ini.ang;
          while (da > Math.PI) da -= 2 * Math.PI; while (da < -Math.PI) da += 2 * Math.PI;
          sel.r = clamp(Math.round((ini.r + da * 180 / Math.PI) * 10) / 10, -15, 15);
          var zm = zMinRot(sel, sel.r); if (sel.z < zm) sel.z = zm;
          aplicar();
        }
      });
      function solta(ev) { ini = null; try { a.releasePointerCapture(ev.pointerId); } catch (x) {} if (camada) camada.classList.remove('rq-arr'); }
      a.addEventListener('pointerup', solta);
      a.addEventListener('pointercancel', solta);
      camada.appendChild(a);
    });
    var ptrs = {};
    function dist(a, b) { return Math.sqrt((a.x - b.x) * (a.x - b.x) + (a.y - b.y) * (a.y - b.y)); }
    camada.addEventListener('pointerdown', function (ev) {
      ev.preventDefault();
      try { camada.setPointerCapture(ev.pointerId); } catch (x) {}
      ptrs[ev.pointerId] = { x: ev.clientX, y: ev.clientY };
      camada.classList.add('rq-arr');
    });
    camada.addEventListener('pointermove', function (ev) {
      var p = ptrs[ev.pointerId];
      if (!p || !sel) return;
      ev.preventDefault();
      var ids = Object.keys(ptrs);
      if (ids.length === 1) {
        var ddx = ev.clientX - p.x, ddy = ev.clientY - p.y;
        p.x = ev.clientX; p.y = ev.clientY;
        mover(ddx, ddy);
        return;
      }
      var a = ptrs[ids[0]], b = ptrs[ids[1]];
      var d0 = dist(a, b), m0 = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
      p.x = ev.clientX; p.y = ev.clientY;
      var d1 = dist(a, b), m1 = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
      if (d0 > 4) {
        var q = medir(sel);
        zoomEm(sel.z * d1 / d0, m1.x - q.x, m1.y - q.y);
        mover(m1.x - m0.x, m1.y - m0.y);
      }
    });
    function fim(ev) { delete ptrs[ev.pointerId]; if (!Object.keys(ptrs).length && camada) camada.classList.remove('rq-arr'); }
    camada.addEventListener('pointerup', fim);
    camada.addEventListener('pointercancel', fim);
    camada.addEventListener('wheel', function (ev) {
      if (!sel) return;
      ev.preventDefault();
      var q = medir(sel);
      zoomEm(sel.z * Math.exp(-ev.deltaY * (ev.ctrlKey ? 0.01 : 0.0015)), ev.clientX - q.x, ev.clientY - q.y);
    }, { passive: false });
    camada.addEventListener('dblclick', function (ev) { ev.preventDefault(); });
  }
  function tirarCamadas() {
    if (camada && camada.parentNode) camada.parentNode.removeChild(camada);
    if (fantasma && fantasma.parentNode) fantasma.parentNode.removeChild(fantasma);
    camada = fantasma = null;
  }
  function posicionar() {
    if (!sel || !camada) return;
    var st = sel, q = medir(st);
    if (Math.abs(q.w - st.bw) > 0.5 || Math.abs(q.h - st.bh) > 0.5) {
      st.bw = q.w; st.bh = q.h;
      if (st.tipo === 'fundo' && st.mexeu) { aplicar(); return; }
    }
    var g = geo(st);
    function px(v) { return (Math.round(v * 100) / 100) + 'px'; }
    setI(camada, 'left', px(q.x)); setI(camada, 'top', px(q.y));
    setI(camada, 'width', px(st.bw)); setI(camada, 'height', px(st.bh));
    setI(fantasma, 'left', px(q.x + g.dx)); setI(fantasma, 'top', px(q.y + g.dy));
    setI(fantasma, 'width', px(g.W)); setI(fantasma, 'height', px(g.H));
    var hx = -g.dx, hy = -g.dy, hx2 = hx + st.bw, hy2 = hy + st.bh;
    function pp(x, y) { return (Math.round(x * 10) / 10) + 'px ' + (Math.round(y * 10) / 10) + 'px'; }
    var rr = st.tipo === 'img' ? (st.r || 0) : 0, furo = [[hx, hy], [hx, hy2], [hx2, hy2], [hx2, hy]];
    if (rr) {
      var Ox = st.px * st.bw, Oy = st.py * st.bh, a = -rr * Math.PI / 180, c = Math.cos(a), s2 = Math.sin(a);
      furo = [[0, 0], [0, st.bh], [st.bw, st.bh], [st.bw, 0]].map(function (p) { var x = p[0] - Ox, y = p[1] - Oy; return [Ox - g.dx + x * c - y * s2, Oy - g.dy + x * s2 + y * c]; });
      setI(fantasma, 'transform-origin', px(Ox - g.dx) + ' ' + px(Oy - g.dy));
      setI(fantasma, 'transform', 'rotate(' + rr.toFixed(2) + 'deg)');
    } else { fantasma.style.removeProperty('transform'); fantasma.style.removeProperty('transform-origin'); }
    var poly = 'polygon(evenodd,' + [pp(0, 0), pp(g.W, 0), pp(g.W, g.H), pp(0, g.H), pp(0, 0)].concat(furo.map(function (p) { return pp(p[0], p[1]); })).concat([pp(furo[0][0], furo[0][1]), pp(0, 0)]).join(',') + ')';
    setI(fantasma, 'clip-path', poly);
    setI(fantasma, '-webkit-clip-path', poly);
  }

  /* ---------- seleção ---------- */
  function selecionar(c) {
    tirarHover();
    var e = c.el;
    toast('Carregando a foto…', 1500);
    tamanhoReal(c.url).then(function (nat) {
      if (!nat) { toast('Não consegui ler esta foto.'); return; }
      if (!e.isConnected) return;
      var cs = iWin.getComputedStyle(e);
      var st = { el: e, tipo: c.tipo, url: c.url, camada: c.camada || 0, n: c.n || 1, iw: nat[0], ih: nat[1], zAp: 0, mexeu: false };
      var guard = e.__rq;
      st.orig = guard ? guard.orig : guardar(e, c.tipo === 'img' ? P_IMG : P_BG);
      st.tBase = guard ? guard.tBase : (c.tipo === 'img' ? cs.transform : 'none');
      if (guard && guard.zAp > 1.0005) { st.zAp = guard.zAp; st.pxAp = guard.px; st.pyAp = guard.py; }
      var q = medir(st);
      st.bw = q.w; st.bh = q.h;
      if (st.bw < 10 || st.bh < 10) { toast('O quadro desta foto é pequeno demais.'); return; }
      var ajuste, pos;
      if (c.tipo === 'img') { ajuste = cs.objectFit; pos = cs.objectPosition; }
      else { st.sizes = listaN(cs.backgroundSize, st.n); st.poss = listaN(cs.backgroundPosition, st.n); ajuste = st.sizes[st.camada]; pos = st.poss[st.camada]; }
      var s0 = Math.max(st.bw / st.iw, st.bh / st.ih);
      var p = lerPos(pos, st.bw - st.iw * s0, st.bh - st.ih * s0);
      st.antes = guard ? guard.antes : { ajuste: ajuste, pos: pos, z: 1 };
      st.z0 = 1; st.px0 = p[0]; st.py0 = p[1];
      if (guard) { st.z0 = guard.z; st.px0 = guard.px; st.py0 = guard.py; }
      st.coberto = ajuste === 'cover' || Math.abs(st.bw / st.bh - st.iw / st.ih) < 0.01;
      st.r = guard ? (guard.r || 0) : 0; st.rAp = guard && guard.r ? guard.r : 0;
      st.z = st.z0; st.px = st.px0; st.py = st.py0;
      sel = st;
      montarCamadas();
      posicionar();
      abrirPainel();
      numeros();
      mostrarAcima();
    });
  }
  function mostrarAcima() {
    /* com o painel aberto, deixa o quadro visível acima dele */
    if (!sel || !iWin) return;
    var k = escala.__k || 1, hPainel = painel.offsetHeight / k, hVis = iWin.innerHeight - hPainel;
    iDoc.body.style.setProperty('padding-bottom', Math.ceil(hPainel) + 'px', 'important');
    var q = medir(sel);
    if (q.y + Math.min(q.h, hVis * 0.8) > hVis || q.y < 0) {
      var alvo = q.y + iWin.scrollY - Math.max(8, (hVis - q.h) / 2);
      iWin.scrollTo({ top: Math.max(0, alvo), behavior: 'smooth' });
    }
  }
  function abrirPainel() {
    painel.hidden = false;
    atualizarDica();
    var e = sel.el, nome = sel.tipo === 'img' ? (e.getAttribute('alt') || '') : '';
    if (!nome) { try { nome = decodeURIComponent(sel.url.split('?')[0].split('/').pop()); } catch (x) { nome = sel.url.split('/').pop(); } }
    $('#rq-nome').textContent = (sel.tipo === 'img' ? 'Foto: ' : 'Fundo: ') + nome;
    $('#rq-obs').value = '';
    marcarSeg($('#rq-onde'), 'data-a', onde = 'aqui');
    $('#rq-link').hidden = !linkSel;
  }
  function fecharPainel() {
    painel.hidden = true;
    if (iDoc && iDoc.body) iDoc.body.style.removeProperty('padding-bottom');
    atualizarDica();
  }
  function numeros() {
    if (!sel) return;
    var st = sel, g = geo(st);
    $('#rq-num').textContent = 'posição ' + f1(st.px * 100) + '% · ' + f1(st.py * 100) + '%';
    var zp = Math.round(st.z * 100);
    $('#rq-z').value = zp;
    $('#rq-zv').textContent = zp + '%';
    var rv = Math.round((st.r || 0) * 10) / 10; $('#rq-r').value = Math.round(rv * 10); $('#rq-rv').textContent = (rv > 0 ? '+' : '') + String(rv).replace('.', ',') + '°';
    $('#rq-rot-l').classList.toggle('off', st.tipo !== 'img');
    var dpr = (iWin && iWin.devicePixelRatio) || 1, notas = [];
    if (!st.coberto) notas.push('Hoje esta foto aparece inteira. Com o ajuste ela passa a preencher o quadro.');
    if (g.s * dpr > 1.25) notas.push('Com este zoom a foto fica ampliada além do arquivo usado aqui; ao aplicar, o Claude parte da original quando houver.');
    var n = $('#rq-nota');
    n.hidden = !notas.length;
    n.textContent = notas.join(' ');
  }
  function cancelar() {
    if (!sel) return;
    fecharConf();
    restaurar(sel.el, sel.orig);
    if (sel.el.__rq) aplicarGuardado(sel.el);
    tirarCamadas();
    sel = null;
    fecharPainel();
  }
  function aplicarGuardado(e) {
    /* volta ao ajuste já salvo antes nesta foto (prévia de um pedido anterior) */
    var g = e.__rq, st = sel;
    if (!g || !st) return;
    st.z = g.z; st.px = g.px; st.py = g.py; st.r = g.r || 0;
    aplicar();
  }
  function original() {
    if (!sel) return;
    var st = sel;
    restaurar(st.el, st.orig);
    st.zAp = 0; st.rAp = 0; st.r = 0;
    st.mexeu = false;
    var cs = iWin.getComputedStyle(st.el), q = medir(st);
    st.bw = q.w; st.bh = q.h;
    var pos = st.tipo === 'img' ? cs.objectPosition : listaN(cs.backgroundPosition, st.n)[st.camada];
    var s0 = Math.max(st.bw / st.iw, st.bh / st.ih), p = lerPos(pos, st.bw - st.iw * s0, st.bh - st.ih * s0);
    st.z = 1; st.px = p[0]; st.py = p[1];
    if (st.tipo === 'fundo') { st.sizes = listaN(cs.backgroundSize, st.n); st.poss = listaN(cs.backgroundPosition, st.n); }
    posicionar();
    numeros();
  }

  /* ---------- pedido ---------- */
  function seletor(e) {
    var partes = [], x = e, CSSe = (iWin.CSS && iWin.CSS.escape) ? iWin.CSS.escape : function (s) { return s; };
    while (x && x.nodeType === 1 && x !== iDoc.documentElement && partes.length < 8) {
      if (x.id) { partes.unshift('#' + CSSe(x.id)); break; }
      var t = x.tagName.toLowerCase();
      var cls = [].slice.call(x.classList).filter(function (c) { return !/^rq-/.test(c) && !/^w--/.test(c); }).slice(0, 2);
      var s = t + (cls.length ? '.' + cls.map(CSSe).join('.') : '');
      var pai = x.parentElement;
      if (pai) {
        var irmaos = [].filter.call(pai.children, function (c) { return c.tagName === x.tagName; });
        if (irmaos.length > 1) s += ':nth-of-type(' + (irmaos.indexOf(x) + 1) + ')';
      }
      partes.unshift(s);
      x = pai;
    }
    return partes.join(' > ');
  }
  function tituloPerto(e) {
    var fig = e.closest('figure');
    if (fig) { var fc = fig.querySelector('figcaption'); if (fc && fc.textContent.trim()) return fc.textContent.trim().replace(/\s+/g, ' ').slice(0, 120); }
    var x = e;
    for (var i = 0; i < 8 && x && x !== iDoc.body; i++, x = x.parentElement) {
      var h = x.querySelector && x.querySelector('h1,h2,h3');
      if (h && h.textContent.trim()) return h.textContent.trim().replace(/\s+/g, ' ').slice(0, 120);
    }
    return '';
  }
  function montarPedido() {
    var st = sel, e = st.el, g = geo(st);
    var x0 = -g.dx / g.W, y0 = -g.dy / g.H;
    var lw = larg || 0;
    return {
      v: 1,
      id: rid(),
      quando: new Date().toISOString(),
      ferramenta: V,
      pagina: iWin.location.pathname,
      busca: iWin.location.search,
      idioma: (iWin.location.pathname.match(/^\/(en|es|fr)(?=\/|$)/) || [0, 'pt'])[1],
      tela: lw === 390 ? 'celular' : lw === 820 ? 'tablet' : lw === 1440 ? 'computador' : 'este aparelho',
      largura: iWin.innerWidth,
      onde: onde,
      obs: $('#rq-obs').value.trim(),
      elemento: {
        tipo: st.tipo,
        seletor: seletor(e),
        id: e.id || '',
        classes: [].slice.call(e.classList).filter(function (c) { return !/^rq-/.test(c); }).join(' '),
        alt: st.tipo === 'img' ? (e.getAttribute('alt') || '') : (e.getAttribute('aria-label') || ''),
        perto: tituloPerto(e)
      },
      foto: { url: st.url, orig: e.getAttribute('data-orig') || '', px: [st.iw, st.ih] },
      quadro: [Math.round(st.bw), Math.round(st.bh)],
      antes: st.antes,
      depois: { pos: f1(st.px * 100) + '% ' + f1(st.py * 100) + '%', z: Math.round(st.z * 1000) / 1000, rot: Math.round((st.r || 0) * 10) / 10, recorte: [r4(x0), r4(y0), r4(x0 + st.bw / g.W), r4(y0 + st.bh / g.H)] }
    };
  }
  function enviar(ped) {
    var msg = '[REENQUADRAR v1] ' + JSON.stringify(ped);
    if (TESTE) {
      var pre = $('#rq-teste');
      pre.hidden = false;
      pre.textContent = 'MODO TESTE (nada foi enviado). Clique aqui para fechar.\n\n' + msg;
      pre.onclick = function () { pre.hidden = true; };
      window.rqUltimo = msg;
      return Promise.resolve({ ok: true, teste: true });
    }
    var f = document.querySelector('#wf-form-Contato-do-Site') || document.querySelector('.w-form form');
    if (!f || !window.Webflow) return Promise.resolve({ ok: false, erro: 'formulário não encontrado' });
    var nome = f.querySelector('#Nome, [name="Nome"]'), email = f.querySelector('#E-mail-4, input[type="email"]'), m = f.querySelector('#Mensagem, textarea');
    if (!m) return Promise.resolve({ ok: false, erro: 'campo Mensagem não encontrado' });
    [nome, email, m].forEach(function (x) { if (x) x.removeAttribute('required'); });
    [].forEach.call(f.querySelectorAll('[required]'), function (x) { x.removeAttribute('required'); });
    if (nome) nome.value = ('Reenquadrar ' + ped.pagina).slice(0, 250);
    if (email) email.value = '';
    m.value = msg;
    return new Promise(function (resolve) {
      var feito = false, t0 = Date.now(), wrap = f.closest('.w-form') || f.parentElement;
      var done = wrap ? wrap.querySelector('.w-form-done') : null, fail = wrap ? wrap.querySelector('.w-form-fail') : null;
      var jq = window.jQuery, iv;
      function visivel(x) { return x && window.getComputedStyle(x).display !== 'none'; }
      function fim(r) {
        if (feito) return;
        feito = true;
        clearInterval(iv);
        if (jq) jq(document).off('ajaxComplete.rq');
        resolve(r);
      }
      if (done) done.style.display = 'none';
      if (fail) fail.style.display = 'none';
      if (jq) jq(document).on('ajaxComplete.rq', function (ev, xhr, s) {
        if (s && /\/api\/v1\/form\//.test(s.url || '')) {
          var j = xhr.responseJSON;
          fim({ ok: xhr.status === 200 && (!j || j.code === undefined || j.code === 200), erro: 'o Webflow respondeu ' + xhr.status });
        }
      });
      iv = setInterval(function () {
        if (visivel(done)) return fim({ ok: true });
        if (visivel(fail)) return fim({ ok: false, erro: 'o Webflow recusou' });
        if (Date.now() - t0 > 20000) fim({ ok: false, erro: 'sem resposta em 20 s' });
      }, 250);
      try {
        if (f.requestSubmit) f.requestSubmit();
        else { var b = f.querySelector('[type="submit"]'); if (b) b.click(); else fim({ ok: false, erro: 'sem botão de envio' }); }
      } catch (x) { fim({ ok: false, erro: String(x) }); }
    });
  }
  /* 1.0.3: confirmação dentro do painel (onde aplicar + reCAPTCHA do formulário, quando houver) */
  function capEl() { var f = document.querySelector('#wf-form-Contato-do-Site'); return f ? f.querySelector('.g-recaptcha') : null; }
  function capPor() {
    var g = capEl(), slot = $('#rq-cap-slot'); if (!g || slot.hidden) return;
    var r = slot.getBoundingClientRect();
    g.style.cssText = 'position:fixed;left:' + Math.round(r.left) + 'px;top:' + Math.round(r.top) + 'px;z-index:2147483647;width:304px;height:78px;margin:0';
  }
  function capMostrar(sim) {
    var g = capEl(); if (!g) return;
    var sec = g.closest('.form-section') || g.closest('.w-form');
    if (sim) { if (sec) sec.style.cssText = 'display:block!important;position:fixed;left:-10000px;top:0;width:10px;height:10px;overflow:visible;z-index:2147483647'; capPor(); }
    else { g.style.cssText = ''; if (sec) sec.style.cssText = ''; }
  }
  function abrirConf() {
    if (!sel) return;
    var c = $('#rq-conf'); c.hidden = false;
    $('.rq-acoes').hidden = true;
    var ped = montarPedido();
    $('#rq-resumo').textContent = 'Posição ' + ped.depois.pos + ' · zoom ' + Math.round(ped.depois.z * 100) + '% · ' + ped.pagina;
    marcarSeg($('#rq-onde2'), 'data-a', onde);
    var tem = !!(capEl() && window.grecaptcha && !TESTE);
    $('#rq-cap-txt').hidden = !tem; $('#rq-cap-slot').hidden = !tem;
    $('#rq-semcap-l').hidden = !tem;
    clearInterval(capT); clearTimeout(capT2);
    if (tem) {
      try { grecaptcha.reset(); } catch (e) {}
      setTimeout(function () { capMostrar(true); try { $('#rq-cap-slot').scrollIntoView({ block: 'nearest' }); } catch (e) {} capPor(); }, 30);
      capT = setInterval(capPor, 250);
      capT2 = setTimeout(function () { if (!$('#rq-conf').hidden && !capOk()) semCap(true); }, 5000);
    }
  }
  var capT = 0, capT2 = 0;
  function capOk() {
    var g = capEl(), f = g && g.querySelector('iframe'); if (!f) return false;
    var r = f.getBoundingClientRect();
    return r.height > 20 && r.width > 100 && r.top >= 0 && r.bottom <= (window.innerHeight || 9999);
  }
  function semCap(auto) {
    if (!sel) return;
    var ped = montarPedido(), msg = '[REENQUADRAR v1] ' + JSON.stringify(ped), st = sel;
    var item = { id: ped.id, quando: ped.quando, pagina: ped.pagina, pos: ped.depois.pos, z: ped.depois.z, rot: ped.depois.rot, onde: ped.onde, ok: false, teste: false, erro: '', msg: msg };
    pedidos.unshift(item); pedidos = pedidos.slice(0, 60); LS.set('rq-pedidos', pedidos); desenharLista();
    fecharConf();
    st.el.__rq = { orig: st.orig, tBase: st.tBase, antes: st.antes, z: st.z, px: st.px, py: st.py, zAp: st.zAp, r: st.r || 0 };
    var txt = (auto ? 'A caixa “Não sou um robô” não carregou neste navegador. ' : '') + 'Pedido salvo e copiado. Cole aqui na conversa com o Claude.';
    var fim = function () { item.copiado = true; LS.set('rq-pedidos', pedidos); desenharLista(); toast(txt, 6000); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(msg).then(fim, function () { toast((auto ? 'A caixa “Não sou um robô” não carregou. ' : '') + 'Pedido guardado: abra Pedidos e toque em Copiar todos.', 8000); });
    else fim();
    tirarCamadas(); sel = null; fecharPainel();
  }
  function fecharConf() {
    var c = $('#rq-conf'); if (!c) return; c.hidden = true; $('.rq-acoes').hidden = false; capMostrar(false); clearInterval(capT); clearTimeout(capT2);
  }
  function salvar() {
    if (!sel) return;
    if (!TESTE) { semCap(false); return; } /* 1.0.9: sem reCAPTCHA; guarda e copia */
    if ($('#rq-conf').hidden) { abrirConf(); return; }
    if (!$('#rq-cap-slot').hidden) { var resp = ''; try { resp = grecaptcha.getResponse(); } catch (e) {} if (!resp) { toast('Marque “Não sou um robô” antes de enviar.', 3500); return; } }
    var ped = montarPedido(), st = sel, bt = $('#rq-enviar');
    bt.disabled = true;
    bt.textContent = 'Salvando…';
    enviar(ped).then(function (r) {
      bt.disabled = false;
      bt.textContent = 'Enviar pedido';
      fecharConf();
      var item = { id: ped.id, quando: ped.quando, pagina: ped.pagina, pos: ped.depois.pos, z: ped.depois.z, onde: ped.onde, ok: !!r.ok, teste: !!r.teste, erro: r.ok ? '' : (r.erro || 'falhou'), msg: r.ok ? '' : '[REENQUADRAR v1] ' + JSON.stringify(ped) };
      pedidos.unshift(item);
      pedidos = pedidos.slice(0, 60);
      LS.set('rq-pedidos', pedidos);
      desenharLista();
      if (!r.ok) { toast('Não consegui salvar (' + item.erro + '). Abra "Pedidos" e toque em "Copiar todos".', 7000); return; }
      /* a foto fica com a prévia do ajuste salvo enquanto a página estiver aberta */
      st.el.__rq = { orig: st.orig, tBase: st.tBase, antes: st.antes, z: st.z, px: st.px, py: st.py, zAp: st.zAp, r: st.r || 0 };
      tirarCamadas();
      sel = null;
      fecharPainel();
      toast(r.teste ? 'Teste: pedido montado (não enviado).' : 'Pedido salvo às ' + hora() + ' (' + (ped.onde === 'site' ? 'em todo o site' : 'só neste lugar') + '). O Claude aplica.', 4000);
    });
  }

  /* ---------- lista de pedidos ---------- */
  function desenharLista() {
    $('#rq-n').textContent = pedidos.length;
    var ol = $('#rq-ol');
    if (!pedidos.length) { ol.innerHTML = '<li>Nenhum pedido ainda.</li>'; return; }
    ol.innerHTML = pedidos.map(function (p, i) {
      var d = new Date(p.quando);
      var est = p.teste ? '<span class="ok">teste</span>' : p.ok ? '<span class="ok">enviado</span>' : (p.msg ? '<button type="button" class="rq-b rq-mini" data-copiar="' + i + '">Copiar</button>' + (p.copiado ? ' <span class="ok">copiado</span>' : ' <span class="er">não copiado</span>') : '');
      return '<li><b>' + dia(d) + ' ' + hora(d) + '</b> · ' + esc(p.pagina) + ' · posição ' + esc(p.pos) + ' · zoom ' + Math.round(p.z * 100) + '%' + (p.rot ? ' · giro ' + String(p.rot).replace('.', ',') + '°' : '') + ' · ' + (p.onde === 'site' ? 'todo o site' : 'só neste lugar') + ' · ' + est + ' <button type="button" class="rq-b rq-mini rq-x" data-apagar="' + i + '" aria-label="Apagar este pedido" title="Apagar este pedido">×</button></li>';
    }).join('');
  }

  /* ---------- ligações ---------- */
  function ligar() {
    $('#rq-volta').addEventListener('click', function () { if (sel) cancelar(); try { ifr.contentWindow.history.back(); } catch (e) {} });
    $('#rq-avanca').addEventListener('click', function () { if (sel) cancelar(); try { ifr.contentWindow.history.forward(); } catch (e) {} });
    $('#rq-link').addEventListener('click', function () { var h = linkSel; if (!h) return; cancelar(); try { var u = new URL(h); if (u.host === location.host) ifr.contentWindow.location.href = u.href; else toast('Este link é de fora do site.'); } catch (e) {} });
    $('#rq-ir').addEventListener('submit', function (ev) { ev.preventDefault(); ev.stopPropagation(); abrir(endInput.value); endInput.blur(); });
    marcarSeg($('#rq-larg'), 'data-w', larg);
    $('#rq-larg').addEventListener('click', function (ev) {
      var b = ev.target.closest('button'); if (!b) return;
      if (sel) cancelar();
      larg = +b.getAttribute('data-w') || 0;
      LS.set('rq-larg', larg);
      marcarSeg($('#rq-larg'), 'data-w', larg);
      ajustarEscala();
    });
    $('#rq-modo').addEventListener('click', function (ev) {
      var b = ev.target.closest('button'); if (!b) return;
      if (sel) cancelar();
      modo = b.getAttribute('data-m');
      marcarSeg($('#rq-modo'), 'data-m', modo);
      tirarHover();
      atualizarDica();
    });
    $('#rq-onde').addEventListener('click', function (ev) {
      var b = ev.target.closest('button'); if (!b) return;
      onde = b.getAttribute('data-a');
      marcarSeg($('#rq-onde'), 'data-a', onde);
    });
    $('#rq-z').addEventListener('input', function () { if (sel) zoomEm(+this.value / 100, sel.bw / 2, sel.bh / 2); });
    $('#rq-menos').addEventListener('click', function () { if (sel) zoomEm(sel.z / 1.1, sel.bw / 2, sel.bh / 2); });
    $('#rq-mais').addEventListener('click', function () { if (sel) zoomEm(sel.z * 1.1, sel.bw / 2, sel.bh / 2); });
    function girar(v) { if (!sel || sel.tipo !== 'img') return; sel.r = clamp(Math.round(v * 10) / 10, -15, 15); var zm = zMinRot(sel, sel.r); if (sel.z < zm) sel.z = zm; aplicar(); }
    $('#rq-r').addEventListener('input', function () { girar(+this.value / 10); });
    $('#rq-rmenos').addEventListener('click', function () { if (sel) girar((sel.r || 0) - 0.5); });
    $('#rq-rmais').addEventListener('click', function () { if (sel) girar((sel.r || 0) + 0.5); });
    $('#rq-orig').addEventListener('click', original);
    $('#rq-canc').addEventListener('click', cancelar);
    $('#rq-salv').addEventListener('click', salvar);
    $('#rq-enviar').addEventListener('click', salvar);
    $('#rq-voltar').addEventListener('click', fecharConf);
    $('#rq-semcap').addEventListener('click', function () { semCap(false); });
    $('#rq-onde2').addEventListener('click', function (ev) { var b = ev.target.closest('button'); if (!b) return; onde = b.getAttribute('data-a'); marcarSeg($('#rq-onde2'), 'data-a', onde); marcarSeg($('#rq-onde'), 'data-a', onde); });
    window.addEventListener('resize', capPor);
    $('#rq-lista-b').addEventListener('click', function () { listaEl.hidden = !listaEl.hidden; desenharLista(); });
    $('#rq-lista-x').addEventListener('click', function () { listaEl.hidden = true; });
    $('#rq-ol').addEventListener('click', function (ev) {
      var x = ev.target.closest('[data-apagar]');
      if (x) { var k = +x.getAttribute('data-apagar'); pedidos.splice(k, 1); LS.set('rq-pedidos', pedidos); desenharLista(); toast('Pedido apagado.'); return; }
      var b = ev.target.closest('[data-copiar]'); if (!b) return;
      var p = pedidos[+b.getAttribute('data-copiar')];
      if (!p || !p.msg) return;
      var ok = function () { p.copiado = true; LS.set('rq-pedidos', pedidos); desenharLista(); toast('Pedido copiado. Cole na conversa com o Claude.'); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(p.msg).then(ok, function () { prompt('Copie o pedido:', p.msg); });
      else prompt('Copie o pedido:', p.msg);
    });
    /* 1.0.2: Copiar todos (pedidos não enviados ainda não copiados; se todos já foram, copia todos de novo) */
    /* 1.0.5: Limpar lista (os pedidos já ficam registrados no log do Claude, backup-webflow/reenquadrar-pedidos/) */
    $('#rq-limpar').addEventListener('click', function () {
      var pend = pedidos.filter(function (p) { return p.msg && !p.copiado; }).length;
      if (!pedidos.length) { toast('A lista já está vazia.'); return; }
      if (!confirm('Limpar os ' + pedidos.length + ' pedidos desta lista?' + (pend ? ' ' + pend + ' ainda não foram enviados nem copiados.' : ''))) return;
      pedidos = []; LS.set('rq-pedidos', pedidos); desenharLista(); toast('Lista limpa.');
    });
    $('#rq-copiar-todos').addEventListener('click', function () {
      var com = pedidos.filter(function (p) { return p.msg; });
      var novos = com.filter(function (p) { return !p.copiado; });
      var lista = novos.length ? novos : com;
      if (!lista.length) { toast('Nenhum pedido para copiar.'); return; }
      var txt = lista.map(function (p) { return p.msg; }).join('\n\n');
      var ok = function () { lista.forEach(function (p) { p.copiado = true; }); LS.set('rq-pedidos', pedidos); desenharLista(); toast(lista.length + (lista.length == 1 ? ' pedido copiado' : ' pedidos copiados') + '. Cole na conversa com o Claude.', 5000); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(ok, function () { prompt('Copie os pedidos:', txt); ok(); });
      else { prompt('Copie os pedidos:', txt); ok(); }
    });
    ifr.addEventListener('load', aoCarregar);
    window.addEventListener('resize', ajustarEscala);
    if (window.ResizeObserver) new ResizeObserver(ajustarEscala).observe(palco);
    /* rede de segurança: se o Webflow não tratar o envio, o formulário nunca recarrega esta página
       (este ouvinte roda depois do Webflow, que escuta no document) */
    window.addEventListener('submit', function (ev) { if (!ev.defaultPrevented) ev.preventDefault(); });
  }

  function iniciar() {
    if (!document.body) return;
    if (!montar()) return;
    ligar();
    ajustarEscala();
    desenharLista();
    atualizarDica();
    var q = new URLSearchParams(location.search).get('p');
    abrir(q || LS.get('rq-ultima', '/'));
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();
})();
