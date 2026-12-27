"""Tabela antes/depois para a reportagem Muralhas (/world/castles, página FIXA do Webflow, id 6b0a1ccafc5b63800b099193).
O texto da página não está no repo: o "antes" é o da ficha do Mapa da aventura (v3), que saiu da reportagem. Uso: python3 -B muralhas.py"""
import difflib, json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
V = {v: json.load(open(f'{R}v1/mapa-aventura/mapa-castelos-v{v}.json')) for v in (3, 4, 5)}
P = {v: {p['n']: p for p in V[v]['CS']['pontos']} for v in V}
def tr(v, t, l): return t if l == 'pt' else V[v]['i18n'].get(l, {}).get(t)
ORDEM = ['Alhambra', 'Palácio da Pena', 'Arg-e Bam', 'Forte de Amber', 'Castillo San Felipe de Barajas', 'Castelo dos Mouros', 'Alcázar de Segóvia']
BUSCA = {'Alhambra': '17 de abril · April 17 / 17 April · 17 de abril · 17 avril', 'Palácio da Pena': 'mais alto · highest · más alto · plus haut (perto de Pena)',
 'Arg-e Bam': 'Bam · adobe (ver se já fala em 2003)', 'Forte de Amber': 'Amber · Man Singh · XVII · 17th · XVIIe', 'Castillo San Felipe de Barajas': '1639',
 'Castelo dos Mouros': 'VIII · 8th · VIIIe', 'Alcázar de Segóvia': 'XIII · 13th · XIIIe (perto de Segóvia)'}
def frases(t): return re.split(r'(?<=[.!?])(?<! D\.) (?=[A-ZÁÉÍÓÚÂÊÔÀÎÇ])', t)
out = []
for i, n in enumerate(ORDEM, 1):
    velho = P[3][n]; novo = P[5][n]; de = 4 if P[4][n]['hist'] != velho['hist'] else 5
    out += [f'### {i}. {n}', f'Procurar: {BUSCA[n]}', '', '| | Antes (como está na ficha antiga) | Depois |', '|---|---|---|']
    for campo in ('pais', 'info', 'hist'):
        a, b = velho.get(campo), novo.get(campo)
        if a == b: continue
        if campo == 'info': a, b = a[0][1], b[0][1]
        for l in ('pt', 'en', 'es', 'fr'):
            x, y = tr(3, a, l) or tr(4, a, l), tr(5, b, l); assert y, (n, l)
            if l == 'fr' and not x: x = tr(4, a, l)
            if not x:  # francês sem "antes": só a(s) frase(s) que mudam, pela posição da mudança em português
                q = [j for j, f in enumerate(frases(b)) if f not in frases(a)] if campo == 'hist' else [0]; fy = frases(y) if campo == 'hist' else [y]; assert campo != 'hist' or len(fy) == len(frases(b))
                out.append(f"| {l} | (sem ficha antiga em francês; achar a frase pelo sentido) | {' '.join(fy[j] for j in q)} |"); continue
            fx, fy = (frases(x), frases(y)) if campo == 'hist' else ([x], [y]); sx = [f for f in fx if f not in fy]; sy = [f for f in fy if f not in fx]
            out.append(f"| {l} | {' '.join(sx) or '(frase nova; entra depois de: ' + fx[0][:70] + '…)'} | {' '.join(sy)} |")
    out.append('')
CAB = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'muralhas-cabecalho.txt')).read()
av = ['## Avisos de viagem (só se a reportagem convidar a visitar)', 'Mesmo texto da ficha do mapa (v5), conferido em 26/12/2026. Um por castelo, logo abaixo do trecho dele.', '']
for n in ('Masada', 'Castillo San Felipe de Barajas', 'Arg-e Bam', 'Krak des Chevaliers', 'Fasil Ghebbi, Gondar'):
    al = P[5][n]['al']; av += [f"**{n}** (conferido em {al['d'][8:]}/{al['d'][5:7]}/{al['d'][:4]}; fontes: " + ', '.join(f'[{a}]({u})' for a, u in al['f']) + ')'] + [f'- {l}: {t}' for l, t in al['t'].items()] + ['']
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'MURALHAS.md'), 'w').write(CAB + '\n' + '\n'.join(out) + '\n' + '\n'.join(av))
