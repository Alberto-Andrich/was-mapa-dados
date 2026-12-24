"""Gera dossies/conferencia-seguranca/SOCOTRA-REPORTAGEM-FINAL-2026-12-24.md. O texto antigo vem do Webflow (só leitura, 24/12/2026) em nos-socotra.json; se um trecho não casar, para."""
import json,re,os,sys
sys.dont_write_bytecode=True
AQUI=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(AQUI,'..','..','..','dossies','conferencia-seguranca')
R=json.load(open(AQUI+'/nos-socotra.json',encoding='utf8')); LG=['pt','en','es','fr']; IX={k[-6:]:k for k in R['pt']}
sp=lambda s:s.replace('\xa0',' ').replace('\u202f',' ')
def txt(n,l): return sp(R[l][IX[n]])
def fr(s): s=re.sub(r' (?=[:;?!»])','\xa0',s).replace('« ','«\xa0'); return re.sub(r'(?<=\d) (?=\d{3}\b)','\xa0',s)
# trechos do rascunho, lidos do arquivo: seção -> língua -> (antigo, novo)
RAS=open(D+'/SOCOTRA-REPORTAGEM-2026-12-24.md',encoding='utf8').read()
def ras(sec):
    m=re.search(r'^### %s .*?(?=^### |^## |\Z)'%re.escape(sec),RAS,re.M|re.S)[0]
    return {l:tuple(re.search(r'^- \*\*%s, %s:\*\* (.*)$'%(l,k),m,re.M)[1].replace('**','') for k in('antigo','novo')) for l in LG}
SAI=[]   # (onde, no, {lg:(antigo,novo)}, nota)
def frag(onde,no,F,nota=''):   # troca um trecho dentro do nó; mostra o nó inteiro
    r={}
    for i,l in enumerate(LG):
        a,b=F[l] if isinstance(F,dict) else F[i]; t=txt(no,l); a=sp(a).strip(); q=t.replace("’","'"); c=q.count(a.replace("’","'")); assert c==1,(onde,l,c,a[:80],t[:200])
        p=q.index(a.replace("’","'")); n=re.sub(r'  +',' ',(t[:p]+b+t[p+len(a):])).strip(); r[l]=(t,n)
    SAI.append((onde,no,r,nota))
def todo(onde,no,N,nota=''): SAI.append((onde,no,{l:(txt(no,l),N[i]) for i,l in enumerate(LG)},nota))
def partes(sec,k): return {l:(a.split(' // ')[k],b.split(' // ')[k]) for l,(a,b) in ras(sec).items()}
def so(sec,k,sepa): return {l:(a.split(sepa)[k].strip(),b.split(sepa)[k].strip()) for l,(a,b) in ras(sec).items()}
x=ras('3.1'); x['es']=(x['es'][0],x['es'][1].replace('Empiece','Empieza')); frag('Abertura, terceiro parágrafo','1fdd18',x,'manter o link do Iêmen, se houver')
frag('Quadro de dados, rótulo','1fdd37',so('3.2',0,'|')); frag('Quadro de dados, valor','1fdd39',so('3.2',1,'|'))
frag('Menu','1fdd5c',so('3.3',0,'·'),'o endereço #lugares fica'); frag('Menu','1fdd64',so('3.3',1,'·'),'o endereço #como-ir fica')
x=ras('3.4'); 
frag('Mapas','5cea7a',x)
frag('Dragoeiro, último parágrafo','0a0a19',ras('3.6')); frag('Abutre-do-egito, linha pequena','a1d251',ras('3.7'))
frag('No mar','a1d27b',partes('3.8',0)); frag('No mar, segundo parágrafo','a1d27d',partes('3.8',1))
frag('Lugares, título','f12acb',partes('3.9',0)); frag('Lugares, abertura','f12acd',partes('3.9',1))
C={'pt':'Português','en':'English','es':'Español','fr':'Français'}; TB={}
for l in LG:
    m=re.search(r'\*\*%s\*\*\n\n(\|.*?)\n\n'%C[l],RAS,re.S)[1]; TB[l]=[[c.strip() for c in r.strip('|').split('|')] for r in m.split('\n')[2:]]
