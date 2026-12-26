"""Tira dos guias as frases de fechamento e regra que o cartão do guia mostra no mapa v104 (decisão 6 do Alberto, 25/12/2026).
Nada é escrito aqui: cada frase é cópia do guia, na própria língua. Só o rótulo antes da frase (nome do lugar, entre barras) é título do próprio guia.
Uso, na raiz do repositório: python3 -B ferramentas/respostas-2026-12-25/mapa/regras_dos_guias.py             grava regras.json
                             python3 -B ferramentas/respostas-2026-12-25/mapa/regras_dos_guias.py --conferir  compara regras.json com os guias de agora (usar sempre que um guia mudar)
Guia mais novo = última cópia em backup-webflow/ ou na fila do CMS, mais as trocas já gravadas depois dela. Fila com data futura não entra."""
import glob, gzip, html, json, os, re, sys
AQ = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(AQ, '..', '..', '..')); HOJE = '2026-12-26'
LO = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}; LG = ('pt', 'en', 'es', 'fr')
tx = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def lp(s): return re.sub(r' ([,.])', r'\1', s)
def fr(t): return re.sub(r'(?<=\d) (?=\d{3}\b)', '\u00a0', re.sub(r'« ', '«\u00a0', re.sub(r' ([:;?!»])', '\u00a0\\1', t)))  # espaço que não quebra, como no guia
IGUAL = lambda s: {l: s for l in LG}
R4 = lambda *a: dict(zip(LG, a))
# guia: [(começo do parágrafo em português, frases usadas, mostrar até ('' = sempre), rótulo)]
SEL = {
 'huascaran-cordillera-blanca': [('De 14 de dezembro de 2026', (0, 1, 2), '2027-03-31', None), ('A lagoa azul fica', (2,), '', IGUAL('Laguna 69'))],
 'mount-fuji': [('Fora da temporada, não suba', (0, 1, 2), '', None), ('Para subir: em 2026', (2, 3), '2027-03-31', None)],
 'manaslu': [('Acima de 3 mil metros', (1, 2), '', None)],
 'tubbataha-reefs-natural-park': [('Os Estados Unidos colocam as Filipinas', (0, 1), '', None), ('O aviso não é claro', (0, 1, 2, 3), '', None), ('A temporada vai', {'pt': (0, 1), 'en': (0,), 'es': (0,), 'fr': (0,)}, '', None)],
 'grand-canyon-national-park': [('Desce pela crista', (3,), '', IGUAL('South Kaibab Trail')), ('Mais alta, fresca', (3, 4), '2027-05-15', R4('Borda Norte', 'North Rim', 'Borde Norte', 'Rive Nord'))],
 'toubkal-national-park': [('Para subir o Toubkal é', (0,), '', None)],
 'sac-actun': [('Mergulho em caverna só com', (0, 1), '', None), ('Na zona de luz', (0,), '', None)],
 'yosemite-national-park': [('A trilha mais famosa do parque', (3, 4, 5), '', None), ('A trilha de um dia mais', (1, 2), '', IGUAL('Half Dome'))],
 'moremi-game-reserve': [('Os animais passam pelos campings', (1,), '', None)],
 'mount-everest': [('Vá com guia licenciado. O Nepal', (0, 1, 2, 3, 4), '', None), ('O campo-base norte', (1, 2), '', None)],
 'annapurna-i': [('Para caminhar na região', (0,), '', None), ('Vá também com guia licenciado', (0, 1, 2, 3, 4), '', None), ('De dezembro a março, o passo', (0, 1, 2), '', IGUAL('Thorong La'))],
 'sagarmatha-national-park': [('Neblina, neve', (1, 2, 3, 4, 5), '', None)],
 'vatnajokull-national-park': [('Fendas podem', (1, 2, 3), '', None), ('Entre só com empresas', (0,), '', R4('Cavernas de gelo', 'Ice caves', 'Cuevas de hielo', 'Grottes de glace'))],
 'akamas-peninsula': [('O desfiladeiro de Avakas', (0, 2, 3), '', None)],
 'carlsbad-caverns': [('Outra caverna do parque', (1, 2), '', IGUAL('Slaughter Canyon Cave'))],
 'cinque-terre': [('As vilas são', (1,), '', None)],
 'cliffs-of-moher': [('Desde agosto de 2024', (0, 1, 2, 3, 4), '', None)],
 'el-yunque': [('Trilhas levam', (1,), '2027-01-08', None), ('Trilhas levam', (2, 3), '', None)],
 'jasper-national-park': [('Hoje quase todas', (1, 3), '', None)],
 'kgari': [('O que está fechado?', (1,), '2027-11-17', None), ('O que está fechado?', (4,), '', None)],
 'krakatoa': [('Barcos saem de Carita', (1,), '', None), ('Antes das fases', (0, 1), '', R4('A cratera', 'The crater', 'El cráter', 'Le cratère'))],
 'kumano-kodo': [('O risco mais comum', (4,), '2027-04-30', None)],
 'le-morne-brabant': [('O cume está fechado', (0, 1, 2, 4), '', None)],
 'mesa-verde-national-park': [('Em 2026 os tours', (2,), '', None), ('A segunda maior casa', (3,), '', R4('Long House e Step House', 'Long House and Step House', 'Long House y Step House', 'Long House et Step House'))],
 'mount-bromo': [('O Bromo fica no Parque', (3,), '', None)],
 'mount-rinjani': [('Do lado norte', (3,), '2027-03-31', None), ('Perto da vila, cachoeiras', (1,), '', None)],
 'olympic-national-park': [('Ruby fica', (2,), '', None)],
 'raja-ampat': [('O cartão-postal', (1, 2, 3), '', IGUAL('Wayag'))],
 'santorini-volcano': [('Tarde: teleférico', (1,), '2027-04-15', None)],
 'kilimanjaro-national-park': [('Desde 1991', (0,), '', None)],
 'kangchenjunga': [('No Nepal, a região', (0,), '', None)],
 'stromboli': [('Acima de 290', (0, 1), '', None)],
 'trolltunga': [('De 1º de outubro', (0,), '', None)],
}
def acervo(slugs):
    ids = {i: s for i, s in json.load(open('ferramentas/guias/ids.json')).items() if s in slugs}; C, T = {}, {}
    for p in sorted(glob.glob('backup-webflow/**/*.gz', recursive=True) + glob.glob('ferramentas/cms/fila/*.json')):
        try: d = json.loads(gzip.open(p, 'rt').read() if p.endswith('gz') else open(p).read())
        except Exception: continue
        for x in d if isinstance(d, list) else d.get('itens', []) if isinstance(d, dict) else []:
            if not isinstance(x, dict) or x.get('id') not in ids or x.get('cmsLocaleId') not in LO: continue
            k = ids[x['id']], LO[x['cmsLocaleId']]; f = x.get('fieldData') or {}; at = (f.get('atualizado-em') or '')[:10]; m = re.search(r'(20\d\d-\d\d-\d\d)\.json$', p)
            if x.get('trocas'):
                if not (m and p.startswith('ferramentas/cms/fila') and m[1] > '2026-12-26'): T.setdefault(k, []).append((at, p, x['trocas']))
            elif f.get('corpo'): C.setdefault(k, []).append((at, p, f['corpo']))
    return C, T
