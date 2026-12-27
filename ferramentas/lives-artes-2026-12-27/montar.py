"""WAS Lives 1.2.0: monta os arquivos públicos, com a arte de cada conversa e as de antes de 13/5/2020.
Uso: python3 -B ferramentas/lives-artes-2026-12-27/montar.py ACERVO.json CASAMENTO.json CASAMENTO-2.json
ACERVO é o mesmo da 1.0.0; CASAMENTO diz quais conversas têm arte (as chaves são os ids); CASAMENTO-2, o mesmo para as novas. Os três ficam fora do repo. Conversas novas, temas e nomes: novas.py, aqui ao lado.
Grava v1/lives/lives-1.2.0.json e v1/lives/pagina-1.2.0-{pt,en,es,fr}.js, e aqui ao lado ids.txt e seo.json (título, descrição e H1). Precisa do node.
Depois de publicado, dado novo = versão nova (nunca editar arquivo no ar)."""
import json, os, re, subprocess, sys, html
A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A); import novas as NV; R=os.path.join(A,'..','..'); VL=os.path.join(R,'v1/lives/')
ORI,*CAS=sys.argv[1:4]
ARTE=set().union(*(json.load(open(c,encoding='utf8')) for c in CAS))
# nomes no lugar do @ ou da empresa (a busca continua achando pelo perfil)
NOMES={k:[n if isinstance(n,str) else dict(zip(['pt','en','es','fr'],n)) for n in v] for k,v in NV.NOMES.items()}
RAIZ='https://was-mapa-dados.albertoandrich.workers.dev/v1/lives/'; SITE='https://www.worldadventuresociety.org'
L=['pt','en','es','fr']; PRE={'pt':'','en':'/en','es':'/es','fr':'/fr'}; LANG={'pt':'pt-BR','en':'en-GB','es':'es','fr':'fr'}; N='\u00a0'
T=lambda p,e,s,f:dict(pt=p,en=e,es=s,fr=re.sub(r' ([;:?!»])',N+r'\1',f).replace('« ','«'+N))
fr=lambda d:T(d['pt'],d['en'],d['es'],d['fr']) if d else None
Q=lambda v:T(*v)
CAT=dict(montanha=T('Montanha e escalada','Mountains and climbing','Montaña y escalada','Montagne et escalade'),mar=T('Mar e mergulho','Sea and diving','Mar y buceo','Mer et plongée'),bici=T('Bicicleta e estrada','Cycling and the road','Bicicleta y carretera','Vélo et route'),
 trilha=T('Trilhas e lugares','Trails and places','Senderos y lugares','Sentiers et lieux'),natureza=T('Natureza e conservação','Nature and conservation','Naturaleza y conservación','Nature et conservation'),inclusao=T('Inclusão','Inclusion','Inclusión','Inclusion'),frio=T('Polos e frio','Poles and cold places','Polos y frío','Pôles et grand froid'),outros=T('Outros','Other','Otros','Autres'))
d=json.load(open(ORI,encoding='utf8')); V=[x for x in d['lives'] if x['publicar']]; IDS={x['id'] for x in V}|{x[0] for x in NV.NOVAS}; assert ARTE<=IDS,ARTE-IDS; assert set(NV.TEMAS)|set(NV.CATEGORIAS)|set(NV.GUIA_DA_CONVERSA)<=IDS
pes={}; anf={}; gui={k:dict(u=v[0],n=Q(v[1])) for k,v in NV.GUIAS.items()}; lives=[]
for i,c,k,z,g,t in NV.NOVAS: # antes de 13/5/2020: sem vídeo no Instagram
    y=dict(id=i,d=i[:10],p=[],c=[c],k=k,a='al_andrich',t=Q(t))
    if z: y['z']=1
    if i in ARTE: y['r']=1
    if g: y['g']=g
    lives.append(y)
