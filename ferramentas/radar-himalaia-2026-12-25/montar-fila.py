"""Segunda leitura: Himalaia (Radar), Hunza e K'gari (25/12/2026).
Parte do JSON do primeiro leitor (intocado), corrige, monta as filas do gravar.py e prova por script.
Uso: python3 ferramentas/radar-himalaia-2026-12-25/montar-fila.py  (sem rede, nao grava no CMS, nao toca em v1/)"""
import copy, gzip, json, os, re
from html.parser import HTMLParser
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
P, F = R + 'ferramentas/radar-himalaia-2026-12-25/', R + 'ferramentas/cms/fila/'
LG = ['pt', 'en', 'es', 'fr']
LOC = dict(zip(LG, ['64deae2f4b5dc28b318084c2', '6b084c5316d65d07bf2c66dc', '6b084c5316d65d07bf2c66dd', '6b0db0cbbd280a2da6c9d11f']))
RAD, DES = '6b0980a99af63138cccd2430', '6b0837c81c01a8c7356ac72e'
HI, HU, KG = 'himalaya-trekking-disasters-2026', 'hunza-valley', 'kgari'
A = json.load(open(R + 'dossies/conferencia-seguranca/releitura-2026-12-25-noite.json', encoding='utf-8'))
G = {s: {i['lingua']: copy.deepcopy(i) for i in A['itens'] if i['slug'] == s} for s in (HI, HU, KG)}
def fr(s):  # espacos do frances, sem mexer dentro de etiquetas
    return ''.join(x if x.startswith('<') else re.sub(r'(?<=\d) (?=\d{3}\b)', '\u00a0', re.sub(r' (?=[:;?!%»])', '\u00a0', x)) for x in re.split(r'(<[^>]+>)', s))
def fonte(u, r): return f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{r}</a></p>'
def acha(s, l, inicio):
    xs = [t for t in G[s][l]['trocas'] if inicio in t['antes']]; assert len(xs) == 1, (s, l, inicio, len(xs)); return xs[0]
def poe(s, inicios, depois):
    for l, i, d in zip(LG, inicios, depois): acha(s, l, i)['depois'] = fr(d) if l == 'fr' else d
def nova(s, antes, depois):
    for l, a, d in zip(LG, antes, depois): G[s][l]['trocas'].append({'antes': a, 'depois': fr(d) if l == 'fr' else d})

# ---------- HIMALAIA ----------
poe(HI, ['(5/10)', '(5 Oct)', '(5/10)', '(5/10)'], [
 'mais de 5.300 no Nepal, contando os desaparecidos declarados mortos em dezembro; o total não é exato',
 'more than 5,300 in Nepal, counting the missing people declared dead in December; the total is not exact',
 'más de 5.300 en Nepal, contando a los desaparecidos declarados muertos en diciembre; el total no es exacto',
 'plus de 5 300 au Népal, en comptant les disparus déclarés morts en décembre ; le total n’est pas exact'])
poe(HI, ['(TAAN, 21/10)', '(TAAN, 21 Oct)', '(TAAN, 21/10)', '(TAAN, 21/10)'], [
 'Langtang, Kyanjin e Gosaikunda reabertos, com início por Dhunche ou Thulo Syabru; confirme antes de ir',
 'Langtang, Kyanjin and Gosaikunda reopened, starting from Dhunche or Thulo Syabru; check before you go',
 'Langtang, Kyanjin y Gosaikunda reabiertos, con inicio en Dhunche o Thulo Syabru; confírmalo antes de ir',
 'Langtang, Kyanjin et Gosaikunda rouverts, avec un départ de Dhunche ou de Thulo Syabru ; vérifiez avant de partir'])
