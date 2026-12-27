"""Ligações de volta para os 2 casos do lote 3 (27/12/2026). Não faz rede, não publica. Na raiz do repositório:
  python3 -B ferramentas/tribunal/lote3/ligar.py confere  -> prova que cada trecho existe UMA vez nas cópias do repositório e escreve LIGAR.md
  python3 -B ferramentas/tribunal/lote3/ligar.py filas    -> grava as filas lig-lote3-perfis.json, lig-lote3-guias.json e lig-lote3-casos.json (com trava: param se o texto do CMS mudou)
  python3 -B ferramentas/tribunal/lote3/ligar.py casos    -> põe as ligações em casos/vinland.py e casos/brasil.py (só depois dos ids do lote 3 em ids.json)
Só depois dos 2 casos no ar: antes, as ligações dariam erro 404."""
import gzip,json,os,re,sys
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../..')
L=['pt','en','es','fr']; PRE={'pt':'','en':'/en','es':'/es','fr':'/fr'}; N='\u00a0'
LOC={'pt':'64deae2f4b5dc28b318084c2','en':'6b084c5316d65d07bf2c66dc','es':'6b084c5316d65d07bf2c66dd','fr':'6b0db0cbbd280a2da6c9d11f'}
MAPA='/court-of-history/is-the-vinland-map-a-fake'; GENTE='/court-of-history/when-did-the-first-people-reach-the-americas'
EXP,DES='6b0837c0a87db1ef502abe95','6b0837c81c01a8c7356ac72e'
# página: coleção, item, cópia lida, caso, fim do parágrafo onde entra (tem de existir uma vez), frase nova com [texto da ligação]
P={
'/explorers/leif-erikson':(EXP,'6b0855d428773d41084b6cee','backup-webflow/trafego-corpos-otimiza-2026-12-22-0144/6b0837c0a87db1ef502abe95.json.gz',MAPA,
 {'pt':'Em 2021, um estudo mostrou que a madeira do local foi cortada no ano de 1021.','en':'In 2021, a study showed that wood at the site was cut in the year 1021.','es':'En 2021, un estudio mostró que la madera del lugar se cortó en el año 1021.','fr':'En 2021, une étude a montré que le bois du site avait été coupé en l’an 1021.'},
 {'pt':'Já o mapa de Vinland não serve de prova: [Yale o declarou falso em 2021].','en':'The Vinland Map, on the other hand, proves nothing: [Yale declared it a fake in 2021].','es':'El mapa de Vinland, en cambio, no sirve de prueba: [Yale lo declaró falso en 2021].','fr':'La carte du Vinland, elle, ne prouve rien : [Yale l’a déclarée fausse en 2021].'}),
'/destinations/lanse-aux-meadows':(DES,'6b2c747a0d3638f58a994f19','backup-webflow/fotos-guias/gravar-lote-05-2026-12-27-060232.json.gz',MAPA,
 {'pt':'um estudo de 2019 admite visitas soltas por até um século.','en':'a 2019 study allows for occasional visits over as much as a century.','es':'un estudio de 2019 admite visitas sueltas durante hasta un siglo.','fr':'une étude de 2019 admet des visites isolées pendant un siècle au plus.'},
 {'pt':'A prova é esta, do chão. O mapa de Vinland não conta: [Yale o declarou falso em 2021].','en':'This is the proof, from the ground. The Vinland Map does not count: [Yale declared it a fake in 2021].','es':'La prueba es esta, la del suelo. El mapa de Vinland no cuenta: [Yale lo declaró falso en 2021].','fr':'La preuve est là, dans le sol. La carte du Vinland ne compte pas : [Yale l’a déclarée fausse en 2021].'}),
'/explorers/niede-guidon':(EXP,'6b2ec79b98b011f50f52adb3','ferramentas/cms/fila/exploradores-w78-1.json',GENTE,
 {'pt':'Os ossos humanos mais antigos achados ali têm cerca de 10 mil anos.','en':'The oldest human bones found there are about 10,000 years old.','es':'Los huesos humanos más antiguos hallados allí tienen unos 10.000 años.','fr':'Les plus anciens ossements humains trouvés là ont environ 10 000 ans.'},
 {'pt':'O debate no continente inteiro está no Tribunal da História: [quando chegaram os primeiros humanos à América?]','en':'The debate across the whole continent is in the Court of History: [when did the first people reach the Americas?]','es':'El debate en todo el continente está en el Tribunal de la Historia: [¿cuándo llegaron los primeros humanos a América?]','fr':'Le débat à l’échelle du continent est au Tribunal de l’Histoire : [quand les premiers humains sont-ils arrivés en Amérique ?]'}),
'/destinations/serra-da-capivara-national-park':(DES,'6b085436c15932b69982f4e9','backup-webflow/cms-gravar/exploradores-w78-1-lugares-1953.json.gz',GENTE,
 {'pt':'de dezenas de milhares de anos, ainda são debatidas por arqueólogos.','en':'tens of thousands of years old, are still debated by archaeologists.','es':'de decenas de miles de años, todavía se debaten entre los arqueólogos.','fr':'de plusieurs dizaines de milliers d’années, sont encore débattues par les archéologues.'},
 {'pt':'[Veja as provas e as dúvidas].','en':'[See the evidence and the doubts].','es':'[Mira las pruebas y las dudas].','fr':'[Voir les preuves et les doutes].'}),
}
CASOS={
'vinland':('O que caiu',{'pt':('O mapa de Vinland, guardado em Yale,','[[%s|O mapa de Vinland]], guardado em Yale,'%MAPA),'en':('The Vinland Map, kept at Yale,','[[%s|The Vinland Map]], kept at Yale,'%MAPA),
 'es':('El mapa de Vinland, guardado en Yale,','[[%s|El mapa de Vinland]], guardado en Yale,'%MAPA),'fr':('La carte du Vinland, conservée à Yale,','[[%s|La carte du Vinland]], conservée à Yale,'%MAPA)}),
'brasil':('O caso, primeiro parágrafo',{'pt':('foram os povos indígenas, e isso ninguém discute.','foram os povos indígenas, e isso ninguém discute. O que se discute é [[%s|quando eles chegaram]].'%GENTE),
 'en':('Indigenous peoples came first, and nobody disputes that.','Indigenous peoples came first, and nobody disputes that. What is debated is [[%s|when they arrived]].'%GENTE),
 'es':('fueron los pueblos indígenas, y eso nadie lo discute.','fueron los pueblos indígenas, y eso nadie lo discute. Lo que se discute es [[%s|cuándo llegaron]].'%GENTE),
 'fr':('sont les peuples autochtones, et personne ne le conteste.','sont les peuples autochtones, et personne ne le conteste. Ce qui se discute, c’est [[%s|quand ils sont arrivés]].'%GENTE)})}
