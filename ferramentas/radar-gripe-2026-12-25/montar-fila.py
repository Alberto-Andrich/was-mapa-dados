"""Segunda leitura da gripe aviária: Radar, Volunteer Point e Grytviken (25/12/2026).
Parte do JSON do primeiro autor (intocado), aplica as correções da segunda leitura, monta as filas do gravar.py e prova por script.
Uso: python3 ferramentas/radar-gripe-2026-12-25/montar-fila.py   (sem rede, não grava no CMS, não toca em v1/)"""
import copy, gzip, json, os, re
from html.parser import HTMLParser
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
P, F = R + 'ferramentas/radar-gripe-2026-12-25/', R + 'ferramentas/cms/fila/'
LG = ['pt', 'en', 'es', 'fr']
LOC = dict(zip(LG, ['64deae2f4b5dc28b318084c2', '6b084c5316d65d07bf2c66dc', '6b084c5316d65d07bf2c66dd', '6b0db0cbbd280a2da6c9d11f']))
SLUG = 'bird-flu-subantarctic-wildlife'
A = json.load(open(R + 'dossies/conferencia-seguranca/gripe-aviaria-2026-12-25.json', encoding='utf-8'))
G = {s: {i['lingua']: copy.deepcopy(i) for i in A[s]['itens']} for s in ('radar', 'volunteer-point', 'grytviken')}
nb = lambda s: re.sub(r' (?=[:;?!%»])', '\u00a0', s)
def li(s): return '<li class="ds-li">' + s + '</li>'
def p(s): return '<p class="dw-p">' + s + '</p>'
def fonte(u, r): return f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{r}</a></p>'
def ajusta(s, i, pares):
    """troca um trecho dentro do 'depois' da troca i"""
    for l, (a, d) in zip(LG, pares):
        x = G[s][l]['trocas'][i]
        if l == 'fr': a, d = (a if a in x['depois'] else nb(a)), nb(d)
        assert x['depois'].count(a) == 1, (s, i, l, a, x['depois'].count(a)); x['depois'] = x['depois'].replace(a, d)
def inteiro(s, i, textos):
    for l, d in zip(LG, textos): G[s][l]['trocas'][i]['depois'] = nb(d) if l == 'fr' else d
def nova(s, onde, pares):
    for l, (a, d) in zip(LG, pares): G[s][l]['trocas'].append({'onde': onde, 'antes': a, 'depois': nb(d) if l == 'fr' else d})

# ---------- RADAR ----------
# 3. risco para pessoas: o que fazer com sintomas (guia das Malvinas 2026-27 e OMS)
ajusta('radar', 2, [
 ('Mesmo assim, não toque em animais doentes ou mortos.', 'Mesmo assim, não toque em animais doentes ou mortos. Se tiver sintomas respiratórios ou conjuntivite depois de contato com animais, procure um médico logo e conte onde esteve.'),
 ('Even so, do not touch sick or dead animals.', 'Even so, do not touch sick or dead animals. If you get respiratory symptoms or conjunctivitis after contact with animals, see a doctor right away and say where you have been.'),
 ('Aun así, no toques animales enfermos o muertos.', 'Aun así, no toques animales enfermos o muertos. Si tienes síntomas respiratorios o conjuntivitis después del contacto con animales, consulta a un médico de inmediato y di dónde estuviste.'),
 ('Ne touchez pas pour autant les animaux malades ou morts.', 'Ne touchez pas pour autant les animaux malades ou morts. En cas de symptômes respiratoires ou de conjonctivite après un contact avec des animaux, consultez vite un médecin et dites-lui où vous étiez.')])
# 4. quadro: nível 1 não é fechamento
ajusta('radar', 3, [
 ('duas áreas com restrição em vigor na lista de 4 de dezembro: Beaver Island e Fox Point, em Fitzroy', 'na lista de 4 de dezembro, duas áreas infectadas, com limpeza reforçada: Beaver Island e Fox Point, em Fitzroy'),
 ('two areas with restrictions in force on the 4 December list: Beaver Island and Fox Point, Fitzroy', 'on the 4 December list, two infected areas with stricter cleaning rules: Beaver Island and Fox Point, Fitzroy'),
 ('dos zonas con restricciones vigentes en la lista del 4 de diciembre: Beaver Island y Fox Point, en Fitzroy', 'en la lista del 4 de diciembre, dos zonas infectadas, con limpieza reforzada: Beaver Island y Fox Point, en Fitzroy'),
 ('deux zones soumises à des restrictions dans la liste du 4 décembre : Beaver Island et Fox Point, à Fitzroy', 'sur la liste du 4 décembre, deux zones infectées, avec un nettoyage renforcé : Beaver Island et Fox Point, à Fitzroy')])
