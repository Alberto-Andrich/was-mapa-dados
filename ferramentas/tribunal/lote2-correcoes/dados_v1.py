"""Tribunal, lote 2: correções nos arquivos de nome fixo de v1/ (27/12/2026). Lê v1/ e escreve SÓ no espelho desta pasta (v1/ e ferramentas/, com os mesmos caminhos da raiz).
  python3 -B dados_v1.py            refaz o espelho a partir do v1/ de agora e confere tudo
Cada troca diz o arquivo, o caminho dentro do JSON, o trecho de hoje e o novo. O trecho tem de existir UMA vez naquele lugar; senão, para.
Francês: Neste dia e Linha do tempo guardam a tradução pela conta (FNV-1a) da frase em PORTUGUÊS. A chave nova entra e a antiga fica."""
import json, os, shutil, subprocess, sys, tempfile
AQ = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(AQ + '/../../..'); ESP = AQ
ND, NF = 'v1/neste-dia/neste-dia-dados.json', 'v1/neste-dia/neste-dia-fr.json'
LI, LD, LF = ('v1/linha-do-tempo/linha-do-tempo-%s.json' % x for x in ('dados', 'detalhes', 'fr'))
GT, RP, RI = 'v1/globo-tempo/globo-tempo-dados.json', 'v1/rotas-paradas.json', 'v1/rotas-indice-v2.json'
EX, EV, VI = 'v1/mapa-aventura/exploradores/exploradores-2-%s.json', 'v1/mapa-aventura/exploradores/exploradores-vida-2-%s.json', 'ferramentas/mapa-exploradores/fichas/vida.json'
LG = ('pt', 'en', 'es', 'fr')
def fnv(b):
    h = 0x811c9dc5
    for c in b: h = ((h ^ c) * 16777619) & 0xffffffff
    return '%08x' % h
