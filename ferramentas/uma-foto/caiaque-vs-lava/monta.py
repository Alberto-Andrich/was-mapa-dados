"""Caiaque vs Lava, volta ao site (26/12/2026). Só lê o repositório; escreve nesta pasta e a fila do CMS. Não grava no CMS, não toca em worker/ nem v1/.
Uso, na raiz: python3 -B ferramentas/uma-foto/caiaque-vs-lava/monta.py
Sai: TEXTO-PT.md, TEXTOS-4-LINGUAS.md, entrada-1.0.3.js/.json, historia-1.0.4.js, porteiro/porteiro.js, busca/gerar_indice.py e ferramentas/cms/fila/caiaque-vs-lava-2026-12-26.json"""
import copy, gzip, hashlib, html, json, os, re
from html.parser import HTMLParser
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); LG = ('pt', 'en', 'es', 'fr'); S = 'caiaque-vs-lava'
USGS = 'https://www.usgs.gov/news/volcano-watch-beware-perilous-beauty-lava-entering-ocean'
N = '\u00a0'
TEXTO = {
'pt': ['Naquela época, o Kīlauea, no Havaí, proporcionava um dos mais impressionantes fenômenos vulcânicos do planeta: o encontro da lava incandescente com as águas do oceano Pacífico. Estávamos lá em 2013, gravando o programa <em>Kaiak</em>, para o Canal Off, e, por causa da falta de água nas cachoeiras, acabamos tendo alguns dias livres. Foi aí que uma pessoa do lugar nos convidou para conhecer o vulcão. A ideia era só passar de barco ao longo da lava e observar o fenômeno. Não sabíamos o que nos esperava.',
 'Chegamos ainda de madrugada, para pegar uma luz boa e fotografar a lava. Tudo era diferente, uma visão a que não estávamos acostumados, uma mistura de adrenalina e curiosidade. A lava caía na água a dez metros de nós. Aquela visão era chocante e motivou Pedro Oliva, protagonista do programa e atleta extremo, a colocar o caiaque na água. Nada disso estava planejado: a decisão dele foi espontânea.',
 'A foto também não estava planejada. Mesmo sem ter um <em>briefing</em>, comecei a clicar o Pedro na água enquanto ele se aproximava da lava. Foi um ato reflexo, do momento, uma combinação de oportunidade, curiosidade e improviso. Logo depois, o sol já havia subido e a luz mudou completamente. Tivemos sorte de chegar ali na hora certa, porque o sol nascente interfere positivamente na coloração da lava. Além disso, ver o trabalho do Pedro se esquivando, com as ondas jogando o caiaque dele para perto da lava, foi espetacular!',
 'Acabamos dando ao ensaio o título <em>Caiaque vs o Monstro de Lava</em>. Até hoje vendo essa foto para publicações do mundo todo, da NatGeo a revistas chinesas.',
 'Pesquisando os registros do Serviço Geológico dos Estados Unidos (USGS), confirmei uma lembrança: poucos meses depois da nossa expedição, a lava deixou de chegar ao oceano. Ela havia voltado a alcançá-lo em novembro de 2012 e parou em agosto de 2013. Um novo fluxo só chegou ao mar em 26 de julho de 2016, quase três anos depois. Em abril de 2018 terminou a erupção do Puʻu ʻŌʻō, iniciada em janeiro de 1983: foram 35 anos, a mais longa conhecida na zona de rifte leste do Kīlauea em mais de 500 anos. Tivemos o privilégio de estar ali dentro de uma janela muito particular da história do vulcão.'],
'en': ['Back then, Kīlauea, in Hawaii, offered one of the most impressive volcanic phenomena on the planet: the meeting of glowing lava and the waters of the Pacific Ocean. We were there in 2013, filming the show <em>Kaiak</em> for the Brazilian channel Canal Off and, because the waterfalls were short of water, we ended up with a few days off. That was when a local invited us to see the volcano. The idea was just to go past the lava by boat and watch the phenomenon. We didn’t know what was in store for us.',
 'We arrived before daybreak to catch good light for photographing the lava. Everything was different, a sight we weren’t used to, a mixture of adrenaline and curiosity. The lava was falling into the water ten meters from us. It was a staggering sight, and it moved Pedro Oliva, star of the show and extreme athlete, to put his kayak in the water. None of this was planned: his decision was spontaneous.',
 'The photo wasn’t planned either. Even without a briefing, I started shooting Pedro in the water as he got closer to the lava. It was a reflex, in the moment, a combination of opportunity, curiosity and improvisation. Soon afterwards the sun was up and the light changed completely. We were lucky to get there at the right time, because the rising sun really brings out the color of the lava. On top of that, watching Pedro at work, dodging as the waves threw his kayak toward the lava, was spectacular!',
 'We ended up giving the shoot the title <em>Kayak vs the Lava Monster</em>. To this day I still sell this photo to publications all over the world, from NatGeo to Chinese magazines.',
 'Going through the records of the United States Geological Survey (USGS), I confirmed something I remembered: a few months after our expedition, the lava stopped reaching the ocean. It had returned to the sea in November 2012 and stopped in August 2013. A new flow did not reach the ocean until July 26, 2016, almost three years later. In April 2018 the Puʻu ʻŌʻō eruption, which had begun in January 1983, came to an end: it had lasted 35 years, the longest known in Kīlauea’s East Rift Zone in more than 500 years. We had the privilege of being there within a very particular window in the volcano’s history.'],
'es': ['En aquella época, el Kīlauea, en Hawái, ofrecía uno de los fenómenos volcánicos más impresionantes del planeta: el encuentro de la lava incandescente con las aguas del océano Pacífico. Estábamos allí en 2013, grabando el programa <em>Kaiak</em> para el canal brasileño Canal Off y, por la falta de agua en las cascadas, acabamos teniendo algunos días libres. Fue entonces cuando una persona del lugar nos invitó a conocer el volcán. La idea era solo pasar en barco a lo largo de la lava y observar el fenómeno. No sabíamos lo que nos esperaba.',
 'Llegamos de madrugada, para tener buena luz y fotografiar la lava. Todo era diferente, una visión a la que no estábamos acostumbrados, una mezcla de adrenalina y curiosidad. La lava caía al agua a diez metros de nosotros. Aquella visión era impactante y motivó a Pedro Oliva, protagonista del programa y atleta extremo, a poner el kayak en el agua. Nada de esto estaba planeado: su decisión fue espontánea.',
 'La foto tampoco estaba planeada. Aun sin haber tenido un <em>briefing</em>, empecé a fotografiar a Pedro en el agua mientras se acercaba a la lava. Fue un acto reflejo, del momento, una combinación de oportunidad, curiosidad e improvisación. Poco después el sol ya había subido y la luz cambió por completo. Tuvimos suerte de llegar en el momento justo, porque el sol naciente influye positivamente en el color de la lava. Además, ver el trabajo de Pedro esquivando, con las olas empujando su kayak hacia la lava, ¡fue espectacular!',
 'Al final le dimos a la sesión el título <em>Kayak vs. el monstruo de lava</em>. Hasta hoy sigo vendiendo esta foto a publicaciones de todo el mundo, desde NatGeo hasta revistas chinas.',
 'Al investigar en los registros del Servicio Geológico de Estados Unidos (USGS), confirmé un recuerdo: pocos meses después de nuestra expedición, la lava dejó de llegar al océano. Había vuelto a alcanzarlo en noviembre de 2012 y paró en agosto de 2013. Un nuevo flujo no llegó al mar hasta el 26 de julio de 2016, casi tres años después. En abril de 2018 terminó la erupción del Puʻu ʻŌʻō, iniciada en enero de 1983: fueron 35 años, la más larga conocida en la zona de rift este del Kīlauea en más de 500 años. Tuvimos el privilegio de estar allí dentro de una ventana muy particular de la historia del volcán.'],
'fr': [f'À cette époque, le Kīlauea, à Hawaï, offrait l’un des phénomènes volcaniques les plus impressionnants de la planète{N}: la rencontre de la lave incandescente avec les eaux de l’océan Pacifique. Nous étions là en 2013 pour tourner l’émission <em>Kaiak</em>, pour la chaîne brésilienne Canal Off, et, à cause du manque d’eau dans les cascades, nous nous sommes retrouvés avec quelques jours libres. C’est alors qu’une personne du coin nous a invités à découvrir le volcan. L’idée était simplement de longer la lave en bateau et d’observer le phénomène. Nous ne savions pas ce qui nous attendait.',
 f'Nous sommes arrivés avant l’aube pour avoir une belle lumière et photographier la lave. Tout était différent, un spectacle auquel nous n’étions pas habitués, un mélange d’adrénaline et de curiosité. La lave tombait dans l’eau à dix mètres de nous. Cette vision était saisissante, et elle a poussé Pedro Oliva, vedette de l’émission et athlète de l’extrême, à mettre son kayak à l’eau. Rien de tout cela n’était prévu{N}: sa décision a été spontanée.',
 f'La photo n’était pas prévue non plus. Même sans <em>briefing</em>, j’ai commencé à photographier Pedro sur l’eau pendant qu’il s’approchait de la lave. C’était un réflexe, sur le moment, un mélange d’occasion, de curiosité et d’improvisation. Peu après, le soleil était déjà levé et la lumière a complètement changé. Nous avons eu la chance d’arriver au bon moment, car le soleil levant met en valeur la couleur de la lave. Et voir le travail de Pedro, qui esquivait pendant que les vagues poussaient son kayak vers la lave, c’était spectaculaire{N}!',
 'Nous avons finalement donné à la série le titre <em>Kayak contre le monstre de lave</em>. Aujourd’hui encore, je vends cette photo à des publications du monde entier, de NatGeo à des magazines chinois.',
 f'En consultant les archives de l’Institut d’études géologiques des États-Unis (USGS), j’ai confirmé un souvenir{N}: quelques mois après notre expédition, la lave a cessé d’atteindre l’océan. Elle l’avait de nouveau atteint en novembre 2012 et s’est arrêtée en août 2013. Une nouvelle coulée n’est arrivée à la mer que le 26 juillet 2016, près de trois ans plus tard. En avril 2018 s’est achevée l’éruption du Puʻu ʻŌʻō, commencée en janvier 1983{N}: elle a duré 35 ans, la plus longue connue dans la zone de rift est du Kīlauea depuis plus de 500 ans. Nous avons eu le privilège d’être là pendant une période très particulière de l’histoire du volcan.']}
