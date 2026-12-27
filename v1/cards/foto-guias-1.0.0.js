/* WAS foto-guias 1.0.0 (27/12/2026, pedido do Alberto às 13h44): os cartões de guia em "Lugares por onde passou" pedem a foto ao CMS, e os guias novos não têm
   imagem lá (regra: nada novo no CDN do Webflow). Aqui a foto e o crédito vêm do Worker. Só busca a lista se houver cartão sem foto.
   Dados: v1/cards/fotos-guias-1.json (slug -> [arquivo, autor, licença, Commons]), por ferramentas/cards-foto-2026-12-27/gerar.py. Desfazer: tirar a linha do rodapé. */
(function(){var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/',L=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[0,'pt'])[1],
PD={pt:'domínio público',en:'public domain',es:'dominio público',fr:'domaine public'}[L],WAS={pt:'cor ajustada pela WAS',en:'colour adjusted by WAS',es:'color ajustado por la WAS',fr:'couleur ajustée par la WAS'}[L],
P=L=='en'?'Photo: ':L=='fr'?'Photo\u00a0: ':'Foto: ',V=(L=='es'?', vía':', via')+' Wikimedia Commons.';
function slug(a){var s=a.getAttribute('data-xc-slug');if(s&&a.getAttribute('data-xc-base')=='/destinations/')return s;var m=(a.getAttribute('href')||'').match(/\/destinations\/([\w-]+)/);return m?m[1]:''}
function vai(){var Q=[];[].forEach.call(document.querySelectorAll('img.dw-card-img,img.ds-card-img'),function(i){if(!i.classList.contains('w-dyn-bind-empty')&&i.getAttribute('src'))return;var a=i.closest('a'),s=a&&slug(a);if(s)Q.push([i,s])});
if(!Q.length)return;fetch(W+'cards/fotos-guias-1.json').then(function(r){return r.ok?r.json():{}}).then(function(D){Q.forEach(function(q){var i=q[0],d=D[q[1]];if(!d)return;
i.onerror=function(){i.onerror=null;i.classList.add('w-dyn-bind-empty');var c=i.nextElementSibling;if(c&&c.classList.contains('ds-card-cred'))c.remove()};
i.src=W+d[0];i.classList.remove('w-dyn-bind-empty');var n=i.nextElementSibling;if(n&&n.classList.contains('ds-card-cred')||!d[1])return;
var l=/^(public domain|dom[ií]nio p)/i.test(d[2])?PD:d[2].replace('cor ajustada pela WAS',WAS),p=document.createElement('p');p.className='ds-card-cred dw-card-cred';p.textContent=P+d[1]+(l?', '+l:'')+(d[3]?V:'.');i.insertAdjacentElement('afterend',p)})}).catch(function(){})}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',vai);else vai()})();