NO=['f12ad1','f12ad5','f12adb','f12ae5','f12ae9','f12aef','f12af9','f12afd','f12b07','f12b11','f12b1b']
for k,no in enumerate(NO): frag('Cartão '+TB['pt'][k][0],no,{l:(TB[l][k][1],'' if TB[l][k][2]=='(sai)' else TB[l][k][2]) for l in LG})
todo('O povo soqotri, último parágrafo (NOVO: faltava no rascunho)','233542',(
 'A vida é simples e hospitaleira. A população é muçulmana e conservadora: as mulheres raramente aparecem para estranhos, e fotografá-las é proibido.',
 'Life is simple and hospitable. The population is Muslim and conservative: women rarely show themselves to strangers, and photographing them is forbidden.',
 'La vida es sencilla y hospitalaria. La población es musulmana y conservadora: las mujeres rara vez se muestran ante extraños, y está prohibido fotografiarlas.',
 'La vie est simple et hospitalière. La population est musulmane et conservatrice : les femmes se montrent rarement aux étrangers, et il est interdit de les photographier.'),'o texto antigo falava de guias que levam visitantes para o chá')
x=ras('3.11'); N311=('As viagens organizadas recomeçaram em outubro de 2026, contra o aviso dos governos. No fim daquele mês, o voo entre a ilha e o resto do Iêmen foi cancelado por duas semanas seguidas.','Organized trips resumed in October 2026, against government advice. At the end of that month, the flight between the island and the rest of Yemen was cancelled two weeks running.','Los viajes organizados se reanudaron en octubre de 2026, en contra del aviso de los gobiernos. A finales de ese mes, el vuelo entre la isla y el resto de Yemen se canceló dos semanas seguidas.','Les voyages organisés ont repris en octobre 2026, contre l’avis des États. À la fin de ce mois, le vol entre l’île et le reste du Yémen a été annulé deux semaines de suite.')
frag('Socotra hoje, terceiro parágrafo','4b223e',{l:(x[l][0],N311[i]) for i,l in enumerate(LG)},'o rascunho dizia “agências voltaram a vender”; a fonte só diz que as viagens recomeçaram')
todo('Caixa “Avisos oficiais”','4b2242',(
 '**Avisos oficiais (conferidos em 24 de dezembro de 2026).** Estados Unidos, Reino Unido, Canadá, Austrália e França pedem para não viajar ao Iêmen, e todos citam Socotra. Os Estados Unidos falam em terrorismo, distúrbios, crime, riscos de saúde, sequestro e minas (23 de outubro de 2026). O Reino Unido vê choques ocasionais entre grupos rivais na ilha (10 de dezembro de 2026). Viajar contra o aviso pode anular o seguro. Confira também o Itamaraty.',
 '**Official advisories (checked on 24 December 2026).** The United States, the United Kingdom, Canada, Australia and France say not to travel to Yemen, and all of them name Socotra. The United States cites terrorism, unrest, crime, health risks, kidnapping and landmines (23 October 2026). The United Kingdom reports occasional clashes between rival groups on the island (10 December 2026). Traveling against the advice can void your insurance. Check your own government’s advice too.',
 '**Avisos oficiales (verificados el 24 de diciembre de 2026).** Estados Unidos, Reino Unido, Canadá, Australia y Francia piden no viajar a Yemen, y todos citan Socotra. Estados Unidos habla de terrorismo, disturbios, delincuencia, riesgos de salud, secuestro y minas (23 de octubre de 2026). El Reino Unido señala choques ocasionales entre grupos rivales en la isla (10 de diciembre de 2026). Viajar en contra del aviso puede anular el seguro. Consulta también el aviso de tu gobierno.',
 '**Avis officiels (vérifiés le 24 décembre 2026).** Les États-Unis, le Royaume-Uni, le Canada, l’Australie et la France demandent de ne pas se rendre au Yémen, et tous citent Socotra. Les États-Unis parlent de terrorisme, de troubles, de criminalité, de risques sanitaires, d’enlèvements et de mines (23 octobre 2026). Le Royaume-Uni signale des heurts occasionnels entre groupes rivaux sur l’île (10 décembre 2026). Voyager contre l’avis officiel peut annuler votre assurance. Consultez aussi les autorités de votre pays.'),'o rascunho dizia “conflito”; a página dos EUA diz “unrest” (distúrbios)')
