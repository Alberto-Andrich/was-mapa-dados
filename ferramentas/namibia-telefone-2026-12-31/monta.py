"""31/12/2026: tira o 10177 (ambulância da África do Sul) dos guias Skeleton Coast e Sossusvlei, 4 línguas. Fonte: gov.uk/foreign-travel-advice/namibia/health. Uso: python3 (raiz do repositório)."""
import json,gzip,hashlib
P='ferramentas/namibia-telefone-2026-12-31/'; COL='6b0837c81c01a8c7356ac72e'
L={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
h=lambda v:hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
F=lambda t:f'<p class="dw-small"><a href="https://www.gov.uk/foreign-travel-advice/namibia/health" class="dw-link" target="_blank" rel="noopener">{t}</a></p>'
T={'pt':('Do celular, a emergência é 112. A polícia atende no 10111 e a ambulância no 10177.','Em emergência, ligue 10111 e peça uma ambulância. Em Windhoek, ligue 211111. A orientação é do governo britânico, consultada em 31 de dezembro de 2026. O 112 funciona no celular.','Governo do Reino Unido: saúde e ambulância na Namíbia (10/12/2025), consultado em 31/12/2026'),
'en':('From a mobile, the emergency number is 112. Police answer on 10111 and ambulances on 10177.','In an emergency, call 10111 and ask for an ambulance. In Windhoek, call 211111. This is UK Government advice, checked on 31 December 2026. 112 works from a mobile.','UK Government: health and ambulances in Namibia (10/12/2025), checked on 31/12/2026'),
'es':('Desde el móvil, la emergencia es el 112. La policía atiende en el 10111 y la ambulancia en el 10177.','En una emergencia, llama al 10111 y pide una ambulancia. En Windhoek, llama al 211111. Es la indicación del gobierno británico, consultada el 31 de diciembre de 2026. El 112 funciona desde el móvil.','Gobierno del Reino Unido: salud y ambulancias en Namibia (10/12/2025), consultado el 31/12/2026'),
'fr':('Depuis un portable, l’urgence est le 112. La police répond au 10111 et l’ambulance au 10177.','En cas d’urgence, appelez le 10111 et demandez une ambulance. À Windhoek, appelez le 211111. C’est la consigne du gouvernement britannique, consultée le 31 décembre 2026. Le 112 fonctionne depuis un portable.','Gouvernement du Royaume-Uni : santé et ambulances en Namibie (10/12/2025), consulté le 31/12/2026')}
ANC='<p class="dw-small"><a href="https://www.gov.uk/foreign-travel-advice/namibia/entry-requirements"'
ida,volta=[],[]
for x in json.load(gzip.open('/home/claude/backup-particular/destinos-itens-4-linguas-2026-12-31.json.gz')):
    f=x['fieldData']
    if f['slug'] not in('skeleton-coast','sossusvlei-deadvlei'): continue
    l=L[x['cmsLocaleId']]; a,b,s=T[l]; ts=[(a,b),(ANC,F(s)+ANC)]; c=n=f['corpo']
    for p,q in ts: assert n.count(p)==1,(f['slug'],l,p); n=n.replace(p,q)
    inv=[(ts[0][1],ts[0][0]),(F(s),'')]; v=n
    for p,q in inv: assert v.count(p)==1; v=v.replace(p,q)
    assert v==c and '10177' not in n
    m=lambda corpo,d,t:{'id':x['id'],'cmsLocaleId':x['cmsLocaleId'],'slug':f['slug'],'lingua':l,'antes_sha256':{'corpo':h(corpo)},'fieldData':{'atualizado-em':d},'trocas':[{'antes':p,'depois':q} for p,q in t]}
    ida.append(m(c,'2026-12-31T12:00:00.000Z',ts)); volta.append(m(n,f['atualizado-em'],inv))
assert len(ida)==8
json.dump({'colecao':COL,'aviso':'Telefone de ambulância da Namíbia em 2 guias, 31/12/2026. '+P,'itens':ida},open('ferramentas/cms/fila/namibia-telefone-1.json','w'),ensure_ascii=False,indent=1)
json.dump({'colecao':COL,'aviso':'Volta da fila namibia-telefone-1','itens':volta},open(P+'desfaz.json','w'),ensure_ascii=False,indent=1); print('ok',len(ida))
