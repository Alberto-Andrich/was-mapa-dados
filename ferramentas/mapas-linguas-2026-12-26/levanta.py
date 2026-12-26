"""Textos do mapa que cada guia mostra em en, es e fr (cfg efetiva: data-mm da figura ou CFG do script; mesma regra do mini-mapa)."""
import json,collections
F=json.load(open('/tmp/figs.json')); CFG=json.load(open('/tmp/cfg.json'))
CAMPOS=[]
def cfgs(l,s):
    g=F[l].get(s) or {'figs':[], 'mm':[]}; c0=CFG.get(s)
    for i,f in enumerate(g['figs']):
        if 'data-mm' in f: c=g['mm'][i]; o='data-mm'
        else: c=c0[i] if isinstance(c0,list) and i<len(c0) else (c0 if i==0 and not isinstance(c0,list) else None); o='CFG'
        if isinstance(c,dict): yield o,c
TPT={}
def w(v):
    if isinstance(v,list): [w(x) for x in v]
    elif isinstance(v,dict):
        if isinstance(v.get('pt'),str):
            t=TPT.setdefault(v['pt'],{}); [t.setdefault(l,v[l]) for l in('en','es','fr') if isinstance(v.get(l),str)]
        else: [w(x) for x in v.values()]
w(CFG)
def lo(v,l,o):
    if isinstance(v,dict): return v.get(l) or (TPT.get(v.get('pt','').strip(),{}).get(l) if o=='data-mm' else None) or v.get('pt','')
    return v or ''
def textos(c,l,o):
    """(tipo, texto) de tudo o que aparece"""
    r=[]
    a=lambda t,v: v and r.append((t,lo(v,l,o)))
    a('legenda',c.get('kt'));a('legenda',c.get('kl'));a('legenda',c.get('cap'))
    if c.get('c') and len(c['c'])>2: a('lugar',c['c'][2])
    for q in c.get('pts',[]):
        if len(q)>2:a('ponto',q[2])
        for x in q[4:6]: a('ficha',x)
    for x in c.get('lin',[]): a('rota',x.get('n'));a('rota',x.get('lg'));a('ficha',x.get('d'))
    for x in c.get('tx',[]): a('rotulo',x[2])
    for x in c.get('ar',[]): a('legenda',x.get('lg'))
    for x in c.get('kx',[]): a('legenda',x[2])
    for x in c.get('vs',[]): a('vista',x.get('n'))
    return [x for x in r if isinstance(x[1],str) and x[1].strip()]
if __name__=='__main__':
    print(collections.Counter(o for s in F['pt'] for o,c in cfgs('pt',s)))
    pt=collections.defaultdict(set); U=collections.defaultdict(lambda:collections.defaultdict(set))
    for s in F['pt']:
        P={t for o,c in cfgs('pt',s) for _,t in textos(c,'pt',o)}
        for l in('en','es','fr'):
            for o,c in cfgs(l,s):
                for k,t in textos(c,l,o):
                    if t in P: U[t][l].add(s)
    print(len(U),'textos iguais ao pt em alguma língua')
    json.dump({t:{l:sorted(x) for l,x in v.items()} for t,v in U.items()},open('/tmp/iguais.json','w'),ensure_ascii=False)