poe(HI, ['5.285', '5,285', '5.285', '285'], [
 acha(HI, 'pt', '5.285')['antes'] + ' Em 2 de dezembro, o governo do Nepal declarou mortas 3.915 pessoas desaparecidas, 623 delas estrangeiras, para que as famílias pudessem ter a certidão de óbito. Com as mortes já contadas, são mais de 5.300: a imprensa publicou totais de 5.366 a 5.379. A autoridade de desastres avisa que a soma não é exata, porque parte dessas pessoas pode estar entre os corpos ainda sem identificação. Do lado chinês, a imprensa estatal informou 43 mortos e 519 desaparecidos.',
 acha(HI, 'en', '5,285')['antes'] + ' On 2 December, Nepal’s government declared dead 3,915 missing people, 623 of them foreigners, so that families could obtain death certificates. With the deaths already counted, that makes more than 5,300: the press published totals from 5,366 to 5,379. The disaster authority warns that the sum is not exact, because some of these people may be among the bodies not yet identified. On the Chinese side, state media reported 43 dead and 519 missing.',
 acha(HI, 'es', '5.285')['antes'] + ' El 2 de diciembre, el gobierno de Nepal declaró muertas a 3.915 personas desaparecidas, 623 de ellas extranjeras, para que las familias pudieran obtener el certificado de defunción. Con las muertes ya contadas, son más de 5.300: la prensa publicó totales de 5.366 a 5.379. La autoridad de desastres advierte que la suma no es exacta, porque parte de esas personas puede estar entre los cuerpos aún sin identificar. Del lado chino, la prensa estatal informó de 43 muertos y 519 desaparecidos.',
 acha(HI, 'fr', '285')['antes'] + ' Le 2 décembre, le gouvernement népalais a déclaré mortes 3 915 personnes disparues, dont 623 étrangers, pour que les familles puissent obtenir un acte de décès. Avec les morts déjà comptés, cela fait plus de 5 300 : la presse a publié des totaux de 5 366 à 5 379. L’autorité chargée des catastrophes avertit que la somme n’est pas exacte, car une partie de ces personnes peut figurer parmi les corps non encore identifiés. Côté chinois, la presse d’État a fait état de 43 morts et 519 disparus.'])
for l, a, d in zip(LG, ['O Canadá retirou o alerta para o corredor do rio Trishuli em 7 de dezembro.', 'Canada lifted its advisory for the Trishuli River corridor on 7 December.', 'Canadá retiró la alerta para el corredor del río Trishuli el 7 de diciembre.', 'Le Canada a levé son alerte pour le corridor de la rivière Trishuli le 7 décembre.'], [
 'O Canadá retirou o alerta para o corredor do rio Trishuli em 7 de dezembro, mas segue pedindo muita cautela no país inteiro.',
 'Canada lifted its advisory for the Trishuli River corridor on 7 December, but still asks for a high degree of caution across the country.',
 'Canadá retiró la alerta para el corredor del río Trishuli el 7 de diciembre, pero sigue pidiendo mucha cautela en todo el país.',
 'Le Canada a levé son alerte pour le corridor de la rivière Trishuli le 7 décembre, mais demande toujours une grande prudence dans tout le pays.']):
    t = [t for t in G[HI][l]['trocas'] if a in t['depois']]; assert len(t) == 1, l; t[0]['depois'] = t[0]['depois'].replace(a, d)
# a TAAN pediu cautela (OnlineKhabar, 23/10): sai a palavra "seguros"
nova(HI, ['declarou abertos e seguros os roteiros', 'routes open and safe, with access', 'declaró abiertas y seguras las rutas', 'a déclaré ouverts et sûrs les itinéraires'],
         ['declarou abertos, com pedido de cautela, os roteiros', 'routes open, while urging caution, with access', 'declaró abiertas, con un llamado a la cautela, las rutas', 'a déclaré ouverts, en appelant à la prudence, les itinéraires'])
poe(HI, ['vale de Tsum', 'Tsum valley', 'valle de Tsum', 'vallée de Tsum'], [
 'Na época, o vale de Tsum continuava fechado pela queda de uma ponte. Uma agência local diz que ele reabriu em 25 de outubro, com quatro pontes provisórias de madeira, mas no mesmo dia a área de conservação do Manaslu ainda previa de 8 a 10 dias de obras. Não achamos confirmação oficial: pergunte antes de pagar. Para Langtang, o começo mudou: a TAAN indica Dhunche ou Thulo Syabru. Syabrubesi, o ponto de sempre, ficou muito danificada, e a ponte para carros dali ainda estava em obras em 24 de dezembro.',
 'At the time, the Tsum valley remained closed after a bridge collapsed. A local agency says it reopened on 25 October, with four temporary wooden bridges, but on the same day the Manaslu conservation area still expected 8 to 10 more days of work. We found no official confirmation: ask before you pay. For Langtang, the starting point has changed: TAAN points to Dhunche or Thulo Syabru. Syabrubesi, the usual start, was badly damaged, and its road bridge was still under construction on 24 December.',
 'En ese momento, el valle de Tsum seguía cerrado por la caída de un puente. Una agencia local dice que reabrió el 25 de octubre, con cuatro puentes provisionales de madera, pero ese mismo día el área de conservación del Manaslu aún preveía de 8 a 10 días de obras. No encontramos confirmación oficial: pregunta antes de pagar. Para Langtang, el punto de partida cambió: la TAAN indica Dhunche o Thulo Syabru. Syabrubesi, el inicio habitual, quedó muy dañada, y su puente para vehículos seguía en obras el 24 de diciembre.',
 'À ce moment-là, la vallée de Tsum restait fermée après l’effondrement d’un pont. Une agence locale dit qu’elle a rouvert le 25 octobre, avec quatre ponts provisoires en bois, mais le même jour l’aire de conservation du Manaslu prévoyait encore 8 à 10 jours de travaux. Nous n’avons pas trouvé de confirmation officielle : demandez avant de payer. Pour le Langtang, le point de départ a changé : la TAAN indique Dhunche ou Thulo Syabru. Syabrubesi, le départ habituel, a été très endommagée, et son pont routier était encore en travaux le 24 décembre.'])