def abre(f):
    with (gzip.open(R+'/'+f,'rt',encoding='utf8') if f.endswith('.gz') else open(R+'/'+f,encoding='utf8')) as g: return json.load(g)
def corpos(arq,item):
    d=abre(arq); o={}
    for x in (d if isinstance(d,list) else d['itens']):
        if x.get('id')!=item: continue
        l=next(k for k in L if LOC[k]==(x.get('cmsLocaleId') or x.get('loc')))
        c=(x.get('fieldData') or {}).get('corpo') or (x.get('valor') if x.get('campo')=='corpo' else None)
        if c: o[l]=c
    assert set(o)==set(L),(arq,item,set(o)); return o
def fim_par(c,trecho): i=c.index(trecho)+len(trecho); return next((x for x in ('</p>','</div>') if c.startswith(x,i)),None)   # o que fecha o parágrafo logo depois do trecho
def trocas():
    o={}
    for p,(col,item,arq,alvo,fim,frase) in P.items():
        cs=corpos(arq,item)
        for l in L:
            f=fim[l]; c=cs[l]; assert c.count(f)==1,(p,l,c.count(f),f)
            z0=fim_par(c,f); assert z0,(p,l,'o trecho não é o fim do parágrafo')
            a,b=frase[l].split('['); t,z=b.split(']')
            if l=='fr': a,t,z=[x.replace(' :',N+':').replace(' ?',N+'?') for x in (a,t,z)]
            antes=f+z0; depois=f+f' {a}<a href="{PRE[l]}{alvo}" class="dw-link">{t}</a>{z}'+z0
            assert c.count(antes)==1; o[p,l]=(col,item,antes,depois)
    return o
