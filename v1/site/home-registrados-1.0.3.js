/* 1.0.3 (31/12/2026): o carregador do "Neste dia" pede a neste-dia-1.1.9.js (calendario na largura do celular) e, se falhar, a 1.1.8. Desfazer: voltar para home-registrados-1.0.2.js. */
/* 1.0.2 (26/12/2026): o carregador do "Neste dia" pede a neste-dia-1.1.8.js (contexto nos fatos curtos) e, se falhar, a 1.1.7. O resto e igual a 1.0.1. Desfazer: voltar o script registrado homeregistrados para 1.0.1. */
/* 1.0.1 (25/12/2026): o carregador do "Neste dia" pede a neste-dia-1.1.7.js (miniaturas sem cortar rosto) e, se falhar, a 1.1.6. O resto e igual a 1.0.0. Desfazer: voltar o rodape da Home para home-registrados-1.0.0.js. */
/* WAS home-registrados 1.0.0 (21/12/2026, chat 70; pedido do Alberto: economia de trafego do Webflow). Scripts da Home (rodape). Mesmo conteudo dos scripts registrados que vinham do CDN do Webflow, um apos o outro, na mesma ordem, cada um isolado em try/catch: wasnestedialoader-1.1.6.js, wasgecred-1.0.0.js, was300rotas-1.0.0.js. Nunca editar: fazer versao nova. Desfazer: backup-webflow/scripts-registrados-2026-12-21/LEIA.md */
/* ---- wasnestedialoader-1.1.6.js ---- */
try{
(function(){var P='/v1/neste-dia/',W='https://was-mapa-dados.albertoandrich.workers.dev'+P,J='https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@87675d863feac50250b02cb1887f617f71db4679'+P;window.WAS_ND_DADOS=[W+'neste-dia-dados.json',J+'neste-dia-dados.json'];var U=[W+'neste-dia-1.1.9.js',W+'neste-dia-1.1.8.js',J+'neste-dia-1.1.3.js'];function go(i){fetch(U[i]).then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(t){if(t.indexOf('__wasNesteDia')<0)throw 0;var s=document.createElement('script');s.src=URL.createObjectURL(new Blob([t],{type:'text/javascript'}));document.body.appendChild(s)}).catch(function(){if(i+1<U.length)go(i+1)})}if(!document.querySelector('[data-neste-dia]'))return;go(0)})();
}catch(e){if(window.console)console.error("WAS wasnestedialoader-1.1.6.js",e)}
/* ---- wasgecred-1.0.0.js ---- */
try{
(function(){var U='https://was-mapa-dados.albertoandrich.workers.dev/v1/home/ge-creditos-1.0.0.json';
function lg(){var p=location.pathname.split('/')[1];return /^(en|es|fr)$/.test(p)?p:'pt';}
function css(){if(document.getElementById('ge-cred-css'))return;var s=document.createElement('style');s.id='ge-cred-css';s.textContent='#grandes-exploradores-home .ge-cred{font-size:11px;line-height:1.35;opacity:.62;margin:6px 0 8px;font-style:normal;letter-spacing:0}';document.head.appendChild(s);}
function go(d){css();var L=lg();var c=document.querySelectorAll('#grandes-exploradores-home .dw-card');for(var i=0;i<c.length;i++){var a=c[i].querySelector('a[href*="/explorers/"]');var im=c[i].querySelector('img');if(!a||!im||c[i].querySelector('.ge-cred'))continue;var sl=a.getAttribute('href').split('/').filter(Boolean).pop();var t=d[sl]&&(d[sl][L]||d[sl].pt);if(!t)continue;var e=document.createElement('div');e.className='ge-cred';e.textContent=t;im.insertAdjacentElement('afterend',e);}}
function run(){if(!document.getElementById('grandes-exploradores-home'))return;fetch(U).then(function(r){return r.json();}).then(go).catch(function(){});}
if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',run);}else{run();}})();
}catch(e){if(window.console)console.error("WAS wasgecred-1.0.0.js",e)}
/* ---- was300rotas-1.0.0.js ---- */
try{
/* 13/12/2026: capa do Mapa da aventura na home: agora sao exatamente 300 rotas. Troca 'Quase/Nearly/Casi/Pres de 300' por '300'. Desfazer: remove_page_script was300rotas na home. */(function(){function f(){var e=document.querySelector('#mapa-da-aventura .wascapa-txt');if(!e)return;var w=e.firstChild;if(w&&w.nodeType===3)w.nodeValue=w.nodeValue.replace(/^(Quase|Nearly|Casi|Près de|Presque) 300 /,'300 ')}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){f();setTimeout(f,300)});else{f();setTimeout(f,300)}window.addEventListener('load',f)})();
}catch(e){if(window.console)console.error("WAS was300rotas-1.0.0.js",e)}