AVISO = {
'pt': ('Aviso da WAS:', 'a foto foi feita por profissionais. Não repita, nem a pé nem de barco. A lava que entra no mar solta um vapor ácido e pode causar explosões, e o terreno novo desaba sem aviso. Já houve mortes. O USGS recomenda ficar a pelo menos 400 metros do ponto em que a lava entra no mar.', 'Fonte:', 'USGS, 28 de julho de 2016'),
'en': ('WAS safety notice:', 'this photo was made by professionals. Do not repeat it, on foot or by boat. Lava entering the sea gives off acidic steam and can set off explosions, and newly formed land collapses without warning. People have died. The USGS advises staying at least 400 meters (one-quarter mile) from where lava enters the sea.', 'Source:', 'USGS, July 28, 2016'),
'es': ('Aviso de la WAS:', 'la foto fue hecha por profesionales. No lo repitas, ni a pie ni en barco. La lava que entra en el mar desprende un vapor ácido y puede causar explosiones, y el terreno nuevo se derrumba sin aviso. Ya ha habido muertes. El USGS recomienda mantenerse a 400 metros como mínimo del punto en que la lava entra en el mar.', 'Fuente:', 'USGS, 28 de julio de 2016'),
'fr': (f'Avertissement de la WAS{N}:', f'cette photo a été réalisée par des professionnels. Ne les imitez pas, ni à pied ni en bateau. La lave qui entre dans la mer dégage une vapeur acide et peut provoquer des explosions, et le terrain nouvellement formé s’effondre sans prévenir. Il y a déjà eu des morts. L’USGS recommande de rester à au moins 400{N}mètres de l’endroit où la lave entre dans la mer.', f'Source{N}:', 'USGS, 28 juillet 2016')}
RESUMO = {'pt': 'O plano era só ver a lava de barco. Pedro Oliva pôs o caiaque na água, e Alexandre Socci fez a foto de improviso.',
 'en': 'The plan was just to see the lava by boat. Pedro Oliva put his kayak in the water, and Alexandre Socci improvised the photo.',
 'es': 'El plan era solo ver la lava en barco. Pedro Oliva puso el kayak en el agua y Alexandre Socci improvisó la foto.',
 'fr': 'Il s’agissait juste de voir la lave en bateau. Pedro Oliva a mis son kayak à l’eau, et Alexandre Socci a improvisé la photo.'}