# 5. onde está: nível 1, Cape Dolphin entra, Beauchene sai (o governo não permite turismo lá)
ajusta('radar', 4, [
 ('A revisão estava marcada para 30 de dezembro.', 'O nível 1 pede limpeza reforçada, e a lista não fala em fechamento. A revisão estava marcada para 30 de dezembro.'),
 ('The review was set for 30 December.', 'Level 1 calls for stricter cleaning, and the list does not mention closure. The review was set for 30 December.'),
 ('La revisión estaba prevista para el 30 de diciembre.', 'El nivel 1 pide una limpieza reforzada, y la lista no habla de cierre. La revisión estaba prevista para el 30 de diciembre.'),
 ('Le réexamen était fixé au 30 décembre.', 'Le niveau 1 demande un nettoyage renforcé, et la liste ne parle pas de fermeture. Le réexamen était fixé au 30 décembre.')])
ajusta('radar', 4, [
 (' A ilha Beauchene, fechada ao público na lista de setembro, não aparece na de dezembro, e não achamos o aviso de reabertura.', ' Também foi levantada, em 1º de dezembro, a das colônias de Cape Dolphin, que estavam fechadas ao público.'),
 (' Beauchene Island, closed to the public on the September list, does not appear on the December one, and we found no notice that it has reopened.', ' They were also lifted, on 1 December, at the Cape Dolphin colonies, which had been closed to the public.'),
 (' La isla Beauchene, cerrada al público en la lista de septiembre, no aparece en la de diciembre, y no encontramos el aviso de reapertura.', ' También se levantaron, el 1 de diciembre, las de las colonias de Cape Dolphin, que estaban cerradas al público.'),
 (' L’île Beauchene, fermée au public sur la liste de septembre, ne figure pas sur celle de décembre, et nous n’avons pas trouvé d’avis de réouverture.', ' Elles ont aussi été levées, le 1er décembre, pour les colonies de Cape Dolphin, qui étaient fermées au public.')])
ajusta('radar', 4, [('Também foi levantada, em 1º de dezembro, a das colônias', 'Também foram levantadas, em 1º de dezembro, as das colônias'), ('Macquarie and Campbell', 'Macquarie and Campbell'), ('Macquarie y Campbell', 'Macquarie y Campbell'), ('Macquarie et Campbell', 'Macquarie et Campbell')])
# 7. distâncias: 10 m é recomendação na Geórgia do Sul; nas Malvinas vale também para animal vulnerável
inteiro('radar', 6, [
 li('Distância: na Geórgia do Sul, pelo menos 5 metros de qualquer animal, vivo ou morto; o governo recomenda até 10 metros dos que parecem doentes. Nas Malvinas, o governo pede de 5 a 6 metros, e 10 metros onde há animais vulneráveis, suspeita ou caso confirmado. Na dúvida, fique a 10.'),
 li('Distance: in South Georgia, at least 5 metres from any animal, alive or dead; the government recommends up to 10 metres from any that look sick. In the Falklands, the government asks for 5 to 6 metres, and 10 metres where there are vulnerable animals or suspected or confirmed cases. If in doubt, stay 10 metres away.'),
 li('Distancia: en Georgia del Sur, al menos 5 metros de cualquier animal, vivo o muerto; el gobierno recomienda hasta 10 metros de los que parezcan enfermos. En las Malvinas, el gobierno pide de 5 a 6 metros, y 10 metros donde hay animales vulnerables, sospecha o casos confirmados. En caso de duda, quédate a 10.'),
 li('Distance : en Géorgie du Sud, au moins 5 mètres de tout animal, vivant ou mort ; le gouvernement recommande jusqu’à 10 mètres de ceux qui semblent malades. Aux Malouines, le gouvernement demande 5 à 6 mètres, et 10 mètres là où il y a des animaux vulnérables, une suspicion ou un cas confirmé. En cas de doute, restez à 10 mètres.')])
