/* WAS livros 1.2.0 (06/12/2026): carrega livros-1.2.0.css; crédito só da capa (resto num <span class="was-crf"> escondido); botão de compartilhar em cada card de livro que ainda não tem (fora da Literatura) e na página de cada livro. Sem dependências. */
(function(){
var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/livros/';
var l=document.createElement('link');l.rel='stylesheet';l.href=W+'livros-1.2.0.css';document.head.appendChild(l);
var lg=(document.documentElement.lang||'pt').slice(0,2).toLowerCase(),L={pt:0,en:1,es:2,fr:3}[lg];if(L==null)L=0;
var K={sh:['Compartilhar este livro','Share this book','Compartir este libro','Partager ce livre'],em:['E-mail','Email','Correo','E-mail'],cp:['Copiar link','Copy link','Copiar enlace','Copier le lien'],ok:['Link copiado','Link copied','Enlace copiado','Lien copié'],rec:['Recomendação de leitura da World Adventure Society:','Reading recommendation from the World Adventure Society:','Recomendación de lectura de la World Adventure Society:','Recommandation de lecture de la World Adventure Society :']};
var IC='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>';
var CAPA=/^(Capa|Cover|Portada|Couverture)/i,JUNTO=/^((?:Capa|Cover|Portada|Couverture))(\s+(?:e|and|y|et)\s+(?:fotos|photos))(?=\s*:)/i,FOTOS=/[.;]\s+(?:Fotos?|Photos?)\s*:/i;
function cred(el){if(el.getAttribute('data-crf')||el.children.length)return;var t=el.textContent;if(!t.trim())return;el.setAttribute('data-crf','1');if(!CAPA.test(t.trim()))return;
var m=t.match(JUNTO),s=document.createElement('span');s.className='was-crf';if(m){el.textContent=m[1];s.textContent=m[2];el.appendChild(s);el.appendChild(document.createTextNode(t.slice(m[0].length)));return}
var i=t.search(FOTOS);if(i<0)return;el.textContent=t.slice(0,i+1);s.textContent=t.slice(i+1);el.appendChild(s)}
var M=null,MB=null;function fecha(){if(M){M.remove();M=null}if(MB){MB.setAttribute('aria-expanded','false');MB=null}}
function avisa(){var t=document.createElement('div');t.textContent=K.ok[L];t.setAttribute('role','status');t.style.cssText='position:fixed;left:50%;bottom:28px;transform:translateX(-50%);z-index:10000;background:#fff;color:#11161d;padding:10px 18px;font:600 14px Lato,sans-serif;border-radius:4px;box-shadow:0 8px 24px rgba(0,0,0,.4)';document.body.appendChild(t);setTimeout(function(){t.remove()},1800)}
function copia(u){if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(u).then(avisa,function(){prompt('',u)});else prompt('',u)}
function abre(h){if(/^mailto:/.test(h)){location.href=h;return}var w=null;try{w=window.open(h,'_blank')}catch(x){}if(w){try{w.opener=null}catch(x){}}else location.href=h}
function compartilha(b,u,t){var txt=K.rec[L]+' '+t;if(navigator.share&&matchMedia('(hover:none)').matches){navigator.share({title:t,text:txt,url:u}).catch(function(){});return}
var j=M&&MB===b;fecha();if(j)return;var E=encodeURIComponent,m=document.createElement('div');m.className='wl-m';m.setAttribute('role','menu');
[['WhatsApp','https://wa.me/?text='+E(txt+' '+u)],[K.em[L],'mailto:?subject='+E(t)+'&body='+E(txt+'\n'+u)],['Facebook','https://www.facebook.com/sharer/sharer.php?u='+E(u)],['LinkedIn','https://www.linkedin.com/sharing/share-offsite/?url='+E(u)],['X','https://twitter.com/intent/tweet?text='+E(txt)+'&url='+E(u)]].forEach(function(o){var a=document.createElement('a');a.href=o[1];a.textContent=o[0];a.setAttribute('role','menuitem');a.onclick=function(ev){ev.preventDefault();fecha();abre(o[1])};m.appendChild(a)});
var c=document.createElement('button');c.type='button';c.textContent=K.cp[L];c.onclick=function(){fecha();copia(u)};m.appendChild(c);
document.body.appendChild(m);var r=b.getBoundingClientRect(),x=Math.min(Math.max(8,r.right-230),innerWidth-238),y=r.bottom+6;if(y+260>innerHeight&&r.top>270)y=r.top-6-m.offsetHeight;m.style.left=(x+scrollX)+'px';m.style.top=(y+scrollY)+'px';M=m;MB=b;b.setAttribute('aria-expanded','true')}
document.addEventListener('click',function(ev){if(M&&!M.contains(ev.target)&&!ev.target.closest('.wl-sh,.wl-shb'))fecha()});
document.addEventListener('keydown',function(ev){if(ev.key==='Escape')fecha()});
function card(c){if(c.querySelector('.was-sh,.wl-sh'))return;var a=c.querySelector('a.dw-card-link[data-livro],a.dw-card-link[href*="/indicacoes-de-literatura/"],a.dw-card-link[href*="/books/"]');if(!a||!c.querySelector('.was-mos,[data-bib]'))return;var h=a.getAttribute('href');if(!h||h.charAt(0)=='#')return;
if(getComputedStyle(c).position=='static')c.style.position='relative';var t=((c.querySelector('.dw-card-h')||{}).textContent||'').trim(),b=document.createElement('button');b.type='button';b.className='wl-sh';b.title=K.sh[L];b.setAttribute('aria-label',K.sh[L]+': '+t);b.innerHTML=IC;
b.onclick=function(ev){ev.preventDefault();ev.stopPropagation();compartilha(b,new URL(a.getAttribute('href'),location.href).href,t)};c.appendChild(b)}
function pagina(){var ld=document.querySelector('.lv-lead')||document.querySelector('.lv-meta');if(!ld||document.querySelector('.wl-shb'))return;var d=document.createElement('div');d.className='wl-shb';d.innerHTML='<button type="button">'+IC+'<span></span></button>';d.querySelector('span').textContent=K.sh[L];ld.parentNode.insertBefore(d,ld.nextSibling);
var b=d.querySelector('button');b.onclick=function(){var h=document.querySelector('h1');compartilha(b,location.origin+location.pathname,(h?h.textContent:document.title).trim())}}
function roda(){document.querySelectorAll('[data-bib=cred],.was-mos-cred,.lv-cred').forEach(cred);document.querySelectorAll('.dw-card').forEach(card);pagina()}
var tm;function agenda(){clearTimeout(tm);tm=setTimeout(roda,250)}
function liga(){roda();if(window.MutationObserver)new MutationObserver(agenda).observe(document.body,{childList:true,subtree:true})}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',liga);else liga();
})();
