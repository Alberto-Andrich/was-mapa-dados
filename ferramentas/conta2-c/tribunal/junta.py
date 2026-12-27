"""Junta leituras/*.md em SEGUNDA-LEITURA.md. Uso: python3 -B ferramentas/conta2-c/tribunal/junta.py"""
import os,re,sys
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R)
from monta import CASOS
q=['| Caso | Veredito |','|---|---|']; c=[]
for n in CASOS:
    p=f'{R}/leituras/{n}.md'
    if os.path.exists(p):
        t=open(p).read().strip(); q.append(f"| {n} | {re.search(r'^## .*?: *(.+)$',t,re.M).group(1)} |"); c+=[t,'']
open(R+'/SEGUNDA-LEITURA.md','w').write('\n'.join(['# Segunda leitura dos casos da Conta 2 C','Quem conferiu não escreveu. Gerado por junta.py a partir de leituras/*.md.','']+q+['']+c)); print('\n'.join(q))
