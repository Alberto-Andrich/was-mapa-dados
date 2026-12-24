from base99 import *
if os.environ.get('RAP'): import rap
CONTR=re.search(r"CONTR='''(.*?)'''",open('/home/claude/w74/mapa94/t3.py').read(),re.S).group(1).replace('\\\\','\\')
mal=n=0
def ok(t,c,x=''):
    global mal,n; n+=1; mal+=not c
    if not c: print('FALHOU',t,str(x)[:400],flush=True)
VE="""()=>{const f=document.getElementById('ficha'),r=[];const F=f.getBoundingClientRect(),x=document.getElementById('fechar').getBoundingClientRect(),q=s=>[...document.querySelectorAll('#fichaConteudo '+s)];
 if(f.scrollWidth>f.clientWidth+1) r.push('largura '+f.scrollWidth+'>'+f.clientWidth);
 for(const e of q('h2.nome,.ex-dl dd,.chapeu,.ex-feito b')){const g=document.createRange();g.selectNodeContents(e);for(const b of g.getClientRects()){if(b.right>F.right-4) r.push('sai '+e.className+e.textContent.slice(0,30));if(b.left<x.right&&b.right>x.left&&b.top<x.bottom&&b.bottom>x.top&&b.width>1) r.push('sob o X '+e.className+' '+e.textContent.slice(0,30))}}
 if(q('dd').some(e=>!e.textContent.trim())||/undefined|null|NaN/.test(f.innerText)) r.push('vazio');const im=q('.ex-fo img')[0];if(im&&im.complete&&im.naturalWidth){const b=im.getBoundingClientRect(),a=b.width/b.height,o=im.naturalWidth/im.naturalHeight;if(!im.classList.contains('lo')&&Math.abs(a/o-1)>.03) r.push('foto cortada '+a.toFixed(2)+' '+o.toFixed(2))}
 return r}"""
with sync_playwright() as pw:
    br=pw.chromium.launch(args=ARGS)
    for lg,tema,larg in (('pt','escuro',360),('en','claro',360),('es','escuro',360),('fr','claro',360),('fr','escuro',1440),('pt','claro',1440)):
        p,er,fa,t=abre(br,lg,tema=tema,larg=larg); E=json.load(open(DADOS+f'exploradores-2-{lg}.json'))['e']; T=f'{lg} {tema} {larg}'
        for i,e in enumerate(E):
            if i==0: vai(p,e['n'],1200)
            else: p.evaluate("document.querySelector('.fnav [data-d=\"1\"]').click()"); p.wait_for_timeout(120)
            if i%8==0: p.wait_for_timeout(250)
            r=p.evaluate(VE); ok(T+' '+p.inner_text('#ficha h2'),not r,r)
        for nm in ('Shackleton','Junko Tabei'): vai(p,nm,700); r=p.evaluate(CONTR); ok(T+' contraste '+nm,not r,r)
        c=p.inner_text('#ficha'); vai(p,'Marcos Pontes',500); c=p.inner_text('#ficha .ex-dl'); ok(T+' vivo sem morte',p.locator('#ficha .ex-dl>div').count()==1,c)
        ok(T+' sem erro',not [x for x in er if '404' not in x],er); print(T,f'{n-mal}/{n}',flush=True); p.context.close()
print(f'{n-mal} de {n} certas')
