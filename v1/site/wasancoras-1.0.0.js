/* wasancoras 1.0.0 (05/12/2026): no perfil de explorador, liga os links do sumario (.dw-nav) as secoes sem id, casando o texto do link com o h2, na ordem. */
(function(){function n(s){return(s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9 ]+/g,' ')}
function go(){var as=document.querySelectorAll('.dw-nav a[href^="#"]');if(!as.length)return;
var secs=[].slice.call(document.querySelectorAll('.dw-section,.dw-alt')).filter(function(s){var h=s.querySelector('h2');return h&&!s.querySelector('.dw-nav')});
var p=0;[].forEach.call(as,function(a){var id=decodeURIComponent(a.getAttribute('href').slice(1));if(!id||document.getElementById(id))return;
var ws=n(a.textContent).split(' ').filter(function(w){return w.length>=4}),k=-1;
for(var i=p;i<secs.length&&k<0;i++){var t=n(secs[i].querySelector('h2').textContent);for(var j=0;j<ws.length;j++){if(t.indexOf(ws[j])>=0){k=i;break}}}
if(k<0)k=p;if(k>=secs.length||secs[k].id)return;secs[k].id=id;p=k+1});
if(location.hash){var t=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(t)t.scrollIntoView()}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();