frag('Socotra hoje, último parágrafo','4b2244',ras('3.13'))
todo('Seção #como-ir, título','f86aac',('Por que não ir agora','Why not to go now','Por qué no ir ahora','Pourquoi ne pas y aller maintenant'))
def cart(nome,ns,N,nota=''):
    for k,(no,q) in enumerate(zip(ns,('linha pequena','título','texto'))): todo(f'Cartão {nome}, {q}',no,[n[k] for n in N],nota if k==2 else '')
cart('“Voo”',('f86aae','f86ab0','f86ab2'),(
 ('Voos que param','Voo','Em janeiro de 2026, o aeroporto fechou e cerca de 600 turistas ficaram presos na ilha. No fim de maio, os voos pararam por falta de combustível. O Reino Unido avisa que pode haver novos cancelamentos.'),
 ('Flights that stop','Flights','In January 2026 the airport closed and about 600 tourists were stranded on the island. In late May, flights stopped for lack of fuel. The United Kingdom warns of possible flight cancellations.'),
 ('Vuelos que se detienen','Vuelo','En enero de 2026, el aeropuerto cerró y unos 600 turistas quedaron atrapados en la isla. A finales de mayo, los vuelos se detuvieron por falta de combustible. El Reino Unido avisa de que puede haber nuevas cancelaciones.'),
 ('Des vols qui s’arrêtent','Vol','En janvier 2026, l’aéroport a fermé et quelque 600 touristes sont restés bloqués sur l’île. Fin mai, les vols se sont arrêtés faute de carburant. Le Royaume-Uni prévient que d’autres annulations sont possibles.')))
cart('“Visto e agência”',('f86ab6','f86ab8','f86aba'),(
 ('Vistos sem validade','Visto','Os Estados Unidos alertam que empresas de fora do Iêmen vendem viagens a Socotra com “vistos” que não valem e põem o turista em perigo e em risco legal. Só o governo do Iêmen pode emitir o visto.'),
 ('Invalid visas','Visa','The United States warns that companies outside Yemen sell trips to Socotra with “visas” that are not valid and put tourists in danger and at legal risk. Only the government of Yemen can issue a visa.'),
 ('Visados sin validez','Visado','Estados Unidos alerta de que empresas de fuera de Yemen venden viajes a Socotra con “visados” que no son válidos y ponen al turista en peligro y en riesgo legal. Solo el gobierno de Yemen puede emitir el visado.'),
 ('Des visas sans valeur','Visa','Les États-Unis préviennent que des sociétés hors du Yémen vendent des voyages à Socotra avec des « visas » qui ne sont pas valables et exposent le touriste au danger et à un risque juridique. Seul le gouvernement du Yémen peut délivrer le visa.')))
cart('“Quando ir” (vira “Socorro”)',('f86abe','f86ac0','f86ac2'),(
 ('Sem ajuda para sair','Socorro','Os Estados Unidos dizem que não podem ajudar seus cidadãos em Socotra. O Reino Unido diz que não pode ajudar a sair e que não há plano de retirada.'),
 ('No help to leave','Assistance','The United States says it cannot help its citizens on Socotra. The United Kingdom says it cannot help people leave and has no evacuation procedures.'),
 ('Sin ayuda para salir','Auxilio','Estados Unidos dice que no puede ayudar a sus ciudadanos en Socotra. El Reino Unido dice que no puede ayudar a salir y que no hay plan de evacuación.'),
 ('Aucune aide pour partir','Secours','Les États-Unis disent ne pas pouvoir aider leurs citoyens à Socotra. Le Royaume-Uni dit ne pas pouvoir aider à partir et n’a pas de procédure d’évacuation.')))