for k,(n,q,u) in NV.PESSOAS.items(): pes[k]={a:b for a,b in dict(n=n,i='',q=Q(q),u=u).items() if b is not None}
for x in V:
    for c in x['convidados']:
        f=c['perfil']; pes[c['chave']]={k:v for k,v in dict(n=NOMES.get(f,c['nomes']),i=f or '',q=Q(NV.QUEM[f]) if f in NV.QUEM else fr(c['quem']),u=NV.PAGINA.get(f,c['pagina'])).items() if v is not None}
    a=x['anfitriao']; ka=a and a['perfil']
    if a: anf[ka]=NV.ANFITRIOES.get(ka,a['nome'])
    g=x['guia']; kg=NV.GUIA_DA_CONVERSA.get(x['id']) or ([g['pagina'].rsplit('/',1)[-1]] if g else None)
    if g: gui[g['pagina'].rsplit('/',1)[-1]]=dict(u=g['pagina'],n=fr(g['nome']))
    y=dict(id=x['id'],d=x['data'],p=[p['codigo'] for p in x['partes']],c=[c['chave'] for c in x['convidados']],k=NV.CATEGORIAS.get(x['id'],x['categoria']))
    if ka: y['a']=ka
    if x['id'] in ARTE: y['r']=1
    tm=Q(NV.TEMAS[x['id']]) if x['id'] in NV.TEMAS else fr(x['tema'])
    if tm: y['t']=tm
    if kg: y['g']=kg
    if x['lingua']!='pt-BR': y['l']=x['lingua']
    lives.append(y)
lives.sort(key=lambda y:(not y.get('p'),y['d'])) # com vídeo primeiro; estável: no mesmo dia vale a ordem do acervo
assert len({y['id'] for y in lives})==len(lives) and all(c in pes for y in lives for c in y['c'])
D=dict(v=1,atualizado=d['atualizado'],categorias={k:CAT[k] for k in d['categorias']},anfitrioes=anf,guias=gui,pessoas=pes,lives=lives)
assert set(NOMES)|set(NV.QUEM)|set(NV.PAGINA)<={p['i'] for p in pes.values()}
# endereços do portal: todos têm de existir no índice da busca
IND={i['p'] for i in json.load(open(R+'/v1/busca/indice.json',encoding='utf8'))['itens']}
HIST='/historico-de-atividades/was-inova-com-lives-inspiradoras-conectando-e-promovendo-a-aventura-responsavel'; CONT='/contact/send-a-message'
for u in [p['u'] for p in pes.values() if 'u' in p]+[g['u'] for g in gui.values()]+[HIST,CONT]: assert u in IND,u
s=json.dumps(D,ensure_ascii=False,separators=(',',':')); open(VL+'lives-1.2.0.json','w',encoding='utf8').write(s)
q=len(lives)//10*10; en=sum(1 for x in lives if x.get('l')=='en'); EN={1:('uma','one','una','une'),2:('duas','two','dos','deux'),3:('três','three','tres','trois')}[en]
P=dict(
 h1=T(*['WAS Lives']*4),
 seo_t=T(f'WAS Lives: mais de {q} conversas de aventura de 2020 | WAS',f'WAS Lives: over {q} adventure conversations from 2020 | WAS',f'WAS Lives: más de {q} conversaciones de aventura de 2020 | WAS',f'WAS Lives : plus de {q} conversations d’aventure de 2020 | WAS'),
 seo_d=T('Montanha, mar, bicicleta, trilhas e conservação: as gravações das conversas ao vivo da WAS em 2020, com busca por nome e por assunto.','Mountains, sea, cycling, trails and conservation: recordings of the live conversations the WAS held in 2020, searchable by name and subject.','Montaña, mar, bicicleta, senderos y conservación: las grabaciones de las conversaciones en vivo de la WAS en 2020, con búsqueda por nombre y tema.','Montagne, mer, vélo, sentiers et conservation : les enregistrements des conversations en direct de la WAS en 2020, par nom et par thème.'),
 abre=T(f'Em abril de 2020, nos primeiros meses da pandemia, a WAS começou a conversar ao vivo, no Instagram, com gente que escala, navega, mergulha, pedala e cuida da natureza. Foram mais de {q} conversas até dezembro. Aqui estão as gravações que reunimos até agora. As conversas de abril e do começo de maio ainda não têm vídeo.',
  f'In April 2020, in the first months of the pandemic, the WAS began holding live conversations on Instagram with people who climb, sail, dive, cycle and look after nature. There were more than {q} by December. These are the recordings we have gathered so far. The conversations from April and early May do not have a video yet.',
  f'En abril de 2020, en los primeros meses de la pandemia, la WAS empezó a conversar en vivo, en Instagram, con gente que escala, navega, bucea, pedalea y cuida la naturaleza. Fueron más de {q} conversaciones hasta diciembre. Aquí están las grabaciones que hemos reunido hasta ahora. Las conversaciones de abril y principios de mayo todavía no tienen video.',
  f'En avril 2020, dans les premiers mois de la pandémie, la WAS a commencé à dialoguer en direct, sur Instagram, avec des personnes qui grimpent, naviguent, plongent, pédalent et protègent la nature. Il y a eu plus de {q} conversations jusqu’en décembre. Voici les enregistrements réunis jusqu’ici. Les conversations d’avril et du début du mois de mai n’ont pas encore de vidéo.'),
 av=T(f'Gravações de 2020, em português ({EN[0]} em inglês). Regras, preços e condições podem ter mudado: confira antes de viajar. Os vídeos abrem no Instagram, que pode pedir para você entrar na sua conta.',
  f'Recordings from 2020, in Portuguese ({EN[1]} in English). Rules, prices and conditions may have changed, so check before you travel. The videos open on Instagram, which may ask you to log in.',
  f'Grabaciones de 2020, en portugués ({EN[2]} en inglés). Las reglas, los precios y las condiciones pueden haber cambiado: consúltalos antes de viajar. Los videos se abren en Instagram, que puede pedirte que inicies sesión.',
  f'Enregistrements de 2020, en portugais ({EN[3]} en anglais). Les règles, les prix et les conditions ont pu changer : vérifiez avant de partir. Les vidéos s’ouvrent sur Instagram, qui peut vous demander de vous connecter.'),
 h2=T('As conversas','The conversations','Las conversaciones','Les conversations'),
 q=T('Buscar por nome ou assunto','Search by name or subject','Buscar por nombre o tema','Chercher par nom ou par thème'),qp=T('Ex.: Everest','E.g. Everest','Ej.: Everest','Ex. : Everest'),
 k=T('Categoria','Category','Categoría','Catégorie'),todas=T('Todas','All','Todas','Toutes'),
 o=T('Ordem','Order','Orden','Ordre'),vid=T('Com vídeo primeiro','With video first','Con video primero','Avec vidéo d’abord'),ant=T('Mais antigas primeiro','Oldest first','Más antiguas primero','Les plus anciennes d’abord'),nov=T('Mais novas primeiro','Newest first','Más recientes primero','Les plus récentes d’abord'),
 n=T(f'+{q} conversas',f'+{q} conversations',f'+{q} conversaciones',f'+{q} conversations'),
 mais=T('Mostrar mais','Show more','Mostrar más','Afficher plus'),
 ns=T('Estas são as 12 primeiras. As gravações estão no Instagram da WAS.','These are the first 12. The recordings are on the WAS Instagram account.','Estas son las 12 primeras. Las grabaciones están en el Instagram de la WAS.','Voici les 12 premières. Les enregistrements sont sur le compte Instagram de la WAS.'),
 ig=T('Instagram da WAS','WAS on Instagram','Instagram de la WAS','La WAS sur Instagram'),
 fim=T('Você participou e quer corrigir algo?','Did you take part and want to correct something?','¿Participaste y quieres corregir algo?','Vous avez participé et souhaitez corriger quelque chose ?'),
 fimb=T('Escreva para a WAS','Write to the WAS','Escribe a la WAS','Écrivez à la WAS'),hist=T('Como as lives começaram','How the live conversations began','Cómo empezaron las conversaciones en vivo','Comment les directs ont commencé'))
