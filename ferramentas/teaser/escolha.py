import json,re,os
P=json.load(open('ferramentas/teaser/candidatas.json'))
def r(s):
    o=[]
    for t in s.split():
        a=t.split('-'); o+=range(int(a[0]),int(a[-1])+1)
    return set(o)
FORA=r('25 54 78 82-86 87 91 92 124 126 128 133 135 138 152 167 218 219 335')
C=[('bichos','Bichos',r('2-5 9 11-14 18 19 21 24 28 29 37-40 44-46 56 57 59 65 72 76 77 93 97-99 102-104 109 111-117 125 127 140 146 148 149 153 162 163 168 176 178 180 181 200 208 215 229 331 333 334 336-338 347-354')),
('gelo','Gelo e polos',r('17 30 31 34 53 69 70 88-90 100 101 105-108 110 134 154 156 199 203 210-212 216 217 220-222 225 226 228 230-232 235-237 239 241-243 246 355-369')),
('montanha','Montanhas',r('7 8 10 15 47 55 60 136 139 144 145 155 160 177 182-185 188-190 195 197 214 252 255 296-306 339-342 345 346')),
('mar','Mar e rios',r('23 64 94 141 161 164 169 202 204 205 207 223 224 227 288 290 291 293 308 309 327')),
('floresta','Florestas e cachoeiras',r('6 26 33 36 71 142 143 171 175 307 310 311 313 314 332 343 344')),
('deserto','Desertos e savanas',r('1 22 42 62 63 130 157 158 209 213 256 258-265 312 315 316 318-322')),
('vulcao','Vulcões e fontes termais',r('16 20 35 66 67 159 179 186 187 191-194 196')),
('caverna','Cavernas',r('0 32 165 166 170 370-383')),
('ceu','Céu',r('27 48 137 150 151 240 317 384-407')),
('gente','Gente e expedições',r('41 43 49-52 68 73-75 79-81 95 96 129 131 132 147 172-174 198 201 238 244 245 247-251 253 254 257 266-283 289 324-326 328-330 323')),
('lugar','Castelos, vilas e lugares',r('58 61 118-123 206 233 234 284-287 292 294 295'))]
usados=set().union(*[c[2] for c in C])
assert not usados&FORA, usados&FORA
falta=set(range(len(P)))-usados-FORA; assert not falta, sorted(falta)
soma=sum(len(c[2]) for c in C); assert soma==len(usados),(soma,len(usados),[x for x in usados if sum(x in c[2] for c in C)>1])
S=r('0 1 2 3 5 7 9 12 14 16 18 23 27 29 32 36 42 43 47 53 60 62 66 69 73 79 94 95 104 106 109 110 112 113 117 119 120 123 137 142 145 147 150 158 160 161 164 165 173 179 187 192 193 196 198 209 214 216 226 227 230 239 240 250 251 257 262 265 284 292 301 307 308 313 317 321 325 338 343 345 346 351 353 359 362 366 368 371 376 384 394 399 401 404')
have=set(os.listdir('v1/leves'))
D=[]
for cid,_,s in C:
    for i in sorted(s):
        p=P[i]; a=p['a']; t=re.sub(r'-\d+\.webp$','-480.webp',a); t=t if t.split('/')[-1] in have else a
        q='w' if re.search(r'Wikimedia|CC BY|CC0|Domínio|NASA|NPS|ESO',p['c']) and '/ WAS' not in p['c'] else ('a' if 'Alberto Andrich' in p['c'] else 'c')
        D.append([i,cid,t,a,re.sub(r', via Wikimedia Commons','',p['c']),q,1 if i in S else 0])
