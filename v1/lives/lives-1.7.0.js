/* WAS Lives 1.7.0 (27/12/2026): acervo das conversas ao vivo de 2020 (/lives), com a arte de cada conversa que tem uma e as conversas de abril e do começo de maio, ainda sem vídeo. Lê lives-1.7.0.json ao lado deste arquivo. O HTML das 12 primeiras já vem no embed; aqui entram busca, categoria, ordem e "Mostrar mais". As artes vêm de v1/leves-h/lives/<id>-640.webp e -320.webp. Nada do Instagram é carregado: só links. Nunca editar: fazer versão nova. Guia: ferramentas/lives-artes-2026-12-27/LEIA.md */
(function () {
  'use strict';
  var N = '\u00a0', PASSO = 12, ARTES = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/lives/';
  var TX = {
    pt: { prep: 'Gravação em preparo', arte: 'Arte da conversa com ', capa: 'Capa do vídeo da conversa com ', conversa: 'Conversa com ', com: 'Com ', e: ' e ', anf: 'Apresentação: ', ver: 'Assistir no Instagram', parte: 'Parte ', aba: 'abre em outra aba', perfil: 'Perfil no portal: ', en: 'Em inglês', uma: ' conversa', varias: ' conversas', nada: 'Nenhuma conversa encontrada. Tente outro nome ou outra categoria.', mais: 'Mostrar mais', falhou: 'A lista completa não carregou. Recarregue a página ou veja as gravações no Instagram da WAS.' },
    en: { prep: 'Recording in preparation', arte: 'Artwork for the conversation with ', capa: 'Cover of the video of the conversation with ', conversa: 'Conversation with ', com: 'With ', e: ' and ', anf: 'Host: ', ver: 'Watch on Instagram', parte: 'Part ', aba: 'opens in a new tab', perfil: 'Profile on this site: ', en: 'In English', uma: ' conversation', varias: ' conversations', nada: 'No conversations found. Try another name or category.', mais: 'Show more', falhou: 'The full list did not load. Reload the page or see the recordings on the WAS Instagram account.' },
    es: { prep: 'Grabación en preparación', arte: 'Arte de la conversación con ', capa: 'Portada del video de la conversación con ', conversa: 'Conversación con ', com: 'Con ', e: ' y ', anf: 'Presenta: ', ver: 'Ver en Instagram', parte: 'Parte ', aba: 'se abre en otra pestaña', perfil: 'Perfil en el portal: ', en: 'En inglés', uma: ' conversación', varias: ' conversaciones', nada: 'No se encontró ninguna conversación. Prueba con otro nombre u otra categoría.', mais: 'Mostrar más', falhou: 'La lista completa no se cargó. Recarga la página o mira las grabaciones en el Instagram de la WAS.' },
    fr: { prep: 'Enregistrement en préparation', arte: 'Visuel de la conversation avec ', capa: 'Couverture de la vidéo de la conversation avec ', conversa: 'Conversation avec ', com: 'Avec ', e: ' et ', anf: 'Animation' + N + ': ', ver: 'Regarder sur Instagram', parte: 'Partie ', aba: 's’ouvre dans un nouvel onglet', perfil: 'Profil sur le portail' + N + ': ', en: 'En anglais', uma: ' conversation', varias: ' conversations', nada: 'Aucune conversation trouvée. Essayez un autre nom ou une autre catégorie.', mais: 'Afficher plus', falhou: 'La liste complète ne s’est pas chargée. Rechargez la page ou regardez les enregistrements sur le compte Instagram de la WAS.' }
  };
  var MES = {
    pt: 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro', en: 'January February March April May June July August September October November December',
    es: 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre', fr: 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'
  };
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function data(d, L) { var p = d.split('-'), m = MES[L].split(' ')[p[1] - 1], de = L === 'pt' || L === 'es' ? ' de ' : ' '; return (+p[2]) + (L === 'fr' && +p[2] === 1 ? 'er' : '') + de + m + de + p[0]; }
  function lista(n, L) { if (n.length < 2) return n[0] || ''; var u = n[n.length - 1], e = L === 'es' && /^@?(i|hi(?!e))/i.test(u) ? ' e ' : TX[L].e; return n.slice(0, -1).join(', ') + e + u; }
  /* nome: texto igual nas 4 línguas, ou um por língua ("Elias Luiz, do Extremos") */
  function nomesDe(p, L) { return p.n.map(function (n) { return n[L] || n; }); }
  function nomes(v, D, L) { return lista([].concat.apply([], v.c.map(function (k) { return nomesDe(D.pessoas[k], L); })), L); }
  function titulo(v, D, L) { return v.t ? v.t[L] : TX[L].conversa + nomes(v, D, L); }
  /* a arte: proporção fixa de 4:5, com largura e altura no HTML para a página não pular; as 2 primeiras da lista não esperam */
  function arte(v, D, L, i) {
    var u = ARTES + (v.i || v.id);
    return '<img class="wlv-r" src="' + u + '-320.webp" srcset="' + u + '-320.webp 320w, ' + u + '-640.webp 640w" sizes="(max-width:479px) 116px, (max-width:767px) 150px, (max-width:991px) 180px, 220px" width="640" height="800" alt="' + esc((v.r === 2 ? TX[L].capa : TX[L].arte) + nomes(v, D, L) + ', ' + data(v.d, L)) + '"' + (i < 2 ? '' : ' loading="lazy"') + ' decoding="async">';
  }
  /* o cartão: a mesma função faz o HTML estático da página (montar.py, com node) e a lista na página */
  function cartao(v, D, L, i) {
    var t = TX[L], pre = L === 'pt' ? '' : '/' + L, tit = titulo(v, D, L), g = v.c.map(function (k) { return D.pessoas[k]; }), h = '', um = v.p.length < 2;
    h += '<li class="wlv-c' + (v.r ? ' wlv-ca' : '') + '" id="' + v.id + '">' + (v.r ? arte(v, D, L, i) : '') + '<div class="wlv-m"><p class="wlv-d"><time datetime="' + v.d + '">' + data(v.d, L) + '</time></p><p class="wlv-k">' + esc(D.categorias[v.k][L]) + '</p>' + (v.l === 'en' ? '<p class="wlv-k wlv-i">' + t.en + '</p>' : '') + '</div><div class="wlv-x"><h3>' + esc(tit) + '</h3>';
    if (v.t && g.length) h += '<p class="wlv-g">' + t.com + esc(nomes(v, D, L)) + '</p>';
    g.forEach(function (p) { if (p.q) h += '<p class="wlv-q">' + (g.length > 1 ? '<b>' + esc(lista(nomesDe(p, L), L)) + (L === 'fr' ? N : '') + ':</b> ' : '') + esc(p.q[L]) + '.</p>'; });
    if (v.a) h += '<p class="wlv-a">' + t.anf + esc(D.anfitrioes[v.a]) + '</p>';
    var lk = ''; g.forEach(function (p) { if (p.u) lk += '<a href="' + pre + p.u + '">' + t.perfil + esc(lista(nomesDe(p, L), L)) + '</a>'; });
    (v.g || []).forEach(function (g) { lk += '<a href="' + pre + D.guias[g].u + '">' + esc(D.guias[g].n[L]) + '</a>'; });
    if (lk) h += '<p class="wlv-l">' + lk + '</p>';
    h += '</div>';
    /* sem vídeo no Instagram: z = há gravação guardada, e a página avisa; sem z, nenhuma linha */
    if (!v.p.length) return h + (v.z ? '<p class="wlv-z">' + t.prep + '</p>' : '') + '</li>';
    h += '<div class="wlv-b">';
    v.p.forEach(function (c, i) {
      h += '<a href="https://www.instagram.com/reel/' + c + '/" target="_blank" rel="noopener noreferrer"' + (i ? ' class="wlv-p"' : '') + '>' + (i ? '' : t.ver) + (um ? '' : (i ? '' : ' <span>') + t.parte + (i + 1) + (i ? '' : '</span>')) + '<span class="wlv-lido"> (' + esc(tit) + '; ' + t.aba + ')</span></a>';
    });
    return h + '</div></li>';
  }
  if (typeof module !== 'undefined' && module.exports) { module.exports = { cartao: cartao, titulo: titulo, ordena: ordena }; return; }
  function ordena(v, m) { return v.slice().sort(function (a, b) { var x = a.d < b.d ? -1 : a.d > b.d ? 1 : 0; return m === 'n' ? -x || b.o - a.o : m === 'd' ? x || a.o - b.o : a.o - b.o; }); } // 'v' = com vídeo primeiro (ordem do json), 'd' = mais antigas, 'n' = mais novas
  var EU = document.currentScript, BASE = EU && EU.src ? EU.src.replace(/[^\/]*$/, '') : 'https://was-mapa-dados.albertoandrich.workers.dev/v1/lives/';
  function limpo(s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); }
  function monta() {
    var L = (document.documentElement.lang || 'pt').slice(0, 2).toLowerCase(), S = [].slice.call(document.querySelectorAll('[id="was-lives"]'));
    /* se os 4 embeds estiverem na página, fica só o da língua dela */
    var R = S.filter(function (x) { return x.querySelector('.wlv[data-l="' + L + '"]'); })[0] || S[0]; if (!R || R.getAttribute('data-pronto')) return; R.setAttribute('data-pronto', '1');
    S.forEach(function (x) { if (x !== R) x.remove(); });
    L = R.querySelector('.wlv').getAttribute('data-l'); if (!TX[L]) L = 'pt';
    var t = TX[L], f = R.querySelector('form'), ul = R.querySelector('.wlv-c').parentNode, st = R.querySelector('.wlv-s'), bt = R.querySelector('.wlv-mais'), D, N0, ate = PASSO, vez;
    f.addEventListener('submit', function (e) { e.preventDefault(); });
    function mostra(foco) {
      var q = limpo(f.q.value.trim()).replace(/^@/, '').split(/\s+/), k = f.k.value, r = ordena(D.lives.filter(function (v) { return (!k || v.k === k) && q.every(function (x) { return v.b.indexOf(x) > -1; }); }), f.o.value);
      ul.innerHTML = r.slice(0, ate).map(function (v, i) { return cartao(v, D, L, i); }).join('');
      ul.hidden = !r.length; st.textContent = !r.length ? t.nada : (!k && !q[0] ? N0 : r.length + (r.length === 1 ? t.uma : t.varias));
      bt.hidden = r.length <= ate;
      if (foco != null && ul.children[foco]) { var a = ul.children[foco].querySelector('h3'); a.tabIndex = -1; a.focus({ preventScroll: true }); }
    }
    function vai() { var h = decodeURIComponent(location.hash.slice(1)); if (!h) return; var i = ordena(D.lives, f.o.value).map(function (v) { return v.id; }).indexOf(h); if (i < 0) return; f.q.value = f.k.value = ''; ate = Math.max(ate, Math.ceil((i + 1) / PASSO) * PASSO); mostra(); var e = document.getElementById(h); if (e) e.scrollIntoView(); }
    fetch(BASE + 'lives-1.7.0.json').then(function (r) { if (!r.ok) throw r.status; return r.json(); }).then(function (d) {
      D = d; N0 = st.textContent;
      D.lives.forEach(function (v, i) { v.o = i; v.b = limpo([titulo(v, D, L), nomes(v, D, L), v.c.map(function (k) { var p = D.pessoas[k]; return p.i + ' ' + (p.q ? p.q[L] : ''); }).join(' '), D.anfitrioes[v.a] || '', data(v.d, L), (v.g || []).map(function (g) { return D.guias[g].n[L]; }).join(' ')].join(' ')); });
      f.q.addEventListener('input', function () { clearTimeout(vez); vez = setTimeout(function () { ate = PASSO; mostra(); }, 150); });
      [f.k, f.o].forEach(function (x) { x.addEventListener('change', function () { ate = PASSO; mostra(); }); });
      bt.addEventListener('click', function () { var i = ate; ate += PASSO; mostra(i); });
      f.hidden = false; bt.hidden = D.lives.length <= PASSO; vai(); window.addEventListener('hashchange', vai);
    }).catch(function () { if (!D) { var p = R.querySelector('.wlv-falha'); p.hidden = false; p.firstChild.textContent = t.falhou + ' '; } });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', monta); else monta();
})();