if __name__=='__main__':
    m=(sys.argv[1:] or ['?'])[0]
    if m in ('confere','filas'): T=trocas()
    if m=='confere':
        for n,(_,q) in CASOS.items():
            s=open(f'{R}/ferramentas/tribunal/casos/{n}.py',encoding='utf8').read()
            for l,(a,b) in q.items(): assert s.count(a)==1 or b in s,(n,l,s.count(a))
        h=open(A+'/ligar-cabeca.md',encoding='utf8').read()
        for p,(col,item,arq,*_) in P.items():
            h+=f'\n## {p}\nItem `{item}`, coleção `{col}`. Lido em `{arq}`. A frase entra no fim do parágrafo que termina com o trecho.\n\n| Língua | O parágrafo termina com | Acrescentar |\n|---|---|---|\n'
            for l in L: _,_,a,b=T[p,l]; h+=f'| {l} | {P[p][4][l]} | {b[len(P[p][4][l]):b.rindex("</")].strip()} |\n'
        for n,(onde,q) in CASOS.items():
            h+=f'\n## Caso `{n}` ({onde})\n`casos/{n}.py`\n\n| Língua | Antes | Depois |\n|---|---|---|\n'
            for l in L: h+=f'| {l} | {q[l][0]} | {q[l][1].replace("|",chr(92)+"|")} |\n'
        open(A+'/LIGAR.md','w',encoding='utf8').write(h); print('LIGAR.md escrito;',len(T),'trechos conferidos')
    elif m=='filas':
        for nome,col in (('perfis',EXP),('guias',DES)):
            f={'colecao':col,'itens':[{'id':i,'cmsLocaleId':LOC[l],'slug':p.split('/')[-1],'lingua':l,'fieldData':{},'trocas':[{'antes':a,'depois':b}]} for (p,l),(c,i,a,b) in T.items() if c==col]}
            json.dump(f,open(f'{R}/ferramentas/cms/fila/lig-lote3-{nome}.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print('gravado',nome,len(f['itens']))
        cid=json.load(open(R+'/ferramentas/tribunal/ids.json')); its=[]
        for n,(_,q) in CASOS.items():   # base: a fila que foi ao ar; troca só o trecho
            sl,arq={'vinland':('norse-in-america-where-was-vinland','tribunal-lote1'),'brasil':('who-reached-brazil-first','tribunal-1')}[n]; cs=corpos(f'ferramentas/cms/fila/{arq}.json',cid[sl])
            for l,(a,b) in q.items():
                b=re.sub(r'\[\[(.+?)\|(.+?)\]\]',lambda z:f'<a href="{PRE[l]}{z[1]}" class="dw-link">{z[2]}</a>',b); assert cs[l].count(a)==1,(n,l,cs[l].count(a))
                its.append({'id':cid[sl],'cmsLocaleId':LOC[l],'slug':sl,'lingua':l,'fieldData':{},'trocas':[{'antes':a,'depois':b}]})
        json.dump({'colecao':cid['colecao'],'itens':its},open(f'{R}/ferramentas/cms/fila/lig-lote3-casos.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print('gravado casos',len(its))
    elif m=='casos':
        ids=json.load(open(R+'/ferramentas/tribunal/ids.json')); assert all(ids.get(x.split('/')[-1]) for x in (MAPA,GENTE)),'faltam os ids do lote 3 em ids.json'
        for n,(_,q) in CASOS.items():
            c=f'{R}/ferramentas/tribunal/casos/{n}.py'; s=open(c,encoding='utf8').read()
            for l,(a,b) in q.items():
                if b in s: continue
                assert s.count(a)==1,(n,l); s=s.replace(a,b)
            open(c,'w',encoding='utf8').write(s); print('ligado',n)
    else: print(__doc__)