# 10. fontes: comunicado do MPI de 18/12 (é ele que diz H5N1, sem sintomas, sem mortes anormais)
MPI = 'https://www.mpi.govt.nz/biosecurity/pest-and-disease-threats-to-new-zealand/animal-disease-threats-to-new-zealand/h5-bird-flu/about-bird-flu-and-the-risk-to-nz'
MPI2 = 'https://www.mpi.govt.nz/news/media-releases/bird-flu-detected-in-a-single-bird-on-new-zealand-subantarctic-island'
ajusta('radar', 9, [(MPI, MPI2)] * 4)

# ---------- VOLUNTEER POINT ----------
# 1. permissão: telefone; os dias vão para "Quando ir", onde a pessoa planeja
inteiro('volunteer-point', 0, [
 li('Peça permissão antes de ir: o acesso a Volunteer Point depende sempre da autorização do dono da terra. Não siga viagem sem ela. O telefone, segundo o turismo oficial, é +500 32000. Atenção: fecha às terças e quartas, menos para navios de cruzeiro.'),
 li('Ask permission before going: access to Volunteer Point always depends on the landowner’s authorisation. Do not continue without it. The phone number, according to the official tourism site, is +500 32000. Note: it is closed on Tuesdays and Wednesdays, except for cruise ships.'),
 li('Pida permiso antes de ir: el acceso a Volunteer Point depende siempre de la autorización del dueño de la tierra. No siga sin ella. El teléfono, según el turismo oficial, es +500 32000. Atención: cierra martes y miércoles, salvo para los cruceros.'),
 li('Demandez l’autorisation avant d’y aller : l’accès à Volunteer Point dépend toujours de l’accord du propriétaire. Ne continuez pas sans elle. Le téléphone, selon l’office du tourisme, est le +500 32000. Attention : le site est fermé le mardi et le mercredi, sauf pour les navires de croisière.')])
# 2. gripe: Volunteer Lagoon com as palavras do governo; Beaver e Fox ficam só no Radar (uma lista para atualizar, não duas)
RAD = dict(zip(LG, ['/radar/' + SLUG, '/en/radar/' + SLUG, '/es/radar/' + SLUG, '/fr/radar/' + SLUG]))
a = lambda l, t: f'<a href="{RAD[l]}" class="dw-link">{t}</a>'
ajusta('volunteer-point', 1, [
 (' Beaver Island e Fox Point, em Fitzroy, seguiam como áreas infectadas, com revisão em 30 de dezembro. Até 25 de dezembro não achamos lista mais nova, e um lugar pode fechar em cima da hora, como a colônia vizinha de Volunteer Lagoon em novembro de 2025.',
  ' Até 25 de dezembro não achamos lista mais nova. Um lugar pode fechar em cima da hora: a colônia vizinha de Volunteer Lagoon teve o acesso restrito em novembro de 2025. A situação das outras áreas está no ' + a('pt', 'Radar WAS') + '.'),
 (' Beaver Island and Fox Point, Fitzroy, were still listed as infected areas, with a review on 30 December. As of 25 December we had found no newer list, and a site can close at short notice, as the nearby Volunteer Lagoon colony did in November 2025.',
  ' As of 25 December we had found no newer list. A site can close at short notice: access to the nearby Volunteer Lagoon colony was restricted in November 2025. For the other areas, see the ' + a('en', 'WAS Radar') + '.'),
 (' Beaver Island y Fox Point, en Fitzroy, seguían como zonas infectadas, con revisión el 30 de diciembre. Hasta el 25 de diciembre no encontramos una lista más nueva, y un sitio puede cerrar a última hora, como la colonia vecina de Volunteer Lagoon en noviembre de 2025.',
  ' Hasta el 25 de diciembre no encontramos una lista más nueva. Un sitio puede cerrar a última hora: la colonia vecina de Volunteer Lagoon tuvo el acceso restringido en noviembre de 2025. La situación de las otras zonas está en el ' + a('es', 'Radar WAS') + '.'),
 (' Beaver Island et Fox Point, à Fitzroy, restaient des zones infectées, avec un réexamen le 30 décembre. Au 25 décembre, nous n’avions pas trouvé de liste plus récente, et un site peut fermer au dernier moment, comme la colonie voisine de Volunteer Lagoon en novembre 2025.',
  ' Au 25 décembre, nous n’avions pas trouvé de liste plus récente. Un site peut fermer au dernier moment : l’accès à la colonie voisine de Volunteer Lagoon a été restreint en novembre 2025. Pour les autres zones, voyez le ' + a('fr', 'Radar WAS') + '.')])
