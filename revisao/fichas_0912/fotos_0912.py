import csv,re,collections,sys
R=list(csv.DictReader(open('commons_fotos_fichas.txt',encoding='utf-8'),delimiter='|'))
uso=collections.Counter(r['arquivo'] for r in R)
RUIM=re.compile(r'(\bsign\b|name board|\bmap\b|mapa|แผนที่|OSM|logo|land rover|NasaWorldWind|\.png$|\.svg$|\.gif$)',re.I)
FIX={'Manukan':'Thien Zie Yung, Teofilo','Anuradha Dullewe':'Anuradha Dullewe Wijeyeratne','This Image was created by User:PlaneMad':'PlaneMad','This file is a work by Ester Inbar':'Ester Inbar','Ron from Nieuwegein':'Ron from Nieuwegein','Photo by James Maiden':'James Maiden, CIFOR','Earth Science and Remote Sensing':'NASA Johnson Space Center','ผู้สร้างสรรค์ผลงาน':'เทวประภาส มากคล้าย'}
def autor(a):
    for k,v in FIX.items():
        if a.startswith(k): return v
    a=re.sub(r'^No machine-readable author provided\.\s*(.*?)\s*assumed.*$',r'\1',a)
    a=re.sub(r'^(?:The )?[Oo]riginal uploader was (.*?) at .*$',r'\1',a)
    a=re.sub(r'^User: \(WT-shared\) (\S+) at .*$',r'\1',a)
    a=re.sub(r'^Credit:\s*','',a)
    a=re.sub(r'\s*-?\s*@?Flickr:?\s*https?://\S+','',a)
    a=re.sub(r'https?://\S+','',a)
    a=re.split(r'\s+This work was made by|\s+\(Original text|\s*\(talk\)',a)[0]
    a=re.sub(r'~commonswiki','',a).strip(' -,.;')
    return a
ok={};fora=collections.Counter();longos=[]
for r in R:
    lic=r['licenca']; a=autor(r['autor'])
    if lic in ('FALTA','SEM_RESPOSTA',''): fora['sem arquivo']+=1; continue
    if 'NC' in lic or 'ND' in lic: fora['NC/ND']+=1; continue
    if uso[r['arquivo']]>1: fora['mesma foto em 2 áreas']+=1; continue
    if RUIM.search(r['arquivo']): fora['mapa/placa/carro/png']+=1; continue
    if r['largura'] and int(r['largura'])<640: fora['pequena (<640 px)']+=1; continue
    if lic=='Public domain': lic='Domínio público'
    if not a: a='autor desconhecido' if lic in ('Domínio público','CC0') else ''
    if not a: fora['sem autor']+=1; continue
    if len(a)>60: longos.append(a)
    ok[int(r['q'])]=[r['arquivo'],a,lic]
print(len(ok),dict(fora)); print(longos)
if len(sys.argv)>1:
    with open(sys.argv[1],'w',encoding='utf-8') as f:
        for q,(n,a,l) in ok.items(): f.write(f'{q}|{n}|{a}|{l}\n')
