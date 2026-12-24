"""Troca de texto dentro do HTML sem perder tags, links nem espaços fixos. O antigo precisa aparecer exatamente uma vez."""
import re
NORM={'\xa0':' ','\u202f':' ','’':"'"}
def mapa(h):
    """texto sem tags inline + índice de cada caractere no HTML; tag de bloco vira \\n"""
    t=[];ix=[];i=0
    while i<len(h):
        if h[i]=='<' and re.match(r'</?[a-zA-Z!]',h[i:i+3]):
            m=re.match(r'<(script|style)\b.*?</\1>',h[i:],re.S) or re.match(r'<[^>]*>',h[i:]); tag=re.match(r'</?([a-zA-Z0-9]*)',m[0])[1].lower()
            if tag not in('strong','em','b','i','a','span','br') : t.append('\n');ix.append(i)
            i+=len(m[0]); continue
        if h.startswith('&nbsp;',i): t.append(' ');ix.append(i);i+=6;continue
        if h.startswith('&amp;',i): t.append('&');ix.append(i);i+=5;continue
        t.append(NORM.get(h[i],h[i]));ix.append(i);i+=1
    return ''.join(t),ix
def nz(s): return ''.join(NORM.get(c,c) for c in s)
class NaoCasou(Exception): pass
def acha(h,a):
    t,ix=mapa(h); a=nz(a); n=t.count(a)
    if n!=1: raise NaoCasou(f'{n}x: {a[:90]}')
    p=t.index(a); fim=ix[p+len(a)-1]; e=fim+(6 if h.startswith('&nbsp;',fim) else 5 if h.startswith('&amp;',fim) else 1)
    return p,t,ix,ix[p],e
def tipo(s,h,lg):
    """aspas e espaços como na página"""
    if "’" in h or lg=='fr': s=re.sub(r"(?<=\w)'(?=\w)","’",s) if h.count('’')>=h.count("'s ") or lg=='fr' else s
    if lg=='fr': s=re.sub(r' (?=[:;?!»%])','\xa0',s).replace('« ','«\xa0'); s=re.sub(r'(?<=\d) (?=\d{3}\b)','\xa0',s)
    return s
def rotulo(x):
    m=re.match(r'^([^.:]{3,70}?)( ?:) ',x); return m
def troca(h,a,b,lg,permite=False):
    """troca só o miolo que muda entre a e b"""
    if not a.strip(): raise NaoCasou('vazio')
    p,t,ix,s,e=acha(h,a); A=nz(a);b=tipo(b,h,lg);B=nz(b)
    velho=h[s:e]; m=re.search(r'<strong>$',h[:s])
    if m and rotulo(b):   # rótulo em negrito: "Nível de alerta:" etc.
        k=velho.find('</strong>'); r=rotulo(b); assert k>0
        va=re.sub(r'<[^>]*>','',velho[:k]); resto_a=a[len(va):]; resto_b=b[r.end()-1:]
        h=h[:s]+b[:r.end()-1]+h[s+k:]
        return troca(h,resto_a,resto_b,lg,permite) if nz(resto_a)!=nz(resto_b) else h
    i=0
    while i<min(len(A),len(B)) and A[i]==B[i]: i+=1
    while i>0 and i<len(A)+1 and (i<len(A) and i<len(B)) and A[i-1].isalnum() : i-=1
    j=0
    while j<min(len(A),len(B))-i and A[-1-j]==B[-1-j]: j+=1
    while j>0 and A[len(A)-j].isalnum(): j-=1
    q=p+i; z=p+len(A)-j
    if i==len(A): return h[:e]+b[i:]+h[e:]
    hs=ix[q]; he=ix[z] if z<p+len(A) else e
    if hs>he: he=hs
    if hs<he and h[ix[z-1]:he].find('<')>0: he=ix[z-1]+1
    mio=h[hs:he]
    if '<' in re.sub(r'< ?\d','',mio) and not permite: raise NaoCasou('tag no miolo: '+mio[:200])
    return h[:hs]+b[i:len(b)-j]+h[he:]
def bloco(h,s,e):
    """menor elemento de bloco que contém o trecho: (tag, abre_ini, abre_fim, fecha_ini, fecha_fim)"""
    ab=[m for m in re.finditer(r'<(p|li|div|h3)\b[^>]*>',h[:s])][-1]; fe=re.compile(r'</'+ab[1]+'>').search(h,e)
    return ab[1],ab.start(),ab.end(),fe.start(),fe.end()