LI = '</li><li class="ds-li">'
fim = [acha(HI, l, x)['antes'] for l, x in zip(LG, ['Deixe dias livres', 'Leave spare days', 'Deja días libres', 'Gardez des jours libres'])]
poe(HI, fim, [
 'Vá com guia local licenciado. O Canadá informa que quem caminha por conta própria é obrigado a contratar um. Os Estados Unidos dizem o mesmo sobre os parques nacionais e áreas protegidas. Para esses lugares, o Reino Unido fala em guia ou carregador local. Quem descumpre pode ser multado. Confirme a regra da sua região com a agência.' + LI + 'Dois ou três dias antes de sair, confirme com as autoridades locais e a agência como estão a estrada, as pontes, a trilha e as pousadas.' + LI + fim[0],
 'Go with a licensed local guide. Canada says independent trekkers must hire one. The US says the same about national parks and protected areas. For those places, the UK says a local guide or porter. Breaking the rule can mean a fine. Check the rule for your region with your agency.' + LI + 'Two or three days before you set out, check the road, the bridges, the trail and the lodges with local authorities and your agency.' + LI + fim[1],
 'Ve con un guía local con licencia. Canadá informa de que quien camina por su cuenta está obligado a contratar uno. Estados Unidos dice lo mismo sobre los parques nacionales y las áreas protegidas. Para esos lugares, el Reino Unido habla de guía o porteador local. Quien no cumple puede recibir una multa. Confirma la regla de tu región con la agencia.' + LI + 'Dos o tres días antes de salir, confirma con las autoridades locales y la agencia cómo están la carretera, los puentes, el sendero y los alojamientos.' + LI + fim[2],
 'Partez avec un guide local agréé. Le Canada indique que les randonneurs indépendants sont obligés d’en engager un. Les États-Unis disent la même chose pour les parcs nationaux et les aires protégées. Pour ces lieux, le Royaume-Uni parle d’un guide ou d’un porteur local. En cas d’infraction, une amende est possible. Vérifiez la règle de votre région auprès de l’agence.' + LI + 'Deux ou trois jours avant de partir, vérifiez auprès des autorités locales et de l’agence l’état de la route, des ponts, du sentier et des hébergements.' + LI + fim[3]])
AFP = 'https://globalnation.inquirer.net/351211/3915-missing-people-after-august-flood-in-nepal-now-declared-dead'
KP = 'https://kathmandupost.com/national/2026/10/25/tourism-resumes-in-manaslu-after-budhi-gandaki-floods'
for l, a, k in zip(LG, ['AFP, no Inquirer, 3/12/2026: por que o total não é exato', 'AFP, in the Inquirer, 3 Dec 2026: why the total is not exact', 'AFP, en el Inquirer, 3/12/2026: por qué el total no es exacto', 'AFP, dans l’Inquirer, 3/12/2026 : pourquoi le total n’est pas exact'],
                   ['The Kathmandu Post, 25/10/2026: Manaslu e o acesso a Tsum', 'The Kathmandu Post, 25 Oct 2026: Manaslu and access to Tsum', 'The Kathmandu Post, 25/10/2026: el Manaslu y el acceso a Tsum', 'The Kathmandu Post, 25/10/2026 : le Manaslu et l’accès à Tsum']):
    t = acha(HI, l, 'english.onlinekhabar.com'); m = '<p class="dw-small"><a href="https://english.ratopati.com'
    assert t['depois'].count(m) == 1
    t['depois'] = t['depois'].replace(m, fonte(AFP, fr(a) if l == 'fr' else a) + fonte(KP, fr(k) if l == 'fr' else k) + m)

