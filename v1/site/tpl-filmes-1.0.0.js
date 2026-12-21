/* WAS tpl-filmes 1.0.0 (21/12/2026, chat 70): código que ficava escrito no footer do modelo Filmes (código de página do modelo), agora no Worker para cada página ficar mais leve. Conteúdo igual. Nunca editar: fazer versão nova. Desfazer: colar de volta backup-webflow/html-leve-2026-12-21/modelos/.
 * Histórico (comentários que estavam no código):
 * WAS · Filmoteca · página de cada filme v1.0 · 03/12/2026 · monta ficha, player (só filmes com link de vídeo = teste) e rótulos nos 4 idiomas
 */
(function(){
var pg=document.querySelector('[data-fm=pg]');if(!pg||window.__wasFilme)return;window.__wasFilme=1;
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0,PRE=['','/en','/es','/fr'][L];
function fr(s){return L==3?String(s).replace(/ ([:;?!»])/g,' $1').replace(/« /g,'« '):s}
function t(k){return fr(T[k][L])}
function e(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var T={
volta:['← Filmoteca','← Film Library','← Filmoteca','← Filmothèque'],
tst:['Em teste','On test','En prueba','En test'],crd:['Em curadoria','In curation','En curaduría','En curation'],
tstx:['Exibição de teste: os direitos desta versão ainda estão em avaliação pela WAS.','Test screening: the rights for this version are still being assessed by WAS.','Exhibición de prueba: los derechos de esta versión aún están en evaluación por la WAS.','Projection test : les droits de cette version sont encore en cours d’évaluation par la WAS.'],
dirx:['Em curadoria. A WAS ainda está conferindo os direitos desta versão em cada território. Até lá, o filme não é exibido aqui: use o link do acervo de origem.','In curation. WAS is still checking the rights for this version in each territory. Until then, the film is not screened here: use the source archive link.','En curaduría. La WAS aún está verificando los derechos de esta versión en cada territorio. Hasta entonces, la película no se exhibe aquí: usa el enlace del archivo de origen.','En curation. La WAS vérifie encore les droits de cette version dans chaque territoire. D’ici là, le film n’est pas projeté ici : utilisez le lien de l’archive d’origine.'],
sinT:['Sinopse da WAS','WAS synopsis','Sinopsis de la WAS','Synopsis de la WAS'],ctxT:['Contexto','Context','Contexto','Contexte'],fxT:['Ficha técnica','Credits','Ficha técnica','Fiche technique'],dirT:['Direitos','Rights','Derechos','Droits'],maisT:['Mais na WAS','More on WAS','Más en la WAS','Plus sur la WAS'],
ano:['Ano','Year','Año','Année'],per:['Filmagem','Filmed','Rodaje','Tournage'],dir:['Direção','Director','Dirección','Réalisation'],pais:['País','Country','País','Pays'],dur:['Duração','Running time','Duración','Durée'],fmt:['Formato','Format','Formato','Format'],acv:['Acervo de origem','Source archive','Archivo de origen','Archive d’origine'],
src:['Ver no acervo de origem','View at the source archive','Ver en el archivo de origen','Voir dans l’archive d’origine'],
nov:['Seu navegador não conseguiu tocar este vídeo. Assista no acervo de origem.','Your browser could not play this video. Watch it at the source archive.','Tu navegador no pudo reproducir este video. Míralo en el archivo de origen.','Votre navigateur n’a pas pu lire cette vidéo. Regardez-la dans l’archive d’origine.'],
cur:['Curadoria: World Adventure Society','Curated by World Adventure Society','Curaduría: World Adventure Society','Curation : World Adventure Society']
};
var OP={'Filme integral':['Filme integral','Feature film','Película íntegra','Film intégral'],'Registro curto':['Registro curto','Short record','Registro corto','Document court'],'Cinejornal':['Cinejornal','Newsreel','Noticiero','Actualités filmées'],'Fragmento':['Fragmento','Fragment','Fragmento','Fragment'],'Mudo':['Mudo','Silent','Mudo','Muet'],'Sonoro':['Sonoro','Sound','Sonoro','Sonore']};
function op(v){return OP[v]?fr(OP[v][L]):v}
var D=pg.querySelector('[data-fm=dados]'),A=function(k){return (D&&D.getAttribute('data-'+k)||'').trim()};
var q=function(s){return pg.querySelector('[data-fm='+s+']')};
var vb=q('voltar');if(vb){vb.textContent=t('volta');vb.setAttribute('href',PRE+'/conteudo/filmoteca')}
var vid=A('video'),fonte=A('fonte'),orig=(q('orig')||{}).textContent||'';
var st=document.createElement('div');st.innerHTML='<span class="fmf-st'+(vid?' fmf-st-t':'')+'">'+(vid?'▶ '+e(t('tst')):e(t('crd')))+'</span>';
q('orig').insertAdjacentElement('afterend',st);
if(vid){var mov=vid.replace(/\.480p\.vp9\.webm$/,'.360p.mpeg4.mov'),post='';
var m=vid.match(/\/transcoded\/(\w\/\w\w)\/([^\/]+)\//);if(m)post='https://thumb.wikimedia.org/wikipedia/commons/thumb/'+m[1]+'/'+m[2]+'/500px-'+m[2]+'.jpg';
var ano=A('ano'),dr=A('dir'),acv=A('acervo');
var f=document.createElement('figure');f.className='fmf-vid';
f.innerHTML='<video controls playsinline preload="none"'+(post?' poster="'+e(post)+'"':'')+'><source src="'+e(vid)+'" type="video/webm">'+(mov!=vid?'<source src="'+e(mov)+'" type="video/quicktime">':'')+'<a href="'+e(fonte)+'" target="_blank" rel="noopener">'+e(t('nov'))+'</a></video><figcaption><span class="fmf-st fmf-st-t">'+e(t('tst'))+'</span> '+e(t('tstx'))+'<br>'+e(orig)+(ano?', '+e(ano):'')+'. '+(dr?e(dr)+'. ':'')+(acv?e(fr(['Cópia digital','Digital copy','Copia digital','Copie numérique'][L]))+(L==3?' : ':': ')+e(acv)+'. ':'')+e(t('cur'))+'. '+(fonte?'<a href="'+e(fonte)+'" target="_blank" rel="noopener">'+e(t('src'))+' ↗</a>':'')+'</figcaption>';
st.insertAdjacentElement('afterend',f)}
function h3(txt,before){var h=document.createElement('h2');h.className='fmf-h3';h.textContent=txt;before.parentNode.insertBefore(h,before);return h}
var sin=q('sin');if(sin&&sin.textContent.trim())h3(t('sinT'),sin);
var ctx=q('ctx');if(ctx&&ctx.textContent.trim())h3(t('ctxT'),ctx);else if(ctx)ctx.style.display='none';
var rows=[[t('ano'),A('ano')],[t('per'),A('per')],[t('dir'),A('dir')],[t('pais'),A('pais')],[t('dur'),A('dur')],[t('fmt'),[op(A('tipo')),op(A('som'))].filter(Boolean).join(' · ')],[t('acv'),A('acervo')]].filter(function(r){return r[1]});
var dl=document.createElement('dl');dl.className='fmf-fx';dl.innerHTML=rows.map(function(r){return '<dt>'+e(r[0])+'</dt><dd>'+e(r[1])+'</dd>'}).join('');
var ref=ctx&&ctx.style.display!='none'?ctx:sin;ref.insertAdjacentElement('afterend',dl);h3(t('fxT'),dl);
var dw=document.createElement('div');dw.innerHTML='<p class="fmf-mut">'+e(vid?t('tstx'):t('dirx'))+'</p>'+(fonte?'<div class="fmf-btns"><a class="fmf-b fmf-b1" href="'+e(fonte)+'" target="_blank" rel="noopener">'+e(t('src'))+' ↗</a></div>':'');
dl.insertAdjacentElement('afterend',dw);h3(t('dirT'),dw);
var mais=q('mais');if(mais&&mais.textContent.trim()){mais.parentNode.appendChild(mais);h3(t('maisT'),mais);mais.querySelectorAll('a[href^="/"]').forEach(function(a){var h=a.getAttribute('href');if(PRE&&h.indexOf(PRE+'/')!==0)a.setAttribute('href',PRE+h)})}else if(mais)mais.style.display='none';
var av=q('aviso');if(av&&!av.textContent.trim())av.style.display='none';
})();
