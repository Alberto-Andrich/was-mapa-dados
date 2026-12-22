# Fotos do mosaico do teaser: as 185 que o Alberto marcou (22/12 10h25). Gera v1/teaser/mos/<n>.webp (4:3, 720x540) e mosaico.json (tema, lugar nas 4 línguas, crédito).
import json,re,os,runpy
from PIL import Image
S=[int(x) for x in open('ferramentas/teaser/escolhidas-alberto.txt').read().split(',')]
C=json.load(open('ferramentas/teaser/candidatas.json'))
src=open('ferramentas/teaser/escolha.py').read(); ns={}; exec(src[:src.index('usados=')],ns); TEMA={i:c[0] for c in ns['C'] for i in c[2]}
def r(s):
    o=[]
    for t in s.split(): a=t.split('-'); o+=range(int(a[0]),int(a[-1])+1)
    return o
A='Antártica|Antarctica|Antártida|Antarctique'
L={'0':'Chapada Diamantina, Brasil|Chapada Diamantina, Brazil|Chapada Diamantina, Brasil|Chapada Diamantina, Brésil','1':'Lençóis Maranhenses, Brasil|Lençóis Maranhenses, Brazil|Lençóis Maranhenses, Brasil|Lençóis Maranhenses, Brésil',
'3 5 94 97-99 102 103':'Pantanal, Brasil|Pantanal, Brazil|Pantanal, Brasil|Pantanal, Brésil','6':'Itatiaia, Brasil|Itatiaia, Brazil|Itatiaia, Brasil|Itatiaia, Brésil','7 339 340 342 343 346 362':'Patagônia|Patagonia|Patagonia|Patagonie',
'8':'Canaima, Venezuela','10':'Torres del Paine, Chile|Torres del Paine, Chile|Torres del Paine, Chile|Torres del Paine, Chili','13 14':'Manu, Peru|Manu, Peru|Manu, Perú|Manú, Pérou','16-18 21 65 66 68':'Yellowstone, Estados Unidos|Yellowstone, United States|Yellowstone, Estados Unidos|Yellowstone, États-Unis',
'23':'Grand Canyon, Estados Unidos|Grand Canyon, United States|Gran Cañón, Estados Unidos|Grand Canyon, États-Unis','26':'Yosemite, Estados Unidos|Yosemite, United States|Yosemite, Estados Unidos|Yosemite, États-Unis','27 137 139':'Alasca|Alaska|Alaska|Alaska','29':'Groenlândia|Greenland|Groenlandia|Groenland',
'30-32 34 35':'Vatnajökull, Islândia|Vatnajökull, Iceland|Vatnajökull, Islandia|Vatnajökull, Islande','38 40 41 43 44':'Serengeti, Tanzânia|Serengeti, Tanzania|Serengueti, Tanzania|Serengeti, Tanzanie','45 46':'Etosha, Namíbia|Etosha, Namibia|Etosha, Namibia|Etosha, Namibie','47 50':'Kilimanjaro, Tanzânia|Kilimanjaro, Tanzania|Kilimanjaro, Tanzania|Kilimandjaro, Tanzanie',
'53 90 228 231 235':'Svalbard, Noruega|Svalbard, Norway|Svalbard, Noruega|Svalbard, Norvège','55-57 59':'Sagarmatha, Nepal|Sagarmatha, Nepal|Sagarmatha, Nepal|Sagarmatha, Népal','62':'Socotra, Iêmen|Socotra, Yemen|Socotra, Yemen|Socotra, Yémen','70':'Passagem Noroeste|Northwest Passage|Paso del Noroeste|Passage du Nord-Ouest',
'72 74':'Ártico canadense|Canadian Arctic|Ártico canadiense|Arctique canadien','75 76':'Moremi, Botsuana|Moremi, Botswana|Moremi, Botsuana|Moremi, Botswana','79':'Índia|India|India|Inde','101':'Tuktoyaktuk, Canadá|Tuktoyaktuk, Canada|Tuktoyaktuk, Canadá|Tuktoyaktuk, Canada','104-106 108 110 156 203':A,
'112-117':'Costa Rica','119':'Predjama, Eslovênia|Predjama, Slovenia|Predjama, Eslovenia|Predjama, Slovénie','120':'Eilean Donan, Escócia|Eilean Donan, Scotland|Eilean Donan, Escocia|Eilean Donan, Écosse','123':'Forte dos Reis Magos, Brasil|Reis Magos Fort, Brazil|Fuerte dos Reis Magos, Brasil|Fort des Rois mages, Brésil',
'125':'Polinésia|Polynesia|Polinesia|Polynésie','129':'Punjab, Paquistão|Punjab, Pakistan|Punyab, Pakistán|Pendjab, Pakistan','136 300 301 306':'Aconcágua, Argentina|Aconcagua, Argentina|Aconcagua, Argentina|Aconcagua, Argentine','140':'Bali, Indonésia|Bali, Indonesia|Bali, Indonesia|Bali, Indonésie','142 143':'Açores, Portugal|Azores, Portugal|Azores, Portugal|Açores, Portugal',
'144':'Gasherbrum I, Karakoram','145':'Broad Peak, Karakoram','146-149':'Bwindi, Uganda|Bwindi, Uganda|Bwindi, Uganda|Bwindi, Ouganda','150 151':'Capadócia, Turquia|Cappadocia, Türkiye|Capadocia, Turquía|Cappadoce, Turquie','153':'Churchill, Canadá|Churchill, Canada|Churchill, Canadá|Churchill, Canada','158':'Erta Ale, Etiópia|Erta Ale, Ethiopia|Erta Ale, Etiopía|Erta Ale, Éthiopie',
'161-164':'Grande Barreira de Corais, Austrália|Great Barrier Reef, Australia|Gran Barrera de Coral, Australia|Grande Barrière de corail, Australie','165 166 170':'Son Doong, Vietnã|Son Doong, Vietnam|Son Doong, Vietnam|Son Doong, Viêt Nam','171 307 308 311 313':'Jalapão, Brasil|Jalapão, Brazil|Jalapão, Brasil|Jalapão, Brésil','173':'Kawah Ijen, Indonésia|Kawah Ijen, Indonesia|Kawah Ijen, Indonesia|Kawah Ijen, Indonésie',
'178':'Kaziranga, Índia|Kaziranga, India|Kaziranga, India|Kaziranga, Inde','179':'Kilauea, Havaí|Kīlauea, Hawaii|Kilauea, Hawái|Kīlauea, Hawaï','181':'Makalu, Nepal|Makalu, Nepal|Makalu, Nepal|Makalu, Népal','182 183':'Manaslu, Nepal|Manaslu, Nepal|Manaslu, Nepal|Manaslu, Népal','185 187 188':'Monte Bromo, Indonésia|Mount Bromo, Indonesia|Monte Bromo, Indonesia|Mont Bromo, Indonésie',
'189':'Everest','191':'Etna, Itália|Etna, Italy|Etna, Italia|Etna, Italie','192 193':'Nyiragongo, R. D. do Congo|Nyiragongo, DR Congo|Nyiragongo, R. D. del Congo|Nyiragongo, R. D. Congo','194 195':'Rinjani, Indonésia|Rinjani, Indonesia|Rinjani, Indonesia|Rinjani, Indonésie','196':'Monte Yasur, Vanuatu|Mount Yasur, Vanuatu|Monte Yasur, Vanuatu|Mont Yasur, Vanuatu',
'197':'Nanga Parbat, Paquistão|Nanga Parbat, Pakistan|Nanga Parbat, Pakistán|Nanga Parbat, Pakistan','198':'Nova Caledônia|New Caledonia|Nueva Caledonia|Nouvelle-Calédonie','199 200':'Passagem do Nordeste, Rússia|Northeast Passage, Russia|Paso del Noreste, Rusia|Passage du Nord-Est, Russie','207':'Sri Lanka','208':'Mar Vermelho, Egito|Red Sea, Egypt|Mar Rojo, Egipto|Mer Rouge, Égypte',
'211 212':'Monte Vinson, Antártica|Mount Vinson, Antarctica|Monte Vinson, Antártida|Mont Vinson, Antarctique','213':'Iêmen|Yemen|Yemen|Yémen','215':'Zhangjiajie, China|Zhangjiajie, China|Zhangjiajie, China|Zhangjiajie, Chine','217 225 227':'Ártico|Arctic|Ártico|Arctique','236 239 242':'Extremo Oriente russo|Russian Far East|Extremo Oriente ruso|Extrême-Orient russe',
'248 250-252 257':'Afeganistão|Afghanistan|Afganistán|Afghanistan','259':'Mangistau, Cazaquistão|Mangystau, Kazakhstan|Mangystau, Kazajistán|Mangystaou, Kazakhstan','284 289 290 292 295':'Santorini, Grécia|Santorini, Greece|Santorini, Grecia|Santorin, Grèce','315-317 320 321':'Salar de Uyuni, Bolívia|Salar de Uyuni, Bolivia|Salar de Uyuni, Bolivia|Salar d’Uyuni, Bolivie',
'325':'Mendoza, Argentina|Mendoza, Argentina|Mendoza, Argentina|Mendoza, Argentine','331 333 336-338':'A beleza oculta da natureza|The hidden beauty of nature|La belleza oculta de la naturaleza|La beauté cachée de la nature','365 368 369':'Expedição polar|Polar expedition|Expedición polar|Expédition polaire','370 371 374 376 377':'Abismo Anhumas, Brasil|Anhumas Abyss, Brazil|Abismo Anhumas, Brasil|Abîme d’Anhumas, Brésil',
'384':'Nebulosa de Carina|Carina Nebula|Nebulosa de Carina|Nébuleuse de la Carène','385':'Pilares da Criação|Pillars of Creation|Pilares de la Creación|Piliers de la Création','386':'Nebulosa de Órion|Orion Nebula|Nebulosa de Orión|Nébuleuse d’Orion','387':'Galáxia de Andrômeda|Andromeda Galaxy|Galaxia de Andrómeda|Galaxie d’Andromède','392':'Eclipse total do Sol, 2017|Total solar eclipse, 2017|Eclipse total de Sol, 2017|Éclipse totale de Soleil, 2017',
'394':'Cometa NEOWISE, 2020|Comet NEOWISE, 2020|Cometa NEOWISE, 2020|Comète NEOWISE, 2020','397':'Nuvens noctilucentes|Noctilucent clouds|Nubes noctilucentes|Nuages noctulescents','404':'Via Láctea sobre o Elbrus|Milky Way over Elbrus|Vía Láctea sobre el Elbrús|Voie lactée au-dessus de l’Elbrouz','405':'Observatório do ESO, Chile|ESO observatory, Chile|Observatorio del ESO, Chile|Observatoire de l’ESO, Chili','406':'Chuva de meteoros Perseidas|Perseid meteor shower|Lluvia de meteoros Perseidas|Pluie d’étoiles filantes des Perséides'}
LU={}
for k,v in L.items():
    for i in r(k): assert i not in LU,i; LU[i]=v.split('|') if '|' in v else v
