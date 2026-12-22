# 21/12 (chat 71). uso: python3 fecha.py <eNN> <nome-da-fila> <item> [atlas-versao]
# Faz de uma vez: mk.py rest, fila.py, alerta (destinos-paises.json), FOTOW no destinos-atlas novo (ainda não servido) e a nota no LEIA. Não faz commit.
# Criação do item: 1 chamada do MCP create_collection_items com items:[{allCmsLocales:true,isDraft:false,fieldData:{name,slug}}] cria as 4 línguas com o mesmo id; o CMS gravar escreve o resto.
import sys,os,subprocess,importlib,re,json,html
n,nome,item=sys.argv[1:4]; v=sys.argv[4] if len(sys.argv)>4 else '1.0.8'
g=os.path.dirname(os.path.abspath(__file__)); os.chdir(g); sys.path.insert(0,g)
R=os.path.abspath(g+'/../../..'); D=importlib.import_module(n).D
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/%s-1600.webp'%D['key']
for f in (D['key']+'-1600.webp',D['key']+'-800.webp'): assert os.path.exists(f'{R}/v1/leves-h/{f}'),f
L=['pt','en','es','fr']
for k in D['pt']:
  for l in L:
    assert k in D[l],(l,k)
    if isinstance(D['pt'][k],list): assert len(D['pt'][k])==len(D[l][k]),(l,k)
ex=json.load(open(f'{R}/v1/alerta/destinos-paises.json'))['d']
for l in L:
  for x in D[l].get('alts',[])+D[l].get('world',[]):
    if x[0]: assert x[0].split('/')[-1] in ex,('link',x[0])
  assert len(D[l]['seo_t'])<=110 and 110<=len(D[l]['seo_d'])<=260,(l,len(D[l]['seo_t']),len(D[l]['seo_d']))
subprocess.run(['python3','mk.py',n,'rest',item,'X',W],check=True); subprocess.run(['python3','fila.py',n,nome],check=True)
p=f'{R}/v1/alerta/destinos-paises.json'; s=open(p,encoding='utf8').read(); d=json.loads(s)['d']
if D['slug'] not in d:
  ult=list(d)[-1]; m=re.search(re.escape(json.dumps(ult))+r'\s*:\s*\[[^\]]*\]',s); s=s[:m.end()]+', '+json.dumps(D['slug'])+': ["'+D['cc'].lower()+'"]'+s[m.end():]
  assert json.loads(s)['d'][D['slug']]; open(p,'w',encoding='utf8').write(s)
a=f'{R}/v1/home/destinos-atlas-{v}.js'
if not os.path.exists(a):
  x,y,z=v.split('.'); s=open(f'{R}/v1/home/destinos-atlas-{x}.{y}.{int(z)-1}.js',encoding='utf8').read(); open(a,'w',encoding='utf8').write(s)
s=open(a,encoding='utf8').read()
if "'"+D['slug']+"':[" not in s:
  alt=D['pt']['alt'].replace("'","’"); s=s.replace('var FOTOW={',"var FOTOW={'%s':['%s','%s'],"%(D['slug'],W,alt),1); open(a,'w',encoding='utf8').write(s)
subprocess.run(['node','--check',a],check=True)
open(g+'/../LEIA.md','a',encoding='utf8').write(f"\n## {n} · {D['pt']['name'].split(' — ')[0]} ({D['cc']}), {D['data']}\n- Item `{item}`, slug `{D['slug']}`, fila `{n}-{nome}.json`, alerta `{D['cc'].lower()}`, atlas {v}. Foto `{D['photo_file']}`, {D['photo_author']}, {D['photo_lic']}; chave `{D['key']}`.\n")
print('ok',D['slug'],[len(json.load(open(f'../{D["slug"]}-{l}.json'))['corpo']) for l in L])
