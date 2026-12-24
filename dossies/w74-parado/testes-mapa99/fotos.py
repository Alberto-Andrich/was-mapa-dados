import sys,json,os; os.chdir('/home/claude/was-mapa-dados'); sys.dont_write_bytecode=True; sys.path.insert(0,'ferramentas/mapa')
import gerar_guias as G
its=json.load(open('/home/claude/w74/mapa94/cms-local.json')); por={l:{i['fieldData']['slug']:i['fieldData'] for i in its[l]} for l in G.LG}; log=[]
sl=[g['s'] for g in G.J('v1/mapa-aventura/guias/guias-1-pt.json')['g']]; print(G.grava_fotos(por,sl,log)); print(log[:5]); print([s for s in sl if s not in por['pt']][:20])
