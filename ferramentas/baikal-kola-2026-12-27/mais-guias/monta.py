"""Seis filas de trocas pequenas (27/12/2026): caixa "Não viaje" no alto em franz-josef-land, yamal-peninsula, lena-delta e manpupuner; lena-pillars sem cruzeiro, lancha e trilha; bering-strait com aviso só para o lado russo.
Uso: python3 -B monta.py (grava fila/*.json e antes-completo.json.gz) | monta.py confere"""
import gzip, hashlib, importlib.util, json, os, re, sys
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
from base import G, LOC, LS, base
_e = importlib.util.spec_from_file_location('textos_bk', os.path.dirname(A) + '/textos.py'); TB = importlib.util.module_from_spec(_e); _e.loader.exec_module(TB)
DEST = '6b0837c81c01a8c7356ac72e'; HOJE = '2026-12-28T00:30:00.000Z'
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def nb(t, l):
    if l != 'fr': return t
    t = re.sub(r' (?=[:;?!»])|(?<=«) ', '\xa0', t); return re.sub(r'(?<=\d) (?=\d{3}(?!\d))|(?<=\d) (?=(?:km|mètres|m)\b)', '\xa0', t)
def nota(a, b, l): return f'<div class="ds-note"><strong>{nb(a, l)}</strong> {nb(b, l)}</div>'
CAIXA = [(a.lstrip('⚠ '), b) for a, b in TB.CURTO]; CAIXA_TU = dict(enumerate(CAIXA)); CAIXA_TU[2] = ('No viajes a Rusia ahora.', CAIXA[2][1])  # nas páginas em espanhol que tratam por tú
INTRO = ('Este guia conta', 'This guide', 'Esta guía cuenta', 'Ce guide raconte')
PARTIDO = ('Este guia conta a natureza e a história do lugar, sem tomar partido. Os avisos, com as datas, estão em <a href="#aviso" class="dw-link">Situação atual</a>.', 'This guide tells the natural and human story of the place without taking sides. The advisories, with their dates, are under <a href="#aviso" class="dw-link">Current situation</a>.',
           'Esta guía cuenta la naturaleza y la historia del lugar, sin tomar partido. Los avisos, con las fechas, están en <a href="#aviso" class="dw-link">Situación actual</a>.', 'Ce guide raconte la nature et l’histoire du lieu, sans prendre parti. Les avis, avec leurs dates, sont dans <a href="#aviso" class="dw-link">Situation actuelle</a>.')
TRES = ('EUA, Reino Unido e Canadá: não viajar à Rússia', 'US, UK and Canada: do not travel to Russia', 'EE. UU., Reino Unido y Canadá: no viajar a Rusia', 'États-Unis, Royaume-Uni et Canada : ne pas se rendre en Russie')
CANADA = (' O Canadá pede para evitar qualquer viagem (19 de novembro de 2026).', ' Canada says to avoid all travel (19 November 2026).', ' Canadá pide evitar cualquier viaje (19 de noviembre de 2026).', ' Le Canada demande d’éviter tout voyage (19 novembre 2026).')
ANTES_CANADA = ('em página atualizada em 1º de dezembro de 2026.', 'on a page updated on 1 December 2026.', 'en una página actualizada el 1 de diciembre de 2026.', 'sur une page mise à jour le 1er décembre 2026.')
# ---- Pilares de Lena
L_LEAD = ('A margem direita do rio Lena parece uma muralha: torres, dedos e agulhas de pedra, com pinheiros crescendo nas frestas. No verão, a noite sobre elas nem chega a escurecer. E a muralha segue por dezenas de quilômetros.',
          'The right bank of the Lena looks like a wall: towers, fingers and needles of stone, with pines growing in the cracks. In summer, the night above them never quite gets dark. And the wall runs on for tens of kilometres.',
          'La orilla derecha del río Lena parece una muralla: torres, dedos y agujas de piedra, con pinos que crecen en las grietas. En verano, la noche sobre ellas ni siquiera llega a oscurecer. Y la muralla sigue durante decenas de kilómetros.',
          'La rive droite de la Lena ressemble à une muraille : des tours, des doigts et des aiguilles de pierre, avec des pins dans les fissures. En été, la nuit n’y devient jamais noire. Et la muraille s’étire sur des dizaines de kilomètres.')
