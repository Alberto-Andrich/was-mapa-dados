"""Revisão do guia Cabo Polonio (31/12/2026). Uso, na raiz: python3 -B ferramentas/cabo-polonio-2026-12-31/monta.py
Lê a cópia particular dos destinos (fora do repositório). Não grava no CMS."""
import gzip, hashlib, json, os, re
from html.parser import HTMLParser
D = os.path.dirname(os.path.abspath(__file__)); ID = '6b26a4d5148ae582fbce499d'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
COPIA = '/home/claude/backup-particular/destinos-itens-4-linguas-2026-12-31.json.gz'
DATA = '2026-12-31T15:00:00.000Z'
HOR = 'https://turismorocha.gub.uy/horarios-cabo-polonio'; FAR = 'https://turismorocha.gub.uy/atractivos/faros/faro-de-cabo-polonio'
def h(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def a(u, t): return f'<a href="{u}" class="dw-link" target="_blank" rel="noopener">{t}</a>'
T = {
'pt': [
 ('8 moradores', 'cerca de 70 (Ministério do Ambiente); 95 no censo de 2011', '128 moradores no censo de 2023; 95 no de 2011'),
 ('7 farol', 'o farol pode ser visitado de dia.', f'o farol pode ser visitado. Segundo o turismo de Rocha, abre de quinta a domingo, das 10h às 13h e das 14h às 17h; não é permitido a menores de 8 anos ({a(FAR, "veja os horários do farol")}).'),
 ('3 lobos, cartão', 'Observe de longe, sem descer até eles.', 'Observe de longe, sem descer até eles: é proibido entrar na zona de proteção dos lobos.'),
 ('11 água, trilha', 'Vá com água e de', 'Vá com água potável e de'),
 ('2 arroio', 'cruzar o arroio Valizas: pergunte na vila como atravessar naquele dia.', 'cruzar o arroio Valizas. Não atravesse a nado: pode ser muito perigoso. Use um dos barcos do lugar e pergunte na vila como atravessar naquele dia.'),
 ('6 caminhão', ' em cerca de 30 minutos, em horários fixos.', f', em horários fixos. A viagem leva de 20 a 30 minutos ({a(HOR, "veja a tabela de horários")}).'),
 ('5 crianças', 'por pessoa, grátis para menores de 5 anos, e o estacionamento, 350 pesos por dia para carros.', 'por pessoa, e o estacionamento, 350 pesos por dia para carros. Crianças de até 5 anos, inclusive, não pagam a passagem.'),
 ('3 lobos, segurança', 'defendem os filhotes. Não os alimente.', 'defendem os filhotes. É proibido entrar na zona de proteção dos lobos, para visitantes e animais de estimação. Não toque, não alimente nem tente socorrer animal silvestre, nem doente ou morto.'),
 ('4 bandeiras', 'amarela pede cuidado e verde libera. Sem salva-vidas, fique fora da água.', 'amarela pede cuidado e verde libera, mas não elimina o risco. Preta com raio branco: saia da praia, há tempestade elétrica. Vermelha com cruz verde: banho proibido por risco sanitário. Bandeirinha vermelha na beira: pedras submersas ou corrente de retorno, não entre ali. Sem salva-vidas, fique fora da água.'),
 ('11 água, segurança', 'leve água, chapéu e protetor solar e não ande perdido na neblina.', 'leve água potável, chapéu e protetor solar e não ande perdido na neblina. A vila não tem água encanada, segundo o turismo de Rocha.'),
 ('1 emergência', 'Se não completar, tente 02911.', 'Ligue direto, sem prefixo, ou use o aplicativo 911.'),
 ('9 tartaruga', 'como o sapinho-de-Darwin e a tartaruga-de-couro, e passam', 'como o sapinho-de-Darwin e o cágado Acanthochelys spixii, de água doce, chamado ali de tortuga de canaleta, e passam'),
 ('fontes: data', 'Avisos e regras de segurança conferidos em 24 de dezembro de 2026.', 'Avisos e regras de segurança conferidos em 24 de dezembro de 2026. Emergência, travessia do arroio, caminhão, farol, moradores, bandeiras, água e fauna revistos em 31 de dezembro de 2026.'),
 ('8 fontes: ministério', '(espécies, cerca de 70 moradores)', '(espécies)')],
'en': [
 ('8 moradores', 'about 70 (Ministry of the Environment); 95 in the 2011 census', '128 residents in the 2023 census; 95 in the 2011 one'),
 ('7 farol', 'the lighthouse can be visited by day.', f'the lighthouse can be visited. According to Rocha tourism, it opens Thursday to Sunday, 10 am to 1 pm and 2 pm to 5 pm; children under 8 are not allowed ({a(FAR, "see the lighthouse hours")}).'),
 ('3 lobos, cartão', 'Watch from a distance, without climbing down to them.', 'Watch from a distance, without climbing down to them: entering the sea lion protection zone is prohibited.'),
 ('11 água, trilha', 'Take water and, ideally,', 'Take drinking water and, ideally,'),
 ('2 arroio', 'cross the Valizas stream: ask in the village how to cross that day.', 'cross the Valizas stream. Do not swim across: it can be very dangerous. Use one of the local boats and ask in the village how to cross that day.'),
 ('6 caminhão', 'in about 30 minutes, on a timetable.', f'in 20 to 30 minutes, on a timetable ({a(HOR, "see the timetable")}).'),
 ('5 crianças', 'per person, free for children under 5, and parking cost 350 pesos a day for cars.', 'per person, and parking cost 350 pesos a day for cars. Children up to and including 5 do not pay the fare.'),
 ('3 lobos, segurança', 'defend their pups. Do not feed them.', 'defend their pups. Entering the sea lion protection zone is prohibited, for visitors and pets. Do not touch, feed or try to rescue any wild animal, not even a sick or dead one.'),
 ('4 bandeiras', 'yellow means caution and green means you can swim. With no lifeguard, stay out of the water.', 'yellow means caution and green means you can swim, but it does not remove the risk. Black with a white lightning bolt: leave the beach, there is an electrical storm. Red with a green cross: no swimming because of a health risk. A small red flag at the water’s edge: submerged rocks or a rip current, do not go in there. With no lifeguard, stay out of the water.'),
 ('11 água, segurança', 'carry water, a hat and sunscreen, and do not wander off in fog.', 'carry drinking water, a hat and sunscreen, and do not wander off in fog. The village has no running water, according to Rocha tourism.'),
 ('1 emergência', 'If it does not connect, try 02911.', 'Dial it directly, with no prefix, or use the 911 app.'),
 ('9 tartaruga', 'such as Darwin’s toad and the leatherback turtle, and migratory', 'such as Darwin’s toad and the freshwater turtle Acanthochelys spixii, known there as tortuga de canaleta, and migratory'),
 ('fontes: data', 'Safety advice and rules checked on 24 December 2026.', 'Safety advice and rules checked on 24 December 2026. Emergency number, stream crossing, truck, lighthouse, residents, flags, water and wildlife revised on 31 December 2026.'),
 ('8 fontes: ministério', '(species, about 70 residents)', '(species)')],
'es': [
 ('8 moradores', 'unos 70 (Ministerio de Ambiente); 95 en el censo de 2011', '128 habitantes en el censo de 2023; 95 en el de 2011'),
 ('7 farol', 'el faro se puede visitar de día.', f'el faro se puede visitar. Según el turismo de Rocha, abre de jueves a domingo, de 10 a 13 h y de 14 a 17 h; no se permite el acceso a menores de 8 años ({a(FAR, "mira los horarios del faro")}).'),
 ('3 lobos, cartão', 'Obsérvalos de lejos, sin bajar hasta ellos.', 'Obsérvalos de lejos, sin bajar hasta ellos: está prohibido entrar en la zona de protección de los lobos.'),
 ('11 água, trilha', 'Ve con agua y, mejor,', 'Ve con agua potable y, mejor,'),
 ('2 arroio', 'cruzar el arroyo Valizas: pregunta en el pueblo cómo cruzarlo ese día.', 'cruzar el arroyo Valizas. No lo cruces a nado: puede ser muy peligroso. Usa uno de los botes del lugar y pregunta en el pueblo cómo cruzarlo ese día.'),
 ('6 caminhão', ' en unos 30 minutos, con horarios fijos.', f', con horarios fijos. El viaje lleva de 20 a 30 minutos ({a(HOR, "mira la tabla de horarios")}).'),
 ('5 crianças', 'por persona, gratis para menores de 5 años, y el estacionamiento, 350 pesos por día para autos.', 'por persona, y el estacionamiento, 350 pesos por día para autos. Los niños de hasta 5 años, inclusive, no pagan el pasaje.'),
 ('3 lobos, segurança', 'defienden a sus crías. No les dé de comer.', 'defienden a sus crías. Está prohibido entrar en la zona de protección de los lobos, para visitantes y mascotas. No toques, no alimentes ni intentes socorrer a ningún animal silvestre, tampoco si está enfermo o muerto.'),
 ('4 bandeiras', 'amarilla pide cuidado y verde lo permite. Sin guardavidas, quédate fuera del agua.', 'amarilla pide cuidado y verde lo permite, pero no elimina el riesgo. Negra con rayo blanco: sal de la playa, hay tormenta eléctrica. Roja con cruz verde: baño prohibido por riesgo sanitario. Banderín rojo en la orilla: rocas sumergidas o corriente de retorno, no entres ahí. Sin guardavidas, quédate fuera del agua.'),
 ('11 água, segurança', 'lleva agua, sombrero y protector solar, y no se pierda en la niebla.', 'lleva agua potable, sombrero y protector solar, y no te pierdas en la niebla. El pueblo no tiene agua corriente, según el turismo de Rocha.'),
 ('1 emergência', 'Si no conecta, prueba con 02911.', 'Llama directo, sin prefijo, o usa la aplicación 911.'),
 ('9 tartaruga', 'como el sapito de Darwin y la tortuga laúd, y pasan', 'como el sapito de Darwin y la tortuga de canaleta (Acanthochelys spixii), de agua dulce, y pasan'),
 ('fontes: data', 'Avisos y reglas de seguridad verificados el 24 de diciembre de 2026.', 'Avisos y reglas de seguridad verificados el 24 de diciembre de 2026. Emergencias, cruce del arroyo, camión, faro, habitantes, banderas, agua y fauna revisados el 31 de diciembre de 2026.'),
 ('8 fontes: ministério', '(especies, unos 70 habitantes)', '(especies)')],
'fr': [
 ('8 moradores', 'environ 70 (ministère de l’Environnement) ; 95 au recensement de 2011', '128 habitants au recensement de 2023 ; 95 à celui de 2011'),
 ('7 farol', 'le phare se visite de jour.', f'le phare se visite. Selon l’office de tourisme de Rocha, il ouvre du jeudi au dimanche, de 10 h à 13 h et de 14 h à 17 h ; il est interdit aux moins de 8 ans ({a(FAR, "voir les horaires du phare")}).'),
 ('3 lobos, cartão', 'Observez-les de loin, sans descendre jusqu’à eux.', 'Observez-les de loin, sans descendre jusqu’à eux : il est interdit d’entrer dans leur zone de protection.'),
 ('11 água, trilha', 'Emportez de l’eau et, idéalement, quelqu’un qui connaît le chemin.', 'Emportez de l’eau potable et partez, idéalement, avec quelqu’un qui connaît le chemin.'),
 ('2 arroio', 'traverser le ruisseau Valizas : demandez au village comment passer ce jour-là.', 'traverser le ruisseau Valizas. Ne le traversez pas à la nage : cela peut être très dangereux. Prenez une des barques sur place et demandez au village comment passer ce jour-là.'),
 ('6 caminhão', 'en une trentaine de minutes, à heures fixes.', f'en 20 à 30 minutes, à heures fixes ({a(HOR, "voir le tableau des horaires")}).'),
 ('5 crianças', 'par personne, gratuit pour les moins de 5 ans, et le parking 350 pesos par jour pour une voiture.', 'par personne, et le parking 350 pesos par jour pour une voiture. Les enfants jusqu’à 5 ans inclus ne paient pas le trajet.'),
 ('3 lobos, segurança', 'défendent leurs petits. Ne les nourrissez pas.', 'défendent leurs petits. Il est interdit d’entrer dans leur zone de protection, pour les visiteurs comme pour les animaux de compagnie. Ne touchez pas, ne nourrissez pas et n’essayez pas de secourir un animal sauvage, même malade ou mort.'),
 ('4 bandeiras', 'vert, baignade possible. Sans sauveteur, restez hors de l’eau.', 'vert, baignade possible, mais le risque ne disparaît pas. Noir avec un éclair blanc : quittez la plage, il y a un orage. Rouge avec une croix verte : baignade interdite pour risque sanitaire. Petit drapeau rouge au bord de l’eau : rochers immergés ou courant de retour, n’entrez pas là. Sans sauveteur, restez hors de l’eau.'),
 ('11 água, segurança', 'emportez eau, chapeau et crème solaire, et ne vous égarez pas dans le brouillard.', 'emportez eau potable, chapeau et crème solaire, et ne vous égarez pas dans le brouillard. Le village n’a pas d’eau courante, selon l’office de tourisme de Rocha.'),
 ('1 emergência', 'Si l’appel ne passe pas, essayez le 02911.', 'Appelez directement, sans préfixe, ou utilisez l’application 911.'),
 ('9 tartaruga', 'comme le crapaud de Darwin et la tortue luth, et des', 'comme le crapaud de Darwin et la tortue d’eau douce Acanthochelys spixii, appelée sur place tortuga de canaleta, et des'),
 ('fontes: data', 'Avis et règles de sécurité vérifiés le 24 décembre 2026.', 'Avis et règles de sécurité vérifiés le 24 décembre 2026. Urgences, traversée du ruisseau, camion, phare, habitants, drapeaux, eau et faune revus le 31 décembre 2026.'),
 ('8 fontes: ministério', '(espèces, environ 70 habitants)', '(espèces)')]}
U = [('https://www.gub.uy/ministerio-interior/comunicacion/noticias/policia-rocha-informa-sus-telefonos-contacto', 'Polícia de Rocha: emergência 911, sem prefixo (17/8/2026)', 'Rocha Police: emergency number 911, no prefix (17/8/2026)', 'Policía de Rocha: emergencias 911, sin prefijo (17/8/2026)', 'Police de Rocha : urgences 911, sans préfixe (17/8/2026)'),
 ('https://turismorocha.gub.uy/atractivos/aventuras/caminata-al-cerro-de-la-buena-vista-desde-barra-de-valizas', 'Turismo Rocha: a travessia do arroio Valizas', 'Turismo Rocha: crossing the Valizas stream', 'Turismo Rocha: el cruce del arroyo Valizas', 'Turismo Rocha : la traversée du ruisseau Valizas'),
 (HOR, 'Turismo Rocha: horários e preços do caminhão e do estacionamento', 'Turismo Rocha: truck and parking timetable and prices', 'Turismo Rocha: horarios y precios del camión y del estacionamiento', 'Turismo Rocha : horaires et prix du camion et du parking'),
 (FAR, 'Turismo Rocha: visita ao farol', 'Turismo Rocha: visiting the lighthouse', 'Turismo Rocha: visita al faro', 'Turismo Rocha : visite du phare'),
 ('https://turismorocha.gub.uy/destinos/cabo-polonio', 'Turismo Rocha: Cabo Polonio (sem água encanada)', 'Turismo Rocha: Cabo Polonio (no running water)', 'Turismo Rocha: Cabo Polonio (sin agua corriente)', 'Turismo Rocha : Cabo Polonio (sans eau courante)'),
 ('https://impo.com.uy/bases/resoluciones-mvotma/SN20190220001-2019/8', 'IMPO: plano de manejo, art. 8.3 (zona de proteção dos lobos-marinhos)', 'IMPO: management plan, art. 8.3 (sea lion protection zone)', 'IMPO: plan de manejo, art. 8.3 (zona de protección de los lobos marinos)', 'IMPO : plan de gestion, art. 8.3 (zone de protection des lions de mer)'),
 ('https://www.gub.uy/ministerio-ambiente/politicas-y-gestion/hacer-frente-animal-enfermo', 'Ministério do Ambiente do Uruguai: animal silvestre doente ou morto (14/9/2023)', 'Uruguay Ministry of the Environment: sick or dead wild animals (14/9/2023)', 'Ministerio de Ambiente de Uruguay: animal silvestre enfermo o muerto (14/9/2023)', 'Ministère de l’Environnement de l’Uruguay : animal sauvage malade ou mort (14/9/2023)'),
 ('https://www.gub.uy/sistema-nacional-emergencias/comunicacion/publicaciones/preguntas-frecuentes-sobre-ahogamientos', 'Sistema Nacional de Emergências do Uruguai: as bandeiras das praias', 'Uruguay National Emergency System: beach flags', 'Sistema Nacional de Emergencias de Uruguay: las banderas de las playas', 'Système national d’urgence de l’Uruguay : les drapeaux des plages'),
 ('https://www.citypopulation.de/en/uruguay/towns/rocha/14928__cabo_polonio', 'City Population, com dados do INE: 128 moradores em 2023, 95 em 2011', 'City Population, with INE data: 128 residents in 2023, 95 in 2011', 'City Population, con datos del INE: 128 habitantes en 2023, 95 en 2011', 'City Population, d’après l’INE : 128 habitants en 2023, 95 en 2011'),
 ('https://szu.org.uy/lista-de-especies-reptiles/', 'Sociedade Zoológica do Uruguai: lista de répteis (tortuga de canaleta)', 'Zoological Society of Uruguay: list of reptiles (tortuga de canaleta)', 'Sociedad Zoológica del Uruguay: lista de reptiles (tortuga de canaleta)', 'Société zoologique de l’Uruguay : liste des reptiles (tortuga de canaleta)')]
FOTO = {'pt': '<p class="dw-small">Foto: Wikimedia Commons, com autor', 'en': '<p class="dw-small">Photo: Wikimedia Commons, with author', 'es': '<p class="dw-small">Foto: Wikimedia Commons, con autor', 'fr': '<p class="dw-small">Photo : Wikimedia Commons, avec auteur'}
for n, l in enumerate(LOC): T[l].append(('fontes novas', FOTO[l], ''.join(f'<p class="dw-small">{a(u[0], u[n+1])}</p>' for u in U) + FOTO[l]))
NB = '\u00a0'
def fr(c, x, y):  # o texto francês usa espaço inseparável antes de : ; ? ! em parte dos trechos
    n = lambda v: re.sub(' (?=[:;?!])', NB, v)
    return (x, y) if c.count(x) == 1 and NB not in c else (n(x) if c.count(n(x)) == 1 else x, n(y))
def troca(t, ps):
    for p in ps:
        assert t.count(p['antes']) == 1, (t.count(p['antes']), p['antes'][:90]); t = t.replace(p['antes'], p['depois'])
    return t
class E(HTMLParser):
    def __init__(s): super().__init__(); s.p = []; s.r = []
    def handle_starttag(s, t, k):
        if t not in ('img', 'br', 'hr', 'source'): s.p.append(t)
    def handle_endtag(s, t):
        if not s.p or s.p.pop() != t: s.r.append(t)
if __name__ == '__main__':
    base = {x['cmsLocaleId']: x['fieldData'] for x in json.load(gzip.open(COPIA)) if x['id'] == ID}
    # trava extra: a cópia = fila de 24/12 (seg-leitura2d-5) + etiquetas de 26/12 + galeria e links; nada depois mexeu neste guia
    ida, volta, tab = [], [], {}
    for l, k in LOC.items():
        c = base[k]['corpo']; ps = [dict(zip(('antes', 'depois'), fr(c, x, y) if l == 'fr' else (x, y))) for _, x, y in T[l]]; d = troca(c, ps)
        inv = [{'antes': p['depois'], 'depois': p['antes']} for p in reversed(ps)]; assert troca(d, inv) == c, l
        e = E(); e.feed(d); assert not e.p and not e.r, (l, e.p, e.r)
        assert '02911' not in d and 'utm_source' not in d and all('—' not in y for _, _, y in T[l])
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', d): json.loads(m)
        b = {'id': ID, 'cmsLocaleId': k, 'slug': 'cabo-polonio', 'lingua': l}
        ida.append({**b, 'antes_sha256': {'corpo': h(c), 'atualizado-em': h(base[k]['atualizado-em'])}, 'fieldData': {'atualizado-em': DATA}, 'trocas': ps})
        volta.append({**b, 'antes_sha256': {'corpo': h(d), 'atualizado-em': h(DATA)}, 'fieldData': {'atualizado-em': base[k]['atualizado-em']}, 'trocas': inv})
        print(l, len(c), '->', len(d), 'trocas', len(ps), 'html ok, volta ok')
    COL = '6b0837c81c01a8c7356ac72e'
    AV = 'PREPARADA em 31/12/2026, nada gravado. gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>; gravar só com PODE GRAVAR. Guia Cabo Polonio: revisão aprovada em 31/12/2026.'
    for f, it, av in (('ferramentas/cms/fila/cabo-polonio-revisao-1.json', ida, AV), (D + '/desfaz-cabo-polonio-revisao-1.json', volta, 'DESFAZ cabo-polonio-revisao-1. Só depois de ela ter sido gravada.')):
        json.dump({'colecao': COL, 'aviso': av, 'itens': it}, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
