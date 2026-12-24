"""lista os prazos ambíguos (regex de segunda-leitura-c2/prazos.py) na base atual, por elemento, nas 4 línguas"""
import json,gzip,re,sys,importlib.util,types
from segs import segs
B=json.load(gzip.open('base-cms.json.gz','rt'));LG=['pt','en','es','fr']
src=open('../segunda-leitura-c2/prazos.py').read(); ns={'re':re}; exec(src[src.index('N=r'):src.index('O=collections')],ns); RX=ns['RX']
if __name__=='__main__':
    for s in sys.argv[1:] or sorted({k.split('|')[0] for k in B}):
        S={l:segs(B[s+'|'+l]['fieldData']['corpo']) for l in LG}
        print('=====',s,[len(S[l]) for l in LG])
        for i in range(len(S['pt'])):
            if any(re.search(RX[l],S[l][i][2].replace('\xa0',' '),re.I) for l in LG):
                print('--',i)
                for l in LG:
                    for f in re.split(r'(?<=[.!?]) ',S[l][i][2].replace('\xa0',' ')):
                        if re.search(RX[l],f,re.I): print('  ',l,'|',f)