ajusta('volunteer-point', 1, [
 ('Se tiver sintomas respiratórios depois de estar perto de aves doentes, procure', 'Se tiver sintomas respiratórios ou conjuntivite depois de contato com animais, procure'),
 ('If you get respiratory symptoms after being near sick birds, see', 'If you get respiratory symptoms or conjunctivitis after contact with animals, see'),
 ('Si tiene síntomas respiratorios después de estar cerca de aves enfermas, consulte', 'Si tiene síntomas respiratorios o conjuntivitis después del contacto con animales, consulte'),
 ('En cas de symptômes respiratoires après avoir été près d’oiseaux malades, consultez vite un médecin et signalez les lieux visités.', 'En cas de symptômes respiratoires ou de conjonctivite après un contact avec des animaux, consultez vite un médecin et dites-lui où vous étiez.')])
# 5 e 6. Quando ir: a temporada oficial começa em 1/11, não em outubro; dias, horas e as duas datas de fim
nova('volunteer-point', 'Quando ir: começo da temporada', [
 ('mas a temporada de visitas vai de outubro a março, no verão austral.', 'mas a temporada oficial de visitas começa em 1º de novembro e vai até março ou abril.'),
 ('but the visiting season runs from October to March, in the austral summer.', 'but the official visiting season starts on 1 November and runs until March or April.'),
 ('pero la temporada de visitas va de octubre a marzo, en el verano austral.', 'pero la temporada oficial de visitas empieza el 1 de noviembre y va hasta marzo o abril.'),
 ('mais la saison des visites va d’octobre à mars, pendant l’été austral.', 'mais la saison officielle des visites commence le 1er novembre et dure jusqu’en mars ou avril.')])
Q = [p('<strong>Fecha às terças e quartas.</strong> Na temporada 2026-27, segundo o turismo oficial, as visitas são às segundas e de quinta a domingo, das 10h às 15h. O fechamento não vale para navios de cruzeiro. As páginas oficiais dão duas datas para o fim da temporada, 31 de março e 30 de abril de 2027: confirme ao pedir a permissão.'),
     p('<strong>Closed on Tuesdays and Wednesdays.</strong> In the 2026-27 season, according to the official tourism site, visits are on Mondays and from Thursday to Sunday, 10 am to 3 pm. The closure does not apply to cruise ships. The official pages give two dates for the end of the season, 31 March and 30 April 2027: confirm when you ask for permission.'),
     p('<strong>Cierra martes y miércoles.</strong> En la temporada 2026-27, según el turismo oficial, las visitas son los lunes y de jueves a domingo, de 10 a 15 h. El cierre no se aplica a los cruceros. Las páginas oficiales dan dos fechas para el fin de la temporada, 31 de marzo y 30 de abril de 2027: confírmela al pedir el permiso.'),
     p('<strong>Fermé le mardi et le mercredi.</strong> Pour la saison 2026-27, selon l’office du tourisme, les visites ont lieu le lundi et du jeudi au dimanche, de 10 h à 15 h. La fermeture ne concerne pas les navires de croisière. Les pages officielles donnent deux dates de fin de saison, le 31 mars et le 30 avril 2027 : vérifiez en demandant l’autorisation.')]
I = ['<p class="dw-p">No inverno, de maio a agosto,', '<p class="dw-p">In winter, from May to August,', '<p class="dw-p">En invierno, de mayo a agosto,', '<p class="dw-p">En hiver, de mai à août,']
nova('volunteer-point', 'Quando ir: dias, horas e fim da temporada', [(i, q + i) for i, q in zip(I, Q)])
# fontes: a segunda página do turismo oficial (30 de abril)
ALOJ = 'https://www.falklandislands.com/stay/volunteer-point-p675221'
for l, r in zip(LG, ['Turismo oficial: Volunteer Point, dias de visita e temporada (consulta em 25/12/2026)', 'Official tourism site: Volunteer Point, visiting days and season (checked 25 Dec 2026)', 'Turismo oficial: Volunteer Point, días de visita y temporada (consulta del 25/12/2026)', 'Office du tourisme : Volunteer Point, jours de visite et saison (consulté le 25/12/2026)']):
    x = G['volunteer-point'][l]['trocas'][3]; x['depois'] = fonte(ALOJ, nb(r) if l == 'fr' else r) + x['depois']

