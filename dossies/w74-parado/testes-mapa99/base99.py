import sys; sys.path.insert(0,'/home/claude/w74/mapa96'); from base import *
import teste
S='/home/claude/w74/mapa99/'; DADOS=S+'dados/'
_a=teste.abre
def abre(br,lg='pt',v='v99',tema='escuro',larg=390,**k):
    c0=br.new_context
    def nc(**q):
        if larg==360: q['viewport']={'width':360,'height':740}
        c=c0(**q); r0=c.route
        def rt(pat,h):
            def f(r):
                n=r.request.url.split('/')[-1]
                if os.path.exists(DADOS+n): return r.fulfill(path=DADOS+n,headers={'access-control-allow-origin':'*','content-type':'application/json'})
                return h(r)
            return r0(pat,f)
        c.route=rt; return c
    br.new_context=nc
    try: r=_a(br,lg,v,tema,larg,**k); r[0].wait_for_selector('#subf-I',state='attached',timeout=60000); return r
    finally: del br.__dict__['new_context']
def vai(p,n,t=1500):
    p.evaluate("n=>{const b=document.querySelector('#busca');b.value=n;b.dispatchEvent(new Event('input'));document.querySelector('#resultados button').click()}",n); p.wait_for_timeout(t)