cart('“Saúde e seguro”',('f86ace','f86ad0','f86ad2'),(
 ('Atendimento limitado','Saúde','O hospital principal ficou parado e só voltou a funcionar em fevereiro de 2026, pago pela Arábia Saudita. Um caso grave depende de avião, e não conhecemos serviço de resgate aéreo na ilha.'),
 ('Limited care','Health','The main hospital was out of service and only reopened in February 2026, paid for by Saudi Arabia. A serious case depends on a plane, and we know of no air rescue service on the island.'),
 ('Atención limitada','Salud','El hospital principal estuvo parado y solo volvió a funcionar en febrero de 2026, pagado por Arabia Saudí. Un caso grave depende de un avión, y no conocemos ningún servicio de rescate aéreo en la isla.'),
 ('Des soins limités','Santé','L’hôpital principal a cessé de fonctionner et n’a rouvert qu’en février 2026, payé par l’Arabie saoudite. Un cas grave dépend d’un avion, et nous ne connaissons aucun service de secours aérien sur l’île.')),'a fonte aberta (Asharq Al-Awsat, 04/02/2026) confirma a volta e quem paga, não o mês em que parou')
todo('Caixa “Antes de comprar”','f86b04',(
 '**Quando isso mudar.** Esta reportagem não ensina a ir a Socotra enquanto os governos pedirem para não viajar. [Veja o guia de Socotra](/destinations/socotra), com a situação atual e outras ilhas de natureza única.',
 '**When this changes.** This story will not explain how to get to Socotra while governments say not to travel. [See our Socotra guide](/en/destinations/socotra) for the current situation and other islands with unique nature.',
 '**Cuando esto cambie.** Este reportaje no enseña a llegar a Socotra mientras los gobiernos pidan no viajar. [Mira la guía de Socotra](/es/destinations/socotra), con la situación actual y otras islas de naturaleza única.',
 '**Quand cela changera.** Ce reportage n’explique pas comment aller à Socotra tant que les États demandent de ne pas s’y rendre. [Voir le guide de Socotra](/fr/destinations/socotra), avec la situation actuelle et d’autres îles à la nature unique.'))
