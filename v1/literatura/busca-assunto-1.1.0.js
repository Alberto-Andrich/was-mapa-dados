/* WAS Literatura: busca por assunto + Monte a sua coleção 1.1.0 (06/12/2026, aprovados pelo Alberto). Índice: was-mapa-dados v1/literatura/busca-assunto-indice.json */
(function(){
if(window.__wasBA)return;window.__wasBA=1;
var nav=document.querySelector('[data-bib=nav]');if(!nav)return;
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0;
var IDX='https://was-mapa-dados.albertoandrich.workers.dev/v1/literatura/busca-assunto-indice.json';
var N=' ',T={
h:['Procure por assunto','Search by topic','Busca por tema','Chercher par thème'],
s:['Escreva um tema com as suas palavras. A busca entende o assunto, mesmo sem a palavra exata do título.','Type a topic in your own words. The search understands the subject, even without the exact words of the title.','Escribe un tema con tus propias palabras. La búsqueda entiende el asunto, aunque no uses las palabras exactas del título.','Écrivez un thème avec vos propres mots. La recherche comprend le sujet, même sans les mots exacts du titre.'],
ph:['Ex.: travessias no gelo, naufrágios, Amazônia','E.g. crossings on the ice, shipwrecks, Amazon','Ej.: travesías en el hielo, naufragios, Amazonia','Ex.'+N+': traversées sur la glace, naufrages, Amazonie'],
b:['Buscar','Search','Buscar','Chercher'],
c:['Limpar','Clear','Borrar','Effacer'],
n1:['1 livro sobre','1 book about','1 libro sobre','1 livre sur'],
nn:['{n} livros sobre','{n} books about','{n} libros sobre','{n} livres sur'],
as:['Assuntos ligados:','Related topics:','Temas relacionados:','Thèmes liés'+N+':'],
no:['Nenhum livro encontrado. Tente outro assunto.','No books found. Try another topic.','No encontramos libros. Prueba otro tema.','Aucun livre trouvé. Essayez un autre thème.'],
ex:['Experimente:','Try:','Prueba:','Essayez'+N+':'],
m:['Mostrar mais','Show more','Mostrar más','Afficher plus'],
er:['A busca está indisponível agora. Navegue pelas estantes abaixo.','Search is unavailable right now. Browse the shelves below.','La búsqueda no está disponible ahora. Recorre las estanterías abajo.','La recherche est indisponible pour le moment. Parcourez les étagères ci-dessous.']};
var EX=[['travessias no gelo','naufrágios','mulheres exploradoras','Amazônia','cavernas','volta ao mundo'],['crossings on the ice','shipwrecks','women explorers','Amazon','caves','around the world'],['travesías en el hielo','naufragios','mujeres exploradoras','Amazonia','cuevas','vuelta al mundo'],['traversées sur la glace','naufrages','femmes exploratrices','Amazonie','grottes','tour du monde']][L];
var Q=L==3?['«'+N,N+'»']:['“','”'];
var SW=' de da do das dos e o a os as em no na nos nas num numa um uma uns umas para pra por pelo pela com sem sobre que ao aos the of and in on at to for with about an from into el la los las en y del al un una unos con sin sobre por para le les des du et au aux dans pour avec sur une un d l livro livros book books libro libros livre livres historia historias story stories quero want quiero veux ';
function n(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'')}
function ws(s){return n(s).match(/[a-z0-9]+/g)||[]}
function st(w){return w.length>4&&/oes$/.test(w)?w.slice(0,-2):w.length>4&&/s$/.test(w)?w.slice(0,-1):w}
function e(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var CARDS={};
document.querySelectorAll('[data-bib-lista] .dw-card').forEach(function(c){var a=c.querySelector('a[data-livro]');if(!a)return;var sl=a.getAttribute('data-livro');if(!sl||CARDS[sl])return;
var t=[].map.call(c.querySelectorAll('.dw-card-h,[data-bib=autor],.dw-card-p'),function(x){return x.textContent}).join(' ');CARDS[sl]={el:c,w:ws(t)}});
var st0=document.createElement('style');st0.textContent='.bq{margin:34px 0 30px;padding:26px 26px 22px;background:#11161d;border:1px solid #262d37;border-radius:4px;font-family:Lato,sans-serif;color:#e6e6e6}.bq h2{font:700 24px/1.2 Montserrat,sans-serif;color:#fff;margin:0 0 8px;text-transform:none}.bq-s{font-size:15px;line-height:1.5;color:#aeb8c3;margin:0 0 16px}.bq-f{display:flex;gap:10px}.bq-f input{flex:1;min-width:0;height:52px;padding:0 16px;background:#0c1117;border:1px solid #3a434e;border-radius:3px;color:#fff;font:400 17px Lato,sans-serif}.bq-f input:focus{outline:none;border-color:#64aaff;box-shadow:0 0 0 2px rgba(100,170,255,.25)}.bq-f button{height:52px;padding:0 20px;border-radius:3px;border:1px solid #b90000;background:#b90000;color:#fff;font:600 14px Montserrat,sans-serif;cursor:pointer}.bq-f button.bq-c{background:none;border-color:#3a434e}.bq-x{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:14px;font-size:13px;color:#8794a1}.bq-x button{padding:6px 12px;border:1px solid #3a434e;border-radius:999px;background:none;color:#e6e6e6;font:400 13px Lato,sans-serif;cursor:pointer}.bq-x button:hover,.bq-x button:focus-visible{border-color:#c9d1d9;color:#fff}.bq-r{margin-top:22px}.bq-r[hidden]{display:none}.bq-n{font:700 19px/1.3 Montserrat,sans-serif;color:#fff;margin:0 0 6px}.bq-a{font-size:13px;color:#8794a1;margin:0}.bq-r .dw-cards{margin-top:20px}.bq-m{margin-top:18px;height:46px;padding:0 20px;border:1px solid #3a434e;border-radius:3px;background:none;color:#fff;font:600 14px Montserrat,sans-serif;cursor:pointer}@media(max-width:600px){.bq{padding:20px 16px}.bq-f{flex-wrap:wrap}.bq-f input{flex-basis:100%}}';document.head.appendChild(st0);
var box=document.createElement('section');box.className='bq';box.setAttribute('role','search');
box.innerHTML='<h2>'+e(T.h[L])+'</h2><p class="bq-s">'+e(T.s[L])+'</p><form class="bq-f"><label for="bq-i" style="position:absolute;left:-9999px">'+e(T.h[L])+'</label><input id="bq-i" type="search" autocomplete="off" enterkeyhint="search" placeholder="'+e(T.ph[L])+'"><button type="submit">'+e(T.b[L])+'</button><button type="button" class="bq-c" hidden>'+e(T.c[L])+'</button></form><div class="bq-x"><span>'+e(T.ex[L])+'</span>'+EX.map(function(x){return '<button type="button">'+e(x)+'</button>'}).join('')+'</div><div class="bq-r" aria-live="polite" hidden></div>';
nav.parentNode.insertBefore(box,nav);
var inp=box.querySelector('input'),fm=box.querySelector('form'),R=box.querySelector('.bq-r'),cl=box.querySelector('.bq-c'),D=null,ld=null,tm;
function load(){if(!ld)ld=fetch(IDX).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){D=j;return j});return ld}
function busca(q){
var nq=' '+ws(q).join(' ')+' ',tk=ws(q).filter(function(w){return w.length>1&&SW.indexOf(' '+w+' ')<0}).map(st);
if(!tk.length)return null;var cs=[],sc={};
D.c.forEach(function(c){var hit={};c[2].forEach(function(t){if(t.indexOf(' ')>0){if(nq.indexOf(' '+t+' ')>=0)tk.forEach(function(k,i){if(t.indexOf(k)>=0)hit[i]=1})}else tk.forEach(function(k,i){if(k==t||(t.length>=4&&k.indexOf(t)==0&&k.length-t.length<=3)||(k.length>=4&&t.indexOf(k)==0))hit[i]=1})});
var hk=Object.keys(hit);if(hk.length){cs.push(c[1][L]);c[3].forEach(function(b){var s=D.b[b];sc[s]=sc[s]||{};hk.forEach(function(i){sc[s][i]=Math.max(sc[s][i]||0,2)})})}});
Object.keys(CARDS).forEach(function(s){var w=CARDS[s].w;tk.forEach(function(k,i){if(w.some(function(x){return x==k||(k.length>=4&&x.indexOf(k)==0)})){sc[s]=sc[s]||{};sc[s][i]=3}})});
var rs=Object.keys(sc).filter(function(s){return CARDS[s]}).map(function(s){var o=sc[s],k=Object.keys(o);return{s:s,n:k.length,v:k.reduce(function(a,i){return a+o[i]},0)}});
rs.sort(function(a,b){return b.n-a.n||b.v-a.v});
var top=rs.length&&rs[0].n;if(tk.length>1){var all=rs.filter(function(r){return r.n==top});if(all.length>=4)rs=all}
return{r:rs,c:cs}}
function mostra(q){q=(q||'').trim();cl.hidden=!q;if(q.length<3){R.hidden=true;R.innerHTML='';return}
load().then(function(){var o=busca(q);if(!o){R.hidden=true;return}R.hidden=false;
if(!o.r.length){R.innerHTML='<p class="bq-n">'+e(T.no[L])+'</p>';return}
var h='<p class="bq-n">'+e((o.r.length==1?T.n1[L]:T.nn[L].replace('{n}',o.r.length))+' '+Q[0]+q+Q[1])+'</p>'+(o.c.length?'<p class="bq-a">'+e(T.as[L]+' '+o.c.slice(0,5).join(' · '))+'</p>':'');
R.innerHTML=h+'<div data-bib-lista="busca"><div class="dw-cards"></div></div>';var g=R.querySelector('.dw-cards'),i=0;
function mais(){o.r.slice(i,i+12).forEach(function(r){var k=CARDS[r.s].el.cloneNode(true);k.querySelectorAll('.was-sh').forEach(function(x){x.remove()});g.appendChild(k)});i+=12;var mb=R.querySelector('.bq-m');if(mb)mb.remove();
if(i<o.r.length){var b=document.createElement('button');b.type='button';b.className='bq-m';b.textContent=T.m[L]+' ('+(o.r.length-i)+')';b.onclick=mais;R.appendChild(b)}}
mais()}).catch(function(){R.hidden=false;R.innerHTML='<p class="bq-a">'+e(T.er[L])+'</p>'})}
fm.addEventListener('submit',function(ev){ev.preventDefault();clearTimeout(tm);mostra(inp.value)});
inp.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(function(){mostra(inp.value)},300)});
inp.addEventListener('focus',load,{once:true});
cl.addEventListener('click',function(){inp.value='';mostra('');inp.focus()});
box.querySelector('.bq-x').addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;inp.value=b.textContent;mostra(inp.value)});
var u=new URLSearchParams(location.search).get('q');if(u){inp.value=u;mostra(u)}

