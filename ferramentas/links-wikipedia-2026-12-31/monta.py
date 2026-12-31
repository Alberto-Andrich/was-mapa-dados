"""31/12/2026: links "X on Wikipedia" dos perfis que abrem a Wikipédia de outra língua. Só lê as cópias particulares; escreve nesta pasta. Rodar: python3 monta.py (na raiz do repositório).
Prova de cada endereço: 'site' = outro item no ar já liga para ele (link visível ou sameAs); 'busca' = apareceu no WebSearch de 31/12/2026. Sem prova, vai para nao-resolvidos.json."""
import json,gzip,re,hashlib,collections,urllib.parse as U
AQUI='ferramentas/links-wikipedia-2026-12-31/'; FILA='ferramentas/cms/fila/'; B='/home/claude/backup-particular/'
L={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
F={'exploradores':'explorers-itens-4-linguas','aventureiros':'aventureiros-itens-4-linguas','destinos':'destinos-itens-4-linguas-2026-12-31','expedicoes':'expedicoes-historicas-itens-4-linguas-2026-12-31'}
h=lambda v:hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
D={k:json.load(gzip.open(B+v+'.json.gz','rt')) for k,v in F.items()}
I={(x['id'],x['cmsLocaleId']):x for c in D.values() for x in c}
# filas gravadas depois das cópias, na ordem em que entraram
for f in ['perfis-indice-exploradores-1','perfis-indice-aventureiros-1','perfis-item3-exploradores-1','perfis-item3-aventureiros-1','links-parques-exploradores-1','links-parques-aventureiros-1','links-parques-destinos-1']:
    for it in json.load(open(FILA+f+'.json'))['itens']:
        x=I[(it['id'],it['cmsLocaleId'])]; s=x['fieldData']['corpo']
        assert h(s)==it['antes_sha256']['corpo'],(f,it['slug'],it['lingua'])
        for t in it['trocas']:
            assert s.count(t['antes'])==1; s=s.replace(t['antes'],t['depois'])
        x['fieldData']['corpo']=s
no_ar=lambda x:not x.get('isDraft') and not x.get('isArchived')
A=re.compile(r'<a\b[^>]*?href\s*=\s*(["\'])(https?://([a-z\-]+)\.(?:m\.)?wikipedia\.org/[^"\']*)\1[^>]*>(.*?)</a>',re.S)
limpo=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s)).strip()
DECLARA=re.compile(r'ingl[eêé]s|franc[eêé]s|espa[nñ]h?ol|portug|anglais|espagnol|français|French|Spanish|Portuguese|German|English',re.I)
SITE=collections.defaultdict(set)
for c in D:
    for x in D[c]:
        if no_ar(x):
            for m in re.finditer(r'https://(en|es|fr)\.wikipedia\.org/wiki/([^"\'<>\s\\#]+)',x['fieldData'].get('corpo') or ''): SITE[(m[1],U.unquote(m[2]))].add((c+'/'+x['fieldData']['slug'],m[0]))
BUSCA={('en','Robert_Peary'):'https://en.wikipedia.org/wiki/Robert_Peary',('en','Matthew_Henson'):'https://en.wikipedia.org/wiki/Matthew_Henson'}
cont=collections.Counter(); itens=[]; prova=[]; nao=[]
for c in D:
    for x in D[c]:
        s=x['fieldData'].get('corpo') or ''; l=L[x['cmsLocaleId']]; slug=x['fieldData']['slug']; tr=[]; esperado=[]
        for m in A.finditer(s):
            if m[3]==l: continue
            if not no_ar(x): cont[(c,l,m[3],'fora do ar')]+=1; continue
            a=max(s.rfind(t,0,m.start()) for t in('<p','<li','<div'))
            txt=limpo(m[4])
            if c=='destinos' or re.match(r'(Fontes|Fuentes|Sources)\b',limpo(s[a:m.start()])): cont[(c,l,m[3],'b: fonte')]+=1; continue
            if DECLARA.search(txt[max(0,txt.find('iki')-12):]): cont[(c,l,m[3],'a: leia, avisa a língua')]+=1; continue
            cont[(c,l,m[3],'a: leia, NÃO avisa')]+=1
            nome=re.sub(r' (on|en|sur|na) Wikip.*','',txt).replace(' ','_'); k=(l,nome); url=None
            if k in SITE: url=sorted(SITE[k])[0][1]; pr='site: '+', '.join(sorted({y[0] for y in SITE[k]}))
            elif k in BUSCA: url=BUSCA[k]; pr='busca 31/12/2026'
            if not url: nao.append({'colecao':c,'slug':slug,'lingua':l,'texto':txt,'link_atual':m[2]}); continue
            i,j=m.start(2),m.end(2); an=s[m.start():m.end()]; assert s.count(an)==1
            de=s[m.start():i]+url+s[j:m.end()]; tr.append({'antes':an,'depois':de}); esperado.append((i,j,url)); prova.append({'slug':slug,'lingua':l,'de':m[2],'para':url,'texto':txt,'prova':pr})
        if tr:
            assert c=='exploradores'
            novo=s
            for t in tr: assert novo.count(t['antes'])==1; novo=novo.replace(t['antes'],t['depois'])
            ref=s
            for i,j,u in sorted(esperado,reverse=True): ref=ref[:i]+u+ref[j:]
            assert novo==ref; tira=lambda v:re.sub(r'https?://[a-z\-]+\.wikipedia\.org/wiki/[^"\']*','W',v)
            assert tira(novo)==tira(s) and limpo(novo)==limpo(s) and novo!=s
            itens.append({'id':x['id'],'cmsLocaleId':x['cmsLocaleId'],'slug':slug,'lingua':l,'antes_sha256':{'corpo':h(s)},'fieldData':{},'trocas':tr})
g=lambda n,v:json.dump(v,open(AQUI+n,'w'),ensure_ascii=False,indent=0)
g('links-wikipedia-exploradores-1.json',{'colecao':'6b0837c0a87db1ef502abe95','aviso':'PREPARADA em 31/12/2026, nada gravado. Guia: ferramentas/links-wikipedia-2026-12-31/LEIA.md','itens':itens})
g('provas.json',prova); g('nao-resolvidos.json',nao)
for k,v in sorted(cont.items()): print(v,*k)
print('na fila',len(itens),collections.Counter(i['lingua'] for i in itens),'não resolvidos',len(nao),collections.Counter(n['lingua'] for n in nao))
for p in prova: print(p['lingua'],p['slug'],U.unquote(p['para']),'|',p['prova'])