# a copia da pagina dos EUA que os dois leitores abriram e de 24/12
for l, (a, d) in zip(LG, [('(4/9/2026), consultado em 25/12', '(4/9/2026), consultado em 24/12'), ('(4 Sep 2026), checked on 25 Dec', '(4 Sep 2026), checked on 24 Dec'), ('(4/9/2026), consultado el 25/12', '(4/9/2026), consultado el 24/12'), ('(4/9/2026), consulté le 25/12', '(4/9/2026), consulté le 24/12')]):
    t = acha(HI, l, 'english.onlinekhabar.com'); assert t['depois'].count(a) == 1, l; t['depois'] = t['depois'].replace(a, d)

# ---------- HUNZA ----------
poe(HU, ['Muitas pousadas', 'Many guesthouses', 'Muchas posadas', 'Beaucoup d’auberges'], [
 'A neve e os deslizamentos também fecham a estrada dentro de Hunza. Em dezembro de 2026, segundo a imprensa do Paquistão, um deslizamento bloqueou a Karakoram Highway em Hassanabad, e a neve prejudicou a passagem por estrada no alto Hunza. O serviço de meteorologia do Paquistão (PMD) avisou de neve até 27 de dezembro, com risco de deslizamento e avalanche na região, e pediu para evitar viagens desnecessárias. Veja a previsão, não pegue a estrada com aviso de neve e confirme com as autoridades locais e a agência antes de sair. Muitas pousadas fecham de novembro a março.',
 'Snow and landslides also close the road inside Hunza. In December 2026, according to the Pakistani press, a landslide blocked the Karakoram Highway at Hassanabad, and snow disrupted road access in upper Hunza. Pakistan’s weather service (PMD) warned of snow until 27 December, with a risk of landslides and avalanches in the region, and asked people to avoid unnecessary travel. Check the forecast, stay off the road when there is a snow warning, and check with local authorities and your agency before you set out. Many guesthouses close from November to March.',
 'La nieve y los desprendimientos también cierran la carretera dentro de Hunza. En diciembre de 2026, según la prensa de Pakistán, un desprendimiento bloqueó la Karakoram Highway en Hassanabad, y la nieve dificultó el paso por carretera en el alto Hunza. El servicio meteorológico de Pakistán (PMD) avisó de nieve hasta el 27 de diciembre, con riesgo de desprendimientos y aludes en la región, y pidió evitar viajes innecesarios. Mira el pronóstico, no salgas a la carretera con aviso de nieve y confirma con las autoridades locales y la agencia antes de salir. Muchas posadas cierran de noviembre a marzo.',
 'La neige et les glissements de terrain coupent aussi la route à l’intérieur du Hunza. En décembre 2026, selon la presse pakistanaise, un glissement a bloqué la Karakoram Highway à Hassanabad, et la neige a perturbé la circulation routière dans le haut Hunza. Le service météo du Pakistan (PMD) a annoncé de la neige jusqu’au 27 décembre, avec un risque de glissement et d’avalanche dans la région, et a demandé d’éviter les déplacements inutiles. Consultez les prévisions, ne prenez pas la route en cas d’alerte à la neige et vérifiez auprès des autorités locales et de l’agence avant de partir. Beaucoup d’auberges ferment de novembre à mars.'])
nova(HU, ['conferidas em 23 de dezembro de 2026.', 'Practical information checked on 23 December 2026.', 'verificada el 23 de diciembre de 2026.', 'vérifiées le 23 décembre 2026.'],
         ['conferidas em 23 de dezembro de 2026; neve e estradas em Hunza, em 25 de dezembro.', 'Practical information checked on 23 December 2026; snow and roads in Hunza, on 25 December.', 'verificada el 23 de diciembre de 2026; nieve y carreteras en Hunza, el 25 de diciembre.', 'vérifiées le 23 décembre 2026 ; neige et routes dans le Hunza, le 25 décembre.'])
