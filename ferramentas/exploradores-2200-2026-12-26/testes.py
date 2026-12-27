"""gravar.py e confere_rotulo.py DE VERDADE contra um CMS de mentira com o texto de hoje (modelo: credito-was-ultimo). Nada vai para a rede; nenhum dado pessoal é mostrado. Uso: python3 -B testes.py"""
import copy, difflib, glob, importlib.util, tempfile
from monta_filas import *
_s = importlib.util.spec_from_file_location('testes1944', R + 'ferramentas/respostas-1944-2026-12-26/testes.py'); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)
T.TRAVA = AQUI + '/confere_rotulo.py'; N_ = 'exploradores-2200-rotulo'
its = json.load(open(FI + N_ + '.json'))['itens']; alvo = {(i['id'], i['cmsLocaleId']) for i in its}; assert len(its) == len(alvo) == 32
def ciclo(cms, nome):
    antes = copy.deepcopy(cms)
    s, e, cop, env, tr = T.roda(N_, cms, 'teste'); assert e is None and not env and cms == antes and tr.startswith('PODE GRAVAR 32'), (nome, e, tr)
    s, e, cop, env, tr = T.roda(N_, cms, 'gravar'); assert e is None and s.count(' igual') == 32 and 'DIFERENTE' not in s and len(env) == 32, (nome, e)
    assert all(set(x['fieldData']) == {'corpo'} for x in env)
    for k in cms:
        for c in cms[k]:
            if cms[k][c] != antes[k].get(c): assert k in alvo and c == 'corpo'
    for i in its:  # desfazendo as trocas, volta o texto de antes, letra por letra
        k = i['id'], i['cmsLocaleId']; v = cms[k]['corpo']
        for t in i['trocas']: assert v.count(t['depois']) == 1; v = v.replace(t['depois'], t['antes'])
        assert v == antes[k]['corpo']
        for j in re.findall(r"ld\+json['\"]>(.*?)</script>", cms[k]['corpo'], flags=re.S): json.loads(j)
    certo = copy.deepcopy(cms); s, e, _, env, tr = T.roda(N_, cms, 'gravar'); assert e and not env and cms == certo and tr.startswith('NÃO'), nome
    print('ok', nome, '| 32 itens: passa, grava igual, só o rótulo muda, repetir é recusado')
    return cms
base = T.mundo(); fim = ciclo(copy.deepcopy(base), 'texto de hoje')
# depois da so-ano: datas inteiras viram ano no CMS de mentira (só na memória)
x = copy.deepcopy(base); n = 0
for k in alvo:
    v = re.sub(r'("birthDate": ?")(\d{4})-\d\d-\d\d"', r'\1\2"', x[k]['corpo']); n += v != x[k]['corpo']; x[k]['corpo'] = v + ' '
ciclo(x, f'texto mexido por outra fila ({n} com data encurtada)')
for p in sorted(glob.glob(FI + 'so-ano-aventureiros*.json')):  # a de verdade, se já existir: as duas ordens
    f = json.load(open(p)); 
    if f['colecao'] != AV: continue
    y = copy.deepcopy(base); tocou = 0
    for i in f['itens']:
        k = i['id'], i['cmsLocaleId']
        if k not in y: continue
        for t in i.get('trocas') or []:
            if y[k]['corpo'].count(t['antes']) == 1: y[k]['corpo'] = y[k]['corpo'].replace(t['antes'], t['depois']); tocou += k in alvo
            if k in alvo: assert fim[k]['corpo'].count(t['antes']) == y[k]['corpo'].count(t['antes']) + (t['antes'] not in t['depois'] and base[k]['corpo'].count(t['antes'])) or fim[k]['corpo'].count(t['antes']) == base[k]['corpo'].count(t['antes']), 'as filas se tocam'
        if isinstance((i.get('fieldData') or {}).get('corpo'), str): print('ATENÇÃO:', os.path.basename(p), i['slug'], 'grava o corpo inteiro')
    ciclo(y, 'depois de ' + os.path.basename(p) + f' ({tocou} trocas nos mesmos perfis)')
# texto do rótulo mexido: recusa tudo
z = copy.deepcopy(base); k = sorted(alvo)[0]; t = next(i for i in its if (i['id'], i['cmsLocaleId']) == k)['trocas'][0]['antes']; z[k]['corpo'] = z[k]['corpo'].replace(t, 'x'); g = copy.deepcopy(z)
s, e, _, env, tr = T.roda(N_, z, 'gravar'); assert e and not env and z == g and tr.startswith('NÃO'); print('ok rótulo mexido: nada é gravado')
# conteúdo
CONS = {'pt': 'membro do conselho da entidade', 'en': 'sits on the boards of WAS', 'es': 'miembro del consejo de la entidad', 'fr': 'siège au conseil de la WAS'}
ROT = '|'.join(list(VEL.values()) + [FRLONGO]); FR = r'aventureiros? da WAS|WAS adventurers?|aventureros? de la WAS|aventuriers? de la WAS'
for l in LS:
    assert CONS[l] in fim[ID['marcos-palhares'], LOC[l]]['corpo']
    for s in SETE:
        v = fim[ID[s], LOC[l]]['corpo']; assert v.count(f"dw-kicker'>{NOV[l]} ·") == 1 and not re.search(r"dw-kicker'>(" + ROT + ')', v) and not re.search(FR, v), (s, l)
        for m in re.finditer(r"ds-meta'>(?:" + ROT + r")</div><h3 class='dw-card-h'>([^<]*)", v): assert m[1] == 'Karina Oliani', m[1]
for (i, l), fd in ATUAL.items():  # nenhum cartão do CMS leva a um dos sete com o rótulo velho
    for c, v in fd.items():
        if l and isinstance(v, str): v = fim[i, LOC[l]].get(c) or ''; assert not re.search(r"ds-meta'>(?:" + ROT + r")</div><h3 class='dw-card-h'>(?:Arthur Sim|Celso Cav|Marcos Pal|Max Ferc|Mike O|Sanner|S[ií]lvio Mar)", v), (SLUG.get(i), l, c)
print('ok conteúdo: 7 rótulos novos nas 4 línguas, Conselho do Marcos mantido, nenhum cartão velho para os sete')
# distância das trocas até os textos de nascimento
NASC = r'birthDate|[Nn]asc|[Bb]orn\b|[Nn]aci[ód]|[Nn]ace\b|\b[Nn]é\b|[Nn]aît|[Nn]aissance|[Bb]irth'
d = min(abs(m.start() - base[i['id'], i['cmsLocaleId']]['corpo'].index(t['antes'])) for i in its for t in i['trocas'] for m in re.finditer(NASC, base[i['id'], i['cmsLocaleId']]['corpo']))
print('menor distância entre uma troca e um texto de nascimento:', d, 'letras')
# v1-novos
A = AQUI + '/v1-novos/'
for novo, velho in (('sugestoes/wassugestoes06.json', 'sugestoes/wassugestoes05.json'), ('destinos/wasdestav-dados-5.json', 'destinos/wasdestav-dados-4.json')):
    a, b = json.load(open(R + 'v1/' + velho)), json.load(open(A + novo)); mud = [k for k in a['P'] if a['P'][k] != b['P'][k]]
    for k in mud:
        for t, u in zip(a['P'][k][3], b['P'][k][3]): t[0] = u[0]
    assert a == b and set(mud) <= set(SETE); print('ok', novo, '| só o rótulo de:', ', '.join(mud))
