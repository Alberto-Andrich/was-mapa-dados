from cenas import *
import multiprocessing as mp
def g(i): c=CENAS[i]; grava(*c); return c[0]
if __name__=='__main__':
    with mp.get_context('fork').Pool(2) as p: print(p.map(g,range(len(CENAS)),chunksize=1))
    open('l.txt','w').write(''.join(f"file '{c[0]}.mp4'\n" for c in CENAS))
