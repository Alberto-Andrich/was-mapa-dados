"""Ajuda dos casos do Tribunal da História. Cada caso escreve o texto numa marcação simples e a função pronto() devolve
D['corpo'] no MESMO formato das séries (ferramentas/series/monta.py): lista de ('h'|'p'|'l'|'n', conteúdo).
Marcação: '# ' título · '- ' item de lista · '! ' quadro de destaque · **negrito** · [[/caminho|texto]] ligação interna."""
import re
L=['pt','en','es','fr']; N='\u00a0'
def fr(s):
    s=re.sub(r' ([;:?!»])',N+r'\1',s); s=s.replace('« ','«'+N)
    s=re.sub(r'(\d) (\d{3})(?!\d)',r'\1'+N+r'\2',s)
    return re.sub(r'(\d) (h|m|km|mètres|kilomètres)\b',r'\1'+N+r'\2',s)
def marca(s):
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    return re.sub(r'\[\[(.+?)\|(.+?)\]\]',r'<a href="\1" class="dw-link">\2</a>',s)
def corpo(t):
    o=[]
    for x in t.strip().split('\n'):
        x=x.strip()
        if not x: continue
        if x.startswith('# '): o.append(('h',marca(x[2:])))
        elif x.startswith('! '): o.append(('n',marca(x[2:])))
        elif x.startswith('- '):
            if o and o[-1][0]=='l': o[-1][1].append(marca(x[2:]))
            else: o.append(('l',[marca(x[2:])]))
        else: o.append(('p',marca(x)))
    return o
def limpa(v):
    if isinstance(v,dict): return {k:(fr(w) if k=='fr' and isinstance(w,str) else limpa(w)) for k,w in v.items()}
    if isinstance(v,(list,tuple)): return type(v)(limpa(w) for w in v)
    return v
def pronto(D):
    D=limpa(D); D['corpo']={l:corpo(D['texto'][l]) for l in L}
    return D
