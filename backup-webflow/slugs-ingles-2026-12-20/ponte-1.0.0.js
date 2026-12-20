(function(){try{var P=[['/world','/mundo-was'],['/content','/conteudo'],['/about','/sobre-a-was'],['/contact/members-area','/contato/area-restrita'],['/contact','/contato'],['/membership','/membros']];
var l=location,m=l.pathname.match(/^(\/(?:en|es|fr))?(\/.*)$/);if(!m)return;var pre=m[1]||'',p=m[2];
for(var i=0;i<P.length;i++){var a=P[i][0];if(p===a||p.indexOf(a+'/')===0){var novo=l.pathname,velho=pre+P[i][1]+p.slice(a.length);
history.replaceState(history.state,'',velho+l.search+l.hash);window.__wasPonte={novo:novo,velho:velho};
var volta=function(){if(location.pathname===velho)history.replaceState(history.state,'',novo+location.search+location.hash);};
window.addEventListener('load',function(){setTimeout(volta,2500);});break;}}}catch(e){}})();