"""Monta um caso do Tribunal da História nas 4 línguas (mesmas classes das séries: ferramentas/series/monta.py).
Uso: python3 -B ferramentas/tribunal/monta.py todos | brasil      -> confere e grava saida/<caso>.json (corpo pronto, NÃO é fila do CMS)
A fila do CMS só pode sair depois de: 1) leitura final de outra pessoa; 2) coleção criada; 3) foto escolhida (D['foto'], como nas séries); 4) id do item.
Não faz rede, não publica."""
import importlib,json,os,re,sys
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R)
from nomes_fontes import tr,T
from casos._base import fr,L
N='\u00a0'
CASOS=['brasil','colombo','polo','everest','marcopolo','voo','vinland','cabral','antartica1820','bonatti',
 'scott','nilo','machupicchu','evolucao','voltaaomundo','pirireis','gusmao','cerrotorre',
 'mapavinland','primeirosamericanos']   # só acrescentar no fim: a posição dá o minuto de atualizado-em (até 60 casos)
SERIE={'pt':'O Tribunal da História','en':'The Court of History','es':'El Tribunal de la Historia','fr':'Le Tribunal de l’Histoire'}
SUB={'pt':'Quem tem razão?','en':'Who’s Right?','es':'¿Quién tiene razón?','fr':'Qui a raison'+N+'?'}
PARTES={'pt':['O caso','As versões','As provas','Onde a balança está hoje','O julgamento continua'],'en':['The case','The versions','The evidence','Where the scales stand today','The trial goes on'],
 'es':['El caso','Las versiones','Las pruebas','Dónde está hoy la balanza','El juicio continúa'],'fr':['L’affaire','Les versions','Les preuves','Où en est la balance aujourd’hui','Le procès continue']}
BAL={'empate':{'pt':'Empate','en':'A tie','es':'Empate','fr':'Égalité'},
 'pende':{'pt':'Pende para um lado','en':'Tips to one side','es':'Se inclina hacia un lado','fr':'Penche d’un côté'},
 'quase':{'pt':'Quase todos de um lado','en':'Almost all on one side','es':'Casi todos de un lado','fr':'Presque tous du même côté'},
 'criterio':{'pt':'Depende do critério','en':'Depends on the criterion','es':'Depende del criterio','fr':'Dépend du critère'}}
BL={'pt':'A balança hoje:','en':'The scales today:','es':'La balanza hoy:','fr':'La balance aujourd’hui'+N+':'}
FIM={'pt':'O Tribunal da História não dá sentença. Mostra os argumentos e diz onde os estudos estão hoje. Se você conhece uma fonte melhor, escreva para a WAS.',
 'en':'The Court of History hands down no verdict. It sets out the arguments and says where the research stands today. If you know a better source, write to the WAS.',
 'es':'El Tribunal de la Historia no dicta sentencia. Muestra los argumentos y dice dónde están hoy los estudios. Si conoces una fuente mejor, escribe a la WAS.',
 'fr':'Le Tribunal de l’Histoire ne rend pas de verdict. Il expose les arguments et dit où en sont les recherches. Si vous connaissez une meilleure source, écrivez à la WAS.'}
VEJA={'pt':'Para ir mais longe','en':'Read on','es':'Para seguir leyendo','fr':'Pour aller plus loin'}
FON={'pt':'Fontes','en':'Sources','es':'Fuentes','fr':'Sources'}
CON={'pt':'Fontes consultadas em {}.','en':'Sources consulted on {}.','es':'Fuentes consultadas el {}.','fr':'Sources consultées le {}.'}
MES={'pt':'jan. fev. mar. abr. maio jun. jul. ago. set. out. nov. dez.','en':'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec','es':'ene. feb. mar. abr. may. jun. jul. ago. sep. oct. nov. dic.','fr':'janv. févr. mars avr. mai juin juill. août sept. oct. nov. déc.'}
def consulta(d,l):
    """data das fontes: campo 'consulta' do caso (dd/mm/aaaa); sem ele, 24/12/2026, a dos 6 primeiros casos"""
    a,m,y=d.get('consulta','24/12/2026').split('/')
    return CON[l].format(f'{int(a)} {MES[l].split()[int(m)-1]} {y}')
PRE={'pt':'','en':'/en','es':'/es','fr':'/fr'}
IDX={i['p']:i for i in json.load(open(R+'/../../v1/busca/indice.json'))['itens']}
def irmaos():
    """casos já criados no CMS (id em ids.json) que a busca ainda não leu: deixa um caso ligar para o outro (27/12/2026)"""
    ids=json.load(open(R+'/ids.json'))
    for n in CASOS:
        d=importlib.import_module('casos.'+n).D; p='/court-of-history/'+d['slug']
        if p not in IDX and ids.get(d['slug']): IDX[p]={'p':p,'l':{l:['','',d['nome'][l],''] for l in L}}
