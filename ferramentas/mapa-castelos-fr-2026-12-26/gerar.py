"""mapa-castelos-v3 -> v4 (a camada ganha francês + correções de língua e 2 fatos) e mapa-aventura-v105 -> v106 (aponta para a v4).
Uso, na raiz do repositório: python3 -B ferramentas/mapa-castelos-fr-2026-12-26/gerar.py
castelos-fr.txt: português|francês, uma linha por texto; '=' fica igual; nos textos longos basta o começo do português (tem de casar com um só)."""
import base64, hashlib, json, os, re
A = os.path.dirname(os.path.abspath(__file__)); V = A + '/../../v1/mapa-aventura/'
N = '\u00a0'
def fr(s): return re.sub(r' ([:;»!?%])', N + r'\1', s).replace('« ', '«' + N)
def troca(s, a, b): assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
d = json.load(open(V + 'mapa-castelos-v3.json', encoding='utf8')); I = d['i18n']; PS = d['CS']['pontos']
P = {p['lk']: p for p in PS}
# (ficha, campo, {língua: (antes, depois)}). A chave do dicionário acompanha a troca do português.
MUDA = [
 ('kronborg', 'lugar', {'pt': ('o mar do Norte', 'o Mar do Norte')}),
 ('kronborg', 'hist', {'es': ('mide solo 4 kilómetros,', 'tiene solo 4 kilómetros de ancho,')}),
 ('himeji', 'hist', {'es': ('recuerdan, de lejos, una garza', 'recuerdan, de lejos, a una garza')}),
 ('alhambra', 'hist', {
   'pt': ('foi na Alhambra que ele apresentou seus planos e assinou, em 17 de abril, o contrato da viagem às Índias.', 'foi na Alhambra que ele apresentou seus planos. O contrato da viagem às Índias foi assinado em 17 de abril em Santa Fé, perto de Granada.'),
   'en': ('it was at the Alhambra that he presented his plans and, on 17 April, signed the contract for the voyage to the Indies.', 'it was at the Alhambra that he presented his plans. The contract for the voyage to the Indies was signed on 17 April in Santa Fe, near Granada.'),
   'es': ('fue en la Alhambra donde presentó sus planes y firmó, el 17 de abril, el contrato del viaje a las Indias.', 'fue en la Alhambra donde presentó sus planes. El contrato del viaje a las Indias se firmó el 17 de abril en Santa Fe, cerca de Granada.')}),
 ('pena', 'lugar', {'pt': ('Pico mais alto', 'Segundo ponto mais alto'), 'en': ('Highest peak', 'Second highest point'), 'es': ('Pico más alto', 'Segundo punto más alto')}),
 ('pena', 'hist', {'pt': ('No pico mais alto', 'No segundo ponto mais alto'), 'en': ('On the highest peak', 'On the second highest point'), 'es': ('En el pico más alto', 'En el segundo punto más alto')}),
]
for lk, campo, m in MUDA:
    p = P[lk]; velho = p['hist'] if campo == 'hist' else p['info'][0][1]
    novo = troca(velho, *m['pt']) if 'pt' in m else velho
    for l in ('en', 'es'):
        t = I[l][velho]; t = troca(t, *m[l]) if l in m else t
        I[l] = {(novo if k == velho else k): (t if k == velho else v) for k, v in I[l].items()}
    if campo == 'hist': p['hist'] = novo
    else: p['info'][0][1] = novo
S = []
def w(v):
    if isinstance(v, str): v.strip() and v.strip() not in S and S.append(v.strip())
    elif isinstance(v, list): [w(x) for x in v]
    elif isinstance(v, dict): [w(x) for x in v.values()]
c = d['CS']; w([c['nome'], c['sing'], c['grupos'], c['lugar'], c['ler']])
for p in PS: w([p[k] for k in ('n', 'pais', 'reg', 'info', 'hist')])
T = {}
for l in open(A + '/castelos-fr.txt', encoding='utf8'):
    a, b = l.rstrip('\n').split('|')
    alvo = [a] if a in S else [s for s in S if s.startswith(a)]
    assert len(alvo) == 1 and alvo[0] not in T, (a, len(alvo)); T[alvo[0]] = alvo[0] if b == '=' else fr(b)
assert not [s for s in S if s not in T], [s for s in S if s not in T]
I['fr'] = {s: T[s] for s in S if T[s] != s}
def grava(p, b):
    open(p, 'wb').write(b); print(os.path.basename(p), len(b), 'sha384-' + base64.b64encode(hashlib.sha384(b).digest()).decode())
grava(V + 'mapa-castelos-v4.json', json.dumps(d, ensure_ascii=False, separators=(',', ':')).encode())
CAB = '/* mapa-aventura-v106 (26/12/2026): = v105 + camada Castelos e fortalezas em francês (mapa-castelos-v4). Gerado por ferramentas/mapa-castelos-fr-2026-12-26/gerar.py; LEIA na mesma pasta. Desfazer: voltar para mapa-aventura-v105.js. */\n'
s = open(V + 'mapa-aventura-v105.js', encoding='utf8').read()
grava(V + 'mapa-aventura-v106.js', (CAB + troca(s, 'mapa-aventura/mapa-castelos-v3.json', 'mapa-aventura/mapa-castelos-v4.json')).encode())
print('textos', len(S), 'fr', len(I['fr']))
# tabela pt x fr: grave com -t (cópia no LEIA)
if '-t' in __import__('sys').argv: open(A + '/tabela.md', 'w', encoding='utf8').write('| Português | Francês |\n|---|---|\n' + ''.join(f'| {s} | {T[s] if T[s] != s else "(igual)"} |\n' for s in S))
