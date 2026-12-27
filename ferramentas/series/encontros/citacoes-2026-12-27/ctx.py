import json,sys
o=json.load(open('extraido.json'))
for n in sys.argv[1:]:
    x=o[n];print('\n#####',n)
    for c,q,ctx in x['q']: print('*',c,ctx[:700])
    r=x['rest']
    print('NOTAS:',json.dumps(r.get('notas'),ensure_ascii=False)[:3500])
    print('FONTES:',json.dumps(r.get('fontes'),ensure_ascii=False)[:2500])
    s=json.dumps([r.get('imagens'),r.get('foto')],ensure_ascii=False)
    import re
    print('ASPAS EM IMAGENS:',re.findall(r'.{60}“[^”]+”.{10}',s)[:6])
