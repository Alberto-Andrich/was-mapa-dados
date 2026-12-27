"""Gera LISTA.md a partir de dados/p1.py a p9.py. Uso: python3 -B montar_lista.py"""
import os,sys
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R+'/dados')
import p1
for i in range(2,10): __import__(f'p{i}')
D={x['k']:x for x in p1.A}
O='''was-cambridge-bay sacagawea-cameahwait crowther-mae goss-dinelli guillaumet-garcia gagarin-takhtarova ibn-battuta-bushri fram-terra-nova flinders-baudin tupaia-maori laperouse-first-fleet rondon-nambikwara apollo-soyuz mackenzie-vancouver gondokoro jemmy-button panara rae-inuk sauma-eduardo tasman-mohua saint-ex-beduino younghusband-grombchevsky bezeguiche guanaja lincoln-hall-mazur
was-mike-oshea klink-delignieres was-belov-oleg was-port-lockroy david-neel-dalai-lama newby-thesiger kingsley-slessor hall-taqulittuq bly-verne was-nepal
was-brotto'''.split()
assert sorted(O)==sorted(D),set(O)^set(D)
f=lambda k:D[k]['f'][0]
assert ''.join(map(f,O))==''.join(sorted(map(f,O)))
h=open(R+'/dados/cabeca.md').read().rstrip()+'\n'
NOME={'A':'Força A: podem ser escritos primeiro','B':'Força B: bons, falta uma peça ou a cena já está na casa','C':'Força C: ainda não é um encontro'}
g=None
for n,k in enumerate(O,1):
    x=D[k]
    if f(k)!=g: g=f(k); h+=f'\n## {NOME[g]}\n'
    h+=f"\n### {n}. {x['t']}{' · WAS' if x.get('was') else ''}\n"
    h+=f"- **Quem:** {x['q']}\n- **Onde e quando:** {x['o']}; {x['d']}\n- **Tipo e meio:** {x['tp']}; {x['m']}\n- **Por que é bom:** {x['pq']}\n- **A cena:** {x['c']}\n- **Força:** {x['f']}\n- **A dúvida:** {x['du']}\n"
    if x.get('mem'): h+=f"- **Achar no original antes de publicar:** {x['mem']}.\n"
    h+='- **Fontes:** '+' · '.join(f'<{u}>' for u in x['ft'])+'\n'
    h+=f"- **Liga com:** {x['li']}\n- **Foto livre:** {x['fo']}\n"
    if x.get('rep'): h+=f"- **Já está no site?** {x['rep']}\n"
h+='\n'+open(R+'/dados/pe.md').read()
open(R+'/LISTA.md','w').write(h); print(len(O),len(h))
