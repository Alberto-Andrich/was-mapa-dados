"""mapa-aventura-v101 (25/12/2026): 28 fichas corrigidas pela segunda leitura (avisos de viagem, fechamentos e regras). Fontes e vereditos: dossies/conferencia-seguranca/MAPA-V101-APLICAR.md
Uso, na raiz do repositório: python3 ferramentas/mapa/versao_101.py   (nunca edita arquivo publicado; se o novo já existir com outro conteúdo, para. Com --refazer, regrava os da v101 ANTES da publicação)
Textos: ferramentas/mapa/fichas_v101.json. tipo 'al' = vira aviso (a ficha perde "como fazer" e meses); tipo 'fazer' = troca o "como fazer".
Grava 7 camadas, 3 dicionários dados-v4, o mapa v101 e os 3 mini-mapas (v139, destinos-v84, reportagens-v3)."""
import json, re, os, sys, hashlib, base64
D = '2026-12-25'; LG = ('pt', 'en', 'es', 'fr'); P = 'v1/mapa-aventura/'
CAM = {'fauna-ativ': (3, 4), 'mergulho-trekking': (2, 3), 'camadas2': (2, 3), 'baleias': (1, 2), 'destaques': (3, 4), 'cumes': (3, 4), 'naufragios': (2, 3)}
le = lambda p: json.load(open(p, encoding='utf-8'))
def grava(p, s):
    if os.path.exists(p) and open(p, encoding='utf-8').read() != s and '--refazer' not in sys.argv: sys.exit(p + ' já existe com outro conteúdo')
    open(p, 'w', encoding='utf-8').write(s); print(p, len(s.encode()))
js = lambda d: json.dumps(d, ensure_ascii=False, separators=(',', ':'))
frn = lambda s: re.sub(r'(\d) (\d{3})', '\\1\u202f\\2', re.sub(r'« ', '«\u00a0', re.sub(r' ([:;?!»])', '\u00a0\\1', s)))
FI = le('ferramentas/mapa/fichas_v101.json')
dados = {c: le(f'{P}mapa-{c}-v{a}.json') for c, (a, _) in CAM.items()}
DIC = {l: le(f'v1/i18n/dados-v3-{l}.json') for l in LG[1:]}
velhos = []
for r in FI:
    c = re.search(r'/mapa-([a-z0-9-]+)-v\d+\.json', r['arq'])[1]; assert r['arq'] == f'{P}mapa-{c}-v{CAM[c][0]}.json', r['arq']
    d = dados[c]; d = d[r['ch']] if isinstance(d, dict) and r['ch'] in d else d; o = (d if isinstance(d, list) else d['pontos'])[r['i']]
    assert o['n'] == r['n'] and o['fazer'] == r['antes'] and 'al' not in o, r['id']
    t = dict(r['t'], fr=frn(r['t']['fr'])); velhos.append(o['fazer'])
    if r['tipo'] == 'al':
        # pr = aviso próprio: vale mais que o texto geral do guia ligado (sem isso, a monarca mostraria só "há avisos oficiais")
        o['fazer'] = ''; o['meses'] = []; o['al'] = {'cc': '', 'd': D, 't': t, 'f': r['f'], 'pr': 1}
    else:
        o['fazer'] = t['pt']; o['rg'] = D  # rg = tem regra de acesso: o mini-mapa mostra o texto inteiro numa caixa; o mapa grande ignora
        for l in LG[1:]: assert DIC[l].get(t['pt'], t[l]) == t[l]; DIC[l][t['pt']] = t[l]
usados = set()
def anda(x):
    if isinstance(x, dict): [anda(v) for v in x.values()]
    elif isinstance(x, list): [anda(v) for v in x]
    elif isinstance(x, str): usados.add(x)
for x in dados.values(): anda(x)
for v in velhos:
    assert v not in usados
    for l in LG[1:]: del DIC[l][v]
