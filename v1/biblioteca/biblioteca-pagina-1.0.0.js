/* WAS biblioteca-pagina 1.0.0 (25/12/2026, chat 77): junta, sem mudar uma letra, os blocos que ficavam escritos no rodape da pagina Biblioteca do Webflow (links dos livros, abertura, Destaque literario, Costa Rica, Compartilhar), para tirar peso do Webflow. Carregar SEM defer, no mesmo lugar. Desfazer: colar backup-webflow/biblioteca-idiomas-2026-12-25/rodape-antes.html no rodape. Nunca editar: fazer versao nova. */
try{
(function(){var m=location.pathname.match(/^\/(en|es)(\/|$)/),L=m?m[1]:'pt',pre=m?'/'+L:'';
var T={pt:'Sobre o livro',en:'About the book',es:'Sobre el libro'}[L];
var LV='/indicacoes-de-literatura/';
document.querySelectorAll('[data-bib-lista] .dw-card-link').forEach(function(a){var t=a.querySelector('[data-bib=mais]'),sl=(a.getAttribute('data-livro')||'').trim(),h=sl?LV+sl:'';
var im=a.querySelector('.dw-card-img');if(!im||im.classList.contains('w-dyn-bind-empty')||!im.getAttribute('src'))a.classList.add('bib-sem-foto');
if(!h){a.removeAttribute('href');a.setAttribute('aria-disabled','true');a.setAttribute('tabindex','-1')}else{a.setAttribute('href',pre+h);if(t)t.textContent=T}});
})();
(function(){var m=location.pathname.match(/^\/(en|es)(\/|$)/);if(!m)return;var L=m[1],pre='/'+L;
var C={en:'Ernest Shackleton’s Endurance trapped in the ice of the Weddell Sea in 1915. This story is told in several books in this library. Photo: <a class="dw-link" href="/en/explorers/frank-hurley">Frank Hurley</a>, public domain.',es:'El Endurance de Ernest Shackleton, atrapado en el hielo del mar de Weddell en 1915. Esta historia aparece en varios libros de esta biblioteca. Foto: <a class="dw-link" href="/es/explorers/frank-hurley">Frank Hurley</a>, dominio público.'};
var A={en:'The ship Endurance trapped in the Weddell Sea ice under a lilac Antarctic winter sky',es:'El barco Endurance atrapado en el hielo del mar de Weddell, bajo un cielo lila de invierno antártico'};
var f=document.querySelector('[data-bib=abertura]');if(f){var c=f.querySelector('figcaption');if(c)c.innerHTML=C[L];var i=f.querySelector('img');if(i)i.setAttribute('alt',A[L])}
document.querySelectorAll('#inicio a[href^="/"],[data-bib=estante] a.dw-btn[href^="/"],#indique a[href^="/"]').forEach(function(a){var h=a.getAttribute('href');if(h.indexOf(pre+'/')!==0)a.setAttribute('href',pre+h)});
})();
}catch(e){console.error(e)}
try{
(function(){
var ini=document.getElementById('inicio');if(!ini||document.querySelector('.lit-dest'))return;
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0,PRE=['','/en','/es','/fr'][L];
function fr(s){return L==3?String(s).replace(/ ([:;?!»])/g,' $1').replace(/« /g,'« '):s}
function t(k){return fr(T[k][L])}
function e(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var T={
k:['Destaque literário','Literary highlight','Destacado literario','Coup de cœur littéraire'],
g:['28 homens, um navio esmagado pelo gelo da Antártica e ninguém no mundo sabendo onde eles estavam. Todos voltaram para casa.','28 men, a ship crushed by Antarctic ice and no one in the world knowing where they were. Every one of them came home.','28 hombres, un barco aplastado por el hielo antártico y nadie en el mundo sabiendo dónde estaban. Todos volvieron a casa.','28 hommes, un navire broyé par la glace de l’Antarctique et personne au monde ne sachant où ils étaient. Tous sont rentrés chez eux.'],
p:['Para escrever o livro, o jornalista americano Alfred Lansing conversou com dez sobreviventes da expedição Endurance e leu os diários de outros oito. O resultado se lê como um romance, mas cada cena aconteceu.','To write this book, American journalist Alfred Lansing interviewed ten survivors of the Endurance expedition and read the diaries of eight others. It reads like a novel, but every scene really happened.','Para escribir el libro, el periodista estadounidense Alfred Lansing conversó con diez sobrevivientes de la expedición Endurance y leyó los diarios de otros ocho. Se lee como una novela, pero cada escena ocurrió.','Pour écrire ce livre, le journaliste américain Alfred Lansing a interrogé dix survivants de l’expédition Endurance et lu les journaux de huit autres. Cela se lit comme un roman, mais chaque scène a eu lieu.'],
q:['Tínhamos visto Deus em seus esplendores, ouvido o texto que a natureza recita. Tínhamos alcançado a alma nua do homem.','We had seen God in His splendours, heard the text that Nature renders. We had reached the naked soul of man.','Habíamos visto a Dios en su esplendor, oído el texto que recita la naturaleza. Habíamos alcanzado el alma desnuda del hombre.','Nous avions vu Dieu dans sa splendeur, entendu le texte que récite la nature. Nous avions atteint l’âme nue de l’homme.'],
qa:['Ernest Shackleton, em South (1919)','Ernest Shackleton, South (1919)','Ernest Shackleton, en South (1919)','Ernest Shackleton, dans South (1919)'],
b1:['Sobre o livro','About the book','Sobre el libro','À propos du livre'],
b2:['Quem foi Shackleton','Who was Shackleton','Quién fue Shackleton','Qui était Shackleton'],
b3:['Leia o relato do próprio Shackleton, grátis (em inglês)','Read Shackleton’s own account, free','Lee el relato del propio Shackleton, gratis (en inglés)','Lisez le récit de Shackleton, gratuit (en anglais)'],
eh:['Comece por estes','Start with these','Empieza por estos','Commencez par ceux-ci'],
es:['Oito livros para quem quer viajar com os grandes exploradores.','Eight books for anyone who wants to travel with the great explorers.','Ocho libros para quien quiera viajar con los grandes exploradores.','Huit livres pour voyager avec les grands explorateurs.'],
n:['{n} livros em {s} estantes','{n} books on {s} shelves','{n} libros en {s} estanterías','{n} livres sur {s} étagères'],
ce:['Capas: editoras de cada livro.','Covers: each book’s publisher.','Portadas: editoriales de cada libro.','Couvertures : éditeurs de chaque livre.'],
nv:['Ver todas as estantes ↓','See all shelves ↓','Ver todas las estanterías ↓','Voir toutes les étagères ↓']
};
var C8='https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/',CAP={'a-incrivel-viagem-de-shackleton':[C8+'6b09839eec7747a1eabe4ea2_capa-a-incrivel-viagem-de-shackleton.jpg','Sextante'],'a-pior-viagem-do-mundo':[C8+'6b09817884c76d636bab1267_capa-a-pior-viagem-do-mundo.jpg'],'o-ultimo-lugar-da-terra':[C8+'6b098178ed0b64a00f304816_capa-o-ultimo-lugar-da-terra.jpg'],'paratii-entre-dois-polos':[C8+'6b098178ed0b64a00f304824_capa-paratii-entre-dois-polos.jpg'],'a-expedicao-kon-tiki':[C8+'6b09839fd5e27788ba7bd8bf_capa-a-expedicao-kon-tiki.jpg'],'no-ar-rarefeito':[C8+'6b09819a7c6e5cacbf03c0cd_capa-no-ar-rarefeito.jpg'],'terra-dos-homens':[C8+'6b0981c09ccd5aed12ffae81_capa-terra-dos-homens.jpg'],'os-sertoes':[C8+'6b09819cd64d6b73283c9ce0_capa-os-sertoes.jpg'],'rota-polar':['https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b095a105c7adb4dc322d36e_6b0959ff403e40f00869a29c_livro-rota-polar-capa-recorte.jpeg']};
function card(sl){var a=document.querySelector('[data-bib-lista] a[data-livro="'+sl+'"]');if(!a)return null;var c=a.closest('.dw-card')||a,mt=c.querySelector('[data-bib=meta]');
return {href:a.getAttribute('href')||'',rel:(a.getAttribute('data-href')||'').trim(),cap:CAP[sl]?CAP[sl][0]:'',t:((c.querySelector('.dw-card-h')||{}).textContent||'').trim(),m:mt?[].map.call(mt.children,function(x){return x.classList.contains('w-dyn-bind-empty')?'':x.textContent.trim()}).filter(Boolean).join(' · '):''}}
var d=card('a-incrivel-viagem-de-shackleton');if(!d||!d.cap)return;
var rel=d.rel?(PRE+d.rel):'';
var cr=['Capa: ','Cover: ','Portada: ','Couverture : '][L]+CAP['a-incrivel-viagem-de-shackleton'][1];
var h='<div class="lit-k">'+e(t('k'))+'</div><div class="lit-grid"><a class="lit-capa" href="'+e(d.href)+'"><img src="'+e(d.cap)+'" alt="'+e(d.t)+'"></a><div><p class="lit-meta">'+e(d.m)+'</p><h2>'+e(d.t)+'</h2><p class="lit-gancho">'+e(t('g'))+'</p><p class="lit-p">'+e(t('p'))+'</p><blockquote class="lit-q"><p>“'+e(t('q'))+'”</p><cite>'+e(t('qa'))+'</cite></blockquote><div class="lit-btns"><a class="lit-b lit-b1" href="'+e(d.href)+'">'+e(t('b1'))+' →</a>'+(rel?'<a class="lit-b" href="'+e(rel)+'">'+e(t('b2'))+'</a>':'')+'<a class="lit-b" href="https://www.gutenberg.org/ebooks/5199" target="_blank" rel="noopener">'+e(t('b3'))+' ↗</a></div><p class="lit-cred">'+e(cr)+'.</p></div></div>';
var ES=['a-pior-viagem-do-mundo','o-ultimo-lugar-da-terra','paratii-entre-dois-polos','a-expedicao-kon-tiki','no-ar-rarefeito','terra-dos-homens','os-sertoes','rota-polar'],it='';
ES.forEach(function(s){var c=card(s);if(!c||!c.cap)return;it+='<a class="lit-it" href="'+e(c.href)+'"><img src="'+e(c.cap)+'" alt="'+e(c.t)+'" loading="lazy"><b>'+e(c.t)+'</b><small>'+e(c.m)+'</small></a>'});
if(it)h+='<div class="lit-ess"><div class="lit-ess-h"><h3>'+e(t('eh'))+'</h3><span>'+e(t('es'))+'</span></div><div class="lit-row">'+it+'</div><p class="lit-cred">'+e(t('ce'))+'</p></div>';
var nb=document.querySelectorAll('[data-bib-lista] .dw-card').length,ns=document.querySelectorAll('[data-bib=estante]').length,nav=document.querySelector('[data-bib=nav]');
if(nb&&ns)h+='<p class="lit-num">'+e(t('n').replace('{n}',nb).replace('{s}',ns))+(nav?' · <a href="#lit-estantes">'+e(t('nv'))+'</a>':'')+'</p>';
if(nav&&!nav.id)nav.id='lit-estantes';
var s=document.createElement('div');s.className='lit-dest';s.innerHTML=h;
var w=ini.querySelector('.dw-wrap')||ini;w.insertBefore(s,w.firstChild);
})();
}catch(e){console.error(e)}
try{
(function(){
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0,B='https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/';
var W={c:['Capa','Cover','Portada','Couverture'],f:['Fotos','Photos','Fotos','Photos'],dp:['domínio público','public domain','dominio público','domaine public'],v:['Via Wikimedia Commons.','Via Wikimedia Commons.','Vía Wikimedia Commons.','Via Wikimedia Commons.'],a:['Fotos sobre o livro ','Photos about the book ','Fotos sobre el libro ','Photos sur le livre ']};
var X={
'the-sixth-extinction':['6b0ad49281c29c607590edd3_7910870-L.jpeg','6b0acfc82778b5ca3d332ef3_6b0acbe10c23fa4372707dbc_jv-golden.jpeg','6b0acfc82778b5ca3d332eee_6b0acbe1db875015f021fc1f_jv-atelopus.jpeg','Henry Holt and Company',[['Charles H. Smith, USFWS','dp'],['Brian Gratwicke','CC BY 2.0']]],
'the-amphibians-and-reptiles-of-costa-rica':['6b0ad49381c29c607590eddc_142843-L.jpeg','6b0ad023b4e7d42e62a3291a_6b0acc95fc5fcb89007d1d4e_jv-eyelash.jpeg','6b0acfbf2778b5ca3d332d60_6b0acbb9fc5fcb89007cdf9f_jv-frog-a.jpeg','University of Chicago Press',[['Geoff Gallice','CC BY 2.0'],['Rhododendrites','CC BY-SA 4.0']]],
'the-birds-of-costa-rica':['6b0ad49481c29c607590ede5_1507997-L.jpeg','6b0acfc82778b5ca3d332f11_6b0acbde080da8157cc53875_jv-quetzal-a.jpeg','6b0acfc92778b5ca3d332f1f_6b0acc952da17922acb7f260_jv-keel-a.jpeg','Cornell University Press',[['Giles Laurent','CC BY-SA 4.0'],['Ttschleuder','CC BY-SA 3.0']]],
'the-quetzal-and-the-macaw':['6b0ad49581c29c607590edee_661615-L.jpeg','6b0acfcb2778b5ca3d332f8b_6b0acc0aec55ec22a26aa688_jv-scarlet-b.jpeg','6b0acfcb2778b5ca3d332f9d_6b0acd07fa46f7164b856fa5_jv-greenmacaw-b2.jpeg','Sierra Club Books',[['Satdeep Gill','CC BY-SA 4.0'],['Hans Norelius','CC BY 2.0']]]
};
var sp=L==3?' : ':': ';
Object.keys(X).forEach(function(g){var a=document.querySelector('[data-bib-lista] a[data-livro="'+g+'"]');if(!a||a.querySelector('.was-mos'))return;var x=X[g],im=a.querySelector('.dw-card-img'),h=a.querySelector('h3,.dw-card-h');
var d=document.createElement('div');d.className='was-mos cv';d.setAttribute('role','img');d.setAttribute('aria-label',W.a[L]+(h?h.textContent.trim():''));
x.slice(0,3).forEach(function(q){var i=document.createElement('img');i.src=B+q;i.loading='lazy';i.alt='';d.appendChild(i)});
im?im.replaceWith(d):a.prepend(d);a.classList.remove('bib-sem-foto');
var k=a.querySelector('[data-bib=cred]');if(k){k.textContent=W.c[L]+sp+x[3]+'. '+W.f[L]+sp+x[4].map(function(f){return f[0]+' ('+(f[1]=='dp'?W.dp[L]:f[1])+')'}).join('; ')+'. '+W.v[L];k.classList.remove('w-dyn-bind-empty')}});
})();
}catch(e){console.error(e)}
try{(function(){var e=document.createElement("style"),c=document.currentScript;e.textContent="\n.was-sh{position:absolute;top:10px;right:10px;z-index:3;width:38px;height:38px;border-radius:50%;border:1px solid rgba(255,255,255,.4);background:rgba(10,14,20,.75);color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0;-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);transition:background .15s,border-color .15s,transform .15s}\n.was-sh:hover,.was-sh:focus-visible,.was-sh[aria-expanded=true]{background:#b90000;border-color:#b90000;transform:scale(1.07)}\n.was-sh:focus-visible{outline:2px solid #fff;outline-offset:2px}\n.was-sh svg{width:18px;height:18px;pointer-events:none}\n.was-shm{position:absolute;z-index:9999;width:230px;background:#11161d;border:1px solid rgba(255,255,255,.18);box-shadow:0 12px 32px rgba(0,0,0,.55);padding:6px;font-family:Lato,sans-serif}\n.was-shm p{margin:0;padding:8px 12px 6px;font-size:12px;line-height:1.35;color:rgba(255,255,255,.6);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}\n.was-shm a,.was-shm button{display:flex;gap:10px;align-items:center;width:100%;box-sizing:border-box;padding:10px 12px;color:#fff;background:none;border:0;font:inherit;font-size:14px;text-align:left;text-decoration:none;cursor:pointer}\n.was-shm a:hover,.was-shm button:hover,.was-shm a:focus-visible,.was-shm button:focus-visible{background:rgba(255,255,255,.09);outline:none}\n.was-shm svg{width:18px;height:18px;flex:none}\n.was-sht{position:fixed;left:50%;bottom:28px;transform:translateX(-50%);z-index:10000;background:#fff;color:#11161d;padding:10px 18px;font:600 14px Lato,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.4)}\n";if(c&&c.parentNode)c.parentNode.insertBefore(e,c);else document.head.appendChild(e)})()}catch(e){console.error(e)}
try{
(function(){
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0,SP=L==3?' : ':': ';
var T={sh:['Compartilhar','Share','Compartir','Partager'],em:['E-mail','Email','Correo electrónico','E-mail'],cp:['Copiar link','Copy link','Copiar enlace','Copier le lien'],ok:['Link copiado','Link copied','Enlace copiado','Lien copié']};
var IC='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>';
var IW='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 2s.8 2.3.9 2.5c.1.2 1.6 2.5 4 3.5 1.5.6 2 .7 2.8.6.4-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.5-.3z"/></svg>';
var IE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1"/><path d="M3 7l9 6 9-6"/></svg>';
var IL='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 14a5 5 0 0 0 7.1 0l3-3a5 5 0 0 0-7.1-7.1l-1 1"/><path d="M14 10a5 5 0 0 0-7.1 0l-3 3a5 5 0 0 0 7.1 7.1l1-1"/></svg>';
var M=null,MB=null;
function fecha(f){if(!M)return;M.remove();M=null;if(MB){MB.setAttribute('aria-expanded','false');if(f)MB.focus()}MB=null}
function aviso(){var t=document.createElement('div');t.className='was-sht';t.setAttribute('role','status');t.textContent=T.ok[L];document.body.appendChild(t);setTimeout(function(){t.remove()},2200)}
function copia(u){if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(u).then(aviso,function(){velho(u)})}else velho(u)}
function velho(u){var x=document.createElement('textarea');x.value=u;x.setAttribute('readonly','');x.style.cssText='position:fixed;top:-99px;opacity:0';document.body.appendChild(x);x.select();try{document.execCommand('copy');aviso()}catch(e){}x.remove()}
function menu(b,u,t){var j=M&&MB===b;fecha();if(j)return;
var m=document.createElement('div');m.className='was-shm';m.setAttribute('role','menu');
var w=document.createElement('a');w.href='https://wa.me/?text='+encodeURIComponent(t+' '+u);w.target='_blank';w.rel='noopener';w.setAttribute('role','menuitem');w.innerHTML=IW+'WhatsApp';
var e=document.createElement('a');e.href='mailto:?subject='+encodeURIComponent(t)+'&body='+encodeURIComponent(t+'\n\n'+u);e.setAttribute('role','menuitem');e.innerHTML=IE+T.em[L];
var c=document.createElement('button');c.type='button';c.setAttribute('role','menuitem');c.innerHTML=IL+T.cp[L];c.addEventListener('click',function(){copia(u);fecha(true)});
var h=document.createElement('p');h.textContent=t;
m.appendChild(h);m.appendChild(w);m.appendChild(e);m.appendChild(c);[w,e].forEach(function(x){x.addEventListener('click',function(){setTimeout(function(){fecha()},0)})});
document.body.appendChild(m);var r=b.getBoundingClientRect(),l=r.right+scrollX-m.offsetWidth;m.style.left=Math.max(8,l)+'px';m.style.top=(r.bottom+scrollY+6)+'px';
M=m;MB=b;b.setAttribute('aria-expanded','true');w.focus()}
function vai(b,u,t){if(navigator.share&&window.matchMedia&&matchMedia('(pointer:coarse)').matches){navigator.share({title:t,text:t,url:u}).catch(function(){});return}menu(b,u,t)}
document.addEventListener('click',function(ev){if(M&&!M.contains(ev.target)&&!ev.target.closest('.was-sh'))fecha()});
document.addEventListener('keydown',function(ev){if(ev.key==='Escape')fecha(true)});
window.addEventListener('resize',function(){fecha()});
function poe(card,a){if(!card||!a||card.querySelector('.was-sh'))return;var h=a.getAttribute('href');if(!h||h.charAt(0)=='#'||a.getAttribute('aria-disabled')=='true')return;
var t=((card.querySelector('h3,.dw-card-h')||{}).textContent||document.title).trim();
if(getComputedStyle(card).position=='static')card.style.position='relative';
var b=document.createElement('button');b.type='button';b.className='was-sh';b.title=T.sh[L];b.setAttribute('aria-label',T.sh[L]+SP+t);b.setAttribute('aria-haspopup','menu');b.setAttribute('aria-expanded','false');b.innerHTML=IC;
b.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();vai(b,new URL(a.getAttribute('href')||h,location.href).href,t)});card.appendChild(b)}
document.querySelectorAll('[data-bib-lista] .dw-card').forEach(function(c){poe(c,c.querySelector('a.dw-card-link'))});
})();
}catch(e){console.error(e)}
