import json,sys
slug,lang,fid,url=sys.argv[1:5]
fd=json.load(open(f'{slug}-{lang}.json'))
alt=fd.pop('_alt')
fd['corpo']=fd['corpo'].replace('{{IMG_HERO}}',url)
fd['foto-principal']={'fileId':fid,'url':url,'alt':alt}
json.dump(fd,open(f'{slug}-{lang}-final.json','w'),ensure_ascii=False)
if lang=='pt': out={'corpo':fd['corpo']}
else: out=fd
print(json.dumps(out,ensure_ascii=False))