def novo(C, T, k):
    """as cópias de fotos-guias (24 e 25/12) não trazem data: são as mais novas dos guias que têm"""
    c = max(C[k], key=lambda z: ('fotos-guias/gravar' in z[1], z[0], len(z[2])))
    b, o = c[2], [c[1]]; datas = [z[0] for z in C[k] if z[0]] + re.findall(r'"dateModified"\s*:\s*"(20\d\d-\d\d-\d\d)', html.unescape(b))
    for at, p, tr in sorted(T.get(k, [])):
        n = 0
        for z in tr:
            if b.count(z['antes']) == 1 and not (z['depois'] and z['depois'] in b): b = b.replace(z['antes'], z['depois']); n += 1
        if n: o.append(f'{p} ({n} trocas)'); datas.append(at)
    return b, o, min(max(datas), HOJE)
def paragrafos(b):
    b = re.sub(r'<(script|style).*?</\1>', '', b, flags=re.S)
    return [lp(tx(p)) for p in re.findall(r'<(?:p|li|td|dd)\b[^>]*>(.*?)</(?:p|li|td|dd)>', b, flags=re.S)]
def frases(p): return [x.replace('\x01', ' ') for x in re.split(r'(?<=[.!?])\s+', re.sub(r'\b(Mt\.|EE\. UU\.|St\.) ', '\\1\x01', p).replace('EE. UU.', 'EE.\x01UU.'))]
def monta():
    C, T = acervo(set(SEL)); saida, prova = {}, {}
    for s, itens in SEL.items():
        B = {l: novo(C, T, (s, l)) for l in LG}; P = {l: paragrafos(B[l][0]) for l in LG}
        assert len({len(p) for p in P.values()}) == 1, s; o = {'d': B['pt'][2], 'i': []}; prova[s] = B['pt'][1]
        for com, qs, ate, rot in itens:
            i = [j for j, p in enumerate(P['pt']) if p.startswith(com)]; assert i, (s, com); i = i[0]; F = {l: frases(P[l][i]) for l in LG}
            if (len({len(F[l]) for l in LG}) != 1 or max(qs) >= len(F['pt'])) and not isinstance(qs, dict): print('ATENÇÃO, número de frases difere:', s, com); [print('   ', l, list(enumerate(F[l]))) for l in LG]; continue
            t = {l: ' '.join(F[l][q] for q in (qs[l] if isinstance(qs, dict) else qs)) for l in LG}
            if rot:
                for l in LG: assert rot[l] in tx(B[l][0]), (s, l, rot[l])
            t['fr'] = fr(t['fr'])
            for l in LG: assert '—' not in t[l] and '  ' not in t[l]
            o['i'].append({'ate': ate, 'r': rot, 't': t})
        saida[s] = o
    return saida, prova
if __name__ == '__main__':
    s, prova = monta(); a = AQ + '/regras.json'
    if '--conferir' in sys.argv:
        v = json.load(open(a)); dif = [k for k in SEL if [x['t'] for x in s[k]['i']] != [x['t'] for x in v['guias'][k]['i']]]
        print('IGUAL AOS GUIAS' if not dif else 'MUDOU NO GUIA: ' + ', '.join(dif)); sys.exit(bool(dif))
    json.dump({'fonte': prova, 'guias': s}, open(a, 'w'), ensure_ascii=False, indent=1); print(len(s), 'guias')
    for k, o in s.items():
        print('##', k, o['d'], prova[k][0].split('/')[-1], len(prova[k]))
        for x in o['i']:
            for l in LG: print('  ', l, x['ate'], '|', (x['r'] or {}).get(l, ''), '|', x['t'][l])