L_FATO = (('Porta de entrada', 'Cidade grande mais próxima'), ('Gateway', 'Nearest big city'), ('Puerta de entrada', 'Ciudad grande más cercana'), ('Porte d’entrée', 'Grande ville la plus proche'))
L_AV = ((', e os cruzeiros pelo rio continuam a levar viajantes russos no verão. Mesmo assim, os avisos valem', '. Mesmo assim, os avisos valem'), (', and river cruises still carry Russian travellers there in summer. Even so, the advisories', '. Even so, the advisories'),
        (', y los cruceros por el río siguen llevando viajeros rusos en verano. Aun así, los avisos', '. Aun así, los avisos'), (', et les croisières sur le fleuve transportent toujours des voyageurs russes l’été. Les avis', '. Les avis'))
L_CA = (('evitar qualquer viagem', ' (19/11/2026)'), ('avoid all travel', ' (19/11/2026)'), ('evitar cualquier viaje', ' (19/11/2026)'), ('éviter tout voyage', ' (19/11/2026)'))
L_INTRO = ('A pedra, o rio, os bichos e o povo sakha contam a história deste trecho da Sibéria.', 'The stone, the river, the animals and the Sakha people tell the story of this stretch of Siberia.', 'La piedra, el río, los animales y el pueblo sajá cuentan la historia de este tramo de Siberia.', 'La pierre, le fleuve, les animaux et le peuple sakha racontent l’histoire de ce coin de Sibérie.')
L_RIO = (('Rio', 'O Lena', 'O rio nasce nas montanhas ao lado do Baikal e corre cerca de 4.400 km até o Ártico. Diante dos pilares ele é largo como um lago, cheio de ilhas de areia. No inverno, congela.'),
         ('River', 'The Lena', 'The river rises in the mountains beside Lake Baikal and runs about 4,400 km to the Arctic. In front of the pillars it is as wide as a lake, dotted with sand islands. In winter it freezes.'),
         ('Río', 'El Lena', 'El río nace en las montañas junto al Baikal y corre unos 4.400 km hasta el Ártico. Frente a los pilares es ancho como un lago, lleno de islas de arena. En invierno se congela.'),
         ('Fleuve', 'La Lena', 'Le fleuve naît dans les montagnes voisines du Baïkal et parcourt environ 4 400 km jusqu’à l’Arctique. Devant les colonnes, il est large comme un lac et semé d’îles de sable. En hiver, il gèle.'))
L_PEDRA = (('Rocha', 'A floresta de pedra', 'As torres chegam a cerca de 100 metros. O calcário se formou no fundo do mar há mais de 500 milhões de anos, e a pedra guarda fósseis daquela época.'),
           ('Rock', 'The stone forest', 'The towers reach about 100 metres. The limestone formed on the sea floor more than 500 million years ago, and the stone holds fossils from that time.'),
           ('Roca', 'El bosque de piedra', 'Las torres llegan a unos 100 metros. La caliza se formó en el fondo del mar hace más de 500 millones de años, y la piedra guarda fósiles de aquella época.'),
           ('Roche', 'La forêt de pierre', 'Les tours atteignent près de 100 mètres. Le calcaire s’est formé au fond de la mer il y a plus de 500 millions d’années, et la pierre garde des fossiles de cette époque.'))
L_SAKHA = ('Os sakha têm o ritual de alimentar o fogo, para pedir licença aos espíritos do lugar. Eles chegaram do sul há centenas de anos, com os seus cavalos.', 'The Sakha have a ritual of feeding the fire, to ask leave of the spirits of the place. They came from the south hundreds of years ago, with their horses.',
           'Los sajá tienen el ritual de alimentar el fuego, para pedir permiso a los espíritus del lugar. Llegaron del sur hace cientos de años, con sus caballos.', 'Les Sakhas ont un rituel d’offrande au feu, pour demander la permission aux esprits du lieu. Ils sont venus du sud il y a des centaines d’années, avec leurs chevaux.')