# ---------- GRYTVIKEN (entra) ----------
ajusta('grytviken', 0, [
 ('e a 10 metros se parecer doente.', 'e a 10 metros se parecer doente. Se não der para manter os 5 metros, o desembarque é cancelado.'),
 ('and 10 metres if it looks sick.', 'and 10 metres if it looks sick. If the 5 metres cannot be kept, the landing is called off.'),
 ('y a 10 metros si parece enfermo.', 'y a 10 metros si parece enfermo. Si no se pueden mantener los 5 metros, el desembarco se cancela.'),
 ('et à 10 mètres s’il semble malade.', 'et à 10 mètres s’il semble malade. Si les 5 mètres ne peuvent pas être respectés, le débarquement est annulé.')])
ajusta('grytviken', 0, [
 (': pergunte ao operador.', ': pergunte ao operador. Se tiver sintomas respiratórios ou conjuntivite depois de contato com animais, procure logo o médico do navio.'),
 (': ask your operator.', ': ask your operator. If you get respiratory symptoms or conjunctivitis after contact with animals, see the ship’s doctor right away.'),
 (': pregunte al operador.', ': pregunte al operador. Si tiene síntomas respiratorios o conjuntivitis después del contacto con animales, consulte de inmediato al médico del barco.'),
 (' : demandez à l’opérateur.', ' : demandez à l’opérateur. En cas de symptômes respiratoires ou de conjonctivite après un contact avec des animaux, consultez vite le médecin du navire.')])
OMS = 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON629'
for l, r in zip(LG, ['OMS, 24/11/2026: risco do H5N1 para as pessoas', 'WHO, 24 Nov 2026: H5N1 risk to people', 'OMS, 24/11/2026: riesgo del H5N1 para las personas', 'OMS, 24/11/2026 : risque du H5N1 pour l’homme']):
    G['grytviken'][l]['trocas'][1]['depois'] += fonte(OMS, nb(r) if l == 'fr' else r)

# ---------- PROVAS ----------
class T(HTMLParser):
    V = {'img', 'br', 'hr', 'meta', 'link', 'input', 'source', 'path', 'circle'}
    def __init__(s): super().__init__(); s.p = []; s.ruim = []
    def handle_starttag(s, t, _): s.p.append(t) if t not in s.V else None
    def handle_endtag(s, t):
        if t in s.V: return
        if s.p and s.p[-1] == t: s.p.pop()
        else: s.ruim.append(t)
def html_ok(c): t = T(); t.feed(c); return not t.p and not t.ruim
corpos = {}
for col in ('6b0980a99af63138cccd2430', '6b0837c81c01a8c7356ac72e'):
    for x in json.load(gzip.open(R + f'backup-webflow/trafego-corpos-otimiza-2026-12-22-0144/{col}.json.gz')):
        if x['campo'] == 'corpo': corpos[x['id'], x['loc'], '22/12'] = x['valor']
for x in json.load(gzip.open(R + 'backup-webflow/cms-gravar/dados-2026-3-volunteer-point-1102.json.gz')): corpos[x['id'], x['cmsLocaleId'], '24/12 lido'] = x['fieldData']['corpo']
for x in json.load(open(F + 'dados-2026-3-volunteer-point.json'))['itens']: corpos[x['id'], x['cmsLocaleId'], '24/12 fila'] = x['fieldData']['corpo']
num = lambda s: sorted(re.findall(r'\d+', re.sub(r'<[^>]+>', ' ', s)))
os.makedirs(P + 'corpos', exist_ok=True)
for s in G:
    for l in LG:
        it = G[s][l]; bases = [(k[2], v) for k, v in corpos.items() if k[0] == it['id'] and k[1] == it['cmsLocaleId']]; assert bases
        for nome, c in bases:
            orig = c
            for t in it['trocas']:
                assert orig.count(t['antes']) == 1 and c.count(t['antes']) == 1, (s, l, nome, t['antes'][:60], orig.count(t['antes']), c.count(t['antes']))
                assert '\u2014' not in t['depois'] and html_ok(re.sub(r'<p class="dw-(p|small)">(<a href="[^"]*$)?[^<]*$', '', t['depois'])), (s, l, t['onde'])
                c = c.replace(t['antes'], t['depois'])
            assert html_ok(c) == html_ok(orig) == True, (s, l, nome)
        open(P + f'corpos/{s}-{l}.html', 'w', encoding='utf-8').write(c)
    for i in range(len(G[s]['pt']['trocas'])):
        n = {l: num(G[s][l]['trocas'][i]['depois']) for l in LG}
        if len({str(v) for v in n.values()}) > 1: print('números diferem, olhar:', s, i, G[s]['pt']['trocas'][i]['onde'], {l: [x for x in v if n['pt'].count(x) != v.count(x)] for l, v in n.items()}, [x for x in n['pt'] if n['en'].count(x) != n['pt'].count(x)])