frag('Linha do tempo, data','78c422',so('3.15',0,'|')); frag('Linha do tempo, texto','78c424',so('3.15',1,'|'))
frag('Crédito do texto','014400',(('novembro de 2026','novembro de 2026, atualizado em dezembro de 2026'),('November 2026','November 2026, updated December 2026'),('noviembre de 2026','noviembre de 2026, actualizado en diciembre de 2026'),('novembre 2026','novembre 2026, mis à jour en décembre 2026')))
o=[]; w=o.append
w('''# Socotra, a grande reportagem: versão final, com segunda leitura (24/12/2026)

**Nada foi aplicado.** Página fixa /world/socotra, id 6b0758ef3ca17c7561d8f6c0. Esta versão vale no lugar de SOCOTRA-REPORTAGEM-2026-12-24.md. Quem leu não escreveu o rascunho.
O texto antigo de cada troca foi lido no próprio Webflow em 24/12 (só leitura) e casa letra por letra. O código de 6 letras é o fim do id do elemento.

## 1. O que a segunda leitura mudou no rascunho
1. **Convite que faltava na Home.** O painel de Socotra termina em “e como chegar lá hoje”, nas 4 línguas (parte 6).
2. **Convite que faltava nos dados para o Google.** Em português eles dizem “um guia prático para viajar em 2026 e 2027” (parte 2).
3. **Convite que faltava no texto.** “Os guias costumam levar os visitantes para tomar chá” (parágrafo do povo soqotri).
4. **“Conflito” virou “distúrbios”.** A página dos Estados Unidos lista terrorismo, distúrbios, crime, saúde, sequestro e minas.
5. **Hospital.** A fonte aberta confirma que voltou a funcionar em fevereiro de 2026, pago pela Arábia Saudita. Não confirma que parou em janeiro. Texto ajustado.
6. **Reino Unido.** O que ele diz é que não pode ajudar a **sair** da ilha. O aviso do topo dizia “não podem ajudar quem estiver na ilha” para os dois países. Separado.
7. **França.** O endereço do rascunho abre uma cópia velha, de 2024. O certo está na tabela, com data de 15/09/2026.
8. **Espanhol com tuteio.** O rascunho usava “usted”. A parte 5 lista o que sobra na página.

## 2. Fontes oficiais, reabertas em 24/12
| Governo | O que diz de Socotra | Data |
|---|---|---|
| [Estados Unidos](https://travel.state.gov/en/international-travel/travel-advisories/yemen.html) | Nível 4, não viaje, com Socotra. “Vistos” de empresas de fora não valem. Não pode ajudar na ilha | 23/10/2026; cópia de 24/12 |
| [Reino Unido](https://www.gov.uk/foreign-travel-advice/yemen) | Contra toda viagem, com Socotra. Não ajuda a sair, sem plano de retirada. Choques ocasionais entre grupos | 10/12/2026; valia em 21/12 |
| [Canadá](https://travel.gc.ca/destinations/yemen) | Evite toda viagem, com Socotra. Situação instável, choques ocasionais | 13/10/2026; cópia de 23/12 |
| [Austrália](https://www.smartraveller.gov.au/destinations/middle-east/yemen) | Não viaje, com Socotra. A maioria dos seguros australianos não cobre | a página não mostra data |
| [França](https://www.diplomatie.gouv.fr/fr/information-par-pays/yemen/conseils-aux-voyageurs-securite) | País todo em vermelho, com Socotra: sequestro e pirataria; volta sem garantia | 15/09/2026; cópia de 23/12 |

Também reabertas: [falta de combustível](https://www.yemenmonitor.com/en/Details/ArtMID/908/ArticleID/172955) (01/06/2026), [voo cancelado duas semanas](https://en.almahriah.net/reports/socotras-isolation-suspended-flights-rising-costs) (01/11/2026) e [hospital](https://english.aawsat.com/node/5237330) (04/02/2026).

## 3. Descrições e dados para o Google
''')
SEO=re.search(r'### Descrição para o Google.*?(?=Antigo ao compartilhar)',RAS,re.S)[0]
META={'SEO':('Socotra, no Iêmen: dragoeiros, plantas que só existem ali, a caverna de Hoq, o povo soqotri, mapa da WAS e como ir com segurança em 2026 e 2027.','Dragon trees, endemic plants and wildlife, Hoq Cave and the Soqotri people, plus a practical 2026–2027 guide to reaching Socotra, Yemen. A WAS feature story.','Dragos, plantas y fauna endémicas, la cueva de Hoq y el pueblo soqotri, con una guía práctica 2026–2027 para llegar a Socotra, Yemen. Gran reportaje de la WAS.','Socotra, au Yémen : dragonniers, plantes uniques au monde, la grotte de Hoq, le peuple soqotri, carte de la WAS et comment s’y rendre en sécurité en 2026-27.'),
'OG':('A ilha mais estranha do planeta: dragoeiros, árvores-garrafa, 2 mil anos de navegantes e o que um aventureiro precisa saber para ir hoje.','The strangest island on the planet: dragon trees, bottle trees, 2,000 years of seafarers and what an adventurer needs to know to go today.','La isla más extraña del planeta: dragos, árboles botella, 2.000 años de navegantes y lo que un aventurero necesita saber para ir hoy.','L’île la plus étrange de la planète : dragonniers, arbres-bouteilles, 2 000 ans de navigateurs et ce qu’un aventurier doit savoir pour y aller aujourd’hui.')}
nov=re.findall(r'^- \*\*(pt|en|es|fr)\*\* \(\d+ caracteres\): (.*)$',SEO,re.M); assert len(nov)==8
for nome,k,ns in(('Descrição para o Google (SEO)','SEO',nov[:4]),('Descrição ao compartilhar (Open Graph)','OG',nov[4:])):
    w(f'### {nome}')
    for i,l in enumerate(LG): assert ns[i][0]==l and len(ns[i][1])<=160; w(f'- **{l}, antigo:** {META[k][i]}\n- **{l}, novo:** {ns[i][1]}')
    w('')
