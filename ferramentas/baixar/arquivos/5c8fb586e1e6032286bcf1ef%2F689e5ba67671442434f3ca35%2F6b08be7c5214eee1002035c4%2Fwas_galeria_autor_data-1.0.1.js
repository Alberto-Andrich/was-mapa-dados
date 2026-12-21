(function(){function go(){
var L=(location.pathname.match(/^\/(en|es)\//)||[])[1]||'pt';
var s=document.createElement('style');s.textContent='@media (max-width:767px){.cpg-galerias-authorcopyright{text-align:center!important;padding-left:16px!important;padding-right:16px!important}}.cpg-galerias-fotografo-link.was-azul .cpg-galerias-fotografo-nome{color:#64aaff!important;text-decoration:underline;text-decoration-color:rgba(100,170,255,.55);text-underline-offset:3px}';document.body.appendChild(s);
var a=document.querySelector('.cpg-galerias-fotografo-link'),n=a&&a.querySelector('.cpg-galerias-fotografo-nome');
if(a){var po=a.querySelector('.cpg-galerias-fotografo-por');if(po&&L==='en')po.textContent='By ';if(!n||!n.textContent.trim()){a.style.display='none'}else{var h=a.getAttribute('href')||'',m=h.match(/\/autores\/([^\/?#]+)/);
if(m&&!/varios/.test(m[1])){var p=(L==='pt'?'':'/'+L)+'/aventureiros-e-exploradores/'+m[1];fetch(p,{method:'HEAD'}).then(function(r){if(r.ok){a.setAttribute('href',p);a.classList.add('was-azul')}}).catch(function(){})}}}
var d=document.querySelector('.cpg-galerias-datadepublicacao'),t=d&&d.textContent.trim().match(/^(\d{4})-(\d{2})-(\d{2})$/);
if(t){var dt=new Date(Date.UTC(+t[1],+t[2]-1,+t[3]));d.textContent=new Intl.DateTimeFormat({pt:'pt-BR',en:'en-US',es:'es-ES'}[L],{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'}).format(dt)}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();