# ---------- FILAS (gravar.py aceita uma coleção por arquivo) ----------
def grava(f, o, **k): open(f, 'w', encoding='utf-8').write(json.dumps(o, ensure_ascii=False, **(k or {'indent': 1})))
def itens(s): return [{'id': G[s][l]['id'], 'cmsLocaleId': LOC[l], 'slug': G[s][l]['slug'], 'lingua': l, 'fieldData': {}, 'trocas': [{'antes': t['antes'], 'depois': t['depois']} for t in G[s][l]['trocas']]} for l in LG]
grava(F + 'gripe-aviaria-2026-12-25.json', {'colecao': A['radar']['colecao'], 'itens': itens('radar')})
grava(F + 'gripe-aviaria-guias-2026-12-25.json', {'colecao': A['volunteer-point']['colecao'], 'itens': itens('volunteer-point') + itens('grytviken')})
H = '2026-12-25T12:00:00.000Z'; AV = 'LER O CMS ANTES: antes_esperado vem das cópias do repositório, não do CMS de hoje. Se o valor atual for outro, parar e olhar.'
campos = lambda s, antes, dep: [{'id': G[s][l]['id'], 'cmsLocaleId': LOC[l], 'slug': G[s][l]['slug'], 'lingua': l, 'antes_esperado': antes, 'fieldData': dep} for l in LG]
grava(F + 'gripe-aviaria-campos-2026-12-25.json', {'colecao': A['radar']['colecao'], 'aviso': AV, 'itens': campos('radar', {'atualizado-em': '2026-12-06T12:00:00.000Z', 'revisar-ate': '2027-01-31T12:00:00.000Z'}, {'atualizado-em': H, 'revisar-ate': '2027-01-24T12:00:00.000Z'})})
gry = json.load(open(R + 'backup-webflow/destinos-america-do-sul-2026-12-19/gerador/e08_upd.json'))
gry = gry[0] if isinstance(gry, list) else (gry.get('items') or gry.get('itens') or [gry])[0]
grava(F + 'gripe-aviaria-guias-campos-2026-12-25.json', {'colecao': A['volunteer-point']['colecao'], 'aviso': AV, 'itens': campos('volunteer-point', {'atualizado-em': '2026-12-24T12:00:00.000Z'}, {'atualizado-em': H}) + campos('grytviken', {'atualizado-em': gry['fieldData']['atualizado-em']}, {'atualizado-em': H})})
grava(P + 'trocas-final.json', {s: [G[s][l] for l in LG] for s in G})

# ---------- RADAR-DADOS e RADAR-FR ----------
cru = open(R + 'v1/radar/radar-dados.json', encoding='utf-8').read(); rd = json.loads(cru)
assert json.dumps(rd, ensure_ascii=False, separators=(',', ':')) == cru.rstrip('\n'), 'formato'
xs = [x for x in rd['ativos'] if x.get('slug') == SLUG]; assert len(xs) == 1 and xs[0]['atu'] == '2026-12-06'; xs[0]['atu'] = '2026-12-25'
open(P + 'radar-dados-novo.json', 'w', encoding='utf-8').write(json.dumps(rd, ensure_ascii=False, separators=(',', ':')) + cru[len(cru.rstrip('\n')):])
fr = open(R + 'v1/radar/radar-fr.json', encoding='utf-8').read()
open(P + 'radar-fr-novo.json', 'w', encoding='utf-8').write(fr)
assert sum(x != y for x, y in zip(json.loads(cru)['ativos'], rd['ativos'])) == 1 and json.loads(cru)['memoria'] == rd['memoria']
print('ok', {s: len(G[s]['pt']['trocas']) for s in G})
