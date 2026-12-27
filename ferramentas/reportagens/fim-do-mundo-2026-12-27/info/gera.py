#!/usr/bin/env python3
"""Infográficos de "Onde é o fim do mundo?". Lê dados.json (números e fontes) e textos.json (rótulos por língua)
e escreve um HTML por peça, sem JavaScript: texto é texto, barras são HTML, desenhos são SVG.
Uso: python3 gera.py [pt|en|es|fr]   (pt escreve NN-nome.html; as outras, NN-nome.en.html)
Tema: html[data-tema="claro"] ou escuro (padrão do portal). Tudo fica dentro de .wfm."""
import json,sys,os,math
from html import escape as E
AQ=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(AQ+'/dados.json')); X=json.load(open(AQ+'/textos.json')); I=D['infograficos']
CSS='''.wfm{--f:#11161d;--l:#262d37;--t:#e6e6e6;--s:#a9b2bc;--v:#ff6b61;--b:#e0483c;--c:#6f7a87;--p:#f3a79f;--g:#1b222b;box-sizing:border-box;margin:0 auto;max-width:1000px;padding:28px 30px 16px;background:var(--f);color:var(--t);border:1px solid var(--l);border-radius:6px;font:400 16px/1.45 Lato,system-ui,sans-serif;font-variant-numeric:lining-nums tabular-nums}
html[data-tema="claro"] .wfm{--f:#fff;--l:#d9d4ca;--t:#1a1d21;--s:#4a5361;--v:#a3180f;--b:#b90000;--c:#7d8691;--p:#dd8a80;--g:#efece5}
.wfm *{box-sizing:border-box}:where(.wfm) :where(h3,h4,p,ul,ol,dl,dd,figure){margin:0;padding:0}.wfm ul,.wfm ol{list-style:none;margin:0;padding:0}
.wfm-k{font:700 12px/1.3 Montserrat,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--v)}.wfm-k:before{content:"";display:inline-block;width:26px;height:3px;background:var(--b);margin-right:10px;vertical-align:4px}
.wfm h3{font:800 28px/1.15 Montserrat,system-ui,sans-serif;margin:8px 0 6px;color:var(--t);text-wrap:balance}.wfm-s{color:var(--s);max-width:62ch}.wfm h4{font:700 15px/1.3 Montserrat,system-ui,sans-serif;margin:24px 0 8px;color:var(--t)}
.wfm-c{margin-top:22px}.wfm b,.wfm strong{font-weight:700;color:var(--t)}
.wfm-n{margin-top:18px;font-size:14px;color:var(--s)}.wfm-sd{margin-top:16px;padding-top:12px;border-top:1px dashed var(--c);font-size:15px;color:var(--s)}
.wfm-r{display:flex;justify-content:space-between;gap:20px;margin-top:18px;padding-top:12px;border-top:1px solid var(--l);font-size:13px;line-height:1.45;color:var(--s)}.wfm-r details{flex:1}.wfm-r summary{cursor:pointer;font-weight:700;min-height:24px}.wfm-r a{color:inherit;text-decoration:underline;text-underline-offset:2px}.wfm-r strong{flex:none;font:800 12px/1.6 Montserrat,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase}.wfm-r strong:after{content:"";display:inline-block;width:6px;height:6px;margin-left:6px;background:var(--b);border-radius:1px}
.wfm-l{display:grid;grid-template-columns:minmax(230px,34%) 1fr;gap:0 16px;align-items:center;padding:7px 0;border-top:1px solid var(--l)}.wfm-l:first-child{border-top:0}
.wfm-l .q{line-height:1.25}.wfm-l .q b{font-family:Montserrat,system-ui,sans-serif;font-size:15px}.wfm-l .q span{display:block;font-size:14px;color:var(--s)}
.wfm-b{position:relative;display:flex;align-items:center;gap:8px;height:24px}.wfm-b i{display:block;height:14px;background:var(--b);border-radius:0 4px 4px 0;min-width:3px;flex:none}.wfm-b i.f{background:var(--p);margin-left:-8px}.wfm-b i.h{background:repeating-linear-gradient(135deg,var(--b) 0 4px,var(--p) 4px 8px)}.wfm-b i.ref{background:var(--c)}.wfm-b em{font:700 15px/1 Montserrat,system-ui,sans-serif;white-space:nowrap;color:var(--t)}
@media(max-width:640px){.wfm{padding:20px 16px 14px}.wfm h3{font-size:23px}.wfm-l{grid-template-columns:1fr;padding:9px 0 6px}.wfm-r{flex-direction:column;gap:6px}}'''
ATE={'pt':'a','en':'to','es':'a','fr':'à'} # 27/12/2026: era 'a' fixo nas 4 línguas
PT={'pt':'pontos','en':'dots','es':'puntos','fr':'points'}
def bolas(xy,r): # bolinhas cheias num traço só (menos elementos na página)
    return f'<path class="bo" style="stroke-width:{r*2}" d="'+''.join(f'M{x:g} {y:g}h0' for x,y in xy)+'"/>'