L_TIT = ('Pilares de Lena: a floresta de pedra da Sibéria | WAS', 'Lena Pillars: the stone forest of Siberia, Russia | WAS', 'Pilares del Lena: el bosque de piedra de Siberia | WAS', 'Colonnes de la Lena : la forêt de pierre de Sibérie | WAS')
L_SEO = ('Pilares de Lena, na Iacútia: torres de pedra de até 100 metros, fósseis de 500 milhões de anos, o povo sakha, os avisos de viagem e lugares parecidos.', 'Lena Pillars, in Yakutia: stone towers up to 100 metres high, fossils 500 million years old, the Sakha people, travel advisories and similar places.',
         'Pilares del Lena, en Yakutia: torres de piedra de hasta 100 metros, fósiles de 500 millones de años, el pueblo sajá, los avisos y lugares parecidos.', 'Colonnes de la Lena, en Iakoutie : des tours de près de 100 mètres, des fossiles de 500 millions d’années, le peuple sakha et les avis de voyage.')
L_FONTE = ('Museu Americano de História Natural: o rio Lena (lida só em resumo)', 'American Museum of Natural History: the Lena River (read in summary only)', 'Museo Americano de Historia Natural: el río Lena (leída solo en resumen)', 'Musée américain d’histoire naturelle : la Lena (lue en résumé seulement)')
# ---- Estreito de Bering
B_CAIXA = (('⚠ Lado russo: não viaje agora.', 'Os Estados Unidos põem a Rússia no nível 4, “não viajar” (29 de dezembro de 2025). O Reino Unido desaconselha qualquer viagem ao país (1º de dezembro de 2026), e o Canadá pede para evitar qualquer viagem (19 de novembro de 2026). O que esta página traz de viagem vale só para o Alasca.'),
           ('⚠ Russian side: do not travel now.', 'The United States puts Russia at level 4, “do not travel” (29 December 2025). The United Kingdom advises against all travel to the country (1 December 2026), and Canada says to avoid all travel (19 November 2026). The travel information on this page is for Alaska only.'),
           ('⚠ Lado ruso: no viajes ahora.', 'Estados Unidos pone a Rusia en el nivel 4, “no viajar” (29 de diciembre de 2025). El Reino Unido desaconseja cualquier viaje al país (1 de diciembre de 2026), y Canadá pide evitar cualquier viaje (19 de noviembre de 2026). Lo que esta página trae de viaje vale solo para Alaska.'),
           ('⚠ Côté russe : ne vous y rendez pas en ce moment.', 'Les États-Unis placent la Russie au niveau 4, « ne pas voyager » (29 décembre 2025). Le Royaume-Uni déconseille tout voyage dans le pays (1er décembre 2026), et le Canada demande d’éviter tout voyage (19 novembre 2026). Les informations de voyage de cette page ne concernent que l’Alaska.'))
B_LADO = ('Não vá. Os Estados Unidos, o Reino Unido e o Canadá pedem para não viajar à Rússia. Por isso esta página não ensina caminho nem travessia para lá.', 'Do not go. The United States, the United Kingdom and Canada advise against all travel to Russia. That is why this page gives no route or crossing to it.',
          'No vayas. Estados Unidos, el Reino Unido y Canadá piden no viajar a Rusia. Por eso esta página no explica cómo llegar ni cómo cruzar hasta allí.', 'N’y allez pas. Les États-Unis, le Royaume-Uni et le Canada déconseillent tout voyage en Russie. C’est pourquoi cette page n’indique ni accès ni traversée vers ce côté.')
B_FRONT = (('Nenhum barco deve cruzá-la sem autorização.', 'Não a cruze: do outro lado vale o aviso de não viajar.'), ('No boat should cross it without permission.', 'Do not cross it: the other side is under a do-not-travel advisory.'),
           ('Ningún barco debe cruzarla sin autorización.', 'No la cruces: del otro lado vale el aviso de no viajar.'), ('Aucun bateau ne doit la franchir sans autorisation.', 'Ne la franchissez pas : de l’autre côté, l’avis est de ne pas voyager.'))
B_CRED = (('Avisos e regras de segurança conferidos em 24 de dezembro de 2026.', ' O aviso sobre a Rússia, em 27 de dezembro de 2026.'), ('Safety advice and rules checked on 24 December 2026.', ' The advisory on Russia, on 27 December 2026.'),
          ('Avisos y reglas de seguridad verificados el 24 de diciembre de 2026.', ' El aviso sobre Rusia, el 27 de diciembre de 2026.'), ('Avis et règles de sécurité vérifiés le 24 décembre 2026.', ' L’avis sur la Russie, le 27 décembre 2026.'))
