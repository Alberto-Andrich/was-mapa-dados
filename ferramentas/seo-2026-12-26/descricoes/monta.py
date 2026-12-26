# Confere e escreve descricoes.json e DESCRICOES.md. Uso, na raiz: python3 ferramentas/seo-2026-12-26/descricoes/monta.py
import json,os,re,sys
def fr(s): return re.sub(r'(?<=\d) (?=(?:\d{3}|h|m|km|°C)\b)|(?<=\d) (?=°C)|(?<=-20) | (?=[:;?!%»])','\u00a0',s) # espaço que não quebra, como no resto do site
A=os.path.dirname(os.path.abspath(__file__)); H='/historias/'; T='/historico-de-atividades/'
# endereço: (situação, nomes que têm de aparecer nas 4 línguas, pt, en, es, fr)
D={
H+'de-volta-as-origens-da-terra':('no ar',['Alberto Andrich','La Payunia','Mendoza','2010'],
"Alberto Andrich conta a expedição de 2010 a La Payunia, em Mendoza, Argentina: vulcões adormecidos, solo escuro de basalto, guanacos e vento gelado.",
"Alberto Andrich recalls his 2010 expedition to La Payunia, in Mendoza, Argentina: dormant volcanoes, dark basalt ground, guanacos and freezing wind.",
"Alberto Andrich recuerda su expedición de 2010 a La Payunia, en Mendoza, Argentina: volcanes dormidos, suelo oscuro de basalto, guanacos y viento helado.",
"Alberto Andrich raconte son expédition de 2010 à La Payunia, à Mendoza, en Argentine : volcans en sommeil, sol sombre de basalte, guanacos et vent glacé."),
H+'nos-trilhos-da-vida':('no ar',['Arthur Simões','Uyuni'],
"Arthur Simões conta como a foto que fez de brincadeira nos trilhos do Salar de Uyuni, na Bolívia, ganhou um sentido que ele não previa.",
"Arthur Simões tells how a photo taken as a joke on the train tracks of the Salar de Uyuni, in Bolivia, took on a meaning he had never intended.",
"Arthur Simões cuenta cómo una foto hecha en broma en las vías del tren del Salar de Uyuni, en Bolivia, cobró un sentido que él no había previsto.",
"Arthur Simões raconte comment une photo prise pour rire sur les rails du salar d’Uyuni, en Bolivie, a pris un sens qu’il n’avait pas prévu."),
H+'porta-aberta-nas-alturas':('no ar',['Alberto Andrich','2013','20 °C'],
"Em março de 2013, Alberto Andrich fotografou o cume do Aconcágua da porta aberta de um helicóptero de resgate, a 7 mil metros e cerca de -20 °C.",
"In March 2013, Alberto Andrich photographed the summit of Aconcagua from the open door of a rescue helicopter, at 7,000 meters and about -20 °C.",
"En marzo de 2013, Alberto Andrich fotografió la cumbre del Aconcagua desde la puerta abierta de un helicóptero de rescate, a 7000 metros y unos -20 °C.",
"En mars 2013, Alberto Andrich a photographié le sommet de l’Aconcagua par la porte ouverte d’un hélicoptère de secours, à 7 000 m et environ -20 °C."),
H+'sol-sob-a-agua':('no ar',['Alexandre Socci','Ben Stookesberry','Upside Down'],
"No mar cristalino do Havaí, Alexandre Socci fotografa o rolamento de caiaque de Ben Stookesberry e vira a imagem de ponta-cabeça: nasce Upside Down.",
"In Hawaii’s crystal-clear water, Alexandre Socci photographs Ben Stookesberry’s kayak roll and then flips the image: that is how Upside Down was born.",
"En el agua cristalina de Hawái, Alexandre Socci fotografía el esquimotaje de Ben Stookesberry y pone la imagen del revés: así nace Upside Down.",
"Dans l’eau cristalline d’Hawaï, Alexandre Socci photographie l’esquimautage de Ben Stookesberry, puis retourne l’image : ainsi naît Upside Down."),
H+'uma-manha-especial':('no ar',['Valter Patrial','Fitz Roy','Poincenot'],
"Após dois dias de trekking sem ver o cume, Valter Patrial acorda por volta das 4h no acampamento Poincenot e fotografa o Fitz Roy na luz laranja da manhã.",
"After two days of trekking without seeing the summit, Valter Patrial wakes around 4 a.m. at Poincenot camp and photographs Fitz Roy in orange dawn light.",
"Tras dos días de trekking sin ver la cumbre, Valter Patrial despierta hacia las 4 en el campamento Poincenot y fotografía el Fitz Roy con luz naranja.",
"Après deux jours de trek sans voir le sommet, Valter Patrial se lève vers 4 h au camp Poincenot et photographie le Fitz Roy dans la lumière orangée."),
H+'vestidos-e-tubaroes':('no ar',['Alexandre Socci','Karina Oliani','Bahamas'],
"Nas Bahamas, Karina Oliani posa de vestido entre tubarões para chamar a atenção para a matança desses animais. Alexandre Socci conta como foi o ensaio.",
"In the Bahamas, Karina Oliani poses in a dress among sharks to draw attention to the killing of these animals. Alexandre Socci tells the story.",
"En las Bahamas, Karina Oliani posa con vestido entre tiburones para llamar la atención sobre su matanza. Alexandre Socci cuenta cómo fue la sesión.",
"Aux Bahamas, Karina Oliani pose en robe parmi les requins pour alerter sur leur massacre. Alexandre Socci raconte cette séance photo sous l’eau."),
H+'caiaque-vs-lava':('retida',['Alexandre Socci','Pedro Oliva'],
"Alexandre Socci conta a manhã em que fotografou o atleta Pedro Oliva de caiaque perto da lava que caía no mar, no Havaí. Feito por profissionais.",
"Alexandre Socci recalls the morning he photographed athlete Pedro Oliva kayaking near lava falling into the sea in Hawaii. Done by professionals.",
"Alexandre Socci cuenta la mañana en que fotografió al atleta Pedro Oliva en kayak cerca de la lava que caía al mar, en Hawái. Hecho por profesionales.",
"Alexandre Socci raconte le matin où il a photographié l’athlète Pedro Oliva en kayak près de la lave tombant dans la mer, à Hawaï. Par des professionnels."),
H+'escoltado-no-iemen':('retida',['Arthur Simões','200 km','2008'],
"Relato de 2008: na volta ao mundo de bicicleta, Arthur Simões é escoltado por soldados por cerca de 200 km no Iêmen. A história por trás da foto.",
"A 2008 account: on his bicycle trip around the world, Arthur Simões is escorted by soldiers for about 200 km in Yemen. The story behind the photo.",
"Relato de 2008: en su vuelta al mundo en bicicleta, Arthur Simões es escoltado por soldados durante unos 200 km en Yemen. La historia tras la foto.",
"Récit de 2008 : pendant son tour du monde à vélo, Arthur Simões est escorté par des soldats sur environ 200 km au Yémen. L’histoire de la photo."),
T+'adventure-crossroads-x-celebracao-de-aventura-e-exploracao-em-vitoria-es':('no ar',['Alberto Andrich','Marco Brotto','Vitória','WAS'],
"Encontro da WAS em Vitória (ES), em 24 de junho: Alberto Andrich e Marco Brotto falam de auroras; outras palestras, de travessias e mergulho.",
"WAS gathering in Vitória, Brazil, on June 24: Alberto Andrich and Marco Brotto on the northern lights, plus talks on extreme crossings and diving.",
"Encuentro de la WAS en Vitória, Brasil, el 24 de junio: Alberto Andrich y Marco Brotto hablan de auroras; hubo charlas sobre travesías y buceo.",
"Rencontre de la WAS à Vitória, au Brésil, le 24 juin : Alberto Andrich et Marco Brotto parlent d’aurores ; autres sujets, traversées et plongée."),
T+'diretoria-da-world-adventure-society-assina-ata-constitutiva':('no ar',['World Adventure Society','Casa Argentina','São Paulo','Adventure Sports Fair'],
"A World Adventure Society nasce na Casa Argentina, em São Paulo: diretores assinam a ata constitutiva no lançamento da Adventure Sports Fair.",
"The World Adventure Society is born at Casa Argentina, in São Paulo: directors sign its founding charter at the launch of the Adventure Sports Fair.",
"La World Adventure Society nace en la Casa Argentina, en São Paulo: directores firman el acta constitutiva en el lanzamiento de la Adventure Sports Fair.",
"La World Adventure Society naît à la Casa Argentina, à São Paulo : ses directeurs signent l’acte constitutif au lancement de l’Adventure Sports Fair."),
T+'ii-adventure-crossroads-uma-celebracao-inesquecivel-da-aventura-e-exploracao':('no ar',['2016','Danilo España','Luah Galvão','Sabrina Paschoal','Alexandre Socci','São Paulo'],
"Em 21 de julho de 2016, em São Paulo, o II Adventure Crossroads reuniu Danilo España e Luah Galvão, Sabrina Paschoal e Alexandre Socci em palestras.",
"On July 21, 2016, in São Paulo, the 2nd Adventure Crossroads featured talks by Danilo España and Luah Galvão, Sabrina Paschoal and Alexandre Socci.",
"El 21 de julio de 2016, en São Paulo, el II Adventure Crossroads reunió charlas de Danilo España y Luah Galvão, Sabrina Paschoal y Alexandre Socci.",
"Le 21 juillet 2016, à São Paulo, le II Adventure Crossroads a réuni Danilo España et Luah Galvão, Sabrina Paschoal et Alexandre Socci en conférence."),
T+'sete-cumes-embaixador-da-was-na-india-busca-apoio-para-projeto':('no ar',['Madhusudan Patidar','WAS','Everest'],
"Madhusudan Patidar, embaixador da WAS na Índia, buscou apoio para escalar em um ano o pico mais alto de cada continente, depois de subir o Everest.",
"Madhusudan Patidar, WAS ambassador in India, sought support to climb the highest peak on each continent in a single year, after summiting Everest.",
"Madhusudan Patidar, embajador de la WAS en la India, buscó apoyo para subir en un año el pico más alto de cada continente, tras coronar el Everest.",
"Madhusudan Patidar, ambassadeur de la WAS en Inde, a cherché des soutiens pour gravir en un an le toit de chaque continent, après l’Everest."),
T+'was-inicia-filmagens-de-documentario-sobre-baleias-jubarte':('no ar',['WAS','Dani Abras','Ilhabela','Abrolhos'],
"A WAS filma a migração das baleias-jubarte na costa do Brasil, de Ilhabela a Abrolhos, com a bióloga Dani Abras. Veja como foi a primeira expedição.",
"WAS films the humpback whale migration along Brazil’s coast, from Ilhabela to Abrolhos, with biologist Dani Abras. See how the first expedition went.",
"La WAS filma la migración de las ballenas jorobadas en la costa de Brasil, de Ilhabela a Abrolhos, con la bióloga Dani Abras: la primera expedición.",
"La WAS filme la migration des baleines à bosse au large du Brésil, d’Ilhabela à Abrolhos, avec la biologiste Dani Abras : la première expédition."),
T+'was-marca-presenca-no-padi-dive-festival-2016':('no ar',['Alberto Andrich','Allan Piccinin','PADI Dive Festival','2016','WAS'],
"Em 9 de outubro de 2016, Alberto Andrich e Allan Piccinin apresentaram a WAS no PADI Dive Festival, três dias antes do lançamento oficial.",
"On October 9, 2016, Alberto Andrich and Allan Piccinin presented WAS at the PADI Dive Festival, three days before the society’s official launch.",
"El 9 de octubre de 2016, Alberto Andrich y Allan Piccinin presentaron la WAS en el PADI Dive Festival, tres días antes del lanzamiento oficial.",
"Le 9 octobre 2016, Alberto Andrich et Allan Piccinin ont présenté la WAS au PADI Dive Festival, trois jours avant son lancement officiel."),
T+'was-realiza-primeiro-adventure-crossroads-em-parceria-com-adventure-sports-fair-em-sao-paulo':('no ar',['2016','São Paulo Expo','Celso Cavallini','Allan Piccinin','Adventure Crossroads'],
"Em 30 de junho de 2016, o primeiro Adventure Crossroads levou ao São Paulo Expo o repórter Celso Cavallini e o instrutor de mergulho Allan Piccinin.",
"On June 30, 2016, the first Adventure Crossroads brought TV reporter Celso Cavallini and diving instructor Allan Piccinin to São Paulo Expo.",
"El 30 de junio de 2016, el primer Adventure Crossroads llevó al São Paulo Expo al reportero Celso Cavallini y al instructor de buceo Allan Piccinin.",
"Le 30 juin 2016, le premier Adventure Crossroads a accueilli au São Paulo Expo le reporter Celso Cavallini et le moniteur de plongée Allan Piccinin."),
T+'xi-adventure-crossroads-refletindo-sobre-o-encontro-inspirador-entre-aventura-e-conhecimento':('no ar',['Adventure Crossroads','Alphaville Mall','Alberto Andrich','Sanner Moraes'],
"O XI Adventure Crossroads, no Alphaville Mall Lagoa dos Ingleses, teve Alberto Andrich sobre fotografia de aventura e Sanner Moraes sobre canionismo.",
"The 11th Adventure Crossroads, at Alphaville Mall Lagoa dos Ingleses, featured Alberto Andrich on adventure photography and Sanner Moraes on canyoning.",
"El XI Adventure Crossroads, en el Alphaville Mall Lagoa dos Ingleses, contó con Alberto Andrich (fotografía de aventura) y Sanner Moraes (barranquismo).",
"Le XI Adventure Crossroads, à l’Alphaville Mall Lagoa dos Ingleses : Alberto Andrich sur la photo d’aventure et Sanner Moraes sur le canyoning."),
T+'xiii-adventure-crossroads-aconteceu-no-ultimo-fim-de-semana-em-curitiba':('no ar',['Adventure Crossroads','2018','Curitiba','Marco Brotto','Roy Rudnick','Michelle Weiss'],
"Em 24 de março de 2018, o XIII Adventure Crossroads levou a Curitiba Marco Brotto, caçador de auroras, e o casal viajante Roy Rudnick e Michelle Weiss.",
"On March 24, 2018, the 13th Adventure Crossroads brought aurora hunter Marco Brotto and travelers Roy Rudnick and Michelle Weiss to Curitiba, Brazil.",
"El 24 de marzo de 2018, el XIII Adventure Crossroads llevó a Curitiba a Marco Brotto, cazador de auroras, y a los viajeros Roy Rudnick y Michelle Weiss.",
"Le 24 mars 2018, le XIII Adventure Crossroads a réuni à Curitiba Marco Brotto, chasseur d’aurores, et les voyageurs Roy Rudnick et Michelle Weiss."),
T+'was-lanca-primeira-base-em-socorro-sp-e-realiza-vi-adventure-crossroads':('no ar',['2016','WAS','Pedra Bela Vista','Socorro','Adventure Crossroads'],
"Em 29 de outubro de 2016, a WAS abriu sua primeira base na Pedra Bela Vista, em Socorro (SP), com o VI Adventure Crossroads, palestras e música.",
"On October 29, 2016, WAS opened its first base at Pedra Bela Vista, in Socorro, Brazil, with the 6th Adventure Crossroads, talks and live music.",
"El 29 de octubre de 2016, la WAS abrió su primera base en la Pedra Bela Vista, en Socorro, Brasil, con el VI Adventure Crossroads, charlas y música.",
"Le 29 octobre 2016, la WAS a ouvert sa première base à la Pedra Bela Vista, à Socorro, au Brésil, avec le VI Adventure Crossroads et des concerts."),
}
J=json.load(open('v1/busca/indice.json')); S={i['p']:i for i in J['itens']}; F=set(json.load(open('v1/busca/faltas.json'))['seo_sem_meta_description'])
velhas={r[1] for i in J['itens'] for r in i['l'].values() if r}; ruim=[]; vistos=set()
for p,(sit,nomes,*tx) in D.items():
    tx[3]=fr(tx[3]); D[p]=(sit,nomes,*tx)
    if sit=='no ar' and p not in F and 'socorro-sp' not in p: ruim.append(('não estava na lista de faltas',p))
    if (sit=='no ar')!=(p in S): ruim.append(('situação',p))
    for l,t in zip(('pt','en','es','fr'),tx):
        if not 120<=len(t)<=155: ruim.append((len(t),l,p,t))
        if '—' in t or '–' in t or t in velhas or t in vistos or not t.endswith('.'): ruim.append(('forma',l,p))
        vistos.add(t)
        for n in nomes:
            if n not in t.replace('\u00a0',' '): ruim.append(('falta '+n,l,p))
falta=F-set(D)-{x for x in F if x.startswith(('/staff','/parceiros'))}
for r in ruim: print(r)
print(len(D),'páginas; sem texto:',falta)
if ruim: sys.exit(1)
json.dump({p:{'situacao':v[0],'campo':'leading-de-destaque-do-texto' if p.startswith(H) else 'subtitulo',**dict(zip(('pt','en','es','fr'),v[2:]))} for p,v in D.items()},open(A+'/descricoes.json','w'),ensure_ascii=False,indent=1)
m=['# Descrições, já com a segunda leitura de 25/12/2026','Todas têm de 120 a 155 letras. Nada foi gravado. Observações e fontes no LEIA.md da pasta de cima.','']
for p,v in D.items():
    m+=['## '+p,('**RETIDA: não gravar enquanto a história não voltar.**' if v[0]=='retida' else 'No ar.'),'']+['- **%s** (%d): %s'%(l,len(t),t) for l,t in zip(('pt','en','es','fr'),v[2:])]+['']
open(A+'/DESCRICOES.md','w').write('\n'.join(m))
