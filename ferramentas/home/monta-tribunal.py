"""Monta v1/home/serie-home-1.3.0.js = 1.2.0 + a faixa do Tribunal nova (src/tribunal.js, src/tribunal.css, src/tribunal-media.css).
Uso: python3 -B ferramentas/home/monta-tribunal.py    Depois de publicado: nunca regravar, fazer versão nova. Guia: ferramentas/tribunal/HOME.md"""
import os,re
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
SAI='v1/home/serie-home-1.3.0.js'
ALT=dict(TD=1015,TE=945,TT=895,TM=1310)   # altura guardada antes de carregar, medida (ver HOME.md)
def troca(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
def css(arq):
    o=[]
    for l in open('ferramentas/home/src/'+arq).read().splitlines():
        if l.startswith('/*'): continue
        for k,v in ALT.items(): l=l.replace('@'+k+'@',str(v))
        m=re.search(r'BAL\(([^)]*)\)',l); fim=''
        if m: l,fim=l[:m.start()],"'+bal('"+m.group(1)+"')+'"+l[m.end():]
        if l.startswith('Q '): p,l='Q+',l[2:]
        elif l.startswith('K '): p,l='K+',l[1:]
        else: p=''
        o.append(p+"'"+l+fim+"'+")
    return '\n'.join(o)+'\n'
s=open('v1/home/serie-home-1.2.0.js').read()
s='''/* 1.3.0 (27/12/2026, pedido do Alberto às 12h45): O Tribunal da História com os 3 casos mais novos em cima, 6 cartões só de texto embaixo e o botão para todos os casos.
   A lista vem da página /court-of-history (caso novo entra sozinho). As outras faixas não mudam. Fonte: ferramentas/home/monta-tribunal.py. Guia: ferramentas/tribunal/HOME.md. Desfazer: 1.2.0. */
'''+s
i=s.index("{c:'tribunal',"); j=s.index("{c:'sobreviventes',"); trib=s[i:j].strip().rstrip(','); s=s[:i]+s[j:]
s=troca(s,"/* serviços */\nQ+'.wsh-sv{",css('tribunal.css')+"/* serviços */\nQ+'.wsh-sv{")
s=troca(s,"'@media (max-width:384px){'",css('tribunal-media.css')+"'@media (max-width:384px){'")
s=troca(s,"/* ---------- serviços: só texto",open('ferramentas/home/src/tribunal.js').read().replace('@TRIB@',trib)+"/* ---------- serviços: só texto")
s=troca(s,"function go(){servicos();SER.forEach(serie)","function go(){servicos();tribunal();SER.forEach(serie)")
open(SAI,'w').write(s); print(SAI,os.path.getsize(SAI))