def acha(p, c):
    m = re.findall(p, c, re.S); assert len(m) == 1, (len(m), p[:90]); return m[0]
def fonte(u, t, l): return f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{nb(t, l)}</a></p>'
def trocas(s, l, c):
    n = LS.index(l); o = []; tr = lambda a, d: o.append({'antes': a, 'depois': d})
    k = acha(r'(<div class="dw-kicker">[^<]*</div>)<', c)
    if s in ('franz-josef-land', 'yamal-peninsula', 'lena-delta', 'manpupuner'):
        assert c.split('id="aviso"')[0].count('ds-note') == 0; tr(k, k + nota(*CAIXA_TU[n], l)); g = acha(r'</figure><div class="dw-grid2"><div>(.*?)</div>', c.split('id="aviso"')[0]); p = acha(r'(<p class="dw-p"><strong>(?:(?!</p>).)*</p>)', g)
        if s in ('yamal-peninsula', 'lena-delta'):
            tr(p, f'<p class="dw-p">{nb(PARTIDO[n], l)}</p>')
            f = acha(r'(<div class="dw-fact-v">(?:EUA e Reino Unido|US and UK|EE\. UU\. y Reino Unido|États-Unis et Royaume-Uni)[^<]*</div>)', c); tr(f, f'<div class="dw-fact-v">{nb(TRES[n], l)}</div>')
            a = acha('((?:' + '|'.join(re.escape(x) for x in ANTES_CANADA) + '))', c.replace('\xa0', ' ')); assert a in c; tr(a, a + CANADA[n])
            if 'travel.gc.ca' not in c and 'voyage.gc.ca' not in c: u = acha(r'(<p class="dw-small"><a href="https://www\.gov\.uk/foreign-travel-advice/russia[^"]*"(?:(?!</p>).)*</p>)', c); tr(u, u + fonte(*[(u_, q[n]) for u_, q in TB.F_GOV if 'gc.ca' in u_][0], l))
        else: r = re.sub(r'<strong>.*?</strong> (?:Ele conta|It|Cuenta|Il raconte)\b', INTRO[n], p); assert r != p; tr(p, r)
    if s == 'lena-pillars':
        ini = c.split('id="aviso"')[0]; b = acha(r'(<div class="ds-note">.*?</div>)', ini)
        if nota(*CAIXA[n], l) != b: tr(b, nota(*CAIXA[n], l))  # es: a página trata por usted; fr: espaço que não quebra
        le = acha(r'(<p class="dw-lead">.*?</p>)', c); tr(le, f'<p class="dw-lead">{nb(L_LEAD[n], l)}</p>'); d = acha(r'("description":"[^"]*","geo")', c); tr(d, f'"description":{json.dumps(L_LEAD[n], ensure_ascii=False)},"geo"')
        a, z = L_FATO[n]; tr(f'<div class="dw-fact-l">{a}</div>', f'<div class="dw-fact-l">{z}</div>'); tr(*L_AV[n]); a, z = L_CA[n]; tr(f'<div class="dw-fact-v">{a}</div>', f'<div class="dw-fact-v">{a}{z}</div>')
        v = acha(r'(<a href="#o-que-fazer" class="dw-nav-a">[^<]*</a>)', c); tr(v, f'<a href="#o-que-fazer" class="dw-nav-a">{TB.NAV["o-que-fazer"][n]}</a>')
        x = acha(r'(<section id="o-que-fazer".*?</section>)', c)
        ca = lambda q: f'<div class="ds-card"><div class="ds-card-body"><div class="ds-meta">{q[0]}</div><h3 class="dw-card-h">{q[1]}</h3><p class="dw-card-p">{nb(q[2], l)}</p></div></div>'
        cs = re.findall(r'<div class="ds-card"><div class="ds-card-body">.*?</p></div></div>', x, re.S); assert len(cs) == 5
        y = re.sub(r'<h2 class="dw-h2">.*?</h2><p class="dw-p">.*?</p>', lambda m: f'<h2 class="dw-h2">{TB.H_LUGAR[n]}</h2><p class="dw-p">{L_INTRO[n]}</p>', x, count=1, flags=re.S)
        for a, z in ((cs[0], ca(L_RIO[n])), (cs[1], ca(L_PEDRA[n])), (cs[3], re.sub(r'<p class="dw-card-p">.*?</p>', lambda m: f'<p class="dw-card-p">{L_SAKHA[n]}</p>', cs[3]))): assert y.count(a) == 1; y = y.replace(a, z)
        tr(x, y); u = acha(r'(<p class="dw-small"><a href="https://\w+\.wikipedia\.org/(?:(?!</p>).)*</p>)', c); tr(u, fonte('https://amnh.org/learn-teach/curriculum-collections/grace/grace-tracking-water-from-space/lena-basin-russia', L_FONTE[n], l) + u)
    if s == 'bering-strait':
        tr(k, k + nota(*B_CAIXA[n], l)); x = acha(r'(<section id="como-chegar".*?</section>)', c); p = re.findall(r'<h3 class="dw-h3">[^<]*</h3><p class="dw-p">[^<]*</p>', x)[-1]; assert re.search('russo|Russian|ruso|russe', p[:60]); tr(p, re.sub(r'<p class="dw-p">.*?</p>', lambda m: f'<p class="dw-p">{nb(B_LADO[n], l)}</p>', p))
        f = acha(r'(<div class="dw-fact-l">(?:Rússia|Russia|Rusia|Russie)</div><div class="dw-fact-v">[^<]*</div>)', acha(r'(<section id="custos".*?</section>)', c)); tr(f, ''); a, z = B_FRONT[n]; tr(a, nb(z, l)); a, z = B_CRED[n]; tr(a, a + z)
        w = re.findall(r'<p class="dw-small"><a href="https://en\.wikipedia\.org/(?:(?!</p>).)*</p>', acha(r'(<section id="creditos".*?</section>)', c), re.S)[-1]; tr(w, w + ''.join(fonte(u, q[n], l) for u, q in TB.F_GOV))
    d = acha(r'("dateModified":"[^"]*")', c); d != '"dateModified":"2026-12-27"' and tr(d, '"dateModified":"2026-12-27"')
    for t in o: assert c.count(t['antes']) == 1, (s, l, c.count(t['antes']), t['antes'][:90]); c = c.replace(t['antes'], t['depois'])
    return o, c
