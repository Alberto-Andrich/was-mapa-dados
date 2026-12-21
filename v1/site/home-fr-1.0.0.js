/* WAS home-fr 1.0.0 (21/12/2026, chat 70): código que ficava escrito no rodapé da Home (código de página), agora no Worker para a página ficar mais leve. Conteúdo igual. Nunca editar: fazer versão nova. Desfazer: colar de volta backup-webflow/html-leve-2026-12-21/home/.
 * Histórico:

 */
/* 04/12 (Alberto): resto da HOME em francês. Dicionário no repo was-mapa-dados v1/idiomas/home-fr.json (chave = texto exato em PT): legendas de foto (alt), nomes de galerias, aria-labels e créditos. Desfazer = apagar este bloco. */
(function(){if(!/^\/fr(\/|$)/.test(location.pathname))return;
var U=['https://was-mapa-dados.albertoandrich.workers.dev/v1/idiomas/home-fr.json','https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@main/v1/idiomas/home-fr.json'];
function get(i){if(i>=U.length)return Promise.reject();return fetch(U[i]).then(function(r){if(!r.ok)throw 0;return r.json()}).catch(function(){return get(i+1)})}
get(0).then(function(D){
 function run(){
  [].forEach.call(document.querySelectorAll('img[alt]'),function(im){var f=D.alt[im.getAttribute('alt').trim()];if(f)im.setAttribute('alt',f)});
  [].forEach.call(document.querySelectorAll('[aria-label]'),function(e){var f=D.aria[e.getAttribute('aria-label')];if(f)e.setAttribute('aria-label',f)});
  [].forEach.call(document.querySelectorAll('.home-galeria-title,[data-galeria-titulo]'),function(e){var f=D.txt[e.textContent.trim()];if(f)e.textContent=f});
  [].forEach.call(document.querySelectorAll('[data-bib=cred],.wmh-c'),function(e){var t=e.textContent,o=t;D.cred.forEach(function(p){t=t.split(p[0]).join(p[1])});if(t!==o)e.textContent=t});
 }
 run();window.addEventListener('load',run);var n=0,iv=setInterval(function(){run();if(++n>8)clearInterval(iv)},1500);
}).catch(function(){});})();