w('''### Dados para o Google (JSON-LD), só em português
As outras três línguas não têm descrição ali. Trocar também dateModified para o dia da gravação.
- **antigo:** Grande reportagem da World Adventure Society sobre Socotra, no Iêmen: o dragoeiro e as plantas únicas, os bichos, a caverna de Hoq, o povo soqotri e um guia prático para viajar em 2026 e 2027.
- **novo:** Grande reportagem da World Adventure Society sobre Socotra, no Iêmen: o dragoeiro e as plantas únicas, os bichos, a caverna de Hoq, o povo soqotri e por que os governos pedem para não viajar à ilha.

## 4. Trocas no texto da página, na ordem

### Aviso novo no topo
Entre o botão “Compartilhar” e a foto de abertura, na mesma caixa de “Avisos oficiais” (ds-note). É elemento novo.
- **pt:** **Não viaje a Socotra agora.** Os Estados Unidos mantêm o Iêmen no nível 4, “não viaje” (23 de outubro de 2026), e o Reino Unido desaconselha qualquer viagem ao país (10 de dezembro de 2026). Os dois citam Socotra. Os Estados Unidos avisam que não podem ajudar na ilha, e o Reino Unido, que não pode ajudar a sair. Em janeiro de 2026, cerca de 600 turistas ficaram presos ali. Esta reportagem conta a ilha para quem lê de longe. [Veja a situação no guia de Socotra](/destinations/socotra).
- **en:** **Do not travel to Socotra now.** The United States keeps Yemen at level 4, “do not travel” (23 October 2026), and the United Kingdom advises against all travel to the country (10 December 2026). Both name Socotra. The United States warns that it cannot help anyone on the island, and the United Kingdom that it cannot help people leave. In January 2026, about 600 tourists were stranded there. This story is for reading about the island from afar. [See the situation in our Socotra guide](/en/destinations/socotra).
- **es:** **No viajes a Socotra ahora.** Estados Unidos mantiene a Yemen en el nivel 4, “no viajar” (23 de octubre de 2026), y el Reino Unido desaconseja cualquier viaje al país (10 de diciembre de 2026). Los dos citan Socotra. Estados Unidos avisa de que no puede ayudar en la isla, y el Reino Unido, de que no puede ayudar a salir. En enero de 2026, unos 600 turistas quedaron atrapados allí. Este reportaje cuenta la isla a quien la lee de lejos. [Mira la situación en la guía de Socotra](/es/destinations/socotra).
- **fr:** **Ne partez pas à Socotra maintenant.** Les États-Unis maintiennent le Yémen au niveau 4, « ne pas voyager » (23 octobre 2026), et le Royaume-Uni déconseille tout voyage dans le pays (10 décembre 2026). Les deux citent Socotra. Les États-Unis préviennent qu’ils ne peuvent aider personne sur l’île, et le Royaume-Uni qu’il ne peut pas aider à en partir. En janvier 2026, quelque 600 touristes y sont restés bloqués. Ce reportage raconte l’île à ceux qui la lisent de loin. [Voir la situation dans le guide de Socotra](/fr/destinations/socotra).
''')
for onde,no,r,nota in SAI:
    w(f'### {onde} · `{no}`'+(f'\n_{nota}_' if nota else ''))
    for l in LG: a,b=r[l]; w(f'- **{l}, antigo:** {a}\n- **{l}, novo:** {fr(b) if l=="fr" else b}')
    w('')
