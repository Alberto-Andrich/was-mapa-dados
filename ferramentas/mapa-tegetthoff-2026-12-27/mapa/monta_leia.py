import json,os
A=os.path.dirname(os.path.abspath(__file__));S=json.load(open(A+'/somas.json'));L=open(A+'/leia-modelo.txt',encoding='utf8').read()
for k,v in S.items(): L=L.replace('{'+k+'}','`'+v+'`')
assert '{' not in L; open(A+'/LEIA.md','w',encoding='utf8').write(L)
