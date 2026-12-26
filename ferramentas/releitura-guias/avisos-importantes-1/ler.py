"""Mostra a Segurança e as linhas que casam com os termos. Uso: ler.py guia lingua [regex]"""
import sys,re,html,os
P=os.path.dirname(os.path.abspath(__file__))+'/base/'
g,l=sys.argv[1:3]; rx=sys.argv[3] if len(sys.argv)>3 else None
b=open(P+f'{g}.{l}.html').read()
t=re.sub(r'<h2[^>]*>',r'\n## ',b); t=re.sub(r'<(/p|/li|/h\d|/div|br)[^>]*>','\n',t); t=html.unescape(re.sub(r'<[^>]+>','',t)); t=re.sub(r'\n\s*\n+','\n',t)
s=re.split(r'\n(?=## )',t)
for x in s:
  h=x.split('\n')[0]
  if re.search(r'egurança|afety|egur|écurit',h): print(x)
if rx:
  print('--- achados')
  for x in s:
    for y in x.split('\n'):
      if re.search(rx,y,re.I): print('['+x.split('\n')[0][:30]+']',y[:500])