def monta():
    B = base(); F = {}; antes = {}; N = {}
    for s, (i, *_ ) in G.items():
        its = []
        for l in LS:
            fd = B[s][l]; o, c = trocas(s, l, fd['corpo']); N[s, l] = c; v = {'atualizado-em': HOJE}
            if s == 'lena-pillars': v.update({'titulo-seo': nb(L_TIT[LS.index(l)], l), 'descricao-seo': nb(L_SEO[LS.index(l)], l)})
            antes.setdefault(s, {'id': i, 'l': {}})['l'][l] = {'cmsLocaleId': LOC[l], **{k: fd[k] for k in ('corpo', *v)}}
            its.append({'id': i, 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'antes_sha256': {k: h(fd[k]) for k in ('corpo', *v)}, 'depois_sha256': h(c), 'fieldData': v, 'trocas': o})
        F['russia-aviso-' + s] = {'colecao': DEST, 'aviso': 'Aviso de viagem no alto (ferramentas/baikal-kola-2026-12-27/LEIA.md, parte 7). Gravar com trava-e-grava.sh; depois publicar só o espelho.', 'itens': its}
    return F, antes, N
if __name__ == '__main__':
    F, antes, N = monta()
    if sys.argv[1:] == ['confere']:
        assert all(json.load(open(f'{A}/fila/{a}.json')) == q for a, q in F.items()) and json.load(gzip.open(A + '/antes-completo.json.gz')) == antes; print('filas em disco iguais às montadas agora'); sys.exit()
    os.makedirs(A + '/fila', exist_ok=True)
    with gzip.GzipFile(A + '/antes-completo.json.gz', 'wb', mtime=0) as g: g.write(json.dumps(antes, ensure_ascii=False).encode())
    for a, q in F.items(): json.dump(q, open(f'{A}/fila/{a}.json', 'w'), ensure_ascii=False, indent=1); print(a, [len(i['trocas']) for i in q['itens']])
