"""Monta a troca da abertura do Thistlegorm (26/12/2026): a fila do CMS (4 línguas), o atlas 1.0.41 da Home e o foco para o Mapa. Não usa rede. Na raiz: python3 -B ferramentas/fotos-guias/thistlegorm-2026-12-26/monta.py"""
import html, json, os, re
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..')
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'; N = 'Descendiendo_al_Thistlegorm-cor-was'; URL = f'{W}{N}-1600.webp'; FOCO = '61% 43%'
CM = 'https://commons.wikimedia.org/wiki/File:Descendiendo_al_Thistlegorm.jpg'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
ALT = {'pt': 'Quatro mergulhadores, vistos de costas, descem entre partes do casco do Thistlegorm cobertas de corais, em água azul',
       'en': 'Four divers, seen from behind, descend between coral-covered sections of the Thistlegorm’s hull in blue water',
       'es': 'Cuatro buzos, vistos de espaldas, descienden entre partes del casco del Thistlegorm cubiertas de corales, en agua azul',
       'fr': 'Quatre plongeurs, vus de dos, descendent entre des parties de la coque du Thistlegorm couvertes de coraux, dans une eau bleue'}
LEG = {'pt': 'Quatro mergulhadores descem até o Thistlegorm, no fundo do Mar Vermelho.', 'en': 'Four divers descend to the Thistlegorm, on the floor of the Red Sea.',
       'es': 'Cuatro buzos descienden hasta el Thistlegorm, en el fondo del mar Rojo.', 'fr': 'Quatre plongeurs descendent vers le Thistlegorm, au fond de la mer Rouge.'}
AJ = {'pt': 'cor ajustada pela WAS', 'en': 'color adjusted by WAS', 'es': 'color ajustado por la WAS', 'fr': 'couleurs ajustées par la WAS'}
FO = {'pt': 'Foto: ', 'en': 'Photo: ', 'es': 'Foto: ', 'fr': 'Photo&nbsp;: '}
def figura(l):
    return (f'<figure class="ds-hero"><img src="{URL}" srcset="{W}{N}-800.webp 800w, {URL} 1500w" sizes="(max-width: 1440px) 96vw, 1380px" alt="{html.escape(ALT[l])}" class="ds-hero-img" style="object-position:{FOCO}" fetchpriority="high" decoding="async">'
            f'<figcaption class="dw-cap">{LEG[l]} {FO[l]}Gustavo Gerdel, CC BY-SA 4.0 ({AJ[l]}), via <a href="{CM}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>')
def corpos():
    d = json.load(open(R + '/ferramentas/cms/fila/seguranca-urgentes-1.json', encoding='utf-8')); inv = {v: k for k, v in LOC.items()}
    return {inv[i['cmsLocaleId']]: i['fieldData']['corpo'] for i in d['itens'] if i['id'] == ID}
ID = '6b08561cb5c58cdaf4ca77e9'
def trocas(l, c):
    f = re.findall(r'<figure class=["\']ds-hero["\'].*?</figure>', c, re.S); assert len(f) == 1 and 'wrack4' in f[0]
    T = [{'antes': f[0], 'depois': figura(l)}]; n = c.replace(f[0], figura(l))
    for u in re.findall(r'.{40}https://cdn\.prod\.website-files\.com/[^"\'&]*thistlegorm-gal-01\.(?:jpeg|webp)', n):
        assert '"image":"' in u, u
        T.append({'antes': u, 'depois': u[:u.index('https://')] + URL})
    for t in T: assert c.count(t['antes']) == 1; c = c.replace(t['antes'], t['depois'])
    assert 'gal-01' not in c and 'wrack4' not in c, l
    return T, c
if __name__ == '__main__':
    C = corpos(); assert set(C) == set(LOC); itens = []
    for l in LOC:
        T, novo = trocas(l, C[l]); print(l, len(T), 'trocas;', len(C[l]), '->', len(novo))
        itens.append({'id': ID, 'cmsLocaleId': LOC[l], 'slug': 'ss-thistlegorm', 'lingua': l, 'fieldData': {'foto-principal': None, 'foto-de-compartilhamento-worker': URL}, 'trocas': T})
    json.dump({'colecao': '6b0837c81c01a8c7356ac72e', 'itens': itens}, open(R + '/ferramentas/cms/fila/thistlegorm-abertura-2026-12-26.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    a = open(R + '/v1/home/destinos-atlas-1.0.40.js', encoding='utf-8').read()
    def um(x, y):
        global a; assert a.count(x) == 1, x; a = a.replace(x, y)
    um("'ss-thistlegorm':'70% 50%'", f"'ss-thistlegorm':'{FOCO}'")
    um("var FOTOW={", f"var FOTOW={{'ss-thistlegorm':['{URL}','{ALT['pt']}'],")
    um("var ALTD={};", "var ALTD={'ss-thistlegorm':" + json.dumps(ALT, ensure_ascii=False) + "[LGx]};")
    a = "/* destinos-atlas-1.0.41 (26/12/2026) = 1.0.40 + Thistlegorm: foto nova do Worker (o campo Foto principal do CMS foi esvaziado), descrição nas 4 línguas e foco 61% 43%, para os 4 mergulhadores saírem inteiros. Desfazer: rodapé da Home de volta para destinos-atlas-1.0.40.js. Nunca editar: fazer versão nova. */\n" + a
    open(A + '/v1/home/destinos-atlas-1.0.41.js', 'w', encoding='utf-8').write(a)
    json.dump({'ss-thistlegorm': [{'chave': N, 't': 'Descendiendo al Thistlegorm.jpg', 'fp': 'File:Descendiendo_al_Thistlegorm.jpg', 'fx': 61, 'fy': 43, 'w': 1500, 'h': 1046, 'w800': 800, 'autor': 'Gustavo Gerdel',
        'alt': ALT, 'leg': LEG, 'cred': {l: f"{FO[l].replace('&nbsp;', chr(160))}Gustavo Gerdel, CC BY-SA 4.0 ({AJ[l]})" for l in LOC}}]}, open(A + '/escolhidas/mapa-thistlegorm.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