def u16(s): b = s.encode('utf-16-le'); return [b[i] | b[i + 1] << 8 for i in range(0, len(b), 2)]
def u8(s): return s.encode()
def curto(s, n=60):  # a mesma regra de ferramentas/linha-do-tempo/adicionar.py
    s = s.rstrip('.'); return s if len(s) <= n else s[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'
D, F = {}, {}  # dados e formato (indentação) de cada arquivo
def abre(p):
    if p not in D:
        s = open(f'{R}/{p}', encoding='utf-8', newline='').read(); d = json.loads(s)
        for o in (dict(separators=(',', ':')), dict(indent=1)):
            for fim in ('', '\n'):
                if json.dumps(d, ensure_ascii=False, **o) + fim == s: F[p] = (o, fim)
        assert p in F, ('formato desconhecido', p); D[p] = d
    return D[p]
MUD = []
def onde(d, cam):
    for c in cam[:-1]: d = d[c]
    return d, cam[-1]
def troca(p, cam, a, b):
    o, k = onde(abre(p), cam); assert isinstance(o[k], str) and o[k].count(a) == 1, f'{p} {cam}: o trecho não aparece uma vez: {a!r}'
    MUD.append((p, cam, a, b)); o[k] = o[k].replace(a, b)
def quatro(p, cam, pares, junto=lambda c, n, l: c + [n]):
    for n, (l, x) in enumerate(zip(LG, pares)):
        if x: troca(p, junto(list(cam), n, l), *x)
def chave(p, un, velho, novo, fr, esp=None):  # chave nova do francês, logo antes da antiga
    t = abre(p)['t']; kv, kn = fnv(un(velho)), fnv(un(novo)); assert kv in t and kn not in t, (p, kv, kn)
    if esp: assert (kv, kn) == esp, ('a conta não bate com o documento', (kv, kn), esp)
    abre(p)['t'] = {k: v for a, b in t.items() for k, v in (((kn, fr), (a, b)) if a == kv else ((a, b),))}; MUD.append((p, ['t', kn], None, fr)); print(f'francês {p[3:]}: {kv} -> {kn}')
def num(a, de, por): return [(x, x.replace(de, por)) for x in a]
def fato(d, y, com): return next(n for n, f in enumerate(abre(ND)['fatos']) if (f['d'], f['y']) == (d, y) and f['t'][0].startswith(com))
def item(p, i): return next(n for n, x in enumerate(abre(p)['itens']) if x['id'] == i)
def rota(i): return next(n for n, x in enumerate(abre(RI)['rotas']) if x['id'] == i)

# 2.1 Speke
n = fato('09-15', 1864, 'Morre na Inglaterra'); velho = abre(ND)['fatos'][n]['t'][0]; fr = abre(NF)['t'][fnv(u16(velho))]
SP = [[('Com Burton, foi o primeiro europeu a chegar ao lago Vitória, em 1858, e em 1862 encontrou as quedas de Ripon', 'Foi o primeiro europeu a ver o lago Vitória, em 1858, e em 1862 chegou às quedas de Ripon'), ('que ele estava certo.', 'que ele estava certo sobre a saída do lago.')],
 [('With Burton he was the first European to reach Lake Victoria, in 1858, and in 1862 he found the Ripon Falls', 'He was the first European to see Lake Victoria, in 1858, and in 1862 he reached Ripon Falls'), ('He was later proved right.', 'He was later proved right about the lake’s outflow.')],
 [('Con Burton fue el primer europeo en llegar al lago Victoria, en 1858, y en 1862 encontró las cataratas Ripon', 'Fue el primer europeo en ver el lago Victoria, en 1858, y en 1862 llegó a las cataratas Ripon'), ('que tenía razón.', 'que tenía razón sobre la salida del lago.')],
 [('Avec Burton, il fut le premier Européen à atteindre le lac Victoria, en 1858, et en 1862 il découvrit les chutes Ripon', 'Il fut le premier Européen à voir le lac Victoria, en 1858, et en 1862 il atteignit les chutes Ripon'), ('qu’il avait raison.', 'qu’il avait raison sur la sortie du lac.')]]
for l in range(3):
    for a, b in SP[l]: troca(ND, ['fatos', n, 't', l], a, b)
for a, b in SP[3]: assert fr.count(a) == 1; fr = fr.replace(a, b)
chave(NF, u16, velho, abre(ND)['fatos'][n]['t'][0], fr, ('2b4a3fc9', '4ff7ca0f'))
T = json.load(open(AQ + '/trocas.json'))['john-hanning-speke']
for l in LG:
    r = next(x for x in T[l] if x['campo'] == 'resumo'); e = abre(EX % l)['e']; i = next(n for n, x in enumerate(e) if x['s'] == 'john-hanning-speke'); troca(EX % l, ['e', i, 't'], r['antes'], r['depois'])
i = next(n for n, x in enumerate(abre(EX % 'fr')['e']) if x['s'] == 'richard-burton'); troca(EX % 'fr', ['e', i, 't'], 'découvrit le lac Tanganyika avec Speke', 'atteignit le lac Tanganyika avec Speke')

# 2.2 Oates: frase curta, título cortado, texto longo
OA = ['Por volta do dia em que faz 32 anos, Lawrence Oates, doente, sai da barraca de Scott para não atrasar os outros.',
 "Around his 32nd birthday, the ailing Lawrence Oates walks out of Scott's tent into a blizzard so as not to hold back his companions.",
 'Hacia el día en que cumple 32 años, Lawrence Oates, enfermo, sale de la tienda de Scott hacia la ventisca para no retrasar a sus compañeros.',
 'Vers le jour de ses 32 ans, Lawrence Oates, malade, sort de la tente de Scott dans le blizzard pour ne pas retarder ses compagnons.']
n = fato('03-17', 1912, 'No dia em que faz 32 anos'); velho = abre(ND)['fatos'][n]['t'][0]; assert abre(LD)['det']['n152']['x'][0] == velho and len(OA[0]) < 120
tit = abre(LI)['itens'][item(LI, 'n152')]['t'][0]
for l in range(3):
    troca(ND, ['fatos', n, 't', l], abre(ND)['fatos'][n]['t'][l], OA[l]); troca(LD, ['det', 'n152', 'x', l], abre(LD)['det']['n152']['x'][l], OA[l])
    c = ['itens', item(LI, 'n152'), 't', l]; o, k = onde(abre(LI), c); troca(LI, c, o[k], curto(OA[l]))
chave(NF, u16, velho, OA[0], OA[3], ('ed652678', '959c0e29')); chave(LF, u8, velho, OA[0], OA[3], ('5e6de65b', 'd2d7b9ec')); chave(LF, u8, tit, curto(OA[0]), curto(OA[3]))
quatro(LD, ['det', 'n152', 'lx'], [('Em 17 de março de 1912, dia em que fazia 32 anos, Oates saiu', 'Por volta de 17 de março de 1912, dia em que fazia 32 anos, Oates saiu'), ('On 17 March 1912, his 32nd birthday, Oates walked out', 'Around 17 March 1912, his 32nd birthday, Oates walked out'),
 ('El 17 de marzo de 1912, el día en que cumplía 32 años, Oates salió', 'Hacia el 17 de marzo de 1912, el día en que cumplía 32 años, Oates salió'), ('Le 17 mars 1912, jour de ses 32 ans, Oates sortit', 'Vers le 17 mars 1912, jour de ses 32 ans, Oates sortit')])

# 2.2 A última barraca: 20 km
KM = [('a 18 km de um depósito', 'a cerca de 20 km de um depósito'), ('March 1912, 18 km from', 'March 1912, about 20 km from'), ('a 18 km de un depósito', 'a unos 20 km de un depósito'), ('à 18 km d’un dépôt', 'à environ 20 km d’un dépôt')]
velho = abre(LD)['det']['x-scott']['x'][0]; fr = abre(LF)['t'][fnv(u8(velho))]; assert fr.count(KM[3][0]) == 1
quatro(LD, ['det', 'x-scott', 'x'], KM[:3]); chave(LF, u8, velho, abre(LD)['det']['x-scott']['x'][0], fr.replace(*KM[3]))
for i in ('x-scott', 'n177', 'n315'): quatro(LD, ['det', i, 'lx'], num(('cerca de 18 quilômetros', 'about 18 kilometres', 'unos 18 kilómetros', 'environ 18 kilomètres'), '18', '20'))
quatro(GT, ['itens', item(GT, 'x-scott'), 'x'], KM)
quatro(RI, ['rotas', rota('scott'), 'txt'], KM, lambda c, n, l: c + [l])
quatro(RP, ['paradas', 'scott', 1, 5], num(('cerca de 18 km', 'about 18 km', 'unos 18 km', 'environ 18 km'), '18', '20'), lambda c, n, l: c + [l])

# 2.3 Wallace
quatro(LD, ['det', 'n14', 'lx'], [('Em 1858, em Ternate, chegou', 'Em 1858, nas Molucas, chegou'), ('In 1858, on Ternate, he arrived', 'In 1858, in the Moluccas, he arrived'), ('En 1858, en Ternate, llegó', 'En 1858, en las Molucas, llegó'), ('En 1858, à Ternate, il parvint', 'En 1858, aux Moluques, il parvint')])
quatro(LD, ['det', 'x-pa-alfred-russel-wallace-0-0', 'lx'], [('doente de febre em Ternate', 'doente de febre nas Molucas'), ('sick with fever on Ternate', 'sick with fever in the Moluccas'), ('enfermo de fiebre en Ternate', 'enfermo de fiebre en las Molucas'), ('fiévreux à Ternate', 'fiévreux aux Moluques')])
WA = ['Com febre, aqui ou na ilha vizinha de Gilolo, Wallace teve a ideia da seleção natural. De Ternate, mandou um ensaio a Charles Darwin.', 'Ill with fever, here or on the neighbouring island of Gilolo, Wallace hit on the idea of natural selection. From Ternate he sent an essay to Charles Darwin.',
 'Con fiebre, aquí o en la isla vecina de Gilolo, Wallace tuvo la idea de la selección natural. Desde Ternate envió un ensayo a Charles Darwin.', 'Fiévreux, ici ou sur l’île voisine de Gilolo, Wallace eut l’idée de la sélection naturelle. De Ternate, il envoya un essai à Charles Darwin.']
EL = [('voltou no comando da Victoria, com 18 homens.', 'voltou no comando da Victoria. Eram 18 homens, contando com ele.'), ('returned in command of the Victoria, with 18 men.', 'returned in command of the Victoria. They were 18 men, counting him.'),
 ('volvió al mando de la Victoria, con 18 hombres.', 'volvió al mando de la Victoria. Eran 18 hombres, contándolo a él.'), ('aux commandes de la Victoria, avec 18 hommes.', 'aux commandes de la Victoria. Ils étaient 18 hommes, lui compris.')]
for n, l in enumerate(LG):
    v = abre(VI)['alfred-russel-wallace'][4]['texto'][l]; assert v == abre(EV % l)['vi']['alfred-russel-wallace'][4][4]
    troca(VI, ['alfred-russel-wallace', 4, 'texto', l], v, WA[n]); troca(EV % l, ['vi', 'alfred-russel-wallace', 4, 4], v, WA[n])
    troca(VI, ['juan-sebastian-elcano', 0, 'texto', l], *EL[n]); troca(EV % l, ['vi', 'juan-sebastian-elcano', 0, 4], *EL[n])
    c = ['paradas', 'pa-alfred-russel-wallace-0-0', 5, 5, l]; o, k = onde(abre(RP), c)
    troca(RP, c, o[k][:o[k].index('Charles Darwin.') + 15], WA[n] if l != 'fr' else WA[n].replace('eut l’idée', 'a eu l’idée').replace('il envoya', 'il a envoyé'))  # as paradas em francês usam o passé composé
    troca(RP, ['paradas', 'pa-juan-sebastian-elcano-0-1', 5, 5, l], *EL[n])

# 2.5 Gusmão: só o mês. Na Linha do tempo entra o rótulo "dl"; o globo recebe "per" no lugar de "d", como globo_tempo.py faria
i = item(LI, 'lt-a11'); x = abre(LI)['itens'][i]; assert x['d'] == '1709-08-08' and 'dl' not in x; x['dl'] = ['agosto de 1709', 'August 1709', 'agosto de 1709']; MUD.append((LI, ['itens', i, 'dl'], None, x['dl']))
k = fnv(u8('agosto de 1709')); t = abre(LF)['t']; assert t.get(k, 'août 1709') == 'août 1709'
if k not in t: t[k] = 'août 1709'; MUD.append((LF, ['t', k], None, 'août 1709'))
i = item(GT, 'lt-a11'); x = abre(GT)['itens'][i]; assert x['d'] == '1709-08-08'; abre(GT)['itens'][i] = {('per' if a == 'd' else a): (['agosto de 1709', 'August 1709', 'agosto de 1709', 'août 1709'] if a == 'd' else b) for a, b in x.items()}; MUD.append((GT, ['itens', i, 'per'], '1709-08-08', 'agosto de 1709'))

# 2.7 Magalhães: 240
n = fato('09-20', 1519, 'Fernão de Magalhães parte'); velho = abre(ND)['fatos'][n]['t'][0]; assert abre(LD)['det']['n530']['x'][0] == velho
fn, fl = abre(NF)['t'][fnv(u16(velho))], abre(LF)['t'][fnv(u8(velho))]
for l in range(3): troca(ND, ['fatos', n, 't', l], ' 270 ', ' 240 '); troca(LD, ['det', 'n530', 'x', l], ' 270 ', ' 240 ')
novo = abre(ND)['fatos'][n]['t'][0]; chave(NF, u16, velho, novo, fn.replace(' 270 ', ' 240 '), ('e03133ec', '9a6b7d1f')); chave(LF, u8, velho, novo, fl.replace(' 270 ', ' 240 '), ('91ac1deb', 'e6854e68'))
for i in ('n530', 'x-magalhaes', 'r70', 'n503'): quatro(LD, ['det', i, 'lx'], [('270', '240')] * 4)
quatro(GT, ['itens', item(GT, 'n530'), 'x'], [(' 270 ', ' 240 ')] * 4)

def dif(a, b, c=''):
    if type(a) != type(b): return [(c, a, b)]
    if isinstance(a, dict): return [x for k in sorted(set(a) | set(b)) for x in (dif(a[k], b[k], c + '/' + str(k)) if k in a and k in b else [(c + '/' + str(k), a.get(k), b.get(k))])]
    if isinstance(a, list): return [(c, 'tamanho', '')] if len(a) != len(b) else [x for i, (m, n) in enumerate(zip(a, b)) for x in dif(m, n, f'{c}/{i}')]
    return [] if a == b else [(c, a, b)]
if __name__ == '__main__':
    for x in ('v1', 'ferramentas'): shutil.rmtree(f'{ESP}/{x}', ignore_errors=True)
    feitos = {p for p, *_ in MUD}; assert feitos == set(D), set(D) - feitos
    for p in sorted(D):
        o, fim = F[p]; os.makedirs(os.path.dirname(f'{ESP}/{p}'), exist_ok=True); open(f'{ESP}/{p}', 'w', encoding='utf-8', newline='').write(json.dumps(D[p], ensure_ascii=False, **o) + fim)
    # as duas fichas de onde saíram os perfis: o mesmo texto que vai para o CMS (trocas.json)
    TR = json.load(open(AQ + '/trocas.json'))
    for p, s in (('ferramentas/exploradores/perfis/bingham.py', 'hiram-bingham'), ('ferramentas/herois/h_gusmao.py', 'bartolomeu-de-gusmao')):
        x = open(f'{R}/{p}', encoding='utf-8', newline='').read(); n = 0
        for l in LG:
            for t in TR[s][l]:
                a, b = (t[k].removesuffix('</p>') for k in ('antes', 'depois'))
                if t['tipo'] != 'correcao' or a.startswith('<div'): continue
                assert x.count(a) == 1, (p, l, x.count(a), a[:80]); x = x.replace(a, b); n += 1
        if s == 'hiram-bingham': a = "L('2012', '2012', '2012', '2012')"; assert x.count(a) == 1; x = x.replace(a, a.replace('2012', '2011')); n += 1
        compile(x, p, 'exec'); os.makedirs(os.path.dirname(f'{ESP}/{p}'), exist_ok=True); open(f'{ESP}/{p}', 'w', encoding='utf-8', newline='').write(x); print(p, 'trocas', n)
    # contexto do Neste dia: primeiro prova que o gerador repete o que está em v1/, depois roda sobre o espelho
    G = R + '/ferramentas/neste-dia/contexto-2026-12-26/gerar.py'; T0, T1, V = tempfile.mkdtemp(), tempfile.mkdtemp(), tempfile.mkdtemp()
    for p in (ND, LI, LD): os.makedirs(os.path.dirname(f'{V}/{p}'), exist_ok=True); shutil.copy(f'{ESP}/{p}', f'{V}/{p}')
    for v, s in ((R + '/v1', T0), (V + '/v1', T1)): r = subprocess.run([sys.executable, '-B', G, v, s], capture_output=True, text=True); assert r.returncode == 0, r.stderr
    ctx = []
    for f in sorted(os.listdir(T0)):
        q = 'v1/neste-dia/contexto/' + f; hoje = open(f'{R}/{q}', 'rb').read()
        if hoje != open(f'{T0}/{f}', 'rb').read(): print('ATENÇÃO: o gerador já não repete o arquivo de hoje:', q)
        novo = open(f'{T1}/{f}', 'rb').read()
        if novo != hoje:
            os.makedirs(os.path.dirname(f'{ESP}/{q}'), exist_ok=True); open(f'{ESP}/{q}', 'wb').write(novo); a, b = json.loads(hoje), json.loads(novo)
            ctx.append((f, 'saiu', sorted(set(a) - set(b)), 'entrou', sorted(set(b) - set(a)), 'mudou', sorted(k for k in set(a) & set(b) if a[k] != b[k])))
    # conferência: cada arquivo do espelho abre, e só mudaram os lugares registrados
    print()
    for p in sorted(D):
        a, b = json.load(open(f'{R}/{p}')), json.load(open(f'{ESP}/{p}')); d = dif(a, b); esp = {'/' + '/'.join(map(str, c)) for q, c, *_ in MUD if q == p}; ach = {x[0] for x in d}
        if p == GT: ach.discard(f"/itens/{item(GT, 'lt-a11')}/d")
        assert ach == esp, (p, ach ^ esp); print(f'{p:62} lugares mudados: {len(esp)}')
    for x in ctx: print('contexto', *x)
    nd, nf, li, lf, det = D[ND], D[NF]['t'], D[LI]['itens'], D[LF]['t'], D[LD]['det']
    s = [f['t'][0] for f in nd['fatos'] if fnv(u16(f['t'][0])) not in nf]; s2 = [i['id'] for i in li if fnv(u8(i['t'][0])) not in lf or (i.get('dl') and fnv(u8(i['dl'][0])) not in lf)]; s3 = [i for i, d in det.items() if d.get('x') and len(d['x']) < 4 and fnv(u8(d['x'][0])) not in lf]
    print('frases sem francês: Neste dia', len(s), '| títulos da Linha do tempo', len(s2), s2[:5], '| textos', len(s3), s3[:5]); print('título novo:', [curto(x) for x in OA])
