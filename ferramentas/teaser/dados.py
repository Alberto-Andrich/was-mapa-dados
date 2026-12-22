# Baixa do nosso Worker os exploradores publicados nas 4 línguas (nome, crédito, foto) e gera as fotos leves que faltam ao teaser.
import urllib.request, os, sys, subprocess
os.makedirs('ferramentas/teaser/dados',exist_ok=True)
for l in 'pt en es fr'.split():
    u='https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/exploradores-home-1.json?c=400&l='+l
    b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'WAS-teaser/1.0'}),timeout=90).read()
    open('ferramentas/teaser/dados/ex-%s.json'%l,'wb').write(b); print(l,len(b))
subprocess.run([sys.executable,'ferramentas/fotos-leves/webflow.py','ferramentas/teaser/fotos.txt','v1/teaser/img'])
