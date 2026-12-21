(function(){var p=location.pathname,L=/^\/en(\/|$)/.test(p)?'en':/^\/es(\/|$)/.test(p)?'es':'pt';
var N={pt:'português inglês espanhol francês alemão holandês russo chinês árabe italiano norueguês dinamarquês|original|Disponível em',en:'Portuguese English Spanish French German Dutch Russian Chinese Arabic Italian Norwegian Danish|original|Available in',es:'portugués inglés español francés alemán neerlandés ruso chino árabe italiano noruego danés|original|Disponible en'}[L].split('|'),K='pt en es fr de nl ru zh ar it no da'.split(' '),W=N[0].split(' '),O=K.slice(0,9);
function nm(c){var i=K.indexOf(c);return i<0?c.toUpperCase():W[i]}
function go(){document.querySelectorAll('[data-bib=selo],[data-lv=selo]').forEach(function(e){if(e.getAttribute('data-idi'))return;var t=e.textContent.trim().toLowerCase();if(!/^[a-z]{2}\*?( [a-z]{2}\*?)*$/.test(t))return;var s={},o=null;t.split(' ').forEach(function(k){var c=k.slice(0,2);s[c]=1;if(k.length>2)o=c});
var r=(o?[o]:[]).concat(O.filter(function(c){return s[c]&&c!=o}),Object.keys(s).filter(function(c){return O.indexOf(c)<0&&c!=o})),lv=e.matches('[data-lv=selo]');
e.setAttribute('data-idi','1');e.removeAttribute('data-ed');e.classList.remove('outro');e.classList.add('was-idi');e.innerHTML='';
if(lv){var l=document.createElement('span');l.className='was-idi-l';l.textContent=N[2];e.appendChild(l)}
r.forEach(function(c){var b=document.createElement('abbr');b.className='was-idi-c'+(c==o?' o':'');b.textContent=c.toUpperCase();b.title=nm(c)+(c==o?' ('+N[1]+')':'');e.appendChild(b)});
if(lv&&o){var n=document.createElement('span');n.className='was-idi-n';n.textContent=N[1].charAt(0).toUpperCase()+N[1].slice(1)+': '+nm(o);e.appendChild(n)}
e.setAttribute('aria-label',N[2]+' '+r.map(nm).join(', '))})}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',go);else go();setTimeout(go,1500)})();