def monta(lg):
    T=X.get(lg) or X['pt']; P=X['pt']; DP='\u00a0:' if lg=='fr' else ':'; C=T['comum']; LU=T['lugar']; F=D['fontes']
    def n(v,d=None):
        if v is None: return C['sem'].lower()
        s=f'{abs(v):,.{d if d is not None else (0 if float(v).is_integer() else 1)}f}'
        s=s.replace(',','\0').replace('.',T['fmt']['decimal']).replace('\0',T['fmt']['milhar']); return ('−' if v<0 else '')+s
    def fontes(o,acc=None):
        acc=[] if acc is None else acc
        if isinstance(o,dict):
            for k,v in o.items():
                if k=='fonte':
                    for f in v if isinstance(v,list) else [v]:
                        if f not in acc: acc.append(f)
                else: fontes(v,acc)
        elif isinstance(o,list):
            for v in o: fontes(v,acc)
        return acc
    AF={}
    for l in open(AQ+'/../a/FONTES.md'):
        p=l.split('|')
        if len(p)>4 and p[1].strip().rstrip('b').isdigit():
            import re; m=re.search(r'\[([^\]]+)\]\((http[^)]+)\)',p[2])
            if m: AF[p[1].strip()]=(m[1],m[2])
    def fonte(f):
        import re
        if f in F: u,nm=F[f]['url'],F[f]['fonte']; return f'<a href="{E(u)}">{E(nm)}</a>' if u.startswith('http') else E(nm)
        m=re.match(r'a/FONTES ([\d, e]+)',f)
        if m: return ', '.join(f'<a href="{E(AF[k][1])}">{E(AF[k][0])}</a>' for k in re.findall(r'\d+',m[1]))
        if 'socks-studio' in f: return '<a href="https://socks-studio.com/2012/06/30/poles-of-inaccessibility/">Socks Studio</a>'
        if f=='conta WAS': return E(C['conta'])
        return E(re.sub(r'^b: ','',f)) if f!='não achado' and 'LINHA' not in f else ''
    def peca(k,corpo,extra=''):
        t=T[k[:2]]; fs=[]
        for f in map(fonte,fontes(I[k])):
            for g in ([f] if f else []):
                if g not in fs: fs.append(g)
        if k[:2]=='09': fs.insert(0,'Harvard, Universidade de Oxford, Universidade de Las Palmas, Biblioteca Pública de Nova York, Museu Nacional da Dinamarca, Museu Marítimo da Austrália, Arquivo Nacional dos EUA, Guinness')
        return f'''<!doctype html><html lang="{lg}" data-tema="claro"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t['t'])} · WAS</title>
<!--peça--><style>{CSS}{extra}</style>
<figure class="wfm" id="wfm-{k[:2]}" role="group" aria-labelledby="wfm-{k[:2]}-t"><p class="wfm-k">{E(C['kicker'])}</p><h3 id="wfm-{k[:2]}-t">{E(t['t'])}</h3><p class="wfm-s">{E(t['s'])}</p>
<div class="wfm-c">{corpo}</div>{f'<p class="wfm-n">{E(t["n"])}</p>' if t.get('n') else ''}<div class="wfm-r"><details><summary>{C['fontes']}</summary>{'; '.join(fs)}.</details><strong>{C['assina']}</strong></div></figure>
<!--/peça--></html>'''
    def sd(l): return f'<p class="wfm-sd"><b>{C["sem"]}{DP}</b> {E(", ".join(LU[i] for i in l))}.</p>'
    def linha(nome,sub,barra): return f'<li class="wfm-l"><div class="q"><b>{E(nome)}</b><span>{E(sub)}</span></div><div class="wfm-b">{barra}</div></li>'
    S={}
    # 01
    k='01-vizinho'; mx=2695
    S[k]=peca(k,'<ul>'+''.join(linha(LU[i['id']],f"{T['01']['rot']} {T['vizinho'][i['viz']]}",f'<i style="width:{i["valor"]/mx*68:.2f}%"></i><em>{n(i["valor"])} km</em>') for i in I[k]['itens'])+'</ul>')
    # 02
    k='02-navios'; d=I[k]; t=T['02']; nv='<svg viewBox="0 0 48 30" aria-hidden="true"><path d="M3 19h42l-6 9H10z" fill="var(--b)"/><path d="M14 17V9h14v8zM31 17v-6h6v6zM19 7V2h4v5z" fill="var(--b)"/></svg>'
    q=round(d['havai']['visitantes']['valor']/d['ponto_vale']); co=48; ro=math.ceil(q/co)
    pt=bolas([((j%co)*10+5,(j//co)*10+5) for j in range(q)],3.4)
    def lin(a,b): return ''.join(f'<div><dt>{E(t["linhas"][c])}</dt><dd>{E(v)}</dd></div>' for c,v in (('vizinho_km',f'{n(d[a]["vizinho_km"]["valor"])} km'),('viagem',b),('moradores',n(d[a]['moradores']['valor']))))
    S[k]=peca(k,f'''<div class="w2"><section><h4>{LU['tristao']}</h4><p class="g">{d['tristao']['navios']['valor']}</p><p class="d">{E(t['a'])}</p><div class="nv">{nv*9}</div><dl>{lin('tristao',t['va']['viagem'])}</dl></section>
<section><h4>{LU['havai']}</h4><p class="g">{n(d['havai']['visitantes']['valor'])}</p><p class="d">{E(t['b'])}</p><svg class="pt" viewBox="0 0 {co*10} {ro*10}" role="img" aria-label="{q} {PT[lg]}" fill="none">{pt}</svg><p class="d">{E(t['c'])}</p><dl>{lin('havai',t['vb']['viagem'])}</dl></section></div>''',
    '''#wfm-02 .bo{stroke:var(--b);stroke-linecap:round;fill:none}#wfm-02 .w2{display:grid;grid-template-columns:1fr 1fr;gap:36px}#wfm-02 h4{margin:0;font-size:17px}#wfm-02 section{display:flex;flex-direction:column}#wfm-02 .g{font:800 46px/1.1 Montserrat,system-ui,sans-serif;letter-spacing:-.02em}#wfm-02 .d{color:var(--s);font-size:15px}#wfm-02 .nv{display:grid;grid-template-columns:repeat(9,1fr);gap:8px;margin:18px 0}#wfm-02 .nv svg,#wfm-02 .pt{display:block;width:100%}#wfm-02 .pt{margin:18px 0 6px}#wfm-02 dl{margin-top:auto;padding-top:14px}#wfm-02 dl div{display:grid;grid-template-columns:40% 1fr;gap:12px;padding:7px 0;border-top:1px solid var(--l)}#wfm-02 dt{color:var(--s)}#wfm-02 dd{font-weight:700}@media(min-width:641px){#wfm-02 dl div:nth-child(2){min-height:63px}}
@media(max-width:640px){#wfm-02 .w2{grid-template-columns:1fr;gap:32px}#wfm-02 .g{font-size:38px}}''')
    # 03
    k='03-dias'; t=T['03']; mx=30
    def b3(i):
        v=i['valor']
        if isinstance(v,list): return f'<i{" class=h" if "idaevolta" in i["meio"].lower() or i["id"]=="yaripo" or i["id"]=="neblina" else ""} style="width:{v[0]/mx*70:.2f}%;border-radius:0"></i><i class="f" style="width:{(v[1]-v[0])/mx*70:.2f}%"></i><em>{n(v[0])} {ATE[lg]} {n(v[1])} {C["dias"]}</em>'
        h=' class="h"' if i['meio']=='idaevolta' else ''
        return f'<i{h} style="width:{v/mx*70:.2f}%"></i><em>{n(v)} {C["dias"]}</em>'
    def hr(v): h=int(v); m=round((v-h)*60); return (f'{h} h {m:02d} min' if lg=='en' else f'{h} h {m:02d}' if lg=='fr' else f'{h}h{m:02d}') if m else f'{h} h'
    S[k]=peca(k,'<ul>'+''.join(linha(LU[i['id']],t['meio'][i['meio']],b3(i)) for i in I[k]['itens'])+f'</ul><h4>{t["h"]}</h4><ul class="hs">'+''.join(f'<li><em>{hr(i["valor"])}</em><b>{LU[i["id"]]}</b><span>{t["meio"][i["meio"]]}</span></li>' for i in I[k]['horas'])+'</ul>'+sd(I[k]['sem_dado']),
    '''#wfm-03 .hs{display:grid;grid-template-columns:repeat(4,1fr);gap:18px 20px}#wfm-03 .hs li{border-top:3px solid var(--b);padding-top:8px;line-height:1.3}#wfm-03 .hs em{display:block;font:800 24px/1.2 Montserrat,system-ui,sans-serif}#wfm-03 .hs span{display:block;font-size:14px;color:var(--s)}@media(max-width:640px){#wfm-03 .hs{grid-template-columns:1fr 1fr}}''')
    # 04: eixo de -90 a +10
    k='04-frio'; t=T['04']; p=lambda v:(v+90)
    li=''
    for i in I[k]['itens']:
        v=i['valor']; a,b=(p(v),90) if v<0 else (90,p(v)); lado=f'left:{a:.1f}%;width:{b-a:.1f}%'
        dentro=v<-30
        rot=f'<em style="left:{a:.1f}%" class="in">{n(v)} °C</em>' if dentro else (f'<em style="right:{100-a:.1f}%" class="out">{n(v)} °C</em>' if v<0 else f'<em style="right:11%" class="out">+{n(v)} °C</em>')
        li+=f'<li class="wfm-l"><div class="q"><b>{E(LU[i["id"]])}</b><span>{E(t["obs"][i["id"]])}{" · "+t["ref"] if i.get("ref") else ""}</span></div><div class="ef"><i class="{"ref" if i.get("ref") else ""}{" q" if v>0 else ""}" style="{lado}"></i>{rot}</div></li>'
    S[k]=peca(k,f'<ul>{li}</ul><div class="wfm-l ex"><div></div><div class="ef">'+''.join(f'<span style="left:{p(v)}%">{n(v)}</span>' for v in (-90,-60,-30,0))+'</div></div>'+sd(I[k]['sem_dado']),
    '''#wfm-04 .ef{position:relative;height:30px;background:linear-gradient(90deg,var(--l) 1px,transparent 1px) 0 0/30% 100% repeat-x}#wfm-04 .ef i{position:absolute;top:3px;height:24px;background:var(--b);border-radius:4px 0 0 4px}#wfm-04 .ef i.ref{background:#5a6470}#wfm-04 .ef i.q{border-radius:0 4px 4px 0}#wfm-04 .ef em{position:absolute;top:0;font:700 15px/30px Montserrat,system-ui,sans-serif;white-space:nowrap}#wfm-04 .in{color:#fff;padding-left:9px}#wfm-04 .out{color:var(--t);padding-right:8px}#wfm-04 .ex{border-top:0;padding:0}#wfm-04 .ex .ef{background:none;height:20px}#wfm-04 .ex span{position:absolute;transform:translateX(-50%);font-size:14px;color:var(--s)}#wfm-04 .ex span:first-child{transform:none}
html:not([data-tema="claro"]) #wfm-04 .ef i:not(.ref){background:#c43a2f}@media(max-width:640px){#wfm-04 .ex>div:first-child{display:none}}''')
    # 05
    k='05-polos'; t=T['05']; mx=2688
    def bola(i): v=i["valor"]/mx*100; return f'<li><div class="ci"><svg viewBox="-102 -102 204 204" aria-hidden="true"><circle r="{v:.1f}" class="{"m" if i.get("mar") else "e"}"/><path d="M0 0H{v:.1f}"/><circle r="4.5" class="o"/></svg></div><em>{n(i["valor"])} km</em><b>{t["itens"][i["id"]][0]}</b><span>{E(t["itens"][i["id"]][1])}</span></li>'
    S[k]=peca(k,''.join(f'<h4><i class="{c}"></i>{E(t[r])}</h4><ul class="po">'+''.join(bola(i) for i in I[k]['itens'] if bool(i.get('mar'))==(c=='m'))+'</ul>' for c,r in (('e','terra'),('m','mar'))),
    '''#wfm-05 .po{display:grid;grid-template-columns:repeat(6,1fr);gap:26px 14px;text-align:center}#wfm-05 h4{margin:0 0 14px;padding-top:14px;border-top:1px solid var(--l)}#wfm-05 .po+h4{margin-top:30px}#wfm-05 h4 i{display:inline-block;width:16px;height:16px;border:2px solid var(--b);border-radius:50%;background:var(--g);vertical-align:-3px;margin-right:9px}#wfm-05 h4 .m{border-style:dashed;background:none}#wfm-05 .ci svg{display:block;width:100%}#wfm-05 svg circle{stroke-width:2;stroke:var(--b)}#wfm-05 svg .e{fill:var(--g)}#wfm-05 svg .m{fill:none;stroke-dasharray:6 5}#wfm-05 svg .o{fill:var(--b);stroke:none}#wfm-05 svg path{stroke:var(--c);stroke-width:1.5}#wfm-05 .po em{display:block;font:800 20px/1.2 Montserrat,system-ui,sans-serif;margin-top:6px}#wfm-05 .po b{display:block;font-family:Montserrat,system-ui,sans-serif;font-size:15px;line-height:1.25}#wfm-05 .po span{display:block;margin-top:3px;font-size:14px;line-height:1.35;color:var(--s)}#wfm-05 .wfm-n{max-width:75ch}
@media(max-width:860px){#wfm-05 .po{grid-template-columns:repeat(3,1fr)}}@media(max-width:640px){#wfm-05 .po{grid-template-columns:1fr 1fr;gap:22px 12px}#wfm-05 .po em{font-size:18px}#wfm-05 .po li:last-child:nth-child(odd){grid-column:1/-1;width:calc(50% - 6px);margin:0 auto}}''')
    # 06: a nota sai das medidas e do critério, aqui
    k='06-indice'; t=T['06']; cols=['vizinho','viagem','espera','medico','gente']; rows=[]
    for m in I[k]['medidas']:
        z={'vizinho':0 if m['vizinho']<=100 else 1 if m['vizinho']<=1000 else 2,'viagem':0 if m['viagem_dias']<1 else 1 if m['viagem_dias']<5 else 2,'espera':2 if m['espera_dias'] is None or m['espera_dias']>31 else 0 if m['espera_dias']<=2 else 1,'medico':{'hospital':0,'posto':1,'nenhum':2}[m['medico']],'gente':2 if m['gente']==0 else 1 if m['gente']<=1000 else 0}
        rows.append((sum(z.values()),m,z))
    rows.sort(key=lambda r:-r[0]); I[k]['notas']={m['id']:dict(z,total=s) for s,m,z in rows}
    pip=lambda v:f'<span class="pp" role="img" aria-label="{v}"><i{" class=on" if v>0 else ""}></i><i{" class=on" if v>1 else ""}></i></span>'
    S[k]=peca(k,'<div class="tb" role="table"><div class="hd" role="row"><span role="columnheader"></span>'+''.join(f'<span role="columnheader">{t["col"][c]}</span>' for c in cols)+f'<span role="columnheader">{t["tot"]}</span></div>'+''.join(f'<div class="ln" role="row"><b role="rowheader">{E(LU[m["id"]])}</b>'+''.join(f'<span role="cell" data-c="{t["col"][c]}">{pip(z[c])}</span>' for c in cols)+f'<em role="cell">{s}</em></div>' for s,m,z in rows)+f'</div><h4>{t["como"]}</h4><dl class="rg">'+''.join(f'<div><dt>{t["col"][c]}</dt><dd>{E(t["reg"][c])}</dd></div>' for c in cols)+f'</dl><p class="wfm-sd"><b>{t["semt"]}{DP}</b> {E(", ".join(LU[i] for i in I[k]["sem_nota"]))}.</p>',
    '''#wfm-06 .hd,#wfm-06 .ln{display:grid;grid-template-columns:1fr repeat(5,82px) 60px;align-items:center;gap:6px;padding:9px 0;border-top:1px solid var(--l)}#wfm-06 .hd{border:0;font-size:14px;color:var(--s);text-align:center}#wfm-06 .ln b{font-family:Montserrat,system-ui,sans-serif;font-size:15px;line-height:1.25}#wfm-06 .ln>span{text-align:center}#wfm-06 .ln em{font:800 26px/1 Montserrat,system-ui,sans-serif;text-align:center}#wfm-06 .pp{display:inline-flex;gap:4px}#wfm-06 .pp i{width:18px;height:18px;border:2px solid var(--c);border-radius:3px}#wfm-06 .pp .on{background:var(--b);border-color:var(--b)}#wfm-06 .rg div{display:grid;grid-template-columns:90px 1fr;gap:10px;padding:5px 0;font-size:15px}#wfm-06 .rg dt{font-weight:700}#wfm-06 .rg dd{color:var(--s)}
@media(max-width:640px){#wfm-06 .hd{display:none}#wfm-06 .ln{grid-template-columns:repeat(5,1fr);gap:4px 2px;padding:12px 0;position:relative}#wfm-06 .ln b{grid-column:1/-1;padding-right:56px}#wfm-06 .ln em{position:absolute;right:4px;top:9px}#wfm-06 .ln>span:before{content:attr(data-c);display:block;font-size:12.5px;color:var(--s)}#wfm-06 .rg div{grid-template-columns:74px 1fr}}''')
    # 07
    k='07-moradores'; t=T['07']; bl=''
    for i in I[k]['itens']:
        v=i['valor']; co=25 if v>60 else 12; ro=math.ceil(v/co); w=co*9
        bl+=f'<li class="{"L" if v>60 else "M"} {i.get("tipo","mora")}"><p><em>{n(v)}</em> <b>{LU[i["id"]]}</b></p><svg viewBox="0 0 {w} {ro*9}" style="max-width:{w}px" aria-hidden="true">'+(''.join(f'<circle cx="{(j%co)*9+4.5}" cy="{(j//co)*9+4.5}" r="3"/>' for j in range(v)) if i.get('tipo')=='equipe' else bolas([((j%co)*9+4.5,(j//co)*9+4.5) for j in range(v)],3))+'</svg></li>'
    S[k]=peca(k,'<p class="lg">'+''.join(f'<span class="{c}"><svg viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="4"/></svg>{t["tipo"][c]}</span>' for c in ('mora','equipe','antes'))+f'</p><ul class="gt">{bl}</ul><h4>{t["g"]}</h4><ul class="gr">'+''.join(f'<li><em>{n(i["valor"])}</em><span>{LU[i["id"]]}</span></li>' for i in I[k]['grandes'])+f'</ul><p class="wfm-s" style="margin-top:10px">{t["gs"]}</p><p class="wfm-sd">{t["z"]}</p>',
    '''#wfm-07 circle{fill:var(--b)}#wfm-07 .bo{stroke:var(--b);stroke-linecap:round;fill:none}#wfm-07 .antes .bo{stroke:var(--c)}#wfm-07 .equipe circle{fill:none;stroke:var(--b);stroke-width:1.6}#wfm-07 .antes circle{fill:var(--c)}#wfm-07 .lg{display:flex;flex-wrap:wrap;gap:6px 24px;font-size:14px;color:var(--s)}#wfm-07 .lg svg{width:14px;vertical-align:-2px;margin-right:6px}#wfm-07 .gt{display:grid;grid-template-columns:repeat(4,1fr);gap:24px 20px;margin-top:20px;align-items:start}#wfm-07 .gt svg{display:block;width:100%}#wfm-07 .gt p{line-height:1.2;margin-bottom:8px}#wfm-07 .gt em{font:800 24px/1.1 Montserrat,system-ui,sans-serif;display:block}#wfm-07 .gt b{font-size:15px}#wfm-07 .gt+h4{margin-top:30px}#wfm-07 .gr{display:grid;grid-template-columns:repeat(3,1fr);gap:10px 20px}#wfm-07 .gr em{font:800 20px/1.2 Montserrat,system-ui,sans-serif;display:block}#wfm-07 .gr span{font-size:15px;color:var(--s)}@media(max-width:640px){#wfm-07 .gt{grid-template-columns:1fr 1fr;gap:20px 16px}#wfm-07 .gt .L{grid-column:1/-1}#wfm-07 .gt .L svg{max-width:none!important}#wfm-07 .gr{grid-template-columns:1fr 1fr}}''')
    # 08
    k='08-servicos'; t=T['08']; sv={'navio':'M2 15h20l-3 5H5zM6 13V8h7v5zM15 13v-3h4v3zM8 6V3h2v3z','aviao':'M10 2h3l2 8 7 4v2l-8-2-1 5 3 2v1l-5-1-5 1v-1l3-2-1-5-6 2v-2l6-4z','mula':'M3 9h11l3-6 1 3 3 2-1 3-3-1-1 5v6h-2v-5H8v5H6v-6l-2-3-1 5H2z','trator':'M3 6h8l2 5h7v5h-2a3 3 0 0 0-6 0h-1a5 5 0 0 0-9-2zM6 13a4 4 0 1 0 .1 0zM15 14a3 3 0 1 0 .1 0z','carro':'M2 7h12v9H2zM15 10h4l3 3v3h-7zM5 17a2 2 0 1 0 .1 0zM17 17a2 2 0 1 0 .1 0z','horta':'M11 21v-9C5 12 3 9 3 5c5 0 8 2 8 6 0-5 3-8 10-8 0 6-3 9-8 9v9z','caca':'M2 12c4-6 11-6 15-1l5-4v10l-5-4c-4 5-11 5-15-1zM6 10v2h2v-2z','hospital':'M9 3h6v6h6v6h-6v6H9v-6H3V9h6z','posto':'M9 3h6v6h6v6h-6v6H9v-6H3V9h6z','enfermeira':'M9 3h6v6h6v6h-6v6H9v-6H3V9h6z','barquinho':'M2 15h20l-4 6H6zM11 2v11H4zM13 5v8h6z','agencia':'M2 5h20v14H2zM4 7v1l8 5 8-5V7z','nada':'M5 3l7 7 7-7 2 2-7 7 7 7-2 2-7-7-7 7-2-2 7-7-7-7z'}
    ic=lambda a:f'<svg viewBox="0 0 24 24" role="img" aria-label="{t["ic"][a]}"><path fill-rule="evenodd" d="{sv[a]}"/></svg>'
    def cel(m,c,j):
        a=m[c]; tx=t['txt'][m['id']][j]
        return f'<div role="cell" data-c="{t["col"][c]}"'+(f' class="sd">{C["sem"].lower()}' if a is None else f'><span class="ic">{"".join(map(ic,a))}</span>{E(tx)}')+'</div>'
    S[k]=peca(k,'<div role="table"><div class="hd" role="row"><span role="columnheader"></span>'+''.join(f'<span role="columnheader">{t["col"][c]}</span>' for c in ('comida','correio','medico'))+'</div>'+''.join(f'<div class="ln" role="row"><b role="rowheader">{LU[m["id"]]}{f"<small>{t["quando"][m["id"]]}</small>" if m["id"] in t["quando"] else ""}</b>'+''.join(cel(m,c,j) for j,c in enumerate(('comida','correio','medico')))+'</div>' for m in I[k]['itens'])+'</div>',
    '''#wfm-08 .hd,#wfm-08 .ln{display:grid;grid-template-columns:170px 1.25fr 1fr 1fr;gap:18px;padding:11px 0;border-top:1px solid var(--l)}#wfm-08 .hd{border:0;padding:0 0 6px;font:700 14px/1.3 Montserrat,system-ui,sans-serif;color:var(--s)}#wfm-08 .ln{font-size:15px;line-height:1.35}#wfm-08 .ln b{font-family:Montserrat,system-ui,sans-serif}#wfm-08 small{display:block;font:400 14px/1.3 Lato,sans-serif;color:var(--s)}#wfm-08 .ic{display:flex;gap:8px;margin-bottom:4px}#wfm-08 .ic svg{width:24px;height:24px;fill:var(--b)}#wfm-08 .sd{color:var(--s);font-style:italic}
@media(max-width:640px){#wfm-08 .hd{display:none}#wfm-08 .ln{grid-template-columns:1fr;gap:8px;padding:14px 0}#wfm-08 .ln>div{display:grid;grid-template-columns:68px auto 1fr;gap:8px;align-items:start}#wfm-08 .ln>div:before{content:attr(data-c);color:var(--s);font-size:14px}#wfm-08 .ln .ic{margin:0;gap:4px}#wfm-08 .ic svg{width:20px;height:20px}#wfm-08 .sd{grid-template-columns:68px 1fr}#wfm-08 .sd:before{font-style:normal}}''')
    # 09
    k='09-linha-do-tempo'; t=T['09']
    S[k]=peca(k,'<ol>'+''.join(f'<li><time>{E(v[0])}</time><div><b>{E(v[1])}</b><p>{E(v[2])}</p></div></li>' for v in t['itens'].values())+'</ol>',
    '''#wfm-09 li{display:grid;grid-template-columns:150px 1fr;gap:0 44px;position:relative;padding:0 0 20px}#wfm-09 time{text-align:right;font:700 15px/1.4 Montserrat,system-ui,sans-serif;color:var(--v)}#wfm-09 li:before{content:"";position:absolute;left:171px;top:0;bottom:0;width:2px;background:var(--l)}#wfm-09 li:first-child:before{top:6px}#wfm-09 li:last-child:before{bottom:auto;height:8px}#wfm-09 li:after{content:"";position:absolute;left:165px;top:4px;width:14px;height:14px;border-radius:50%;background:var(--b);border:2px solid var(--f)}#wfm-09 b{font:700 17px/1.25 Montserrat,system-ui,sans-serif}#wfm-09 li p{color:var(--s);max-width:60ch}
@media(max-width:640px){#wfm-09 li{grid-template-columns:1fr;padding-left:28px}#wfm-09 time{text-align:left}#wfm-09 li:before{left:6px}#wfm-09 li:after{left:0}}''')
    for k,h in S.items(): open(f'{AQ}/{k}{"" if lg=="pt" else "."+lg}.html','w').write(h)
    return S
if __name__=='__main__':
    lg=sys.argv[1] if len(sys.argv)>1 else 'pt'; S=monta(lg)
    json.dump(D,open(AQ+'/dados.json','w'),ensure_ascii=False,indent=1)
    print({k:len(v) for k,v in S.items()}); print({k:v['total'] for k,v in I['06-indice']['notas'].items()})