for l in L:
    assert len(P['seo_t'][l])<=65,(l,len(P['seo_t'][l])); assert len(P['seo_d'][l])<=160,(l,len(P['seo_d'][l]))
no="const J=require(process.argv[1]),D=JSON.parse(require('fs').readFileSync(process.argv[2]));const v=D.lives.slice(0,12);console.log(JSON.stringify(Object.fromEntries(['pt','en','es','fr'].map(l=>[l,{h:v.map((x,i)=>J.cartao(x,D,l,i)).join('\\n'),t:v.map(x=>[x.id,J.titulo(x,D,l)])}]))))"
C=json.loads(subprocess.run(['node','-e',no,os.path.abspath(VL+'lives-1.2.0.js'),os.path.abspath(VL+'lives-1.2.0.json')],capture_output=True,text=True,check=True).stdout)
e=lambda s:html.escape(s,quote=True); IG='https://www.instagram.com/world_adventure_society/'
def ld(l):
    u=SITE+PRE[l]+'/lives'
    return dict({'@context':'https://schema.org','@type':'CollectionPage','@id':u+'#webpage','url':u,'name':P['seo_t'][l],'description':P['seo_d'][l],'inLanguage':LANG[l],'isPartOf':{'@id':SITE+'/#website'},'publisher':{'@id':SITE+'/#organization'},
     'mainEntity':{'@type':'ItemList','name':P['h2'][l],'numberOfItems':len(lives),'itemListElement':[{'@type':'ListItem','position':i+1,'name':t,'url':u+'#'+x} for i,(x,t) in enumerate(C[l]['t'])]}})