D = '<p class="dw-small"><a href="https://www.dawn.com/news/2052697/'
U = ['https://www.dawn.com/news/2053228/rain-snowfall-predicted-in-countrys-upper-parts-from-dec-25-to-27', 'https://www.dawn.com/news/2050484/landslides-block-karakoram-highway-amid-rain-snow', 'https://www.nation.com.pk/22-Dec-2026/heavy-snowfall-disrupts-life-gb-severe-cold-grips-upper-parts']
nova(HU, [D] * 4, [''.join(fonte(u, r) for u, r in zip(U, rs)) + D for rs in [
 ['Dawn: aviso de neve, deslizamento e avalanche do PMD (23/12/2026)', 'Dawn: Karakoram Highway fechada em Hassanabad (11/12/2026)', 'The Nation: neve no alto Hunza e em Gojal (22/12/2026)'],
 ['Dawn: PMD warning of snow, landslides and avalanches (23/12/2026)', 'Dawn: Karakoram Highway closed at Hassanabad (11/12/2026)', 'The Nation: snow in upper Hunza and Gojal (22/12/2026)'],
 ['Dawn: aviso de nieve, desprendimientos y aludes del PMD (23/12/2026)', 'Dawn: Karakoram Highway cerrada en Hassanabad (11/12/2026)', 'The Nation: nieve en el alto Hunza y en Gojal (22/12/2026)'],
 ['Dawn : alerte du PMD à la neige, aux glissements et aux avalanches (23/12/2026)', 'Dawn : Karakoram Highway coupée à Hassanabad (11/12/2026)', 'The Nation : neige dans le haut Hunza et le Gojal (22/12/2026)']]])

# ---------- K'GARI (so em 30/12) ----------
poe(KG, ['O Natal', 'Christmas', 'La Navidad', 'Noël'], [
 'O Natal traz lotação. No verão há marés muito altas, que tomam a praia: a mais alta prevista para o verão de 2027 em Waddy Point é a de 23 de janeiro. Confira a tábua de marés e os alertas do parque antes de dirigir.',
 'Christmas means crowds. Summer also brings very high tides that cover the beach: the highest forecast for summer 2027 at Waddy Point is on 23 January. Check the tide times and the park alerts before you drive.',
 'La Navidad trae multitudes. En verano hay mareas muy altas que cubren la playa: la más alta prevista para el verano de 2027 en Waddy Point es la del 23 de enero. Consulta la tabla de mareas y las alertas del parque antes de conducir.',
 'Noël attire la foule. L’été apporte aussi de très grandes marées qui recouvrent la plage : la plus haute prévue pour l’été 2027 à Waddy Point est celle du 23 janvier. Consultez les horaires des marées et les alertes du parc avant de rouler.'])
Q = '<p class="dw-small"><a href="https://parks.qld.gov.au/park-alerts" '
nova(KG, [Q] * 4, [fonte('https://www.msq.qld.gov.au/Tides/King-tides', r) + Q for r in ['Segurança Marítima de Queensland: marés mais altas de 2027, consultado em 25/12/2026', 'Maritime Safety Queensland: highest tides of 2027, checked on 25/12/2026', 'Seguridad Marítima de Queensland: mareas más altas de 2027, consultado el 25/12/2026', 'Sécurité maritime du Queensland : plus hautes marées de 2027, consulté le 25/12/2026']])

# ---------- PROVAS ----------
class T(HTMLParser):
    V = {'img', 'br', 'hr', 'meta', 'link', 'input', 'source', 'path', 'circle'}
    def __init__(s): super().__init__(); s.p = []; s.ruim = []
    def handle_starttag(s, t, _): s.p.append(t) if t not in s.V else None
    def handle_endtag(s, t):
        if t in s.V: return
        if s.p and s.p[-1] == t: s.p.pop()
        else: s.ruim.append(t)
def html_ok(c): t = T(); t.feed(c); return (tuple(t.p), tuple(t.ruim))
B = {}
for x in json.load(gzip.open(R + f'backup-webflow/trafego-corpos-otimiza-2026-12-22-0144/{RAD}.json.gz')):
    if x['campo'] == 'corpo': B[x['id'], x['loc']] = x['valor']
gil = {(i['id'], i['cmsLocaleId']): i['trocas'] for i in json.load(open(F + 'avisos-gilgit-2026-12-25.json', encoding='utf-8'))['itens']}
for x in json.load(gzip.open(R + 'backup-webflow/cms-gravar/avisos-gilgit-2026-12-25-2016.json.gz')):
    c = x['fieldData']['corpo']
    for t in gil[x['id'], x['cmsLocaleId']]: assert c.count(t['antes']) == 1; c = c.replace(t['antes'], t['depois'])
    B[x['id'], x['cmsLocaleId']] = c
