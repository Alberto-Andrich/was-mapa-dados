(function(){var T='.ds-lb-n,.gx-c,button';var css=T.split(',').map(function(s){return '.was-fs '+s}).join(',')+'{transition:opacity .35s}'+T.split(',').map(function(s){return '.was-fs.was-idle '+s}).join(',')+'{opacity:0!important;pointer-events:none}.was-fs.was-idle{cursor:none}.was-fs{background:#000!important}.was-fs .ds-lb-img,.was-fs.galx img{max-height:calc(100vh - 96px)!important}';
var fine=matchMedia('(hover:hover) and (pointer:fine)').matches,tm;
function fsEl(){return document.fullscreenElement||document.webkitFullscreenElement}
function idle(el,on){el.classList.toggle('was-idle',on)}
function wake(el){if(!fine)return;idle(el,false);clearTimeout(tm);tm=setTimeout(function(){idle(el,true)},2500)}
function prep(el){if(el.__fs)return;el.__fs=1;
new MutationObserver(function(){var on=el.classList.contains('on');
if(on&&!fsEl()){var r=el.requestFullscreen||el.webkitRequestFullscreen;if(r){try{var p=r.call(el);if(p&&p.catch)p.catch(function(){})}catch(e){}}}
if(!on&&fsEl()===el){(document.exitFullscreen||document.webkitExitFullscreen).call(document)}}).observe(el,{attributes:true,attributeFilter:['class']});
function ch(){var f=fsEl()===el;el.classList.toggle('was-fs',f);if(f)wake(el);else{idle(el,false);if(el.classList.contains('on')){var x=el.querySelector('.ds-lb-x,.gx-x');if(x)x.click()}}}
document.addEventListener('fullscreenchange',ch);document.addEventListener('webkitfullscreenchange',ch);
el.addEventListener('mousemove',function(){wake(el)});
document.addEventListener('keydown',function(e){if(el.classList.contains('was-fs')&&/Arrow/.test(e.key)){clearTimeout(tm);idle(el,true)}})}
function go(){if(!document.getElementById('was-fs-css')){var s=document.createElement('style');s.id='was-fs-css';s.textContent=css;document.body.appendChild(s)}document.querySelectorAll('.ds-lb,.galx').forEach(prep)}
if(document.readyState==='complete')go();else window.addEventListener('load',go);setTimeout(go,2500)})();