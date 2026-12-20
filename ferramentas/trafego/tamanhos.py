"""Tráfego do Webflow (20/12/2026): mede o tamanho (bytes) de cada asset do site no CDN do Webflow.
Entrada: assets.tsv (id, tipo, criado, nome, url) gerado pela API (list_assets).
Saída: tamanhos.tsv (id, bytes, status, tipo, criado, nome, url), do maior para o menor.
Roda no GitHub Actions (o CDN não é alcançável do ambiente do Claude)."""
import sys, urllib.request, concurrent.futures as cf
L=[l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if l.strip()]
def tam(r):
    u=r[4]; err=''
    for m in ('HEAD','GET'):
        try:
            h={'User-Agent':'WAS-trafego/1.0'}
            if m=='GET': h['Range']='bytes=0-0'
            with urllib.request.urlopen(urllib.request.Request(u,method=m,headers=h),timeout=30) as s:
                n=s.headers.get('Content-Length')
                if m=='GET':
                    cr=s.headers.get('Content-Range','');n=cr.rsplit('/',1)[-1] if '/' in cr else n
                if n and n.isdigit() and int(n)>1: return [r[0],n,str(s.status)]+r[1:]
        except Exception as e: err=str(e)[:60]
    return [r[0],'0','erro:'+err]+r[1:]
with cf.ThreadPoolExecutor(24) as ex: R=list(ex.map(tam,L))
R.sort(key=lambda r:-int(r[1]))
open(sys.argv[2],'w').write(''.join('\t'.join(r)+'\n' for r in R))
print('total',sum(int(r[1]) for r in R)/1e6,'MB; erros',sum(1 for r in R if r[2].startswith('erro')))
