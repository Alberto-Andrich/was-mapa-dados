(function(){function go(){var X=window.xcL;if(!X)return;var me=location.pathname.replace(/^\/(en|es|fr)(?=\/|$)/,'').replace(/\/$/,'');
X.D().then(function(d){var FX=['/explorers/frank-hurley'];d=d.filter(function(r){return (r[1].indexOf('/aventureiros-e-exploradores/')==0||FX.indexOf(r[1])>=0)&&r[1]!=me});if(!d.length)return;
var mp={};d.sort(function(a,b){return b[0].length-a[0].length}).forEach(function(r){mp[r[0]]=r[1]});
var re=new RegExp('(?<![\\p{L}\\p{N}-])('+d.map(function(r){return r[0].replace(/[.*+?^${}()|[\]\\]/g,'\\$&')}).join('|')+')(?![\\p{L}\\p{N}])','gu'),
mk=/(fotos?|photos?|fotograf[ií]as?|photograph(y|s)?|cr[eé]ditos?|credits?|imagens?|images?|im[aá]gen(es)?|©)/gi;
document.querySelectorAll('figcaption,.dw-cap,.gx-cap,.dw-small,.dw-fact-v,#creditos p,#creditos li,.gx-credito').forEach(function(el){if(el.closest('a,nav,header,.wn,.ds-card,.dw-card'))return;
var cap=el.matches('figcaption,.dw-cap,.gx-cap'),st=0;
if(cap){var full=el.textContent,mm,lastEnd=-1;mk.lastIndex=0;while(mm=mk.exec(full))lastEnd=mm.index;if(lastEnd<0)return;st=lastEnd}
var w=document.createTreeWalker(el,4,null),ns=[],n,pos=0;while(n=w.nextNode()){if(!n.parentNode.closest('a'))ns.push([n,pos]);pos+=n.nodeValue.length}
ns.forEach(function(p){var t=p[0],base=p[1],s=t.nodeValue,o=0,f=document.createDocumentFragment(),hit=0,m;re.lastIndex=0;
while(m=re.exec(s)){if(base+m.index<st)continue;hit=1;f.appendChild(document.createTextNode(s.slice(o,m.index)));var a=document.createElement('a');a.className='dw-link xc-foto';a.href=X.P+mp[m[1]];a.textContent=m[1];f.appendChild(a);o=m.index+m[1].length}
if(hit){f.appendChild(document.createTextNode(s.slice(o)));t.parentNode.replaceChild(f,t)}})})}).catch(function(){})}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',go);else go()})();