LOCAL = {'pt': 'Vulcão Kīlauea, Havaí, EUA', 'en': 'Kīlauea volcano, Hawaii, USA', 'es': 'Volcán Kīlauea, Hawái, EE. UU.', 'fr': 'Volcan Kīlauea, Hawaï, États-Unis'}
SUB = 'leading-de-destaque-do-texto'
def sha(v): return hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def uma(t, a, d): assert t.count(a) == 1, (a, t.count(a)); return t.replace(a, d)
def plano(x): return html.unescape(re.sub(r'<[^>]+>', '', x.replace('</p><p>', ' ')))
def le(p): return open(f'{R}/{p}', encoding='utf-8').read()
def grava(p, t): open(f'{A}/{p}', 'w', encoding='utf-8').write(t)

base = {x['lingua']: x for x in json.loads(le('ferramentas/uma-foto/historias-2026-12-25-b.json'))['itens'] if x['slug'] == S}
alt = {x['lingua']: x['fieldData'] for x in json.loads(le('ferramentas/uma-foto/historias-2026-12-25-alt.json'))['itens'] if x['slug'] == S}
desc = json.loads(le('ferramentas/seo-2026-12-26/descricoes/descricoes.json'))['/historias/' + S]
assert set(base) == set(alt) == set(LG)

