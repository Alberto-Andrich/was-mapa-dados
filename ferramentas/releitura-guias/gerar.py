"""Gera guias.csv e FALTAM-AVISOS.md. Uso: python3 gerar.py. Lê riscos.txt e faltas.txt (feitos à mão), o índice da busca, os guias do mapa, os alertas e os corpos guardados.
CUIDADO: refaz guias.csv do zero. Depois que os leitores começarem a preencher, não rodar por cima: a planilha de trabalho fica fora deste repositório."""
import csv, json, os, re, sys, collections
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auditoria as A
D = os.path.dirname(os.path.abspath(__file__)); J = lambda p: json.load(open(p, encoding='utf-8'))  # a pasta atual já é a raiz (corpos.py)
T = A.carrega(); C = A.C
G = {x['s']: x for x in J('v1/mapa-aventura/guias/guias-1-pt.json')['g']}
IDX = [i['p'].split('/')[-1] for i in J('v1/busca/indice.json')['itens'] if i['p'].startswith('/destinations/')]
AL = {p: i['g'] for i in J('v1/alerta/alertas.json')['itens'] if i['src'] == 'avisos' for p in i['p']}; DP = J('v1/alerta/destinos-paises.json')['d']
# conferência: índice, guias do Mapa da aventura, lista de países e tabela de riscos têm de ter os mesmos 503
assert len(IDX) == len(set(IDX)) == 503 and set(IDX) == set(G) == set(T) == set(C) and set(IDX) <= set(DP), 'listas diferentes'
# alerta só de região, lido no próprio guia (o país não está na lista do site)
REGIAO = {'barranca-del-cobre': 'Chihuahua, nível 3 dos EUA', 'mariposa-monarca': 'Michoacán, nível 4', 'palenque': 'Chiapas, nível 3', 'iztaccihuatl-popocatepetl': 'Morelos, nível 3',
          'karakul-lake-tajikistan': 'Gorno-Badakhshan, nível 3', 'carstensz-pyramid': 'Papua Central, nível 4', 'bering-strait': 'lado russo, nível 4'}
TIPO = dict(M='montanha', V='vulcão', D='mergulho e mar', T='trilha', C='cidade', H='sítio histórico', P='parque e natureza', S='safári e fauna', I='ilha e praia', X='deserto', K='caverna', G='polar',
            W='rio, lago ou cachoeira', N='país', R='estrada', F='floresta', Y='cânion')
CONT = dict(sa='América do Sul', na='América do Norte', af='África', **{'as': 'Ásia'}, eu='Europa', oc='Oceania', ca='América Central e Caribe', an='Antártida')
R = dict(AL='altitude', AV='avalanche e fendas', MA='ondas e correntes', ME='mergulho e descompressão', GA='gases', ER='erupção', CA='calor e desidratação', FR='frio e hipotermia', AN='animais', ML='malária',
         DO='doenças', QU='quedas', EN='enchente repentina', MI='minas e explosivos', CO='conflito ou terrorismo', CR='crime', RA='queda de pedras', AG='travessia de rios', AF='afogamento', CV='perder-se na caverna',
         IS='socorro longe', PR='prisão e leis locais', VE='estrada', GE='gelo no mar', RD='radiação na comida', PI='pirataria', FO='incêndio', TE='tempestades e terremotos', BA='acidente aéreo', BU='queimaduras')
