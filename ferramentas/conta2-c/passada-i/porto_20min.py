"""Conta 2 I, 29/12/2026. Porto Jofre: o limite de 20 minutos passa a ser dito "segundo as notícias" (o texto oficial da Resolução Consema 85/11 não foi achado).
Uso, na raiz:  porto_20min.py fila   -> escreve ferramentas/cms/fila/conta2i-porto-jofre-20min.json e confere com o texto de hoje
               porto_20min.py py     -> SÓ DEPOIS DO SIM DO ALBERTO: põe o mesmo no gerador (porto_jofre.py)"""
import json, sys
FAUNA = 'ferramentas/destinos/fauna-2026-12-29/'; FILA = 'ferramentas/cms/fila/'; ID = '6b3328a9db41d21c5e0a985b'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
CORPO = {
 'pt': [('é o tempo máximo diante do animal<', 'é o tempo máximo diante do animal, segundo as notícias<'),
        ('no máximo 20 minutos diante do animal. Depois, dê lugar.', 'no máximo 20 minutos diante do animal, segundo as notícias. Depois, dê lugar.')],
 'en': [('maximum time with the animal<', 'maximum time with the animal, according to news reports<'),
        ('20 minutes at most with the animal. Then make room for others.', '20 minutes at most with the animal, according to news reports. Then make room for others.')],
 'es': [('es el tiempo máximo ante el animal<', 'es el tiempo máximo ante el animal, según la prensa<'),
        ('20 minutos como máximo ante el animal. Después, deja sitio.', '20 minutos como máximo ante el animal, según la prensa. Después, deja sitio.')],
 'fr': [('au maximum devant l’animal<', 'au maximum devant l’animal, selon la presse<'),
        ('20 minutes au plus devant l’animal. Ensuite, laissez la place.', '20 minutes au plus devant l’animal, selon la presse. Ensuite, laissez la place.')]}
RESUMO = {
 'pt': ('A regra do estado limita a observação a 20 minutos e proíbe dar comida.', 'Segundo as notícias, a regra do estado limita a observação a 20 minutos e proíbe dar comida.'),
 'en': ('State rules limit each sighting to 20 minutes and ban feeding.', 'According to news reports, state rules limit each sighting to 20 minutes and ban feeding.'),
 'es': ('La norma del estado limita la observación a 20 minutos y prohíbe dar comida.', 'Según la prensa, la norma del estado limita la observación a 20 minutos y prohíbe dar comida.'),
 'fr': ('La règle de l’État limite l’observation à 20 minutes et interdit de nourrir.', 'Selon la presse, la règle de l’État limite l’observation à 20 minutes et interdit de nourrir.')}
J = lambda p: json.load(open(p, encoding='utf8'))
def hoje():
    r = {i['cmsLocaleId']: dict(i['fieldData']) for i in J(FILA + 'destinos-fauna-2026-12-29-1.json')['itens'] if i['id'] == ID}
    for i in J(FILA + 'conta2h-29.json')['itens']:
        if i['id'] == ID:
            f = r[i['cmsLocaleId']]
            for t in i['trocas']: assert f['corpo'].count(t['antes']) == 1; f['corpo'] = f['corpo'].replace(t['antes'], t['depois'])
    return r
if sys.argv[1:] == ['fila']:
    H = hoje(); its = []
    for l, c in LOC.items():
        a, d = RESUMO[l]; f = H[c]
        for x, _ in CORPO[l]: assert f['corpo'].count(x) == 1, (l, x, f['corpo'].count(x))
        assert f['resumo'].count(a) == 1; novo = f['resumo'].replace(a, d); assert len(novo) <= 330, (l, len(novo))
        its.append({'id': ID, 'cmsLocaleId': c, 'slug': 'porto-jofre-jaguars', 'lingua': l, 'antes_esperado': {'resumo': f['resumo']}, 'fieldData': {'resumo': novo}, 'trocas': [{'antes': x, 'depois': y} for x, y in CORPO[l]]})
        print(l, len(novo), novo)
    json.dump({'colecao': '6b0837c81c01a8c7356ac72e', 'aviso': 'SO DEPOIS DO SIM DO ALBERTO. O resumo entra inteiro (a trava so confere o corpo): se o resumo do CMS for outro, parar.', 'itens': its},
              open(FILA + 'conta2i-porto-jofre-20min.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
elif sys.argv[1:] == ['py']:
    p = FAUNA + 'porto_jofre.py'; s = open(p, encoding='utf8').read()
    for l in LOC:
        for a, d in CORPO[l] + [RESUMO[l]]:
            a, d = (a.rstrip('<'), d.rstrip('<'))
            assert s.count(a) == 1, (l, a, s.count(a))
            s = s.replace(a, d)
    open(p, 'w', encoding='utf8').write(s); print('porto_jofre.py pronto; conferir com compara_fauna.py conta2i-porto-jofre-20min.json')
else: print(__doc__)
