from base99 import *
CONTR=re.search(r"CONTR='''(.*?)'''",open('/home/claude/w74/mapa94/t3.py').read(),re.S).group(1).replace('\\\\','\\')
mal=n=0
def ok(t,c,x=''):
    global mal,n; n+=1; mal+=not c
    if not c: print('FALHOU',t,str(x)[:500],flush=True)
VIS="""s=>{const e=document.querySelector(s);if(!e||e.hidden) return null;const r=e.getBoundingClientRect(),f=document.getElementById('ficha').getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,cel=innerWidth<700;return [x>5&&y>20&&(cel?y<f.top-10&&x<innerWidth-5:x<f.left-5&&y<innerHeight-10),x,y,f.left,f.top]}"""
LAR="()=>{const f=document.getElementById('ficha');return f.scrollWidth<=f.clientWidth+1}"
with sync_playwright() as pw:
    br=pw.chromium.launch(args=ARGS)
    for lg,tema,larg in (('pt','escuro',390),('en','claro',390),('es','claro',1440),('fr','escuro',1440),('pt','claro',360)):
        T=f'{lg} {tema} {larg}'; J=json.load(open(DADOS+f'exploradores-2-{lg}.json')); V=json.load(open(DADOS+f'exploradores-vida-2-{lg}.json')); E={e['s']:e for e in J['e']}; pre='' if lg=='pt' else '/'+lg
        p,er,fa,t=abre(br,lg,tema=tema,larg=larg); ped=[]; p.on('request',lambda r:ped.append(r.url)); ok(T+' vida só ao abrir',not any('vida-2' in u for u in ped))
        cl=lambda s:p.evaluate("s=>document.querySelector(s).click()",s); foto=lambda k:p.screenshot(path=S+f't2-{k}-{lg}-{tema}-{larg}.png')
        ok(T+' abertura sem lugares',p.locator('.ev-cam').count()==0)
        # grande feito sem rolar em 390
        if larg==390:
            r=[]
            for s in ('christopher-columbus','ernest-shackleton','junko-tabei','marcos-pontes','roald-amundsen','james-cook','vasco-da-gama'):
                vai(p,E[s]['n'],500); q=p.evaluate("(()=>{const a=document.querySelector('.ex-feito').getBoundingClientRect().bottom,b=document.querySelector('.fnav').getBoundingClientRect().top;return Math.round(a-b)})()"); r.append((s,q))
            ok(T+' grande feito sem rolar',all(q<=22 for _,q in r),r)
        # lugares da vida
        for s in ('christopher-columbus','ernest-shackleton'):
            vai(p,E[s]['n'],1800); v=V['vi'][s]; tt=V['t'].get(s,[]); ok(T+' lista '+s,p.locator('.ev-li [data-v]').count()==len(v) and p.locator('.ev-li [data-t]').count()==len(tt)); ok(T+' pontos',p.locator('.ev-cam .ev-p').count()==len(v) and p.locator('.ev-cam .ev-t').count()==len(tt)); ok(T+' linha',len(p.evaluate("document.querySelector('.ev-cam path.b').getAttribute('d')"))>20); ok(T+' contraste '+s,not (r:=p.evaluate(CONTR)),r)
        for i,q in enumerate(V['vi']['ernest-shackleton']):
            if i==0: cl('.ev-li [data-v]')
            else: cl('.fnav [data-e="1"]')
            p.wait_for_timeout(250); c=p.inner_text('#ficha'); p.wait_for_function('!__wasmapa.isMoving()'); p.wait_for_timeout(150); o=p.evaluate(VIS,'.ev-p.on'); ok(T+f' mapa vai ao lugar {i}',o and o[0],o); ok(T+f' lugar {i}',q[2] in c and q[3] in c and q[4] in c and p.evaluate(LAR),c)
        foto('lugar'); cl('.ev-volta'); p.wait_for_timeout(500); ok(T+' volta',p.inner_text('#ficha h2')==E['ernest-shackleton']['n'] and p.locator('.ev-cam').count()==1)
        cl('.ev-li .tudo'); p.wait_for_timeout(2500); foto('todos')
        cl('#fechar'); p.wait_for_timeout(300); ok(T+' somem ao fechar',p.locator('.ev-cam').count()==0)
        # todas as teses
        k=0
        for s,l in V['t'].items():
            vai(p,E[s]['n'],500); p.wait_for_selector('.ev-li [data-t]'); cl('.ev-li [data-t]')
            for i,q in enumerate(l):
                p.wait_for_timeout(120); p.wait_for_function('!__wasmapa.isMoving()'); p.wait_for_timeout(120); o=p.evaluate(VIS,'.ev-t.on'); ok(T+f' mapa vai à tese {s} {i}',o and o[0],o); c=p.inner_text('#ficha'); ok(T+f' tese {s} {i}',all(z in c for z in (q[2],q[3],q[4],q[5])) and p.locator('.ev-fo').count()==2 and p.evaluate(LAR),c[:300]); k+=1
                if k==1: foto('tese'); ok(T+' contraste tese',not (r:=p.evaluate(CONTR)),r)
                if i<len(l)-1: cl('.fnav [data-e="1"]')
        # sem lugares: todos os 255 (sem erro) por amostra
        # toque num ponto do mapa
        vai(p,E['ernest-shackleton']['n'],1200); cl('.ev-li .tudo'); p.wait_for_timeout(2500); b=[x for x in p.evaluate("[...document.querySelectorAll('.ev-p')].filter(b=>!b.hidden).map(b=>{const r=b.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,b===document.elementFromPoint(r.left+r.width/2,r.top+r.height/2)]})") if x[2]]; ok(T+' ponto alcançável',len(b)>0,b)
        if b: (p.touchscreen.tap if larg<700 else p.mouse.click)(b[0][0],b[0][1]); p.wait_for_timeout(800); ok(T+' toque no ponto',p.locator('.ev-c').count()==1)
        # quem passou por aqui
        g=json.load(open(RA+f'v1/mapa-aventura/guias/guias-1-{lg}.json'))['g']; nm={x['s']:x['n'] for x in g}
        vai(p,nm['mount-everest'],1500); q=p.locator('.ev-quem button').count(); ok(T+' quem passou',1<=q<=7,q); foto('quem')
        if p.locator('.ev-mais').count(): cl('.ev-mais'); ok(T+' mostrar todos',p.locator('.ev-quem button').count()>q-1)
        n0=p.inner_text('.ev-quem button span'); cl('.ev-quem button'); p.wait_for_timeout(500); ok(T+' abre explorador',p.inner_text('#ficha h2')==n0 and p.locator('.ex-topo').count()==1)
        # carrossel
        ped.clear(); vai(p,nm['torres-del-paine-national-park'],1800); ok(T+' carrossel',p.locator('.gu-vp .fz').count()>=3); r=p.evaluate("(()=>{const v=document.querySelector('.gu-vp').getBoundingClientRect(),b=[...document.querySelectorAll('.gu-s')].map(e=>{const r=e.getBoundingClientRect();return (Math.min(r.right,v.right)-r.left)/r.width});return [b.slice(0,3),document.querySelectorAll('.gu-vp img[src]').length]})()"); ok(T+' duas e meia',r[0][0]>.99 and r[0][1]>.99 and .4<r[0][2]<.6,r); ok(T+' só 3 pedidas',r[1]==3,r)
        ok(T+' contraste guia',not (r:=p.evaluate(CONTR)),r); r=p.evaluate("(()=>{const h=document.querySelector('#ficha h2').getBoundingClientRect(),b=document.querySelector('.fnav').getBoundingClientRect();return [h.top,b.top]})()"); ok(T+' nome à vista',larg==360 or r[0]<r[1]-20,r)
        if larg>700: p.click('.gu-b.p'); p.wait_for_timeout(1000)
        else: p.evaluate("document.querySelector('.gu-vp').scrollLeft=320"); p.wait_for_timeout(700)
        ok(T+' anda e carrega',p.evaluate("document.querySelector('.gu-vp').scrollLeft>200&&document.querySelectorAll('.gu-vp img[src]').length>3")); foto('guia')
        # foto ampliada
        ok(T+' grande só ao ampliar',not any('-1600.webp' in u and 'puma' not in u for u in ped),[u for u in ped if '1600' in u])
        p.evaluate("document.querySelectorAll('.gu-vp .fz')[2].click()"); p.wait_for_timeout(1500); tot=p.locator('.gu-vp .fz').count(); DE={'pt':'de','en':'of','es':'de','fr':'sur'}[lg]; ok(T+' lupa contador',f'3 {DE} {tot}' in p.inner_text('#was-lupa .lg'),p.inner_text('#was-lupa .lg')); ok(T+' pediu a grande',any('1600.webp' in u for u in ped)); foto('lupa')
        r=p.evaluate("(()=>{const m=document.querySelectorAll('#was-lupa img')[2],r=m.getBoundingClientRect();return [r.width/r.height,m.naturalWidth/m.naturalHeight,r.left>=-1&&r.right<=innerWidth+1&&r.top>=-1,getComputedStyle(document.getElementById('was-lupa')).backgroundColor,getComputedStyle(document.querySelector('#was-lupa .lg p')||document.querySelector('#was-lupa .lg')).color,getComputedStyle(document.querySelector('#was-lupa .lg')).backgroundColor]})()"); ok(T+' inteira e escura',abs(r[0]/r[1]-1)<.02 and r[2] and r[3]=='rgb(5, 8, 12)' and r[4]=='rgb(255, 255, 255)' and r[5]=='rgb(11, 17, 25)',r)
        p.keyboard.press('ArrowRight'); p.wait_for_timeout(700); ok(T+' tecla',f'4 {DE} {tot}' in p.inner_text('#was-lupa .lg')); p.keyboard.press('Escape'); p.wait_for_timeout(500); ok(T+' Esc: ficha segue e foco volta',p.locator('#was-lupa').count()==0 and p.is_visible('#ficha') and p.evaluate("document.activeElement===document.querySelectorAll('.gu-vp .fz')[2]"))
        u=p.url; p.evaluate("document.querySelectorAll('.gu-vp .fz')[1].click()"); p.wait_for_timeout(700); p.go_back(); p.wait_for_timeout(500); ok(T+' Voltar fecha e fica no mapa',p.locator('#was-lupa').count()==0 and p.url==u and p.is_visible('#ficha'))
        p.evaluate("document.querySelectorAll('.gu-vp .fz')[1].click()"); p.wait_for_timeout(900); (p.touchscreen.tap if larg<700 else p.mouse.click)(larg/2 if larg<700 else 75,12 if larg<700 else 120); p.wait_for_timeout(500); ok(T+' fora fecha',p.locator('#was-lupa').count()==0)
        # explorador, uma foto só, área protegida e destaque sem guia
        vai(p,E['ada-blackjack']['n'],700); cl('.ex-fo .fz'); p.wait_for_timeout(700); ok(T+' retrato amplia',p.locator('#was-lupa .sl').count()==1 and p.locator('#was-lupa .s').count()==0); cl('#was-lupa .x'); p.wait_for_timeout(400); ok(T+' X fecha',p.locator('#was-lupa').count()==0)
        vai(p,nm['machu-picchu'],1500); ok(T+' uma foto, sem carrossel',p.locator('.gu-vp').count()==0 and p.locator('.gu-fo .fz').count()==1); r=p.evaluate("(()=>{const r=document.querySelector('.gu-fo img').getBoundingClientRect();return r.width/r.height})()"); ok(T+' mais alta',r<2,r)
        e=[x for x in er if '404' not in x]; ok(T+' sem erro',not e,e); print(T,f'{n-mal}/{n}',flush=True); p.context.close()
print(f'{n-mal} de {n} certas')
