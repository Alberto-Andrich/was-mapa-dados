"""Conta 1, 29/12: aplica TROCAS-29-12.json sobre a leitura fresca do CMS e escreve as filas seguranca-29-*.json."""
import json,gzip,glob,sys,re
R='/home/claude/was-mapa-dados/';sys.path[:0]=[R+'ferramentas/seguranca-2026-12-27',R+'ferramentas/releitura-guias/avisos-2026-12-26']
from monta import par,espacos
LOC={'pt':'64deae2f4b5dc28b318084c2','en':'6b084c5316d65d07bf2c66dc','es':'6b084c5316d65d07bf2c66dd','fr':'6b0db0cbbd280a2da6c9d11f'}
ID={'old-havana':'6b1ed4ab36ec8d43939410e4','hunza-valley':'6b2c4dafb44bdc67fadbe923','travel-safely-in-tense-times':'6b0981a5bae6e2a2114dd9a1'}
ID['kilauea']={v:k for k,v in json.load(open(R+'ferramentas/guias/ids.json')).items()}['kilauea']
CA={'pt':('e o Canadá, segundo a imprensa, também, e pede a quem está lá que fique abrigado onde está','e o Canadá pede a quem está lá que fique abrigado onde está'),
'en':('and Canada, according to press reports, says the same and tells people already there to shelter in place','and Canada tells people already there to shelter in place'),
'es':('y Canadá, según la prensa, pide lo mismo y dice a quienes ya están allí que permanezcan a resguardo','y Canadá pide a quienes ya están allí que permanezcan a resguardo'),
'fr':('et le Canada, selon la presse, fait de même et demande à ceux qui sont déjà sur place de rester à l’abri','et le Canada demande à ceux qui sont déjà sur place de rester à l’abri')}
T=json.load(open(R+'ferramentas/conta2-c/passada-final/TROCAS-29-12.json'));T=T if isinstance(T,list) else T['trocas'];n=0
for t in T:
    for l in LOC:
        if t['slug']=='old-havana' and CA[l][0] in t['depois'][l]: t['depois'][l]=t['depois'][l].replace(*CA[l]);n+=1
assert n==4,n
ruim=0
for nome in ('guias','radar'):
    g=sorted(glob.glob(R+f'backup-webflow/cms-gravar/seguranca-29-{nome}-ler-*'))[-1];V={(x['id'],x['cmsLocaleId']):x['fieldData'] for x in json.load(gzip.open(g,'rt'))};its=[]
    for s,i in ID.items():
        for l,c in LOC.items():
            if (i,c) not in V: continue
            fd=dict(V[i,c]);novo={}
            for t in [t for t in T if t['slug']==s]:
                a,d=t['antes'][l],t['depois'][l];achou=[]
                for k in ('corpo','resumo','descricao-seo'):
                    v=novo.get(k,fd.get(k)) or ''
                    if k=='corpo':
                        a2,d2=espacos(v,l,a,d)
                        try: a2,d2=par(v,a2,d2)
                        except (AssertionError,ValueError): continue
                    else:
                        a2,d2=a,d
                        if v.count(a2)!=1: a2,d2=espacos(v,l,a,d)
                        if v.count(a2)!=1: continue
                    novo[k]=v.replace(a2,d2);achou.append(k)
                if not achou: ruim+=1;print('NÃO ACHEI',s,l,t.get('campo'),'|',a[:90])
                elif l=='pt': print(s,t.get('campo'),achou)
            novo['atualizado-em']='2026-12-29T17:30:00.000Z'
            if len(novo.get('descricao-seo',''))>400: print('descrição longa',l,len(novo['descricao-seo']))
            its.append({'id':i,'cmsLocaleId':c,'fieldData':novo})
    col=json.load(open(R+f'ferramentas/cms/fila/seguranca-29-{nome}-ler.json'))['colecao']
    json.dump({'colecao':col,'itens':its},open(R+f'ferramentas/cms/fila/seguranca-29-{nome}.json','w'),ensure_ascii=False,indent=1);print(nome,len(its))
print('RUIM',ruim)
