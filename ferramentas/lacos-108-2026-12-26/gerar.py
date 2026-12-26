"""Gera lacos-1.0.8, ajustes-1.0.55 e tema-1.1.42. Nao mexe em arquivo antigo.
python3 -B gerar.py            o que foi pedido hoje
python3 -B gerar.py lote-c X   so depois de gravar o lote C no CMS: gera lacos-X a partir da 1.0.8 com as trocas C"""
import os,sys,json,hashlib,base64
A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A);from trocas import T,C
R=A+'/../../v1/'
le=lambda f:open(R+f,encoding='utf-8',newline='').read()
def um(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]);return s.replace(a,b)
def grava(f,s):
    open(R+f,'w',encoding='utf-8',newline='').write(s);print(f,'sha384-'+base64.b64encode(hashlib.sha384(s.encode()).digest()).decode())
def lacos(base,trocas,topo,sai):
    s=le(base);i=s.index('var CFG=')+8;cfg,n=json.JSONDecoder().raw_decode(s[i:]);assert json.dumps(cfg,ensure_ascii=False)==s[i:i+n]
    for p,q,t in trocas:
        l=[x for x in cfg[p]['lacos'] if x['s']==q];assert len(l)==1 and set(t)=={'pt','en','es','fr'}
        for g,(a,b) in t.items():l[0]['t'][g]=um(l[0]['t'][g],a,b)
    grava(sai,topo+s[:i]+json.dumps(cfg,ensure_ascii=False)+s[i+n:])
if sys.argv[1:2]==['lote-c']:
    v=sys.argv[2];f='lacos/lacos-%s.js'%v;assert not os.path.exists(R+f),'ja existe'
    lacos('lacos/lacos-1.0.8.js',C,'/* WAS Laços de aventura %s = 1.0.8 + 12 textos do lote C (Celso, Coronel Leite, Cristian). Desfazer: 1.0.8. Base: */\n'%v,f);sys.exit()
lacos('lacos/lacos-1.0.7.js',T,'/* WAS Laços de aventura 1.0.8 (26/12/2026) = 1.0.7 + 24 textos (6 laços, 4 línguas) de acordo com os perfis revisados hoje: Marcos Palhares (2), Silvio Martins, Alvanir, Alberto Andrich, Alexandre Socci. Código igual. Guia: ferramentas/lacos-108-2026-12-26/LEIA.md. Desfazer: ajustes-1.0.54.js (chama a 1.0.7). Base: */\n','lacos/lacos-1.0.8.js')
s=um(le('ajustes/ajustes-1.0.54.js'),"/v1/lacos/lacos-1.0.7.js'","/v1/lacos/lacos-1.0.8.js'")
grava('ajustes/ajustes-1.0.55.js','/* WAS ajustes 1.0.55 (26/12/2026) = 1.0.54 + (a) carrega lacos-1.0.8.js; (b) perfis de aventureiro: subtitulo centrado com o nome. Guia: ferramentas/lacos-108-2026-12-26/LEIA.md. Desfazer: 1.0.54. Base: */\n'+s.rstrip('\n')+'\n\n'+open(A+'/ajustes-155-subtitulo.js',encoding='utf-8').read())
s=um(le('tema/tema-1.1.41.js'),"'ajustes/ajustes-1.0.54.js'","'ajustes/ajustes-1.0.55.js'")
grava('tema/tema-1.1.42.js','/* tema-1.1.42 (26/12/2026): = 1.1.41 + ajustes-1.0.55 (no lugar do 1.0.54). Só isso. Desfazer: tema-1.1.41.js. */\n'+s)
