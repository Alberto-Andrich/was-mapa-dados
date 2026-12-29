"""29/12/2026: capa de Porto Jofre com a foto do Alberto e o ícone escolhido por ele em cada guia (CSS no corpo, porque nada novo vai ao CDN do Webflow). Rodar DEPOIS de gerar.py ids. Muda a fila e o atlas."""
import json,re,glob
R='/home/claude/was-mapa-dados/';W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'
L={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
IC={'6b3328a9db41d21c5e0a985b':'pegada-onca-1','6b3328a9db41d21c5e0a9860':'chimpanze-1','6b3328a9db41d21c5e0a9865':'indri-1'}
V='Jaguar__Panthera_onca_palustris__male_Three_Brothers_River_5-97e3ecaf';N='onca-porto-jofre-alberto-andrich'
ALT={'pt':'Onça-pintada deitada na barranca, olhando para a câmera, entre raízes e cipós','en':'Jaguar lying on a riverbank, looking at the camera, among roots and vines','es':'Jaguar echado en la barranca, mirando a la cámara, entre raíces y lianas','fr':'Jaguar couché sur la berge, le regard vers l’objectif, entre racines et lianes'}
CAP={'pt':'Onça-pintada na região de Porto Jofre, em novembro de 2020. Foto: Alberto Andrich / WAS.','en':'Jaguar in the Porto Jofre area, November 2020. Photo: Alberto Andrich / WAS.','es':'Jaguar en la región de Porto Jofre, en noviembre de 2020. Foto: Alberto Andrich / WAS.','fr':'Jaguar dans la région de Porto Jofre, en novembre 2020. Photo\u00a0: Alberto Andrich / WAS.'}
p=R+'ferramentas/cms/fila/destinos-fauna-2026-12-29-1.json';d=json.load(open(p));alt0={}
for it in d['itens']:
    l=L[it['cmsLocaleId']];f=it['fieldData'];c=f['corpo']
    ini='<div data-rt-embed-type="true">';assert c.startswith(ini)
    st='<style>.pg-avex-section img.ds-head-icon{content:url("%sicones-cabecalho/%s.svg")}</style>'%(W,IC[it['id']])
    if st not in c: c=ini+st+c[len(ini):]
    if it['id']=='6b3328a9db41d21c5e0a985b' and V in c:
        m=re.search(r'<figure class="ds-hero"><img [^>]*alt="([^"]*)"[^>]*><figcaption class="dw-cap">.*?</figcaption></figure>',c);b=m.group(0);alt0[l]=m.group(1)
        n=b.replace(m.group(1),ALT[l]).replace('object-position:15% 70%','object-position:42% 32%');n=re.sub(r'(<figcaption class="dw-cap">).*?(</figcaption>)',lambda x:x[1]+CAP[l]+x[2],n)
        c=c.replace(b,n).replace(V,N);assert V not in c and 'Three_Brothers_River_5' not in c,l
        f['foto-de-compartilhamento-worker']=W+'leves-h/'+N+'-1600.webp'
    f['corpo']=c
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
for a in (R+'ferramentas/destinos/atlas-rascunho.js',R+'v1/home/destinos-atlas-1.0.44.js'):
    s=open(a).read();print(a[-28:],s.count(V)); s=s.replace(V,N)
    for l in alt0: s=s.replace(json.dumps(alt0[l],ensure_ascii=False),json.dumps(ALT[l],ensure_ascii=False))
    open(a,'w').write(s)
print(alt0)
