import json,re,sys,html
src,slug=sys.argv[1],sys.argv[2]
raw=json.load(open(src))
t=raw[0]['text'] if isinstance(raw,list) else raw
d=json.loads(t) if isinstance(t,str) else t
items=d['result']['items']
LOC={'6b0db0cbbd280a2da6c9d11f':'?'}
for it in items:
    c=it['fieldData']['corpo'];loc=it['cmsLocaleId']
    i=c.find("data-mm='")+9
    m=re.compile(r"\}'(?=[\s>])").search(c,i)
    seg=c[i:m.start()+1]
    novo=seg.replace("'","’")
    json.loads(html.unescape(novo))
    c2=c[:i]+novo+c[m.start()+1:]
    # validação dica 128
    mm=re.search(r"data-mm='([^']*)'",c2);json.loads(html.unescape(mm.group(1)))
    n=seg.count("'")
    out={'id':it['id'],'cmsLocaleId':loc,'name':it['fieldData']['name'],'corpo':c2}
    json.dump(out,open(f'{slug}-{loc}.json','w'),ensure_ascii=False)
    print(loc,it['fieldData']['name'],'trocas:',n,'len',len(c),len(c2), 'kicker:',re.search(r'dw-kicker">([^<]{0,40})',c).group(1))
