"""25/12/2026: tira do livro Una Isi Kayawa e do perfil de Max Fercondini o que leva à reportagem fora do ar. Uso: gerar_cms.py <exportação>. Desfazer: backup em backup-webflow/cms-gravar/."""
import json,re,sys
L={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
INTRO={'pt':'Max Fercondini é um dos aventureiros da WAS. Em 2015, foi com Alberto Andrich em uma expedição ao Acre. Veja outros nomes e lugares desta história.',
'en':'Max Fercondini is one of the WAS adventurers. In 2015, he went on an expedition to Acre, Brazil, with Alberto Andrich. See other people and places in this story.',
'es':'Max Fercondini es uno de los aventureros de la WAS. En 2015 participó con Alberto Andrich en una expedición a Acre, en Brasil. Mira otros nombres y lugares de esta historia.',
'fr':'Max Fercondini est l’un des aventuriers de la WAS. En 2015, il a participé avec Alberto Andrich à une expédition en Acre, au Brésil. Découvrez d’autres noms et lieux de cette histoire.'}
SE={'pt':'Para conhecer melhor','en':'To learn more about','es':'Para conocer mejor','fr':'Pour mieux connaître'}
liv,mx=[],[]
for x in json.load(open(sys.argv[1])):
    try: d=json.loads(x['text'])
    except Exception: continue
    for it in d['result']['items']:
        f=it['fieldData'];l=L[it['cmsLocaleId']];b={'id':it['id'],'cmsLocaleId':it['cmsLocaleId'],'slug':f['slug'],'lingua':l}
        if f['slug']=='una-isi-kayawa':
            a,n=re.subn(r' '+SE[l]+r'[^<]*<a href="[^"]*huni-kuin">Huni Kuin</a>[^<]*</p>','</p>',f['analise']); assert n==1 and 'huni-kuin' not in a
            print(l,a[-160:]); liv.append(dict(b,fieldData={'analise':a,'link-do-card':None}))
        if f['slug']=='max-fercondini':
            c=f['corpo']; card=re.findall(r"<a href='[^']*huni-kuin' class='ds-card ds-card-link'>.*?</a>",c); assert len(card)==1
            p=re.findall(r"<p class='dw-p'>(Max Fercondini (?:é um|is one|es uno|est l’un)[^<]*)</p>(?=<div class='dw-cards'><a href='[^']*huni-kuin)",c); assert len(p)==1,p
            tr=[{'antes':p[0],'depois':INTRO[l]},{'antes':card[0],'depois':''}]
            assert all(c.count(t['antes'])==1 for t in tr)
            c2=c
            for t in tr:c2=c2.replace(t['antes'],t['depois'])
            print(l,'resta',c2.count('huni-kuin'),len(c)-len(c2)); mx.append(dict(b,trocas=tr,fieldData={'corpo':c2}))
assert len(liv)==4==len(mx)
json.dump({'colecao':'64deae254b5dc28b318043cb','itens':liv},open('ferramentas/cms/fila/hk-fora-livro.json','w'),ensure_ascii=False)
json.dump({'colecao':'64deae254b5dc28b3180428d','itens':mx},open('ferramentas/cms/fila/hk-fora-max.json','w'),ensure_ascii=False)