for x in json.load(open(F + 'destinos-2026-12-25-kgari-1.json', encoding='utf-8'))['itens']: B[x['id'], x['cmsLocaleId']] = x['fieldData']['corpo']
for s in G:
    for l in LG:
        it = G[s][l]; orig = c = B[it['id'], it['cmsLocaleId']]; assert it['cmsLocaleId'] == LOC[l]
        for t in it['trocas']:
            assert orig.count(t['antes']) == 1 and c.count(t['antes']) == 1, (s, l, t['antes'][:70], orig.count(t['antes']), c.count(t['antes']))
            assert '\u2014' not in t['depois'], (s, l)
            c = c.replace(t['antes'], t['depois'])
        assert html_ok(c) == html_ok(orig), (s, l, html_ok(c), html_ok(orig))
        assert re.findall(r'<img[^>]*>', c) == re.findall(r'<img[^>]*>', orig)
        open(P + f'corpos/{s}-{l}.html', 'w', encoding='utf-8').write(c)
    assert len({len(G[s][l]['trocas']) for l in ('en', 'es')}) == 1
    print(s, {l: len(G[s][l]['trocas']) for l in LG})

# ---------- FILAS ----------
def grava(f, o): open(f, 'w', encoding='utf-8').write(json.dumps(o, ensure_ascii=False, indent=1))
def itens(s): return [{'id': G[s][l]['id'], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'fieldData': {}, 'trocas': [{'antes': t['antes'], 'depois': t['depois']} for t in G[s][l]['trocas']]} for l in LG]
def campos(s, antes, dep): return [{'id': G[s][l]['id'], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'antes_esperado': antes, 'fieldData': dep} for l in LG]
grava(F + 'himalaia-2026-12-25.json', {'colecao': RAD, 'itens': itens(HI)})
grava(F + 'hunza-neve-2026-12-25.json', {'colecao': DES, 'itens': itens(HU)})
grava(F + 'kgari-2026-12-30.json', {'colecao': DES, 'aviso': 'SO A PARTIR DE 30/12/2026: ate 29/12 o alerta de mares ainda vale', 'itens': itens(KG)})
AV = 'LER O CMS ANTES: antes_esperado vem das copias do repositorio, nao do CMS de hoje. Se o valor atual for outro, parar e olhar. Rodar so depois da fila do corpo.'
grava(F + 'himalaia-campos-2026-12-25.json', {'colecao': RAD, 'aviso': AV + ' atualizado-em foi deduzido de v1/radar/radar-dados.json; o valor atual de revisar-ate nao existe no repositorio (null = nao sei).', 'itens': campos(HI, {'atualizado-em': '2026-12-05T12:00:00.000Z', 'revisar-ate': None}, {'atualizado-em': '2026-12-25T12:00:00.000Z', 'revisar-ate': '2027-01-02T12:00:00.000Z'})})
grava(F + 'kgari-campos-2026-12-30.json', {'colecao': DES, 'aviso': AV + ' SO A PARTIR DE 30/12/2026.', 'itens': campos(KG, {'atualizado-em': '2026-12-25T17:30:00.000Z'}, {'atualizado-em': '2026-12-30T12:00:00.000Z'})})
grava(P + 'trocas-final.json', {s: [G[s][l] for l in LG] for s in G})

# ---------- RADAR-DADOS e RADAR-FR ----------
cru = open(R + 'v1/radar/radar-dados.json', encoding='utf-8').read(); rd = json.loads(cru)
assert json.dumps(rd, ensure_ascii=False, separators=(',', ':')) == cru.rstrip('\n'), 'formato'
xs = [x for x in rd['ativos'] if x.get('slug') == HI]; assert len(xs) == 1 and xs[0]['atu'] == '2026-12-05'; xs[0]['atu'] = '2026-12-25'
open(P + 'radar-dados-novo.json', 'w', encoding='utf-8').write(json.dumps(rd, ensure_ascii=False, separators=(',', ':')) + cru[len(cru.rstrip('\n')):])
open(P + 'radar-fr-novo.json', 'w', encoding='utf-8').write(open(R + 'v1/radar/radar-fr.json', encoding='utf-8').read())
v = json.loads(cru); assert sum(x != y for x, y in zip(v['ativos'], rd['ativos'])) == 1 and {k: v[k] for k in v if k != 'ativos'} == {k: rd[k] for k in rd if k != 'ativos'}
print('ok')
