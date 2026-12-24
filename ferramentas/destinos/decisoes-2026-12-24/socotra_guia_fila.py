#!/usr/bin/env python3
"""Monta ferramentas/cms/fila/socotra-guia-1.json (guia /destinations/socotra) a partir de socotra-guia-base-cms.json (CMS lido em 24/12/2026, só leitura).
Parte 7 de dossies/conferencia-seguranca/SOCOTRA-REPORTAGEM-FINAL-2026-12-24.md. Não grava no Webflow. A fila troca o corpo inteiro: rode de novo com base nova se o guia mudar antes."""
import json,re,os
AQUI=os.path.dirname(os.path.abspath(__file__)); B=json.load(open(AQUI+'/socotra-guia-base-cms.json',encoding='utf8'))
LOC={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
ROTA={'pt':'A Yemenia mantém uma rota de Jidá, na Arábia Saudita, que constava na lista de 22 de dezembro.','en':'Yemenia keeps a route from Jeddah, in Saudi Arabia, which was on the list for 22 December.','es':'Yemenia mantiene una ruta desde Yeda, en Arabia Saudí, que figuraba en la lista del 22 de diciembre.','fr':'Yemenia garde une ligne depuis Djeddah, en Arabie saoudite, qui figurait sur la liste du 22 décembre.'}
# só na lista dos Estados Unidos (caixa e resumo); "conflito no país", no quadro, não é da lista e fica
LISTA={'pt':[('terrorismo, conflito,','terrorismo, distúrbios,')],'es':[('terrorismo, conflicto,','terrorismo, disturbios,')],'fr':[('de terrorisme, de conflit,','de terrorisme, de troubles,'),('terrorisme, conflit,','terrorisme, troubles,')],'en':[]}
def um(h,a,b):
    r=re.compile(''.join('[ \xa0\u202f]' if c==' ' else re.escape(c) for c in a)); n=len(r.findall(h)); assert n==1,(n,a); return r.sub(lambda m:b,h)
itens=[]
for it in B:
    l=LOC[it['cmsLocaleId']]; f=it['fieldData']; h=f['corpo']; res=f['resumo']
    h=um(h,' '+ROTA[l],'')
    h,n=re.subn(r'<p class="dw-small"><a href="https://www\.almashhad\.news/news/513975"[^>]*>[^<]*</a></p>','',h); assert n==1
    if LISTA[l]: h=um(h,*LISTA[l][0]); res=um(res,*LISTA[l][-1])
    m=re.search(r'<div class="ds-note">.*?</div>',h,re.S); assert h.count('<div class="ds-note">')==1; nota=m[0]; h=h[:m.start()]+h[m.end():]
    m=re.search(r'<div class="dw-kicker">.*?</div>',h); h=h[:m.end()]+nota+h[m.end():]
    h=um(h,'"dateModified":"2026-12-23"','"dateModified":"2026-12-24"')
    d={'corpo':h,'atualizado-em':'2026-12-24T18:00:00.000Z'}
    if res!=f['resumo']: d['resumo']=res
    itens.append({'id':it['id'],'cmsLocaleId':it['cmsLocaleId'],'fieldData':d})
json.dump({'colecao':'6b0837c81c01a8c7356ac72e','itens':itens},open(AQUI+'/../../cms/fila/socotra-guia-1.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(itens),[len(i['fieldData']['corpo']) for i in itens])
