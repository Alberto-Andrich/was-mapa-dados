import json,sys
D='/home/claude/was-mapa-dados/ferramentas/desenhos-300/lote4/';sys.path.insert(0,D+'textos');sys.dont_write_bytecode=True
from confirma import C,SEM
o=json.load(open(D+'obras.json'));L=["# Fontes do lote 4","","A = página aberta em 28/12/2026. B = trecho da página devolvido pela busca, sem abrir a página inteira. Tamanho 0 seria desconhecido: aqui todos foram lidos numa cópia da ficha do Commons.",""]
assert {x['id'] for x in o}==set(C),{x['id'] for x in o}^set(C)
for x in o:
    assert len(C[x['id']])==len(x['fontes']),x['id']
    L+=[f"## {x['id']}",f"- Arquivo: {x['arquivo']} ({x['licenca']}, {x['w']} x {x['h']})"]+[f"- {u} | {c}" for u,c in zip(x['fontes'],C[x['id']])]
    if SEM.get(x['id']): L.append("- Sem fonte aberta: "+SEM[x['id']])
    L.append("")
open(D+'FONTES.md','w').write('\n'.join(L))