irmaos()
def titulo(p,l,curto=False):
    x=IDX[p]['l'].get(l) or IDX[p]['l']['pt']; t=x[2] or x[0]
    t=re.split(r' \| | · Lit',t)[0].strip()
    return t.split(' — ')[0] if curto else t   # 'titulo_curto':True no caso: sem o que vem depois do travessão
def corpo(d,l):
    p=lambda x:x.replace('href="/','href="'+PRE[l]+'/')
    h='<div class="dw-wrap">'
    h+=f'<div class="dw-kicker">{SERIE[l]} · {SUB[l]}</div><p class="dw-small" data-selo="1"><strong>{BL[l]}</strong> {BAL[d["balanca"]][l]}</p><p class="dw-lead">{p(d["lead"][l])}</p>'
    for t,x in d['corpo'][l]:
        if t=='h': h+=f'<h2 class="dw-h2">{x}</h2>'
        elif t=='n': h+=f'<div class="ds-note">{p(x)}</div>'
        elif t=='l': h+='<ul class="ds-list">'+''.join(f'<li>{p(i)}</li>' for i in x)+'</ul>'
        else: h+=f'<p class="dw-p">{p(x)}</p>'
    h+=f'<div class="ds-note">{FIM[l]}</div><h2 class="dw-h2">{VEJA[l]}</h2><ul class="ds-list">'+''.join(f'<li><a href="{PRE[l]}{k}" class="dw-link">{titulo(k,l,d.get('titulo_curto'))}</a></li>' for k in d['ligacoes'])+'</ul>'
    lados=[]
    for _,_,z in d['fontes']:
        if z not in lados: lados.append(z)
    dp=N+':' if l=='fr' else ':'
    for z in lados:
        h+=f'<p class="dw-small"><strong>{FON[l]} ({tr(z,l)}){dp}</strong> '+' · '.join(f'<a href="{b}" class="dw-link" target="_blank" rel="noopener">{fr(tr(a,l)) if l=="fr" else tr(a,l)}</a>' for a,b,y in d['fontes'] if y==z)+'</p>'
    return h+f'<p class="dw-small">{consulta(d,l)}</p></div>'
def confere(n,d):
    e=[]
    for l in L:
        for k,m in (('seo_t',65),('seo_d',160),('resumo',300),('frase',70)):
            if len(d[k][l])>m: e.append(f'{l} {k} {len(d[k][l])}>{m}')
        if [x for t,x in d['corpo'][l] if t=='h']!=PARTES[l]: e.append(l+' partes fora do padrão')
        txt=json.dumps(d['corpo'][l],ensure_ascii=False)
        for a in re.findall(r'href=\\"(/[^\\]+)',txt):
            if a not in IDX: e.append('ligação não existe: '+a)
        if '—' in txt or '–' in txt: e.append(l+' travessão')
        if l=='fr' and re.search(r'[^\u00a0 ][;?!»]|[^\u00a0] [;:?!»]|« ',re.sub(r'<[^>]+>|&\w+;','',txt.replace('\\"',''))): e.append('fr: espaço que quebra ou que falta')
        if l=='fr': 
            for m in re.findall(r'.{12}\w[:;?!](?!//).{5}',re.sub(r'<[^>]+>','',txt.replace('\\"','')))[:4]: e.append('fr sem espaço: '+m)
        if len({len(d['corpo'][x]) for x in L})>1: e.append('línguas com número diferente de blocos')
    for a in d['ligacoes']:
        if a not in IDX: e.append('ligação não existe: '+a)
    for a,_,z in d['fontes']:
        if a not in T and re.search(r'\b(os|as|do|da|sobre|estudo|dez|out)\b',a): e.append('fonte sem tradução? '+a)
    if len(d['fontes'])<4: e.append('menos de 4 fontes')
    return e
if __name__=='__main__':
    alvo=CASOS if sys.argv[1:] in ([],['todos']) else sys.argv[1:]; os.makedirs(R+'/saida',exist_ok=True)
    for n in alvo:
        d=importlib.import_module('casos.'+n).D; e=confere(n,d)
        o={'slug':d['slug'],'balanca':d['balanca'],'fotos_a_conferir':d['fotos'],'linguas':{l:{'name':d['nome'][l],'chapeu':f"{SERIE[l]} · {d['onde'][l]}",'frase-do-card':d['frase'][l],'resumo':d['resumo'][l],'titulo-seo':d['seo_t'][l],'descricao-seo':d['seo_d'][l],'quando':d['quando'][l],'onde':d['onde'][l],'balanca':BAL[d['balanca']][l],'corpo':corpo(d,l)} for l in L}}
        json.dump(o,open(f'{R}/saida/{n}.json','w'),ensure_ascii=False,indent=1)
        print(n,'OK' if not e else e,{l:len(re.sub('<[^>]+>',' ',corpo(d,l)).split()) for l in L})
