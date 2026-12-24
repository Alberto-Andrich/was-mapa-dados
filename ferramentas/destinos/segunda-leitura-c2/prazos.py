"""Lista frases ambíguas do tipo "até 24/48/72 horas antes" em todos os guias achados nas cópias locais (só leitura)."""
import json,gzip,re,glob,os,sys,collections
from leitor import AQUI,LG,LOC
from segs import segs
R=os.path.abspath(os.path.join(AQUI,'..','..','..')); COL='6b0837c81c01a8c7356ac72e'
B={}
for x in json.load(gzip.open(os.path.join(R,'backup-webflow/trafego-corpos-otimiza-2026-12-22-0140',COL+'.json.gz'),'rt')): B[(x['id'],LOC[x['loc']])]=x['valor']
def quando(p): return os.path.getmtime(p)
nome={}
for p in sorted(glob.glob(os.path.join(R,'ferramentas/cms/fila/*.json')),key=quando):
    try: d=json.load(open(p,encoding='utf8'))
    except ValueError: continue
    if not isinstance(d,dict) or d.get('colecao')!=COL: continue
    for i in d.get('itens',[]):
        f=i.get('fieldData',{})
        if f.get('corpo') and i.get('id') and i.get('cmsLocaleId') in LOC: B[(i['id'],LOC[i['cmsLocaleId']])]=f['corpo']
for q in glob.glob(os.path.join(AQUI,'..','segunda-leitura*','base-cms*.json.gz')):
    for k,v in json.load(gzip.open(q,'rt')).items():
        nome[v['id']]=k.split('|')[0]
        if (v['id'],LOC[v['cmsLocaleId']]) not in B: B[(v['id'],LOC[v['cmsLocaleId']])]=v['fieldData']['corpo']
def slug(i):
    if i in nome: return nome[i]
    h=B.get((i,'pt')) or next(v for (a,l),v in B.items() if a==i); m=re.search(r'worldadventuresociety\.org/(?:[a-z-]+/)?destinations/([a-z0-9-]+)',h); return m[1] if m else i
N=r'(?:\d+|um|uma|one|un|une|dois|duas|two|dos|deux|três|three|tres|trois|cinco|five|cinq|sete|seven|siete|sept|dez|ten|diez|dix|quatro|four|cuatro|quatre|seis|six|oito|eight|ocho|huit|nove|nine|nueve|neuf|doze|twelve|doce|douze|vinte|twenty|veinte|vingt|trinta|thirty|treinta|trente|uma)'
RX={'pt':r'\baté (?:cerca de )?'+N+r' (?:horas?|dias?|semanas?|meses|mês) (?:antes|de antecedência)',
 'en':r'\bup to (?:about )?'+N+r' (?:hours?|days?|weeks?|months?) (?:before|ahead|in advance|prior)',
 'es':r'\bhasta (?:unas? )?'+N+r' (?:horas?|días?|semanas?|mes(?:es)?) (?:antes|de antelación|de anticipación)',
 'fr':r"\bjusqu['’]à (?:environ )?"+N+r' (?:heures?|jours?|semaines?|mois) (?:avant|à l)'}
O=collections.defaultdict(dict)
for (i,l),h in B.items():
    for a,b,t in segs(h):
        t=t.replace('\xa0',' ')
        for m in re.finditer(RX[l],t,re.I):
            j=max(t.rfind('. ',0,m.start())+2,0) if '. ' in t[:m.start()] else 0; k=t.find('. ',m.end()); k=len(t) if k<0 else k+1
            O[slug(i)].setdefault(l,[]).append(t[j:k].strip())
if __name__=='__main__':
    print(len({i for i,l in B}),'guias varridos')
    for s in sorted(O):
        for l in LG:
            for f in dict.fromkeys(O[s].get(l,[])): print(s,l,'|',f[:300])
