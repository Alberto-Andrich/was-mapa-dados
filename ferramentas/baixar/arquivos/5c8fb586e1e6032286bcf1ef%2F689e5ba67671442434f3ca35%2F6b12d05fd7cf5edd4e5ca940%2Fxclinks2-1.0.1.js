(function(){function go(){var X=window.xcL;if(!X)return;var me=location.pathname.replace(/^\/(en|es|fr)(?=\/|$)/,'').replace(/\/$/,'');
X.D().then(function(d){d=d.filter(function(r){return r[1]!=me});if(!d.length)return;
var mp={};d.sort(function(a,b){return b[0].length-a[0].length}).forEach(function(r){mp[r[0]]=r[1]});
var re=new RegExp('(?<![\\p{L}\\p{N}-])('+d.map(function(r){return r[0].replace(/[.*+?^${}()|[\]\\]/g,'\\$&')}).join('|')+')(?![\\p{L}\\p{N}])','gu'),
gb=X.gb,ga=X.ga,G=/[a-z]{2}-(e|and)-[a-z]{2}|brothers$/,
no=X.no,used=new Map();
document.querySelectorAll('main p,main li,main .dw-tl-t,section p,section li,section .dw-tl-t,.w-richtext p,.w-richtext li').forEach(function(el){if(el.closest(no))return;
var sec=el.closest('section,.dw-section,.ds-sec-alt')||document.body,u=used.get(sec);if(!u){u={};used.set(sec,u)}
var w=document.createTreeWalker(el,4,null),ns=[],n;while(n=w.nextNode())if(!n.parentNode.closest('a'))ns.push(n);
ns.forEach(function(t){var s=t.nodeValue,o=0,f=document.createDocumentFragment(),hit=0,m;re.lastIndex=0;
while(m=re.exec(s)){var url=mp[m[1]];var key=G.test((url||'').split('/').pop())?url+'|'+m[1]:url;if(!url||u[key]||gb.test(s.slice(Math.max(0,m.index-30),m.index))||ga.test(s.slice(m.index+m[1].length)))continue;
u[key]=1;hit=1;f.appendChild(document.createTextNode(s.slice(o,m.index)));var a=document.createElement('a');a.className='dw-link xc-in';a.href=X.P+url;a.textContent=m[1];f.appendChild(a);o=m.index+m[1].length}
if(hit){f.appendChild(document.createTextNode(s.slice(o)));t.parentNode.replaceChild(f,t)}})})}).catch(function(){})}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',go);else go()})();