# Teaser 3.1.5 (24/12/2026, chat 74): parte da 3.1.4 (não do gera.py, que segue na 3.1.4). Uso, na raiz do repo: python3 ferramentas/teaser/versao_3_1_5.py
import json
A,V='3.1.4','3.1.5'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
j=le(f'v1/teaser/teaser-{A}.js')
def troca(a,b):
    global j
    assert j.count(a)==1,(j.count(a),a[:80]); j=j.replace(a,b)
troca('v3.1.4 · 22/12/2026','v3.1.5 · 24/12/2026')
troca('Gerado por ferramentas/teaser/gera.py.','Gerado por ferramentas/teaser/versao_3_1_5.py, a partir da 3.1.4.')
troca('[407,"",["destinos','[457,"",["destinos')
for a in ('Mais de 400 parques','More than 400 parks','Más de 400 parques','Plus de 400 parcs'): troca(a,a.replace('400','450'))
bloco={"g":1,"foto":"leves-h/Autumn_at_Bohinj_lake-87540c01",
"alt":["Lago Bohinj no outono, com montanhas e nuvens refletidas na água","Lake Bohinj in autumn, with mountains and clouds reflected in the water","El lago Bohinj en otoño, con montañas y nubes reflejadas en el agua","Le lac de Bohinj en automne, montagnes et nuages reflétés dans l’eau"],
"cr":["Lago Bohinj, Eslovênia. Foto: Dreamy Pixel, CC BY 4.0, via Wikimedia Commons. Imagem recortada.","Lake Bohinj, Slovenia. Photo: Dreamy Pixel, CC BY 4.0, via Wikimedia Commons. Image cropped.","Lago Bohinj, Eslovenia. Foto: Dreamy Pixel, CC BY 4.0, vía Wikimedia Commons. Imagen recortada.","Lac de Bohinj, Slovénie. Photo : Dreamy Pixel, CC BY 4.0, via Wikimedia Commons. Image recadrée."],
"t":["Planeje a sua viagem","Plan your trip","Planea tu viaje","Préparez votre voyage"],
"p":["Cinco serviços novos para usar antes de sair de casa.","Five new services to use before you leave home.","Cinco servicios nuevos para usar antes de salir de casa.","Cinq nouveaux services à utiliser avant de partir de chez vous."],
"b":[
[["Para onde ir em cada mês","Where to go each month","Adónde ir cada mes","Où partir chaque mois"],
 ["Escolha o mês e veja os destinos que estão na melhor época.","Choose a month and see which destinations are at their best.","Elige el mes y mira qué destinos están en su mejor época.","Choisissez le mois et voyez les destinations à leur meilleure période."]],
[["Calendário da aventura 2027","Adventure calendar 2027","Calendario de la aventura 2027","Calendrier de l’aventure 2027"],
 ["Eclipses, corridas, regatas e festas, com data e lugar.","Eclipses, races, regattas and festivals, with dates and places.","Eclipses, carreras, regatas y fiestas, con fecha y lugar.","Éclipses, courses, régates et fêtes, avec dates et lieux."]],
[["Calculadoras de aventura","Adventure calculators","Calculadoras de aventura","Calculatrices d’aventure"],
 ["Tempo de trilha, água para o dia e noites para se acostumar à altitude.","Hiking time, water for the day and nights needed to get used to the altitude.","Tiempo de caminata, agua para el día y noches para acostumbrarte a la altitud.","Temps de marche, eau pour la journée et nuits pour s’habituer à l’altitude."]],
[["Se eu não voltar","If I’m not back","Si no vuelvo","Si je ne reviens pas"],
 ["O plano de viagem que você deixa com alguém: se você se atrasar, essa pessoa sabe quando e como pedir ajuda.","The trip plan you leave with someone: if you are late, that person knows when and how to call for help.","El plan de viaje que dejas con alguien: si te retrasas, esa persona sabe cuándo y cómo pedir ayuda.","Le plan de voyage que vous confiez à un proche : en cas de retard, cette personne sait quand et comment appeler les secours."]],
[["Listas de equipamento","Packing lists","Listas de equipo","Listes d’équipement"],
 ["O que levar em oito tipos de aventura, com o motivo de cada item.","What to take on eight kinds of adventure, and why you need each item.","Qué llevar en ocho tipos de aventura y para qué sirve cada cosa.","Quoi emporter pour huit types d’aventure, et à quoi sert chaque objet."]]]}
