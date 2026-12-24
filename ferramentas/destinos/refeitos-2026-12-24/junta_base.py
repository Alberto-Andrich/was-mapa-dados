"""python3 -B junta_base.py <respostas do CMS...> : monta base-cms.json.gz (só leitura, 24/12/2026)"""
import json,gzip,sys,re
LOC={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
O={}
def anda(x):
    if isinstance(x,dict):
        if 'fieldData' in x and 'cmsLocaleId' in x: O[(x['id'],x['cmsLocaleId'])]=x; return
        for v in x.values(): anda(v)
    elif isinstance(x,list):
        for v in x: anda(v)
    elif isinstance(x,str) and x.startswith(('{','[')) and 'fieldData' in x:
        anda(json.loads(x))
for p in sys.argv[1:]:
    t=open(p,encoding='utf8').read(); i=min(k for k in(t.find('{'),t.find('[{')) if k>=0); anda(json.JSONDecoder().raw_decode(t[i:])[0])
S={i:x['fieldData']['slug'] for (i,l),x in O.items() if LOC[l]=='pt'}
R={S[i]+'|'+LOC[l]:{'id':i,'cmsLocaleId':l,'lastUpdated':x.get('lastUpdated'),'isDraft':x.get('isDraft'),'fieldData':x['fieldData']} for (i,l),x in O.items()}
json.dump(R,gzip.open('base-cms.json.gz','wt',encoding='utf8'),ensure_ascii=False)
for s in sorted(set(S.values())): print(s,[len(R[s+'|'+l]['fieldData']['corpo']) for l in LOC.values()],R[s+'|pt']['lastUpdated'],R[s+'|pt']['fieldData'].get('atualizado-em'))
