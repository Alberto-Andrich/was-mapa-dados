"""Gera e confere a fila do CMS com os anos de nascimento de Beto Pandiani (1957) e Flávio Leão (1947). 26/12/2026.
Uso: python3 ferramentas/perfis-anos-2026-12-26/gerar_fila.py   (não grava no CMS; lê a cópia mais nova dos corpos, de 22/12)
Cada "antes" precisa existir uma única vez no corpo, senão para. Só entra o ano: nunca dia nem mês."""
import gzip, json, os, re
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(AQUI + '/../..')
COL = '6b0837c0a87db1ef502abe95'; BETO = '6b1ef1d1308ef738e3eb5076'; FLAVIO = '6b13f1a925a2f752e609a1c8'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
corpos = {(o['id'], o['loc']): o['valor'] for o in json.load(gzip.open(f'{RAIZ}/backup-webflow/trafego-corpos-otimiza-2026-12-22-0144/{COL}.json.gz')) if o['id'] in (BETO, FLAVIO)}
F = lambda l, v: f"<div class='dw-fact-l'>{l}</div><div class='dw-fact-v'>{v}</div>"
TL = lambda a, t: f"<div class='dw-tl-item'><div class='dw-tl-dot'></div><div class='dw-tl-y'>{a}</div><div class='dw-tl-t'>{t}</div></div>"
# língua: nacionalidade (linha da ficha), nascimento, linha do tempo, primeiro item atual, país no dado do Google, kicker do cartão
B = {
 'pt': (('Nacionalidade', 'Brasileira, de São Paulo'), ('Nascimento', '1957, Santos (SP)'), 'Nasce em Santos, São Paulo.', 'Entre Trópicos: de Miami a Ilhabela, em 289 dias.', 'Brasil', 'Oceanos e navegação · nascido em 1957'),
 'en': (('Nationality', 'Brazilian, from São Paulo'), ('Born', '1957, Santos (São Paulo, Brazil)'), 'Born in Santos, São Paulo.', 'Entre Trópicos: Miami to Ilhabela in 289 days.', 'Brazil', 'Oceans and navigation · born 1957'),
 'es': (('Nacionalidad', 'Brasileña, de São Paulo'), ('Nacimiento', '1957, Santos (São Paulo, Brasil)'), 'Nace en Santos, São Paulo.', 'Entre Trópicos: de Miami a Ilhabela en 289 días.', 'Brasil', 'Océanos y navegación · nacido en 1957'),
 'fr': (('Nationalité', 'Brésilienne, de São Paulo'), ('Naissance', '1957, Santos (São Paulo, Brésil)'), 'Naît à Santos, São Paulo.', 'Entre Trópicos : de Miami à Ilhabela en 289 jours.', 'Brésil', 'Océans et navigation · né en 1957')}
FL = {
 'pt': ([('Flávio tinha 65 anos, segundo ele mesmo conta, e o plano era seguir até Diamantina.', 'Flávio, nascido em 1947, planejava seguir até Diamantina.'),
         ('Perto de mil quilômetros aos 65 anos</h3>', 'Perto de mil quilômetros, concluídos aos 65 anos</h3>'),
         ('aos 65 anos, andou perto de mil quilômetros até Diamantina. Perfil', 'aos 65 anos, completou perto de mil quilômetros até Diamantina. Perfil')],
        'Flávio Leão caminhou da França a Santiago e a Lisboa, percorreu os quatro caminhos da Estrada Real e, aos 65 anos, completou quase mil km até Diamantina.'),
 'en': ([('Flávio was 65, as he tells it, and the plan was to go on to Diamantina.', 'Flávio, born in 1947, planned to go on to Diamantina.'),
         ('Close to a thousand kilometres at 65</h3>', 'Close to a thousand kilometres, completed at 65</h3>'),
         ('at 65, walked close to a thousand kilometres to Diamantina. Profile', 'at 65, completed close to a thousand kilometres to Diamantina. Profile')],
        'Flávio Leão walked from France to Santiago and Lisbon, covered all four trails of Brazil’s Estrada Real and, at 65, completed nearly 1,000 km to Diamantina.'),
 'es': ([('Flávio tenía 65 años, según cuenta él mismo, y el plan era llegar a Diamantina.', 'Flávio, nacido en 1947, planeaba llegar a Diamantina.'),
         ('Cerca de mil kilómetros a los 65 años</h3>', 'Cerca de mil kilómetros, completados a los 65 años</h3>'),
         ('a los 65 años, anduvo cerca de mil kilómetros hasta Diamantina. Perfil', 'a los 65 años, completó cerca de mil kilómetros hasta Diamantina. Perfil')],
        'Flávio Leão caminó de Francia a Santiago y a Lisboa, recorrió los cuatro caminos de la Estrada Real y, a los 65 años, completó casi mil km hasta Diamantina.'),
 'fr': ([('Flávio avait 65 ans, comme il le raconte lui-même, et voulait aller jusqu’à Diamantina.', 'Flávio, né en 1947, voulait aller jusqu’à Diamantina.'),
         ('Près de mille kilomètres à 65 ans</h3>', 'Près de mille kilomètres, achevés à 65 ans</h3>'),
         ('à 65 ans, parcouru près de mille kilomètres jusqu’à Diamantina. Portrait', 'à 65 ans, achevé près de mille kilomètres de marche jusqu’à Diamantina. Portrait')],
        'Flávio Leão a marché de la France à Compostelle puis Lisbonne, suivi les quatre chemins de l’Estrada Real et, à 65 ans, achevé près de 1 000 km de marche.')}
itens = []
for l in LOC:
    n, b, t, t0, pais, k = B[l]
    itens.append({'id': BETO, 'slug': 'beto-pandiani', 'lingua': l, 'cmsLocaleId': LOC[l], 'fieldData': {'kicker-do-card': k}, 'trocas': [
        {'antes': F(*n), 'depois': F(*b) + F(*n)},
        {'antes': TL('1994', t0), 'depois': TL('1957', t) + TL('1994', t0)},
        {'antes': f'"nationality": "{pais}", "sameAs"', 'depois': f'"nationality": "{pais}", "birthDate": "1957", "birthPlace": "Santos, São Paulo, Brasil", "sameAs"'}]})
for l in LOC:
    tr, d = FL[l]
    itens.append({'id': FLAVIO, 'slug': 'flavio-leao', 'lingua': l, 'cmsLocaleId': LOC[l], 'fieldData': {'descricao-seo': d}, 'trocas': [{'antes': a, 'depois': z} for a, z in tr]})
for it in itens:
    c = corpos[it['id'], it['cmsLocaleId']]
    for t in it['trocas']:
        assert c.count(t['antes']) == 1, (it['slug'], it['lingua'], c.count(t['antes']), t['antes'])
        c = c.replace(t['antes'], t['depois'])
    for j in re.findall(r"<script type='application/ld\+json'>(.*?)</script>", c, re.S): p = json.loads(j)
    ano = '1957' if it['id'] == BETO else '1947'
    assert p['about']['birthDate'] == ano and c.count('<div') == c.count('</div>'), it['slug']
    assert len(it['fieldData'].get('descricao-seo', '')) <= 160, len(it['fieldData']['descricao-seo'])
    print(it['slug'], it['lingua'], len(it['trocas']), 'trocas ok |', p['about']['birthDate'], p['about']['birthPlace'], '| descrição', len(it['fieldData'].get('descricao-seo', '')))
json.dump({'colecao': COL, 'itens': itens}, open(AQUI + '/perfis-anos-2026-12-26.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
