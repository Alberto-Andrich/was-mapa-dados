import csv,re,json,glob,collections,sys,unicodedata
sys.path.insert(0,'/home/claude/scripts')
import importlib.util
sp=importlib.util.spec_from_file_location('f','/home/claude/scripts/fotos_0912.py')
src=open('/home/claude/scripts/fotos_0912.py').read().split('ok={}')[0]  # só as funções e regex
ns={};exec(src.replace("R=list(csv.DictReader(open('commons_fotos_fichas.txt',encoding='utf-8'),delimiter='|'))","R=[]"),ns)
autor=ns['autor']
RUIM=re.compile(r'(\bsign\b|signboard|name board|\bmap\b|mapa|locator|location|relief|topograph|logo|coat of arms|flag|emblem|land rover|NasaWorldWind|satellite|landsat|sentinel|แผนที่|نقشه)',re.I)
GEN={'national','park','parque','nacional','natural','reserve','marine','game','de','do','da','del','la','el','the','and','of','e','y','national','nature','area','protected','wildlife','refuge','mount','mountain','lake','island','islands','hot','spring','springs','river','valley','hill','hills','sea','state','memorial','national-park','np','pn','pnn','park.'}
def norm(s): return unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
usados=set()
for f in glob.glob('v1/fichas/*.json'):
    if f.endswith('indice.json'): continue
    for d in json.load(open(f)).values():
        for x in d.get('f',[]): usados.add(x[0])
NOME={l.split('|')[0]:l.split('|')[2] for l in open('revisao/fichas_0912/sem_foto.txt',encoding='utf-8')}
R=list(csv.DictReader(open('revisao/fichas_0912/commons_candidatos_sem_foto.txt',encoding='utf-8'),delimiter='|'))
pri={'cat':0}
best={};why=collections.Counter()
for r in R:
    q=r['q']; lic=r['licenca']
    if r['mime']!='image/jpeg': continue
    if 'NC' in lic or 'ND' in lic or not lic: continue
    if not r['largura'] or int(r['largura'])<800: continue
    if RUIM.search(r['arquivo']): continue
    if r['arquivo'] in usados: continue
    a=autor(r['autor'])
    if lic=='Public domain': lic='Domínio público'
    if not a: a='autor desconhecido' if lic in ('Domínio público','CC0') else ''
    if not a or len(a)>70: continue
    if r['fonte']=='busca':
        toks=[t for t in re.findall(r'[a-z]{4,}',norm(NOME[q])) if t not in GEN]
        if not toks or not any(t in norm(r['arquivo']) for t in toks): continue
    p=0 if r['fonte']=='cat' else (2 if r['fonte']=='busca' else 1)
    if q not in best or p<best[q][0]:
        best[q]=(p,r['fonte'],[r['arquivo'],a,lic])
for q,(p,fo,x) in best.items(): why[fo]+=1
print(len(best),'de',len(NOME),dict(why))
with open('revisao/fichas_0912/fotos_escolhidas_2.txt','w',encoding='utf-8') as f:
    for q,(p,fo,x) in best.items(): f.write('|'.join([q]+x+[fo])+'\n')
