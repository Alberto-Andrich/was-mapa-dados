/* WAS revisado 1.0.0 (27/12/2026; o Alberto aprovou às 16h32): crédito de quem revisou e de quem humanizou o texto, logo abaixo da assinatura da página (.was-assin), nas 4 línguas.
   Quem fez o quê está em v1/revisao/assinados.json (marcar com ferramentas/respostas-1632-2026-12-27/creditos-revisao/marcar.py). Página fora da lista: nada muda.
   A pessoa só assina a língua que leu; nas outras, a frase diz de que língua é a leitura. Nunca editar: fazer versão nova. Desfazer: tirar a linha que carrega este script. */
(function(){
var d=document,p=location.pathname.replace(/\/+$/,''),m=p.match(/^\/(en|es|fr)(?=\/|$)/),L=m?m[1]:'pt',c=p.replace(/^\/(en|es|fr)(?=\/|$)/,'')||'/';
if(window.__wasRev)return;window.__wasRev=1;
var src=(d.currentScript&&d.currentScript.src)||'https://was-mapa-dados.albertoandrich.workers.dev/v1/revisao/x',J=src.replace(/[^\/]*$/,'')+'assinados.json';
var T={pt:{r:'Revisado por ',c:', do Conselho Editorial da WAS',h:'Humanizado por ',e:' e ',de:{pt:'Versão em português: ',en:'Versão em inglês: ',es:'Versão em espanhol: ',fr:'Versão em francês: '},am:/\s*\.?\s*Conferimos por amostragem/},
 en:{r:'Reviewed by ',c:', WAS Editorial Council',h:'Edited by ',e:' and ',de:{pt:'Portuguese version: ',en:'English version: ',es:'Spanish version: ',fr:'French version: '},am:/\s*\.?\s*We check a sample of the pages/},
 es:{r:'Revisado por ',c:', del Consejo Editorial de la WAS',h:'Editado por ',e:' y ',de:{pt:'Versión en portugués: ',en:'Versión en inglés: ',es:'Versión en español: ',fr:'Versión en francés: '},am:/\s*\.?\s*Revisamos una muestra de las páginas/},
 fr:{r:'Relu par ',c:', du Conseil éditorial de la WAS',h:'Texte retravaillé par ',e:' et ',de:{pt:'Version portugaise\u00a0: ',en:'Version anglaise\u00a0: ',es:'Version espagnole\u00a0: ',fr:'Version française\u00a0: '},am:/\s*\.?\s*Nous relisons un échantillon des pages/}}[L];
function data(x){var a=/^(\d{4})-(\d\d)-(\d\d)$/.exec(x||'');if(!a)return '';try{return ' ('+new Date(Date.UTC(+a[1],a[2]-1,+a[3])).toLocaleDateString({pt:'pt-BR',en:'en-GB',es:'es-ES',fr:'fr-FR'}[L],{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'})+')'}catch(e){return ''}}
/* reg = [{f:'r'|'h', n:['Nome'], l:'pt', d:'2027-01-05', c:1}]  f: revisou ou humanizou; l: língua lida; c: é do Conselho Editorial */
function linha(reg,f){var a=reg.filter(function(x){return x.f===f}),k=a.filter(function(x){return x.l===L})[0]||a[0];if(!k)return null;
 var o=d.createElement('span');o.className='was-rev-i';o.setAttribute('data-f',f);
 var ini=(k.l!==L?T.de[k.l]:'')+T[f];if(k.l!==L)ini=T.de[k.l]+T[f].charAt(0).toLowerCase()+T[f].slice(1);
 o.appendChild(d.createTextNode(ini));
 k.n.forEach(function(n,i){if(i)o.appendChild(d.createTextNode(i===k.n.length-1?T.e:', '));var b=d.createElement('strong');b.textContent=n;o.appendChild(b)});
 o.appendChild(d.createTextNode((f==='r'&&k.c?T.c:'')+data(k.d)));return {e:o,k:k}}
function poe(reg){var a=d.querySelector('.was-assin');if(!a)return false;if(d.querySelector('.was-rev'))return true;
 var q=d.createElement('p');q.className='was-rev';if(a.className.indexOf('dw-small')>=0)q.className+=' dw-small';
 var r=linha(reg,'r'),h=linha(reg,'h');[r,h].forEach(function(x){if(x){if(q.childNodes.length)q.appendChild(d.createTextNode(' '));q.appendChild(x.e)}});if(!q.childNodes.length)return true;
 a.parentNode.insertBefore(q,a.nextSibling);
 if(r&&r.k.l===L)tira(a);  /* página lida por gente nesta língua: sai o "conferimos por amostragem" */
 [].some.call(d.querySelectorAll('script[type="application/ld+json"]'),function(s){try{var j=JSON.parse(s.textContent);if(j&&/Article|NewsArticle|BlogPosting/.test(j['@type'])){j.editor=(r||h).k.n.map(function(n){return{'@type':'Person',name:n}});s.textContent=JSON.stringify(j);return true}}catch(e){}});
 return true}
function tira(a){function t(){[].forEach.call(a.childNodes,function(n){if(n.nodeType===3&&T.am.test(n.nodeValue))n.nodeValue=n.nodeValue.replace(T.am,'')})}t();if(window.MutationObserver)new MutationObserver(t).observe(a,{childList:true,subtree:true,characterData:true})}
fetch(J).then(function(r){return r.ok?r.json():null}).then(function(j){var g=j&&j.paginas&&j.paginas[c];if(!g||!g.length)return;
 var s=d.createElement('style');s.id='was-rev-css';s.textContent='.was-rev{margin:6px 0 0;font:400 15px/1.55 Lato,sans-serif;color:inherit;opacity:.92}.was-rev-i{display:block}.was-rev strong{font-weight:700;color:inherit}';d.head.appendChild(s);
 function vai(){if(poe(g))return;var o=new MutationObserver(function(){if(poe(g))o.disconnect()});o.observe(d.documentElement,{childList:true,subtree:true});setTimeout(function(){o.disconnect()},15000)}
 if(d.readyState==='loading')d.addEventListener('DOMContentLoaded',vai);else vai()}).catch(function(){});
})();
