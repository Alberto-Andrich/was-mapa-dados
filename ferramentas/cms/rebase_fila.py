"""Refaz os sha de uma fila sobre a cópia do teste, só se cada 'antes' aparece no texto atual tantas vezes quanto a fila espera.
Uso: python3 -B rebase_fila.py <fila.json> <copia.json.gz> <saida.json>"""
import sys,json,gzip,hashlib
f,c,s=sys.argv[1:4]
q=json.load(open(f)); cur={}
def walk(o):
    if isinstance(o,dict):
        if 'id' in o and 'fieldData' in o: cur[(o['id'],o.get('cmsLocaleId'))]=o['fieldData']
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(json.load(gzip.open(c)))
h=lambda v: hashlib.sha256(json.dumps(({k:v.get(k) for k in ('fileId','alt')} if isinstance(v,dict) else v) or None,ensure_ascii=False,sort_keys=True).encode()).hexdigest(); ruim=0; mudou=[]  # h: igual a confere_trava.py
for i in q['itens']:
    a=cur[(i['id'],i['cmsLocaleId'])]
    for k,v in i['antes_sha256'].items():
        n=h(a.get(k))
        if n!=v: i['antes_sha256'][k]=n; mudou.append((i['slug'],i['lingua'],k))
    for t in i.get('trocas',[]):
        campo=t.get('campo','corpo'); n=a[campo].count(t['antes'])
        if n!=t.get('vezes',1): ruim+=1; print('NAO BATE',i['slug'],i['lingua'],campo,n,t['antes'][:80])
        if t['depois']!=t['antes'] and t['depois'] in a[campo] and t['antes'] not in t['depois']: print('ja aplicado?',i['slug'],i['lingua'])
print('mudou',mudou); 
if ruim: sys.exit('PAROU')
json.dump(q,open(s,'w'),ensure_ascii=False,indent=1); print('ok',s)
