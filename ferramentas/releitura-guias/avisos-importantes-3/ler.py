"""Mostra a seguranca, as fontes e os trechos de risco de cada guia. Uso: python3 ler.py slug [lingua]"""
import json,re,sys,html
from base import seg
b=json.load(open('base.json')); g=sys.argv[1]; l=sys.argv[2] if len(sys.argv)>2 else 'pt'; c=b[g]['linguas'][l]['corpo']
t=lambda s:html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',re.sub(r'</(li|p|h2|h3|td)>','\n',s)).replace(' \n','\n')) if 0 else re.sub('<[^>]+>','',re.sub(r'</(li|p|h2|h3|td|div)>','\n',s)))
s=seg(c); print('=====',g,l,'CARTOES' if 'dw-cards' in s else 'LISTA'); print(re.sub(r'\n+','\n',t(s)))
f=[m for m in re.finditer(r'<h2[^>]*>[^<]*</h2>',c)][-1].start(); print('--- fontes'); print('\n'.join(re.findall(r'<p class="dw-p">.*?</p>',c[f:])[:1])); print('\n'.join(re.findall(r'href="([^"]+)"',c[f:])))
