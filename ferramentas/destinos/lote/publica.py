"""Fecha um lote de destinos da conta 2: põe a foto, roda fecha.py e gera as filas.
Uso: python3 -B ferramentas/destinos/lote/publica.py ids.json 263 264 ...  (LEIA.md ao lado)"""
import json,re,glob,os,subprocess,sys
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..'); G=R+'/backup-webflow/destinos-europa-2026-12-20/gerador'
ids=json.load(open(sys.argv[1]))  # {slug: id do item no CMS}
sys.path.insert(0,R+'/ferramentas/destinos/conta2'); sys.dont_write_bytecode=True
import importlib
fs=[os.path.basename(f)[:-9] for f in subprocess.run("ls v1/leves-h | grep -- '-800.webp'",shell=True,capture_output=True,text=True,cwd=R).stdout.split()]
ORD=[int(x) for x in sys.argv[2:]]
for n in ORD:
    D=importlib.import_module(f'e{n}').D; stem=re.sub(r'\.[A-Za-z]+$','',D['photo_file']); k=re.sub(r'[^A-Za-z0-9_-]','_',stem)[:60]
    c=[f for f in fs if re.sub(r"-[0-9a-f]{6,8}$","",f)==k]; assert len(set(c))==1,(n,k,c)
    s=open(f'{R}/ferramentas/destinos/conta2/e{n}.py').read(); m=re.search(r"['\"]?key['\"]?\s*[=:]\s*(['\"])PENDENTE\1",s); assert m,(n,'key')
    open(f'{G}/e{n}.py','w').write(s[:m.start()]+m.group(0).replace('PENDENTE',c[0])+s[m.end():])
    r=subprocess.run(['python3','-B','fecha.py',f'e{n}',D['slug'],ids[D['slug']]],cwd=G,capture_output=True,text=True); print(n,(r.stdout.strip().split('\n')[-1] if r.returncode==0 else r.stderr[-300:]))
