(function(){var L=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'',P=L?'/'+L:'';
window.xcL={P:P,gb:/(corrente|estreito|mar|aeroporto|marechal|ba[ií]a|cabo|ilhas?|rio|geleira|terra|canal|monte|pico|lago|fiorde|vale|passagem|current|strait|sea|bay|cape|islands?|glacier|river|land|channel|mount|lake|fjord|valley|corriente|estrecho|aeropuerto|glaciar|isla|r[ií]o|tierra|lago|valle)\s+((de|do|da|del|of|the)\s+)?$/i,ga:/^\s+(Current|Glacier|Strait|Sea|Bay|River|Islands?|Airport|Land|Channel|Mountains?|Lake|Fjord|Range|Peak)\b/,no:'a,h1,h2,h3,h4,h5,h6,nav,header,footer,button,figcaption,.wn,.dw-cap,.dw-small,.ds-card,.dw-card,.dw-facts,.dw-stats,.dw-nav,.w-dyn-item,[data-xc],#creditos,.xc-nota,.w-condition-invisible',D:function(){var k='xclx4'+L,d=null;try{d=JSON.parse(sessionStorage.getItem(k))}catch(e){}if(d)return Promise.resolve(d);
return fetch(P+'/dados-lugares').then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(t){var x=new DOMParser().parseFromString(t,'text/html'),ok={},m={};
function add(u,n){n=(n||'').trim();if(n.length>3&&!m[n])m[n]=u}
x.querySelectorAll('[data-xs]').forEach(function(e){var u='/destinations/'+e.getAttribute('data-xs');ok[u]=1;add(u,e.getAttribute('data-xn'))});
x.querySelectorAll('[data-xe]').forEach(function(e){var u='/explorers/'+e.getAttribute('data-xe');ok[u]=1;add(u,e.getAttribute('data-xn'))});
var v={};try{v=JSON.parse(x.getElementById('xc-var').textContent)}catch(e){}
return fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/links/grupos.json').then(function(r){return r.json()}).catch(function(){return{}}).then(function(g){g=g.v||{};Object.keys(g).forEach(function(u){v[u]=(v[u]||[]).concat(g[u])});
Object.keys(v).forEach(function(u){if(ok[u]||/^\/(mundo-was|aventureiros-e-exploradores)\//.test(u))v[u].forEach(function(n){add(u,n)})});
d=Object.keys(m).map(function(n){return[n,m[n]]});try{sessionStorage.setItem(k,JSON.stringify(d))}catch(e){}return d})})}}})();