assert set(LU)==set(S),(set(S)^set(LU))
Y=json.load(open('ferramentas/teaser/mosaico-corte.json')) if os.path.exists('ferramentas/teaser/mosaico-corte.json') else {}
os.makedirs('v1/teaser/mos',exist_ok=True); D=[]
for i in S:
    p=C[i]; a=p['a']; b=re.sub(r'-\d+\.webp$','-1600.webp',a); a=b if os.path.exists('v1/'+b) else a
    im=Image.open('v1/'+a).convert('RGB'); w,h=im.size; x,y=Y.get(str(i),[.5,.5 if w>h else .35])
    if w/h>4/3: n=round(h*4/3); q=round((w-n)*x); im=im.crop((q,0,q+n,h))
    else: n=round(w*3/4); q=round((h-n)*y); im=im.crop((0,q,w,q+n))
    W=min(720,im.width); im.resize((W,round(W*3/4)),Image.LANCZOS).save(f'v1/teaser/mos/{i}.webp','WEBP',quality=76,method=6)
    c=p['c'].replace(', via Wikimedia Commons','').replace(' / WAS',''); c=re.sub(r'^NASA, ESA, CSA, STScI;.*','NASA, ESA, CSA, STScI',c); c=re.sub(r' from (Canada|New York, NY, USA)','',c).replace(' at en.wikipedia','').replace('Igor Belly','Igor Bely')
    D.append([i,TEMA[i],LU[i],c])
json.dump(D,open('ferramentas/teaser/mosaico.json','w'),ensure_ascii=False)
from collections import Counter
print(len(D),Counter(d[1] for d in D),sum(os.path.getsize(f'v1/teaser/mos/{i}.webp') for i in S)//len(S)//1024,'KB em média')
from PIL import ImageDraw
for n in range(2):
    Q=S[n*95:(n+1)*95]; W=Image.new('RGB',(10*190,10*143)); d=ImageDraw.Draw(W)
    for k,i in enumerate(Q): W.paste(Image.open(f'v1/teaser/mos/{i}.webp').resize((188,141)),(k%10*190,k//10*143)); d.text((k%10*190+3,k//10*143+2),str(i),fill='#ff0')
    W.save(f'/tmp/mo{n}.jpg')
