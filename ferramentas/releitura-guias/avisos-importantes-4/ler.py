import json,re,sys,html
b=json.load(open('base.json'))
for g in sys.argv[2:]:
  c=b[g]['linguas'][sys.argv[1]]['corpo']; print('\n=====',g)
  for m in re.finditer(r'<h2[^>]*>([^<]*)</h2>(.*?)</section>',c,re.S):
    if re.search('egur|afety|écur|ontes|ources|uentes',m[1]):
      s=m[2]; s=re.sub(r'<a [^>]*href="([^"]+)"[^>]*>',r'[\1] ',s); s=re.sub(r'<(?!/)(h3|p|li)[^>]*>',r'\n<\1> ',s); print('##',m[1],html.unescape(re.sub(r'</[^>]+>|<(?!h3|p>|li)[^>]+>','',s)))