# ---------- fila do CMS ----------
pag = gzip.open(R + '/backup-webflow/oficial-antigo-2026-12-22/mundo-was_uma-foto-uma-historia.gz', 'rt', encoding='utf-8').read()
velho = html.unescape(re.search(r'href="/historias/caiaque-vs-lava"[\s\S]*?txtdiv-parag">([\s\S]*?)</div>', pag)[1])
tenta = {'name': ['Caiaque vs Lava'], 'pessoa-s-que-aparece-m-na-foto': ['Pedro Oliva'], 'copyright': [base['pt']['fieldData']['copyright']], 'subtitulo': [base['pt']['fieldData']['subtitulo'], base['pt']['fieldData']['subtitulo'] + '.'],
 'local-da-foto': ['Kilauea National Park, Havaí, EUA', 'Kilauea National Park, Havaí', 'Kilauea National Park, Havaí.', 'Kilauea National Park, Havaí, EUA.', 'Havaí'], 'historia-html': [velho, velho.strip(), velho + ' '], 'keywords': [base['pt']['fieldData']['keywords']]}
itens, provado = [], set()
for l in LG:
    x = copy.deepcopy(base[l]); f = x['fieldData']; n, r, fo, ft = AVISO[l]
    f['historia'] = ''.join(f'<p>{p}</p>' for p in TEXTO[l]) + f'<p><strong>{n}</strong> {r} {fo} <a href="{USGS}">{ft}</a>.</p>'
    f['historia-html'] = plano(f['historia']); f['local-da-foto'] = LOCAL[l]; f[SUB] = desc[l]
    if l == 'pt': f['keywords'] = uma(f['keywords'], ' Surf na Lava,', '')
    somas = {**x['antes_sha256'], SUB: sha(None)}; esp = {SUB: None}
    for c, vs in tenta.items():
        for v in vs:
            if sha(v) == somas[c]: esp[c] = v; provado.add(c)
    assert set(f) == set(somas), set(f) ^ set(somas)
    tudo = json.dumps(f, ensure_ascii=False)
    assert not re.search('[—–]|2012, mas|único lugar|only place|único lugar|seul endroit|National Park|terremoto|earthquake', tudo), l
    assert 120 <= len(desc[l]) <= 155 and len(RESUMO[l]) <= 155 and f['historia'].count('<p>') == 6, (l, len(desc[l]), len(RESUMO[l]))
    itens.append({'id': x['id'], 'cmsLocaleId': x['cmsLocaleId'], 'slug': S, 'lingua': l, 'antes_esperado': esp, 'antes_sha256': somas, 'fieldData': f})
nums = [sorted(re.findall(r'\d+', re.sub('one-quarter', '', ' '.join(TEXTO[l])))) for l in LG]; assert all(n == nums[0] for n in nums), nums
open(R + '/ferramentas/cms/fila/caiaque-vs-lava-2026-12-26.json', 'w', encoding='utf-8').write(json.dumps({'colecao': '64deae254b5dc28b318043ce', 'aviso': 'SÓ COM O ACEITE DO ALBERTO. Rodar gravar.py em modo teste, depois ferramentas/uma-foto/confere_trava.py com esta fila e o backup que o teste guardou; gravar só com PODE GRAVAR. O gravar.py tira do rascunho. O valor antigo de ' + SUB + ' (vazio) é deduzido: a trava recusa se não for.', 'itens': itens}, ensure_ascii=False, indent=1))