for c, (_, b) in CAM.items(): grava(f'{P}mapa-{c}-v{b}.json', js(dados[c]))
for l in LG[1:]: grava(f'v1/i18n/dados-v4-{l}.json', js(DIC[l]))
def troca(s, a, b, n=1): assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
# ---- mapa grande ----
J = open(P + 'mapa-aventura-v100.js', encoding='utf-8').read()
for c, (a, b) in CAM.items(): J = troca(J, f'mapa-{c}-v{a}.json', f'mapa-{c}-v{b}.json')
J = troca(J, 'i18n/dados-v3-', 'i18n/dados-v4-')
J = troca(J, 'c._al=g&&g.a?avGuia(g)', 'c._al=g&&g.a&&!(c.al&&c.al.pr)?avGuia(g)')
grava(P + 'mapa-aventura-v101.js', '/* mapa-aventura-v101 (25/12/2026): 28 fichas com aviso, fechamento ou regra que faltava; o aviso próprio da ficha (al.pr) vale mais que o texto geral do guia ligado. Base: v100. Gerado por ferramentas/mapa/versao_101.py; LEIA: dossies/conferencia-seguranca/MAPA-V101-APLICAR.md */\n' + J)
# ---- mini-mapas: leem os mesmos JSON (destaques e fauna ainda na v2, dicionário v2: passam a ter também a correção dos gnus) ----
MINI = [('mini-mapa-v138', 'mini-mapa-v139'), ('mini-mapa-destinos-v83', 'mini-mapa-destinos-v84'), ('mini-mapa-reportagens-v2', 'mini-mapa-reportagens-v3')]
VM = dict({c: a for c, (a, _) in CAM.items()}, **{'destaques': 2, 'fauna-ativ': 2})
W = "https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/"
for base, nova in MINI:
    s = open(f'v1/mini/{base}.js', encoding='utf-8').read()
    # sem a reserva do Webflow nas baleias: a cópia de lá é a antiga, sem aviso
    s, n = re.subn(re.escape(f"['{W}mapa-baleias-v1.json',WF+'") + r"[0-9a-f]+_mapa-baleias-v1\.json'\]", f"['{W}mapa-baleias-v2.json']", s); assert n == 1
    for c, a in VM.items():
        if c != 'baleias': s = troca(s, f"'{W}mapa-{c}-v{a}.json'", f"'{W}mapa-{c}-v{CAM[c][1]}.json'")
    s = troca(s, 'i18n/dados-v2-', 'i18n/dados-v4-')
    if 'd.rg&&d.fazer' not in s:  # a caixa "Regras e riscos", que só a família destinos tinha
        s = troca(s, '+avisoFicha(d.al)+', "+(d.al?avisoFicha(d.al):d.rg&&d.fazer?avisoFicha({d:d.rg,t:{[L]:d.fazer}},{pt:'Regras e riscos',en:'Rules and risks',es:'Reglas y riesgos',fr:'Règles et risques'}[L]):'')+")
        s = troca(s, 'function avisoFicha(a){', 'function avisoFicha(a,tit){'); s = troca(s, "<b>⚠ '+TAL[0]+'</b>", "<b>⚠ '+(tit||TAL[0])+'</b>")
    s = troca(s, "[0][1])||d.fazer||d.txt||d.hist||'';", "[0][1])||(d.rg?'':d.fazer)||d.txt||d.hist||'';")  # o texto já está inteiro na caixa: não repetir cortado
    s = f'/* {nova} (25/12/2026): = {base} + as fichas da v101 do Mapa da aventura (avisos e regras), dicionários dados-v4 e a caixa "Regras e riscos" em toda ficha com regra. Gerador: ferramentas/mapa/versao_101.py. Desfazer: voltar para {base}.js. */\n' + s
    grava(f'v1/mini/{nova}.js', s); print('   sha384-' + base64.b64encode(hashlib.sha384(s.encode()).digest()).decode())
