# Extrai as frases entre aspas de cada história, alinhadas por parágrafo nas 4 línguas.
import glob,os,re,json,importlib.util
R='/home/claude/was-mapa-dados/ferramentas/'
fs={}
for d in ('conta2-c/encontros/textos/historias','series/encontros/aprovados/historias'):
    for f in glob.glob(R+d+'/*.py'):
        if '__init__' not in f: fs[os.path.basename(f)[:-3]]=f
Q=re.compile(r'“([^”]+)”|«\s*([^»]+?)\s*»|"([^"<>]+)"')
def qs(t):
    t=re.sub(r'<[^>]+>','',t)
    return [next(x for x in m.groups() if x) for m in Q.finditer(t)]
out={}
for n,f in sorted(fs.items()):
    s=importlib.util.spec_from_file_location(n,f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);D=m.D
    r=[]
    for campo in ('nome','resumo','seo_d','lead'):
        if campo in D:
            q={l:qs(D[campo].get(l,'')) for l in ('pt','en','es','fr')}
            if any(q.values()): r.append((campo,q,re.sub(r'<[^>]+>','',D[campo]['pt'])))
    c=D['corpo']
    for i in range(max(len(c[l]) for l in c)):
        q={l:qs(c[l][i][1]) if i<len(c[l]) else [] for l in ('pt','en','es','fr')}
        if any(q.values()): r.append((f'corpo[{i}]',q,re.sub(r'<[^>]+>','',c['pt'][i][1])))
    rest={k:v for k,v in D.items() if k not in('nome','resumo','seo_d','lead','corpo','seo_t','quem_a','quem_b','onde','quando','slug','was','tipo','escrito')}
    out[n]={'arq':f.replace(R,''),'q':r,'rest':rest}
json.dump(out,open('extraido.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    for n,o in out.items():
        print('=====',n,o['arq'].split('/')[0],'chaves:',list(o['rest']))
        for c,q,ctx in o['q']:
            print('--',c)
            for l in q: print('  ',l,q[l])