# ---------- página de entrada (11 cartões) e script das histórias ----------
e = json.loads(le('v1/uma-foto/entrada-1.0.2.json')); molde = next(x for x in e['itens'] if x['s'] == 'paepalanthus')
o = {'s': S, 'pronta': True, 'c': 'Alexandre Socci / WAS', 'f': alt['pt']['thumb-principal']['url'], 'g': alt['pt']['foto-para-tela-cheia']['url']}
for l in LG: o[l] = {'t': base[l]['fieldData']['name'], 'r': RESUMO[l], 'a': alt[l]['thumb-principal']['alt'], 'h': ('' if l == 'pt' else '/' + l) + '/historias/' + S}
assert set(o) == set(molde) - {'pos', 'w'} and all(o[l].keys() == molde[l].keys() for l in LG)
i = [x['s'] for x in e['itens']].index('de-volta-as-origens-da-terra'); e['itens'].insert(i, o); e['v'] = '1.0.3'  # entre Ruver Bandeira e Alberto Andrich: o mesmo autor não fica em cartões seguidos
assert len(e['itens']) == 11 and all(a['c'] != b['c'] for a, b in zip(e['itens'], e['itens'][1:]))
grava('entrada-1.0.3.json', json.dumps(e, ensure_ascii=False, separators=(',', ':')))
j = uma(le('v1/uma-foto/entrada-1.0.2.js'), "var VERSAO = '1.0.2'", "var VERSAO = '1.0.3'")
grava('entrada-1.0.3.js', uma(j, '   1.0.2 (25/12/2026) =', '   1.0.3 (26/12/2026) = volta Caiaque vs Lava, com o texto acertado com o autor (11 ao todo). Desfazer: 1.0.2.\n   1.0.2 (25/12/2026) ='))
j = uma(le('v1/uma-foto/historia-1.0.3.js'), 'uma-foto/entrada-1.0.2.json', 'uma-foto/entrada-1.0.3.json') if le('v1/uma-foto/historia-1.0.3.js').count('uma-foto/entrada-1.0.2.json') == 1 else le('v1/uma-foto/historia-1.0.3.js').replace("W + 'uma-foto/entrada-1.0.2.json'", "W + 'uma-foto/entrada-1.0.3.json'")
assert "W + 'uma-foto/entrada-1.0.3.json'" in j
grava('historia-1.0.4.js', uma(j, 'v1.0.3, 25/12/2026.', 'v1.0.4, 26/12/2026.\n   1.0.4 = lê a lista de 11 histórias (entrada-1.0.3.json). Desfazer: 1.0.3.'))

# ---------- porteiro e busca: só a proposta ----------
grava('porteiro/porteiro.js', uma(le('worker/porteiro.js'), "'um-amigo-na-fronteira|caiaque-vs-lava|escoltado-no-iemen'", "'um-amigo-na-fronteira|escoltado-no-iemen'"))
grava('busca/gerar_indice.py', uma(le('ferramentas/busca/gerar_indice.py'), '(um-amigo-na-fronteira|caiaque-vs-lava|escoltado-no-iemen)', '(um-amigo-na-fronteira|escoltado-no-iemen)'))

# ---------- textos para ler ----------
def md(t): return re.sub(r'<a href="([^"]+)">([^<]+)</a>', r'[\2](\1)', re.sub(r'</?strong>', '**', re.sub(r'</?em>', '*', t.replace('</p><p>', '\n\n').replace('<p>', '').replace('</p>', ''))))
def bloco(it):
    f = it['fieldData']; return f"# {f['name']}\n\n*{f['subtitulo']}*\n\nAlexandre Socci\n\n" + md(f['historia']) + '\n'
grava('TEXTO-PT.md', bloco(itens[0]))
t = '# Caiaque vs Lava: textos nas 4 línguas (26/12/2026)\n\nGerado por `monta.py`.\n\n| Língua | Resumo do cartão | Descrição para o Google | Letras | Texto alternativo | Local |\n|---|---|---|---|---|---|\n'
t += ''.join(f"| {l} | {RESUMO[l]} | {desc[l]} | {len(desc[l])} | {o[l]['a']} | {LOCAL[l]} |\n" for l in LG)
grava('TEXTOS-4-LINGUAS.md', t + ''.join(f"\n---\n**{x['lingua']}**\n\n" + bloco(x) for x in itens))
print('fila', len(itens), 'itens; texto antigo provado pelo SHA em', sorted(provado), '; só com SHA:', sorted(set(base['pt']['antes_sha256']) - provado))