def corpo(l):
    op=''.join(f'<option value="{k}">{e(v[l])}</option>' for k,v in D['categorias'].items())
    j='\n<script type="application/ld+json">'+json.dumps(ld(l),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+'</script>'
    return f'''<div class="wlv" data-l="{l}">
<p class="wlv-abre">{e(P['abre'][l])}</p>
<p class="wlv-av">{e(P['av'][l])}</p>
<h2>{e(P['h2'][l])}</h2>
<form role="search" hidden><label>{e(P['q'][l])}<input type="search" name="q" autocomplete="off" placeholder="{e(P['qp'][l])}"></label><label>{e(P['k'][l])}<select name="k"><option value="">{e(P['todas'][l])}</option>{op}</select></label><label>{e(P['o'][l])}<select name="o"><option value="v">{e(P['vid'][l])}</option><option value="d">{e(P['ant'][l])}</option><option value="n">{e(P['nov'][l])}</option></select></label></form>
<p class="wlv-s" role="status">{e(P['n'][l])}</p>
<ul class="wlv-lista">
{C[l]['h']}
</ul>
<button type="button" class="wlv-mais" hidden>{e(P['mais'][l])}</button>
<p class="wlv-falha" hidden><span></span><a href="{IG}" target="_blank" rel="noopener noreferrer">{e(P['ig'][l])}</a></p>
<noscript><p class="wlv-falha">{e(P['ns'][l])} <a href="{IG}" target="_blank" rel="noopener noreferrer">{e(P['ig'][l])}</a></p></noscript>
<div class="wlv-f"><p>{e(P['fim'][l])} <a href="{PRE[l]}{CONT}">{e(P['fimb'][l])}</a></p><p><a href="{PRE[l]}{HIST}">{e(P['hist'][l])}</a></p></div>{j}
</div>'''
TOPO='/* WAS Lives, página /lives em %s (27/12/2026): a abertura e as 12 primeiras conversas, com as artes; o resto vem do lives-1.2.0.js. Precisa do lives-1.2.0.css na página. Gerado por ferramentas/lives-artes-2026-12-27/montar.py. Nunca editar: versão nova. */\n'
pag={}
for l in L:
    h='<section id="was-lives">\n'+corpo(l)+'\n</section>'
    pag[l]=TOPO%l+'(function(){var m=document.querySelector(".sobre-bottom-menu-div");if(!m||document.getElementById("was-lives"))return;m.insertAdjacentHTML("beforebegin",'+json.dumps(h,ensure_ascii=False).replace('</','<\\/')+');var s=document.createElement("script");s.src="'+RAIZ+'lives-1.2.0.js";document.body.appendChild(s)})();\n'
    open(f'{VL}pagina-1.2.0-{l}.js','w',encoding='utf8').write(pag[l]); print(l,len(h),len(P['seo_t'][l]),len(P['seo_d'][l]))
json.dump({l:dict(titulo=P['seo_t'][l],descricao=P['seo_d'][l],h1=P['h1'][l]) for l in L},open(A+'/seo.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
open(A+'/ids.txt','w').write('\n'.join(x['id'] for x in lives if x.get('r'))+'\n')
assert not re.search(r'\bWASlives',s+''.join(pag.values())),'nome colado'
tudo=s+''.join(pag.values())+open(VL+'lives-1.2.0.js',encoding='utf8').read()+open(VL+'lives-1.2.0.css',encoding='utf8').read()
assert '\u2014' not in tudo and '\u2013' not in tudo,'travessão'
for ruim in ['conferir','CNPJ']+[p['codigo'] for x in d['lives'] if not x['publicar'] for p in x['partes']]+[f'"{o}"' for x in d['lives'] for o in x['outros_perfis']]: assert ruim not in tudo,ruim # nada do que ficou de fora
import gzip
print('lives',len(lives),'com arte',sum('r' in x for x in lives),'json',len(s.encode()),'gz',len(gzip.compress(s.encode())),'js gz',len(gzip.compress(open(VL+'lives-1.2.0.js','rb').read())),'css gz',len(gzip.compress(open(VL+'lives-1.2.0.css','rb').read())))
