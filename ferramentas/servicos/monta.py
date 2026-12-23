# junta comum.js + CSS próprio + o fonte de cada serviço. uso: python3 monta.py plano 1.0.0
import sys,os
A=os.path.dirname(os.path.abspath(__file__)); n,v=sys.argv[1:3]
c=open(A+'/comum.js').read(); css=open(f'{A}/{n}/css.txt').read().strip(); c=c.replace('/*CSS*/',css); s=open(f'{A}/{n}/{n}.src.js').read(); assert '/*COMUM*/' in s
o=f'{A}/../../v1/{n}/{n}-{v}.js'; open(o,'w').write(s.replace('/*COMUM*/',c)); print(o,os.path.getsize(o)); sys.exit(os.system(f'node --check {o}'))