w('''### Primeiro mapa: imagem e legenda
A imagem tem as linhas de voo desenhadas. O certo é refazer sem elas. Até lá:
- **Texto alternativo (`fbceb4`), antigo:** Mapa da região de Socotra entre a Península Arábica e o Chifre da África, com a rota do voo de Jidá a Socotra e a volta com escala em Mukalla
- **Novo:** Mapa da região de Socotra entre a Península Arábica e o Chifre da África

A legenda não aparece na leitura por programa: trocar no Designer. Em inglês ela está em português hoje.
- **pt, antigo:** Socotra entre a Arábia e a África, e a rota do voo de Jidá.
- **pt, novo:** Socotra entre a Arábia e a África. As linhas mostram a ligação com Jidá, por onde saíram os turistas retidos em janeiro de 2026.
- **en, novo:** Socotra between Arabia and Africa. The lines show the link with Jeddah, through which the tourists stranded in January 2026 left.
- **es, antigo:** Socotra entre Arabia y África, y la ruta del vuelo desde Yeda.
- **es, novo:** Socotra entre Arabia y África. Las líneas muestran la conexión con Yeda, por donde salieron los turistas atrapados en enero de 2026.
- **fr, antigo:** Socotra entre l’Arabie et l’Afrique, et la route du vol depuis Djeddah.
- **fr, novo:** Socotra entre l’Arabie et l’Afrique. Les lignes montrent la liaison avec Djeddah, par où sont partis les touristes bloqués en janvier 2026.

### Apagar, nas 4 línguas
- Cartão “Dinheiro e comunicação”: `f86ac6`, `f86ac8`, `f86aca`.
- Cartão “Regras da ilha”: `f86ad6`, `f86ad8`, `f86ada`. A regra das plantas já está no texto do dragoeiro.
- Barra dos 12 meses: de `f86adf` a `f86af5`. Legenda das cores: `f86b00`.
- Fontes: `01440f` (socotra.guide) e `014412` (Minimalist Journeys, guia de viagem).

### Acrescentar às fontes
Os cinco avisos oficiais da parte 2 e as três notícias logo abaixo dela.

### Data
“Atualizado em 29 de nov. de 2026” passa para o dia da gravação, nas 4 línguas (não vi esse campo na leitura por programa).

## 5. Espanhol: “usted” que sobra na página
- `900f6d`: “Haga clic en una foto para ampliarla.” → “Haz clic en una foto para ampliarla.”
- `9fc9ee`: “Conozca el destino ›” → “Conoce el destino ›” (conferir os outros três cartões iguais)

## 6. Outros lugares que convidam a ir
| Onde | Arquivo ou elemento | Hoje | O que fazer |
|---|---|---|---|
| **Home, painel do rodízio** (faltava no rascunho) | Webflow, página 64deae254b5dc28b31804160, elemento `5bea82` | pt “…, e como chegar lá hoje.” · en “…, and how to get there today.” · es “…, y cómo llegar hoy.” · fr “…, et comment s’y rendre aujourd’hui.” | pt “…, e por que não é hora de ir.” · en “…, and why this is not the time to go.” · es “…, y por qué no es momento de ir.” · fr “…, et pourquoi ce n’est pas le moment d’y aller.” |
| Home, lista de reportagens | `v1/home/wasreportagenshome-1.1.8.js`, linha 125 (pt, en, es) e linha 142 (fr) | “…o que um aventureiro precisa saber para ir hoje” · “plus a practical guide to reaching Socotra” · “con una guía práctica para llegar” · “plus un guide pratique pour se rendre” | Texto “ao compartilhar” da parte 3, em versão nova 1.1.9 |
| “Continue lendo” (sugestões) | `v1/sugestoes/wassugestoes02.json`, linha 1 (coluna 199657, item `"s":"socotra"`) | o mesmo convite, com “guide 2026–2027” | O mesmo texto, em wassugestoes03.json, e o script que o lê |
| Territórios de Aventura | Webflow, página 6b0791630a3b807f6c9261bc, elemento `5f3a3c` | pt “…o povo soqotri e como viajar à ilha.” · en “…and how to travel to the island.” · es “…y cómo viajar a la isla.” · fr “…et comment se rendre sur l’île.” | pt “…o povo soqotri e por que não é hora de viajar à ilha.” · en “…and why this is not the time to travel to the island.” · es “…y por qué no es momento de viajar a la isla.” · fr “…et pourquoi ce n’est pas le moment de se rendre sur l’île.” |
| Mini-mapa da reportagem | `v1/mini/mini-mapa-v133.js`, linha 20 (colunas 1848157 a 1851320, chave `"mundo-was--socotra"`) | duas linhas de voo: “O único voo regular para a ilha é da Yemenia, de Jidá… às terças e quintas” e “Volta com escala em Mukalla” | Tirar as duas linhas em versão nova. O arquivo serve o site todo: testar outras páginas |
| Busca | `v1/busca/indice.json` | repete a descrição | Nada: atualiza sozinho |

Não convidam: menu, teaser (só cita o nome e a foto), livros, mosaico, Alerta WAS e “Antes de ir” (`v1/aviso/aviso-aventura-1.0.0.js`, linha 17, já inclui a reportagem). O rodízio (`rodizio-capas-2.2.7.js`, linha 102) sorteia a reportagem: pode seguir depois do aviso no topo.
Fora de Socotra: Territórios de Aventura anuncia Canaima só com “Salto Ángel, Monte Roraima e a Gran Sabana” (elemento `ae7423`), e o guia de Canaima diz para não ir.

## 7. O guia /destinations/socotra ensina a chegar?
Quase não. Ele abre a “Situação atual” com “Não viaje”, não traz roteiro, preço nem época, e a lista de lugares se chama “O que ver quando for possível”. Mas o resumo da página já diz “Os governos mandam não ir”, e a caixa forte só vem depois da foto e da abertura. Sobram pistas de caminho. Proposta, ainda fora da fila:
- **Tirar a frase da rota:** pt “A Yemenia mantém uma rota de Jidá, na Arábia Saudita, que constava na lista de 22 de dezembro.” · en “Yemenia keeps a route from Jeddah, in Saudi Arabia, which was on the list for 22 December.” · es “Yemenia mantiene una ruta desde Yeda, en Arabia Saudí, que figuraba en la lista del 22 de diciembre.” · fr “Yemenia garde une ligne depuis Djeddah, en Arabie saoudite, qui figurait sur la liste du 22 décembre.”
- **Tirar das fontes** o horário de voos (Almashhad) e, se houver outra fonte para hospital e resgate, os dois sites de viagem (socotra.guide e thisis-socotra.com).
- **Trocar** “conflito”, “conflicto” e “conflit” por “distúrbios”, “disturbios” e “troubles” na lista dos Estados Unidos. O inglês já está certo.
- **Subir a caixa “Não viaje a Socotra hoje”** para logo depois da linha pequena do cabeçalho, como nos outros guias.

## 8. Ordem para aplicar
1. A reportagem nas 4 línguas. Trocas de texto podem ir por programa; caixa do topo, cartões apagados e legenda do mapa pedem o Designer.
2. Publicar o espelho e conferir nos dois temas.
3. Home, sugestões, Territórios e mini-mapa.
4. Se não ficar pronta a tempo: ao menos o aviso do topo, as descrições e a seção “Como ir” fora.
''')
open(D+'/SOCOTRA-REPORTAGEM-FINAL-2026-12-24.md','w',encoding='utf8').write('\n'.join(o)); print(len(SAI),'trocas casadas nas 4 línguas')