print(len(D),{c[0]:len(c[2]) for c in C},'sugestões',sum(d[6] for d in D),{q:sum(d[5]==q for d in D) for q in 'wac'})
H='''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>WAS · Escolha das fotos do teaser</title><style>
*{box-sizing:border-box}body{margin:0;background:#0b1017;color:#f2f2f2;font:16px/1.45 -apple-system,Segoe UI,Roboto,Arial,sans-serif;padding-bottom:104px}
header{padding:22px 16px 6px;max-width:1500px;margin:auto}h1{font-size:25px;margin:0 0 8px}header p{margin:0 0 8px;color:#c4ccd5;max-width:760px}
nav{position:sticky;top:0;z-index:5;background:#0b1017;border-bottom:1px solid #2b3440;display:flex;gap:8px;overflow-x:auto;padding:10px 16px;scrollbar-width:none}
nav button{flex:none;min-height:42px;border-radius:22px;border:1px solid #3a434f;background:#151c25;color:#fff;font:inherit;font-size:14px;padding:0 15px;cursor:pointer}nav button.on{background:#b90000;border-color:#b90000;font-weight:700}
main{max-width:1500px;margin:auto;padding:0 10px}h2{font-size:20px;margin:26px 6px 10px}h2 small{font-weight:400;color:#9fabb8;font-size:14px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px}@media(max-width:600px){.g{grid-template-columns:repeat(2,1fr);gap:6px}}
.f{position:relative;aspect-ratio:1;border-radius:6px;overflow:hidden;background:#1a222c;cursor:pointer;border:0;padding:0;display:block;width:100%}.f img{width:100%;height:100%;object-fit:cover;display:block}
.f:focus-visible{outline:3px solid #fff}.f .b{position:absolute;top:8px;right:8px;width:36px;height:36px;border-radius:50%;border:3px solid #fff;background:rgba(0,0,0,.45);box-shadow:0 1px 6px #000}.f.on .b{background:#d40000}.f.on .b:after{content:"";position:absolute;left:10px;top:4px;width:7px;height:14px;border:solid #fff;border-width:0 4px 4px 0;transform:rotate(42deg)}
.f.on{box-shadow:0 0 0 4px #d40000}.f .s{position:absolute;top:10px;left:8px;background:#f0641e;color:#1a0a00;font-size:12px;font-weight:700;border-radius:4px;padding:2px 7px}.f .c{position:absolute;left:0;right:0;bottom:0;text-align:left;font-size:11px;line-height:1.3;color:#fff;padding:20px 48px 6px 8px;background:linear-gradient(transparent,rgba(0,0,0,.85))}
.w{position:relative}.z{position:absolute;right:6px;bottom:6px;width:38px;height:38px;border-radius:50%;border:0;background:rgba(0,0,0,.65);color:#fff;font-size:19px;cursor:pointer}
footer{position:fixed;left:0;right:0;bottom:0;background:#151c25;border-top:3px solid #b90000;padding:12px 16px;display:flex;gap:12px;align-items:center;justify-content:center;flex-wrap:wrap;z-index:6}footer b{font-size:19px}
.go{min-height:48px;border:0;border-radius:6px;background:#b90000;color:#fff;font:700 16px/1.2 inherit;padding:0 20px;cursor:pointer}.go:hover{background:#d9480f}
#L{position:fixed;inset:0;background:rgba(0,0,0,.95);display:none;z-index:9;align-items:center;justify-content:center;flex-direction:column;gap:12px;padding:12px}#L.on{display:flex}#L img{max-width:100%;max-height:78vh;object-fit:contain}#L div{display:flex;gap:10px}
#R{position:fixed;inset:0;background:rgba(0,0,0,.9);display:none;z-index:10;padding:24px 16px;overflow:auto}#R.on{display:block}#R section{max-width:640px;margin:auto;background:#151c25;border-radius:8px;padding:20px}#R textarea{width:100%;height:150px;background:#0b1017;color:#fff;border:1px solid #3a434f;border-radius:6px;padding:10px;font:14px/1.5 monospace}
.x{min-height:48px;border-radius:6px;border:1px solid #56616e;background:none;color:#fff;font:inherit;padding:0 18px;cursor:pointer}
</style></head><body><header><h1>Fotos do mosaico do teaser</h1><p>Toque na foto para marcar a bolinha. Toque na lupa para ver grande. Marque umas 80, de temas variados. Sua escolha fica guardada neste aparelho.</p><p>No fim, toque em <b>Pronto</b>, copie o texto e cole na conversa com o Claude.</p></header>
<nav id="N"></nav><main id="M"></main><footer><b id="Q"></b><button class="go" id="P">Pronto</button></footer>
<div id="L"><img alt=""><div><button class="go" id="LM"></button><button class="x" id="LX">Fechar</button></div></div>
<div id="R"><section><h2 style="margin-top:0">Sua escolha</h2><p id="RT"></p><textarea readonly id="TX"></textarea><p><button class="go" id="CP">Copiar</button> <button class="x" id="RX">Voltar</button></p></section></div>
<script>
var D=__D__,C=__C__,K='wasTeaserFotos1',sel=new Set();try{JSON.parse(localStorage.getItem(K)||'[]').forEach(function(i){sel.add(i)})}catch(e){}
var $=function(i){return document.getElementById(i)},cur='tudo',big=null,B='/v1/';
var F=[['tudo','Todas'],['marc','Marcadas'],['sug','Sugestões'],['a','Minhas'],['c','Colaboradores']].concat(C);
function ok(d){return cur=='tudo'||(cur=='marc'?sel.has(d[0]):cur=='sug'?d[6]:cur=='a'||cur=='c'?d[5]==cur:d[1]==cur)}
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')}
function nav(){$('N').innerHTML=F.map(function(f){return '<button data-f="'+f[0]+'"'+(f[0]==cur?' class="on"':'')+'>'+f[1]+'</button>'}).join('')}
function card(d){return '<div class="w"><button class="f'+(sel.has(d[0])?' on':'')+'" data-i="'+d[0]+'" aria-pressed="'+sel.has(d[0])+'" aria-label="Foto '+d[0]+', '+esc(d[4])+'"><img loading="lazy" decoding="async" src="'+B+d[2]+'" alt="">'+(d[6]?'<span class="s">sugestão</span>':'')+'<span class="b"></span><span class="c">'+esc(d[4])+'</span></button><button class="z" data-z="'+d[0]+'" aria-label="Ver grande">🔍</button></div>'}
function draw(){nav();$('M').innerHTML=C.map(function(c){var L=D.filter(function(d){return d[1]==c[0]&&ok(d)});return L.length?'<h2>'+c[1]+' <small data-c="'+c[0]+'"></small></h2><div class="g">'+L.map(card).join('')+'</div>':''}).join('')||'<p style="padding:30px 10px">Nenhuma foto marcada ainda.</p>';conta()}
function conta(){$('Q').textContent=sel.size+(sel.size==1?' marcada':' marcadas')+' (meta: 80)';C.forEach(function(c){var e=document.querySelector('[data-c="'+c[0]+'"]');if(e){var t=D.filter(function(d){return d[1]==c[0]});e.textContent=t.filter(function(d){return sel.has(d[0])}).length+' de '+t.length+' marcadas'}})}
function troca(i){sel.has(i)?sel.delete(i):sel.add(i);try{localStorage.setItem(K,JSON.stringify([...sel]))}catch(e){}var b=document.querySelector('[data-i="'+i+'"]');if(b){b.classList.toggle('on',sel.has(i));b.setAttribute('aria-pressed',sel.has(i))}conta()}
function lm(){$('LM').textContent=sel.has(big)?'Desmarcar':'Marcar esta'}
$('N').onclick=function(e){var b=e.target.closest('button');if(b){cur=b.dataset.f;draw();scrollTo(0,document.querySelector('header').offsetHeight)}};
$('M').onclick=function(e){var z=e.target.closest('[data-z]');if(z){big=+z.dataset.z;$('L').querySelector('img').src=B+D.find(function(d){return d[0]==big})[3];lm();$('L').classList.add('on');return}var f=e.target.closest('[data-i]');if(f)troca(+f.dataset.i)};
$('LM').onclick=function(){troca(big);lm()};$('LX').onclick=function(){$('L').classList.remove('on')};
$('P').onclick=function(){var a=[...sel].sort(function(x,y){return x-y});$('RT').textContent=a.length?'Você marcou '+a.length+' fotos. Copie e cole na conversa:':'Você ainda não marcou nenhuma foto.';$('TX').value='FOTOS DO TEASER ('+a.length+'): '+a.join(', ');$('R').classList.add('on')};
$('RX').onclick=function(){$('R').classList.remove('on')};
$('CP').onclick=function(){var t=$('TX'),b=this,ok=function(){b.textContent='Copiado!';setTimeout(function(){b.textContent='Copiar'},2500)};t.select();if(navigator.clipboard)navigator.clipboard.writeText(t.value).then(ok,function(){document.execCommand('copy');ok()});else{document.execCommand('copy');ok()}};
draw();
</script></body></html>'''
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open('v1/teaser/escolha/fotos-1.html','w').write(H.replace('__D__',J(D)).replace('__C__',J([[c[0],c[1]] for c in C])))
