"""31/12/2026: corrige Namíbia (10177) e Uruguai (02911). Uso, na raiz: python3 -B ferramentas/emergencia-telefones-2026-12-31/monta.py
Não grava no site. Recusa sobrescrever arquivo de v1/ com conteúdo diferente. telefones-3.json fica nesta pasta: ver LEIA.md."""
import json,gzip,hashlib,base64,os
D='ferramentas/emergencia-telefones-2026-12-31/'; HOJE='2026-12-31'; LG=['pt','en','es','fr']
NB=lambda s:s.replace(' :','\u00a0:'); q4=lambda a,b,c,d:dict(zip(LG,(a,b,c,NB(d)))); comp=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
def le(p): return open(p,encoding='utf-8').read()
def grava(p,s):
    if p.startswith('v1/') and os.path.exists(p): assert le(p)==s,('já existe e é diferente: fazer versão nova',p)
    open(p,'w',encoding='utf-8').write(s)
def troca(s,a,b,n=1): assert s.count(a)==n,(s.count(a),a); return s.replace(a,b)
ROCHA='https://www.gub.uy/ministerio-interior/comunicacion/noticias/policia-rocha-informa-sus-telefonos-contacto'
# ---- países
j=json.loads(le('v1/emergencia/paises-3.json')); P=j['paises']; j['v']=4; j['gerado']=HOJE
na=P['na']; na['ambulancia']=['10111','+264 61 211 111']
na['rotulos']={'ambulancia':[q4('Fora de Windhoek: peça uma ambulância','Outside Windhoek: ask for an ambulance','Fuera de Windhoek: pide una ambulancia','Hors de Windhoek : demandez une ambulance'),q4('Windhoek','Windhoek','Windhoek','Windhoek')]}
na['obs']=q4('Para ambulância, ligue 10111 e peça uma ambulância. Em Windhoek, ligue 211111 (formato internacional: +264 61 211 111). É a orientação do governo britânico. Os bombeiros de Windhoek atendem no mesmo número. O 112 funciona no celular.',
'For an ambulance, call 10111 and ask for one. In Windhoek, call 211111 (international format: +264 61 211 111). This is UK Government advice. The Windhoek fire service answers on the same number. 112 works from a mobile.',
'Para una ambulancia, llama al 10111 y pídela. En Windhoek, llama al 211111 (formato internacional: +264 61 211 111). Es la indicación del gobierno británico. Los bomberos de Windhoek atienden en el mismo número. El 112 funciona desde el móvil.',
'Pour une ambulance, appelez le 10111 et demandez-en une. À Windhoek, appelez le 211111 (format international : +264 61 211 111). C’est la consigne du gouvernement britannique. Les pompiers de Windhoek répondent au même numéro. Le 112 fonctionne depuis un portable.')
na['fontes'].insert(0,{'nome':'gov.uk (ambulance)','url':'https://www.gov.uk/foreign-travel-advice/namibia/health'}); na['conferido']=HOJE
uy=P['uy']; uy['obs']=q4('Ligue 911 direto, sem prefixo, ou use o aplicativo 911. É a orientação da Polícia de Rocha (17 de agosto de 2026).','Dial 911 directly, with no prefix, or use the 911 app. This is the advice of the Rocha police (17 August 2026).','Llama al 911 directo, sin prefijo, o usa la aplicación 911. Es la indicación de la Policía de Rocha (17 de agosto de 2026).','Appelez directement le 911, sans préfixe, ou utilisez l’application 911. C’est la consigne de la police de Rocha (17 août 2026).')
uy['fontes'].insert(0,{'nome':'gub.uy (Policía de Rocha)','url':ROCHA}); uy['conferido']=HOJE
grava('v1/emergencia/paises-4.json',comp(j))
# ---- telefones do plano: só a ambulância da Namíbia muda (posição 8; nomes na posição 10)
t=json.loads(le('v1/plano/telefones-2.json')); n=t['p']['na']; assert len(n)==10
n[8]=na['ambulancia']; n.append({'8':[[r[l] for l in LG] for r in na['rotulos']['ambulancia']]}); t.update(v=3,conferido=HOJE)
grava(D+'telefones-3.json',comp(t))
# ---- scripts
s=le('v1/emergencia/emergencia-1.0.4.js'); s=troca(s,"jget('paises-3')","jget('paises-4')"); s=troca(s,'<base>/v1/emergencia/paises-3.json','<base>/v1/emergencia/paises-4.json')
grava('v1/emergencia/emergencia-1.0.5.js','/* emergencia-1.0.5 (31/12/2026): = emergencia-1.0.4.js + paises-4.json (Namíbia sem o 10177, Uruguai sem o 02911). Gerado por '+D+'monta.py. Desfazer: voltar para emergencia-1.0.4.js. */\n'+s)
s=le('v1/plano/plano-1.0.2.js'); s=troca(s,"'v1/plano/telefones-2.json'","'v1/plano/telefones-3.json'"); s=troca(s,'<base>/v1/plano/telefones-2.json (tirado de v1/emergencia/paises-3.json)','<base>/v1/plano/telefones-3.json (tirado de v1/emergencia/paises-4.json)')
grava('v1/plano/plano-1.0.3.js','/* plano-1.0.3 (31/12/2026): = plano-1.0.2.js + telefones-3.json (ambulância da Namíbia). Gerado por '+D+'monta.py. Desfazer: voltar para plano-1.0.2.js. */\n'+s)
for p in('v1/emergencia/emergencia-1.0.5.js','v1/plano/plano-1.0.3.js'): print(p,'sha384-'+base64.b64encode(hashlib.sha384(open(p,'rb').read()).digest()).decode())
# ---- guia Colonia
COL='6b0837c81c01a8c7356ac72e'; L={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
h=lambda v:hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
F=lambda x:f'<p class="dw-small"><a href="{ROCHA}" class="dw-link" target="_blank" rel="noopener">{NB(x)}</a></p>'
T={'pt':('A Austrália manda discar 02911 fora de Montevidéu, e o Canadá indica também','Ligue direto, sem prefixo, ou use o aplicativo 911. O Canadá indica também','Polícia de Rocha, Ministério do Interior do Uruguai: 911 direto, sem prefixo (17/08/2026), consultado em 31/12/2026'),
'en':('Australia says to dial 02911 outside Montevideo, and Canada also gives','Dial it directly, with no prefix, or use the 911 app. Canada also gives','Rocha police, Uruguay’s Ministry of the Interior: 911 direct, with no prefix (17/08/2026), checked on 31/12/2026'),
'es':('Australia indica marcar 02911 fuera de Montevideo, y Canadá da también','Llama directo, sin prefijo, o usa la aplicación 911. Canadá da también','Policía de Rocha, Ministerio del Interior de Uruguay: 911 directo, sin prefijo (17/08/2026), consultado el 31/12/2026'),
'fr':('L’Australie indique de composer le 02911 hors de Montevideo, et le Canada donne aussi','Appelez directement, sans préfixe, ou utilisez l’application 911. Le Canada donne aussi','Police de Rocha, ministère de l’Intérieur de l’Uruguay : 911 direct, sans préfixe (17/08/2026), consulté le 31/12/2026')}
ANC='<p class="dw-small"><a href="https://travel.gc.ca/destinations/uruguay"'; ida,volta=[],[]
for x in json.load(gzip.open('/home/claude/backup-particular/destinos-itens-4-linguas-2026-12-31.json.gz')):
    f=x['fieldData']
    if f['slug']!='colonia-del-sacramento': continue
    l=L[x['cmsLocaleId']]; a,b,r=T[l]; ts=[(a,b),(ANC,F(r)+ANC)]; c=n=f['corpo']
    for p,q in ts: n=troca(n,p,q)
    inv=[(b,a),(F(r),'')]; v=n
    for p,q in inv: v=troca(v,p,q)
    assert v==c and '02911' not in n
    m=lambda corpo,d,tt:{'id':x['id'],'cmsLocaleId':x['cmsLocaleId'],'slug':f['slug'],'lingua':l,'antes_sha256':{'corpo':h(corpo)},'fieldData':{'atualizado-em':d},'trocas':[{'antes':p,'depois':q} for p,q in tt]}
    ida.append(m(c,'2026-12-31T12:00:00.000Z',ts)); volta.append(m(n,f['atualizado-em'],inv))
assert len(ida)==4
json.dump({'colecao':COL,'aviso':'Telefone de emergência do Uruguai no guia Colonia, 31/12/2026. '+D,'itens':ida},open('ferramentas/cms/fila/uruguai-telefone-1.json','w'),ensure_ascii=False,indent=1)
json.dump({'colecao':COL,'aviso':'Volta da fila uruguai-telefone-1','itens':volta},open(D+'desfaz.json','w'),ensure_ascii=False,indent=1); print('fila ok',len(ida))