/* ---------- Monte a sua coleção (1.1.0) ---------- */
var K={
h:['Monte a sua coleção','Build your collection','Arma tu colección','Composez votre collection'],
s:['Escolha os assuntos de que você gosta e monte uma estante só sua. Ela fica guardada neste navegador, sem cadastro, e pode ser enviada por link.','Pick the topics you like and build a shelf of your own. It stays saved in this browser, with no sign-up, and you can share it by link.','Elige los temas que te gustan y arma una estantería solo tuya. Queda guardada en este navegador, sin registro, y puedes compartirla con un enlace.','Choisissez les thèmes qui vous plaisent et composez votre propre étagère. Elle reste enregistrée dans ce navigateur, sans inscription, et se partage par un lien.'],
ab:['Montar a minha coleção','Build my collection','Armar mi colección','Composer ma collection'],
t:['1. Assuntos','1. Topics','1. Temas','1. Thèmes'],
l:['2. Idiomas que você lê','2. Languages you read','2. Idiomas que lees','2. Langues que vous lisez'],
y:['3. Tipo de livro','3. Kind of book','3. Tipo de libro','3. Type de livre'],
q:['4. Quantos livros','4. How many books','4. Cuántos libros','4. Combien de livres'],
ya:['Todos','All','Todos','Tous'],yr:['Relatos de quem esteve lá','First-hand accounts','Relatos de quien estuvo allí','Récits de ceux qui y étaient'],yb:['Biografias','Biographies','Biografías','Biographies'],
go:['Montar','Build','Armar','Composer'],
r:['Sua coleção: {n} livros','Your collection: {n} books','Tu colección: {n} libros','Votre collection'+N+': {n} livres'],
r1:['Sua coleção: 1 livro','Your collection: 1 book','Tu colección: 1 libro','Votre collection'+N+': 1 livre'],
sv:['Guardada neste navegador.','Saved in this browser.','Guardada en este navegador.','Enregistrée dans ce navigateur.'],
cp:['Copiar link da coleção','Copy collection link','Copiar enlace de la colección','Copier le lien de la collection'],
ok:['Link copiado','Link copied','Enlace copiado','Lien copié'],
ap:['Apagar coleção','Delete collection','Borrar colección','Effacer la collection'],
ve:['Você tem uma coleção guardada ({n} livros).','You have a saved collection ({n} books).','Tienes una colección guardada ({n} libros).','Vous avez une collection enregistrée ({n} livres).'],
vv:['Ver a coleção','See the collection','Ver la colección','Voir la collection'],
nt:['Escolha pelo menos um assunto.','Pick at least one topic.','Elige al menos un tema.','Choisissez au moins un thème.'],
nb:['Nenhum livro com essa combinação. Tente mais assuntos ou mais idiomas.','No books match this combination. Try more topics or languages.','Ningún libro con esa combinación. Prueba más temas o idiomas.','Aucun livre pour cette combinaison. Essayez plus de thèmes ou de langues.']};
var LG=[['pt','Português','Portuguese','Portugués','Portugais'],['en','Inglês','English','Inglés','Anglais'],['es','Espanhol','Spanish','Español','Espagnol'],['fr','Francês','French','Francés','Français']];
var TEMAS=['polar','travessia','montanha','mar','naufragio','aviacao','deserto','selva','rio','cavernas','mergulho','vulcoes','animais','ciencia','indigenas','mulheres','navegadores','voltamundo','estrada','caminhada','ilhas','africa','asia','americas','brasil','oceania','historia','perigo'];
var SK='wasColecao';
var cs=document.createElement('style');cs.textContent='.bc{margin-top:22px;padding-top:20px;border-top:1px solid #262d37}.bc-o{height:46px;padding:0 20px;border:1px solid #3a434e;border-radius:3px;background:none;color:#fff;font:600 14px Montserrat,sans-serif;cursor:pointer}.bc-o:hover{border-color:#c9d1d9}.bc-f[hidden]{display:none}.bc-f{margin-top:18px}.bc-f h3{font:700 20px/1.2 Montserrat,sans-serif;color:#fff;margin:0 0 6px;text-transform:none}.bc-k{font:600 13px/1.3 Montserrat,sans-serif;color:#c9d1d9;margin:18px 0 8px}.bc-c{display:flex;flex-wrap:wrap;gap:8px}.bc-c label{position:relative}.bc-c input{position:absolute;opacity:0;pointer-events:none}.bc-c span{display:inline-block;padding:7px 13px;border:1px solid #3a434e;border-radius:999px;color:#e6e6e6;font:400 14px Lato,sans-serif;cursor:pointer}.bc-c input:checked+span{background:#b90000;border-color:#b90000;color:#fff}.bc-c input:focus-visible+span{outline:2px solid #64aaff;outline-offset:2px}.bc-g{margin-top:20px;height:48px;padding:0 26px;border:1px solid #b90000;border-radius:3px;background:#b90000;color:#fff;font:600 15px Montserrat,sans-serif;cursor:pointer}.bc-m{margin-top:10px;font-size:14px;color:#ffb4b4}.bc-r{margin-top:24px}.bc-r[hidden]{display:none}.bc-a{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}.bc-a button{height:40px;padding:0 16px;border:1px solid #3a434e;border-radius:3px;background:none;color:#fff;font:600 13px Montserrat,sans-serif;cursor:pointer}.bc-v{margin-top:14px;font-size:14px;color:#aeb8c3}.bc-v button{background:none;border:0;padding:0;color:#64aaff;font:inherit;text-decoration:underline;cursor:pointer}';document.head.appendChild(cs);
function langs(c){var x=c.querySelector('[data-bib=selo]');var t=x?n(x.textContent):'';return t.match(/pt|en|es|fr/g)||[]}
function chk(name,val,lab,on,type){return '<label><input type="'+(type||'checkbox')+'" name="'+name+'" value="'+e(val)+'"'+(on?' checked':'')+'><span>'+e(lab)+'</span></label>'}
var bc=document.createElement('div');bc.className='bc';
bc.innerHTML='<button type="button" class="bc-o" aria-expanded="false">'+e(K.ab[L])+' →</button><div class="bc-v" hidden></div><form class="bc-f" hidden><h3>'+e(K.h[L])+'</h3><p class="bq-s">'+e(K.s[L])+'</p><div class="bc-k">'+e(K.t[L])+'</div><div class="bc-c" data-k="t"></div><div class="bc-k">'+e(K.l[L])+'</div><div class="bc-c">'+LG.map(function(g,i){return chk('l',g[0],g[L+1],i==L||i==0)}).join('')+'</div><div class="bc-k">'+e(K.y[L])+'</div><div class="bc-c">'+chk('y','',K.ya[L],1,'radio')+chk('y','relato',K.yr[L],0,'radio')+chk('y','biografia',K.yb[L],0,'radio')+'</div><div class="bc-k">'+e(K.q[L])+'</div><div class="bc-c">'+[5,10,20].map(function(v){return chk('q',v,String(v),v==10,'radio')}).join('')+'</div><button type="submit" class="bc-g">'+e(K.go[L])+'</button><div class="bc-m" role="alert"></div></form><div class="bc-r" aria-live="polite" hidden></div>';
box.appendChild(bc);
var bo=bc.querySelector('.bc-o'),bf=bc.querySelector('.bc-f'),br=bc.querySelector('.bc-r'),bv=bc.querySelector('.bc-v'),bm=bc.querySelector('.bc-m');
function abre(){bf.hidden=false;bo.setAttribute('aria-expanded','true');load().then(function(){var w=bc.querySelector('[data-k=t]');if(w.firstChild)return;var M={};D.c.forEach(function(c){M[c[0]]=c});w.innerHTML=TEMAS.filter(function(k){return M[k]}).map(function(k){return chk('t',k,M[k][1][L],0)}).join('')})}
bo.addEventListener('click',function(){if(bf.hidden)abre();else{bf.hidden=true;bo.setAttribute('aria-expanded','false')}});
function mostraCol(sl,salva){sl=sl.filter(function(s){return CARDS[s]});if(!sl.length){br.hidden=true;return}
if(salva)try{localStorage.setItem(SK,JSON.stringify(sl))}catch(x){}
br.hidden=false;br.innerHTML='<p class="bq-n">'+e(sl.length==1?K.r1[L]:K.r[L].replace('{n}',sl.length))+'</p><p class="bq-a">'+e(K.sv[L])+'</p><div class="bc-a"><button type="button" data-a="cp">'+e(K.cp[L])+'</button><button type="button" data-a="ap">'+e(K.ap[L])+'</button></div><div data-bib-lista="colecao"><div class="dw-cards"></div></div>';
var g=br.querySelector('.dw-cards');sl.forEach(function(s){var k=CARDS[s].el.cloneNode(true);k.querySelectorAll('.was-sh').forEach(function(x){x.remove()});g.appendChild(k)});
br.querySelector('[data-a=cp]').onclick=function(){var u=location.origin+location.pathname+'?colecao='+sl.join(',');var b=this;function ok(){b.textContent=K.ok[L];setTimeout(function(){b.textContent=K.cp[L]},2000)}if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(u).then(ok,function(){prompt('',u)});else prompt('',u)};
br.querySelector('[data-a=ap]').onclick=function(){try{localStorage.removeItem(SK)}catch(x){}br.hidden=true;br.innerHTML='';bv.hidden=true};
bv.hidden=true}
bf.addEventListener('submit',function(ev){ev.preventDefault();bm.textContent='';
var v=function(nm){return [].map.call(bf.querySelectorAll('input[name='+nm+']:checked'),function(i){return i.value})};
var ts=v('t'),ls=v('l'),ty=v('y')[0]||'',qn=+(v('q')[0]||10);if(!ts.length){bm.textContent=K.nt[L];return}
var M={};D.c.forEach(function(c){M[c[0]]=c});var sc={};
ts.forEach(function(k){(M[k]?M[k][3]:[]).forEach(function(b){var s=D.b[b];sc[s]=(sc[s]||0)+1})});
var tyS={};if(ty&&M[ty])M[ty][3].forEach(function(b){tyS[D.b[b]]=1});
var rs=Object.keys(sc).filter(function(s){var c=CARDS[s];if(!c)return false;if(ty&&!tyS[s])return false;var lg=langs(c.el);return !lg.length||lg.some(function(x){return ls.indexOf(x)>=0})});
rs.sort(function(a,b){var fa=CARDS[a].el.querySelector('.bib-sem-foto')?0:1,fb=CARDS[b].el.querySelector('.bib-sem-foto')?0:1;return sc[b]-sc[a]||fb-fa});
rs=rs.slice(0,qn);if(!rs.length){bm.textContent=K.nb[L];return}
mostraCol(rs,1);br.scrollIntoView({behavior:'smooth',block:'start'})});
var cu=new URLSearchParams(location.search).get('colecao');
if(cu){mostraCol(cu.split(',').slice(0,30),0)}else{try{var sv=JSON.parse(localStorage.getItem(SK)||'[]').filter(function(s){return CARDS[s]});if(sv.length){bv.hidden=false;bv.innerHTML=e(K.ve[L].replace('{n}',sv.length))+' <button type="button">'+e(K.vv[L])+'</button>';bv.querySelector('button').onclick=function(){mostraCol(sv,0)}}}catch(x){}}
})();