# entra no fim dos Serviços, logo depois da Burocracia
troca('\n{"g":2,"k":"livros"','\n'+json.dumps(bloco,ensure_ascii=False)+',\n{"g":2,"k":"livros"')
# desenho: bloco com foto e lista com nome + frase
troca("fig=f.info?TLINFO():","fig=f.info?TLINFO():f.foto?'<div class=\"wt-rwin\"><img data-px src=\"'+W+f.foto+'-800.webp\" srcset=\"'+W+f.foto+'-800.webp 800w, '+W+f.foto+'-1600.webp 1600w\" sizes=\"(max-width:991px) 94vw, 50vw\" alt=\"'+esc(x(f.alt))+'\" loading=\"lazy\" decoding=\"async\"></div><div class=\"wt-fc\">'+esc(x(f.cr))+'</div>':")
troca("s\">'+esc(x(b))+'</li>'","s\">'+(typeof b[0]=='string'?esc(x(b)):'<b>'+esc(x(b[0]))+'</b>'+esc(x(b[1])))+'</li>'")
sob=["jangada",["Sobreviventes","Survivors","Supervivientes","Survivants"],["Gente que ficou sem barco, sem avião ou sem caminho, e voltou viva. O que deu errado e o que cada um fez.","People who lost their boat, their plane or their way, and came back alive. What went wrong and what each of them did.","Gente que se quedó sin barco, sin avión o sin camino, y volvió viva. Qué salió mal y qué hizo cada uno.","Des gens privés de bateau, d’avion ou de chemin, et revenus vivants. Ce qui a mal tourné et ce que chacun a fait."]]
mis=["lupa",["Mistérios sem Resposta","Unsolved Mysteries","Misterios sin Respuesta","Mystères sans réponse"],["Aviões, navios e exploradores que sumiram, escritas que ninguém lê. O que se sabe, o que se supõe e o que resolveria cada caso.","Planes, ships and explorers that vanished, scripts nobody can read. What is known, what is guessed and what would settle each case.","Aviones, barcos y exploradores que desaparecieron, escrituras que nadie lee. Qué se sabe, qué se supone y qué resolvería cada caso.","Des avions, des navires et des explorateurs disparus, des écritures que personne ne lit. Ce qu’on sait, ce qu’on suppose et ce qui trancherait chaque cas."]]
troca("\n['trophy',","\n"+json.dumps(sob,ensure_ascii=False)+",\n"+json.dumps(mis,ensure_ascii=False)+",\n['trophy',")
troca("var IC={","var IC={jangada:G+'<path d=\"M20 5v20M20 7l10 12H20\"/><path d=\"M8 25h24M10 30h20\" stroke=\"#b90000\"/><path d=\"M5 35c3-2 5-2 8 0s5 2 8 0 5-2 8 0 4 2 6 1\"/></g>',\nlupa:G+'<circle cx=\"17\" cy=\"17\" r=\"12\"/><path d=\"M26 26l9 9\"/><path d=\"M13.500 14a3.500 3.500 0 1 1 5 3.200c-1.200.6-1.500 1.200-1.500 2.300M17 23v.1\" stroke=\"#b90000\"/></g>',\n")
grava(f'v1/teaser/teaser-{V}.js',j)
grava(f'v1/teaser/teaser-{V}.css',le(f'v1/teaser/teaser-{A}.css').rstrip('\n')+'\n/* 3.1.5 (24/12/2026): lista com nome e frase, no bloco dos serviços novos */\n.wt-rtx li b{display:block;font-family:Montserrat,Arial,sans-serif;font-weight:600;color:#fff;line-height:1.35}\n')
for n in ('head','footer'): grava(f'ferramentas/teaser/{n}-{V}.html',le(f'ferramentas/teaser/{n}-{A}.html').replace(A,V))
