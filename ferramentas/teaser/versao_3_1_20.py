# Teaser 3.1.20 (27/12/2026, pedidos do Alberto às 16h03 a 16h05): Plantão com a nota da ilha de Baffin (e não do espaço); cartões novos (Tribunal, Mistérios, Sobreviventes, WASlives); telas-6; foto da Cordilheira Huayhuash em "Planeje a sua viagem".
# A partir da 3.1.19; o CSS é o da 3.1.18. Uso: da raiz, python3 ferramentas/teaser/versao_3_1_20.py FOTO.json. DOIS ENVIOS: primeiro o .js, depois worker/teaser-html.js.
import json,sys
A,V='3.1.19','3.1.20'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
s=le(f'v1/teaser/teaser-{A}.js')
def t(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
t(f'v{A} · 26/12/2026',f'v{V} · 27/12/2026')
t('   3.1.19 = 3.1.18 +',f'   {V} = {A} + telas novas (telas-6, com o Plantão na ilha de Baffin), cartões do Tribunal, dos Mistérios, dos Sobreviventes e das WASlives, e a Cordilheira Huayhuash em "Planeje a sua viagem". Desfazer: teaser-{A}.js.\n   3.1.19 = 3.1.18 +')
t('telas-5','telas-6')
F=json.load(open(sys.argv[1])); i=s.index('{"g": 1, "foto": "leves-h/Autumn_at_Bohinj_lake'); j=s.index('"t": ["Planeje a sua viagem"',i)
s=s[:i]+'{"g": 1, "foto": '+json.dumps(F['foto'])+', "alt": '+json.dumps(F['alt'],ensure_ascii=False)+', "cr": '+json.dumps(F['cr'],ensure_ascii=False)+', '+s[j:]
novos0=[
{"g":0,"k":"tribunal","sc":1,"t":["O Tribunal da História","The Court of History","El Tribunal de la Historia","Le Tribunal de l’Histoire"],
"p":["As grandes brigas da exploração, com as provas de cada lado. Você ouve, compara e tira a sua conclusão.","The great disputes of exploration, with the evidence on each side. Hear them out, compare and decide for yourself.","Las grandes disputas de la exploración, con las pruebas de cada lado. Escuchas, comparas y sacas tu conclusión.","Les grandes querelles de l’exploration, avec les preuves de chaque camp. Écoutez, comparez et faites-vous votre idée."],
"b":[["Cabral chegou ao Brasil por acaso?","Did Cabral reach Brazil by chance?","¿Cabral llegó a Brasil por casualidad?","Cabral est-il arrivé au Brésil par hasard ?"],["Quem viu a Antártica primeiro?","Who saw Antarctica first?","¿Quién vio primero la Antártida?","Qui a vu l’Antarctique en premier ?"],["Uma balança mostra para que lado pendem os estudos de hoje","A pair of scales shows which way today’s research leans","Una balanza muestra hacia qué lado se inclinan los estudios de hoy","Une balance montre de quel côté penchent les études actuelles"]]},
{"g":0,"k":"misterios","sc":1,"t":["Mistérios sem Resposta","Unsolved Mysteries","Misterios sin Respuesta","Mystères sans réponse"],
"p":["Aviões, navios e exploradores que sumiram, cidades que ninguém achou, escritas que ninguém lê.","Planes, ships and explorers that vanished, cities no one has found, writing no one can read.","Aviones, barcos y exploradores que desaparecieron, ciudades que nadie encontró, escrituras que nadie lee.","Des avions, des navires et des explorateurs disparus, des villes introuvables, des écritures que personne ne lit."],
"b":[["Amelia Earhart, Percy Fawcett, a Pedra do Ingá","Amelia Earhart, Percy Fawcett, the Ingá Stone","Amelia Earhart, Percy Fawcett, la Piedra de Ingá","Amelia Earhart, Percy Fawcett, la pierre d’Ingá"],["O que se sabe, o que se supõe e o que já caiu","What is known, what is supposed and what has been ruled out","Lo que se sabe, lo que se supone y lo que ya se descartó","Ce que l’on sait, ce que l’on suppose et ce qui a été écarté"],["E o que falta para resolver cada caso","And what it would take to solve each case","Y lo que falta para resolver cada caso","Et ce qu’il faudrait pour résoudre chaque affaire"]]},
{"g":0,"k":"sobreviventes","sc":1,"t":["Sobreviventes","Survivors","Sobrevivientes","Survivants"],
"p":["Gente que ficou sem barco, sem avião ou sem caminho, e voltou viva.","People who were left without a boat, a plane or a way out, and came back alive.","Gente que se quedó sin barco, sin avión o sin camino, y volvió con vida.","Des gens restés sans bateau, sans avion ou sans chemin, et revenus vivants."],
"b":[["O que deu errado e o que cada pessoa fez","What went wrong and what each person did","Qué salió mal y qué hizo cada persona","Ce qui a mal tourné et ce que chacun a fait"],["O que fica de lição para quem viaja","What travellers can learn from it","Qué lección queda para quien viaja","Ce que les voyageurs peuvent en retenir"],["Fatos conferidos em fontes, nada inventado","Facts checked against sources, nothing made up","Hechos verificados en fuentes, nada inventado","Des faits vérifiés, rien d’inventé"]]}]
novos2=[
{"g":2,"k":"lives","sc":1,"t":["WASlives","WASlives","WASlives","WASlives"],
"p":["As conversas ao vivo de 2020 com quem escala, navega, mergulha, pedala e cuida da natureza, reunidas pela primeira vez.","The live conversations of 2020 with people who climb, sail, dive, cycle and care for nature, together for the first time.","Las conversaciones en vivo de 2020 con quienes escalan, navegan, bucean, pedalean y cuidan la naturaleza, reunidas por primera vez.","Les conversations en direct de 2020 avec celles et ceux qui grimpent, naviguent, plongent, pédalent et protègent la nature, réunies pour la première fois."],
"b":[["Mais de 100 conversas gravadas, em português","More than 100 recorded conversations, in Portuguese","Más de 100 conversaciones grabadas, en portugués","Plus de 100 conversations enregistrées, en portugais"],["Busca por nome, assunto e categoria","Search by name, subject and category","Búsqueda por nombre, tema y categoría","Recherche par nom, sujet et catégorie"],["Com as artes originais de cada encontro","With the original artwork for the conversations","Con las piezas gráficas originales de los encuentros","Avec les visuels originaux des rencontres"]]}]
d=lambda L:''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+',\n' for x in L)
a='{"g":0,"k":"andrich2"'; assert s.count(a)==1; s=s.replace(a,d(novos0)+a)
a='{"g":2,"k":"filmes"'; assert s.count(a)==1; s=s.replace(a,d(novos2)+a)
grava(f'v1/teaser/teaser-{V}.js',s)
for x in('head','footer'): grava(f'ferramentas/teaser/{x}-{V}.html',le(f'ferramentas/teaser/{x}-{A}.html').replace(f'teaser-{A}.js',f'teaser-{V}.js').replace(f'v{A}',f'v{V}'))