MES = {m: i + 1 for i, m in enumerate('janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split())}
DT = r'(\d{1,2})º? de (' + '|'.join(MES) + r') de (20\d\d)'
def data(s):
    """data da última conferência de segurança escrita no guia; se só houver a geral, diz isso"""
    t = C[s]['texto']; seg = []; ger = []
    for m in re.finditer(r'[^\n]*', t):
        for f in re.split(r'(?<=[.:]) ', m[0]):
            d = [(int(a[2]), MES[a[1]], int(a[0])) for a in re.findall(DT, f)]
            if not d or not re.search(r'conferid|conferência', f, re.I): continue
            # a data da conferência é a que vem logo depois da palavra
            z = re.search(r'(?:conferid\w*|conferência)[^.\n]{0,60}?' + DT, f, re.I)
            if not z: continue
            x = (int(z[3]), MES[z[2]], int(z[1]))
            if re.search(r'avisos|segurança|situação|até a conferência|na conferência|conferência da WAS|vulcão', f, re.I): seg.append(x)
            elif re.search(r'informações', f, re.I): ger.append(x)
    f = lambda x: '%02d/%02d/%d' % x[::-1]
    return f(max(seg)) if seg else f(max(ger)) + ' (geral do guia)' if ger else 'sem data'
F = {}
for l in open(os.path.join(D, 'faltas.txt'), encoding='utf-8'):
    if l.strip() and l[0] != '#': s, g, x = l.strip().split('|'); assert s in T and s not in F, s; F[s] = (g, x)
al = lambda s: max([AL.get(p, 0) for p in DP[s]])
def prio(s):
    n, _, c = T[s]; a = al(s)
    if n >= 2 or a == 3 or s in REGIAO or (a == 2 and n == 1 and set(c[:2]) & {'CO', 'CR', 'MI'}): return 'A'
    return 'B' if n == 1 or a else 'C'
def peso(s):
    return T[s][0] * 10 + {3: 5, 2: 3}.get(al(s), 2 if s in REGIAO else 0) + {'GRAVE': 12, 'IMPORTANTE': 3, 'LUGAR': 1}.get(F.get(s, ('',))[0], 0)
def riscos(s):
    o = []
    for c in T[s][2]:
        if len(' '.join(o + [R[c]]).split()) <= 12: o.append(R[c])
    return ', '.join(o)
L = sorted(T, key=lambda s: (prio(s), -peso(s), G[s]['n']))
with open(os.path.join(D, 'guias.csv'), 'w', encoding='utf-8', newline='') as h:
    w = csv.writer(h); w.writerow(['Ordem', 'Prioridade', 'Guia', 'País', 'Continente', 'Tipo', 'Principais riscos', 'Última conferência de segurança', 'Alerta de viagem', 'Endereço', 'Leitor', 'Data da leitura', 'Situação', 'Observações'])
    for i, s in enumerate(L, 1):
        w.writerow([i, prio(s), G[s]['n'], G[s]['p'], CONT[G[s]['r']], TIPO[T[s][1]], riscos(s), data(s), 'sim' if al(s) or s in REGIAO else 'não', 'https://www.worldadventuresociety.org/destinations/' + s, '', '', '', ''])
o = ['# Avisos que faltam nos guias (26/12/2026)', '', open(os.path.join(D, 'faltam-intro.txt'), encoding='utf-8').read().strip(), '']
for g, t in (('GRAVE', '1. Graves: falta um risco que mata, na atividade que o guia mostra'), ('IMPORTANTE', '2. Importantes: falta um risco sério, ou falta dizê-lo pelo nome'), ('NAOIR', '3. Guias que já dizem para não ir: falta citar o risco'), ('LUGAR', '4. O aviso existe, mas fora da Segurança')):
    X = [s for s in L if F.get(s, ('',))[0] == g]
    if g == 'GRAVE': X = [s for s in F if F[s][0] == g]
    o += [f'## {t} ({len(X)})', '', '| Prioridade | Guia | O que falta |', '|---|---|---|'] + [f"| {prio(s)} | {G[s]['n']} (`{s}`) | {F[s][1]} |" for s in X] + ['']
open(os.path.join(D, 'FALTAM-AVISOS.md'), 'w', encoding='utf-8').write('\n'.join(o))
if __name__ == '__main__':
    print(collections.Counter(map(prio, L)), 'alerta', sum(1 for s in L if al(s) or s in REGIAO), 'nível 3:', sum(al(s) == 3 for s in L), 'faltas', collections.Counter(v[0] for v in F.values()), 503 - len(F))
    ds = [data(s) for s in L]; print('geral', sum('geral' in d for d in ds), 'sem', [s for s in L if data(s) == 'sem data'], collections.Counter(d[3:10] for d in ds)); print('mais velhas', sorted([(d[6:10] + d[3:5] + d[:2], s) for s, d in zip(L, ds) if d != 'sem data'])[:12])
    print(collections.Counter((prio(s), F[s][0]) for s in F)); print(collections.Counter(TIPO[T[s][1]] for s in L)); print(collections.Counter(CONT[G[s]['r']] for s in L))
