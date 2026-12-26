"""Junta o corpo mais novo dos guias nas 4 línguas (mesma regra de ferramentas/releitura-guias/corpos.py) e guarda só as figuras de mapa.
Saída: /tmp/figs.json  {lingua:{slug:{figs:[html],mm:[...],fonte}}}. Só leitura no repo."""
import re,json,html,os,sys
B=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(B,'..','..')
src=open(os.path.join(R,'ferramentas/releitura-guias/corpos.py'),encoding='utf8').read().replace("os.path.abspath(__file__)","'%s/ferramentas/releitura-guias/x'"%os.path.abspath(R))
LOC={'pt':'64deae2f4b5dc28b318084c2','en':'6b084c5316d65d07bf2c66dc','es':'6b084c5316d65d07bf2c66dd','fr':'6b0db0cbbd280a2da6c9d11f'}
out={}
for l,i in LOC.items():
    g={}; exec(compile(src.replace(LOC['pt'],i),'corpos_'+l,'exec'),g)
    c=g['carrega'](); out[l]={}
    json.dump({s:v['html'] for s,v in c.items()},open(f'/tmp/corpo-{l}.json','w'),ensure_ascii=False)
    for s,v in c.items():
        h=v['html']; figs=[m.group(0) for m in re.finditer(r'<figure\b[^>]*>.*?</figure>',h,re.S) if re.search(r'ds-fig-map|dw-fig-map|data-mm',m.group(0)[:20000].split('>')[0]+m.group(0)[:400]+('data-mm' if 'data-mm' in m.group(0) else ''))]
        mm=[]
        for f in figs:
            m=re.search(r"data-mm=(['\"])(.*?)\1",f,re.S)
            try: mm.append(json.loads(html.unescape(m.group(2))) if m else None)
            except ValueError: mm.append(None); print('  data-mm quebrado',l,s,v['fonte'][-1:],m.group(2)[-60:])
        out[l][s]={'figs':figs,'mm':mm,'fonte':v['fonte'][-1:]}
    print(l,len(c),'com figura',sum(bool(x['figs']) for x in out[l].values()),'com data-mm',sum(any(x['mm']) for x in out[l].values()),'faltam',[s for s in g['S'] if s not in c][:10], len(g['S']))
json.dump(out,open('/tmp/figs.json','w'),ensure_ascii=False)
import subprocess
subprocess.run(['node',os.path.join(B,'cfg.js'),os.path.join(R,'v1/mini/mini-mapa-destinos-v86.js')],check=True) # /tmp/cfg.json: a tabela CFG do script
