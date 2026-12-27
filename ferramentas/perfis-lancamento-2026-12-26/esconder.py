"""Prepara tudo para esconder um ou mais perfis. NÃO grava no CMS, não mexe em v1/ nem em worker/: escreve só na pasta de saída.
Uso (na raiz do repositório):  python3 -B ferramentas/perfis-lancamento-2026-12-26/esconder.py [--saida PASTA] karina-oliani outro-perfil explorers/igor-bely
- nome sozinho = perfil de Aventureiros (/aventureiros-e-exploradores/<nome>); explorers/<nome> = página de Grandes exploradores.
- Dê SEMPRE a lista inteira dos que ficam escondidos: o porteiro recebe a lista toda; em v1/ só muda o que ainda falta mudar.
- Quem está escondido hoje (no worker/porteiro.js) e ficar fora da lista VOLTA: os cartões dele são repostos em v1/. Trazer todos: --ninguem.
Saída: v1-novos/ (versões seguintes às mais altas de v1/), versoes.json (sha384), porteiro-trecho.js, porteiro-novo.js (cópia de worker/porteiro.js já com a mudança), busca-trecho.txt, cms-rascunho.json, fila-cartoes-<coleção>.json (opcional), LUGARES.md."""
from base import *
import base64, collections, datetime, glob, hashlib, json, re, shutil
arg = sys.argv[1:]; SAI = AQ
if '--saida' in arg: i = arg.index('--saida'); SAI = os.path.abspath(arg[i + 1]) + '/'; del arg[i:i + 2]
NINGUEM = '--ninguem' in arg; arg = [a for a in arg if a != '--ninguem']
if not arg and not NINGUEM: raise SystemExit(__doc__)
VISTO = json.load(open(R + 'v1/busca/indice.json', encoding='utf-8')); PAGS = {x['p'].strip('/') for x in VISTO['itens']}
AVS, GES = [], []
for a in dict.fromkeys(x.strip().strip('/').lower() for x in arg):
    a = a.replace('aventureiros-e-exploradores/', '')
    if not re.fullmatch(r'(explorers/)?[a-z0-9-]+', a): raise SystemExit('nome estranho: ' + a)
    c = a if a.startswith('explorers/') else 'aventureiros-e-exploradores/' + a
    ids = {k[0] for k in A if SLUG.get(k[0]) == c.split('/')[1] and COL.get(k[0]) == (EXP if a.startswith('explorers/') else AV)}
    if c not in PAGS and not ids: raise SystemExit('não achei este perfil: ' + c)
    (GES if a.startswith('explorers/') else AVS).append(c.split('/')[1])
FORA = {'aventureiros-e-exploradores/' + s: '/world/explorers-and-adventurers' for s in AVS}
for s in GES: FORA['explorers/' + s] = '/aventureiros-e-exploradores/' + s if 'aventureiros-e-exploradores/' + s in PAGS and s not in AVS else '/world/explorers-and-adventurers' if s in AVS else '/world/great-explorers'
hoje = datetime.date.today().strftime('%d/%m/%Y'); quem = ', '.join(AVS + ['explorers/' + s for s in GES]) or 'ninguém'
BASE = open(R + 'worker/porteiro.js', encoding='utf-8').read(); ja = re.search(r"// 26/12/2026, 22h21, pedido do Alberto: no lançamento[\s\S]*?// fim de PERFIS_FORA\n", BASE)
VOLTAM = [s for s in (re.findall(r"^  'aventureiros-e-exploradores/([a-z0-9-]+)': ", ja[0], re.M) if ja else []) if s not in AVS]  # escondidos até hoje, que saem da lista
os.makedirs(SAI, exist_ok=True); shutil.rmtree(SAI + 'v1-novos', ignore_errors=True)
for p in glob.glob(SAI + 'fila-cartoes-*.json'): os.remove(p)
VERS = []
sha = lambda b: 'sha384-' + base64.b64encode(hashlib.sha384(b).digest()).decode()
def num(p): return [int(x) for x in re.findall(r'\d+', os.path.basename(p))]
def ultimo(padrao): return max(glob.glob(R + 'v1/' + padrao), key=num)
def grava(rel, texto, sai, onde, muda):
    b = texto.encode(); os.makedirs(os.path.dirname(SAI + 'v1-novos/' + rel), exist_ok=True); open(SAI + 'v1-novos/' + rel, 'wb').write(b)
    VERS.append({'novo': 'v1/' + rel, 'sai': sai, 'onde': onde, 'muda': muda, 'sha384': sha(b)})
def um(s, a, b, n=1):
    if s.count(a) != n: raise SystemExit(f'esperava {n} e achei {s.count(a)}: {a[:90]}')
    return s.replace(a, b)
compacto = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
seg = lambda p: re.sub(r'(\d+)(?=\.js$)', lambda m: str(int(m[1]) + 1), os.path.basename(p))
fora = set(AVS)
fora_p = lambda P: {s for s in fora if s in P and P[s][0] == 'a'}

# 1) Continue a aventura
fd = ultimo('sugestoes/wassugestoes*.json'); fj = ultimo('sugestoes/wascontinue-*.js'); D = json.load(open(fd, encoding='utf-8')); P, S = D['P'], D['S']; TROCAS = []
def com(padrao, tem):
    """a versão mais alta de v1/ que ainda traz a pessoa"""
    for f in sorted(glob.glob(R + 'v1/' + padrao), key=num, reverse=True):
        d = tem(open(f, encoding='utf-8').read())
        if d: return d
VOLTOU = []; VELHOS = {}; tem_p = lambda s: com('sugestoes/wassugestoes*.json', lambda t: (lambda d: d if s in d['P'] else None)(json.loads(t)))
for s in VOLTAM:
    if s in P: continue
    o = VELHOS[s] = tem_p(s)
    if not o: print('sem cartão antigo para repor:', s); continue
    P[s] = o['P'][s]; S[s] = o['S'].get(s, []); VOLTOU.append(s)
for s in VOLTOU: S[s] = [[x for x in l if x in P] for l in S[s]]
for s in VOLTOU:
    for d, ls in VELHOS[s]['S'].items():
        for i, l in enumerate(ls):
            if s not in l or d not in S or i >= len(S[d]) or s in S[d][i]: continue
            n = S[d][i]; extra = [x for x in n if x not in l]
            if extra: n[n.index(extra[0])] = s  # sai quem tinha entrado no lugar
            else: n.insert(min(l.index(s), len(n)), s)
tira = fora_p(P) | {s for s in fora if s in S and s not in P}
MAO = json.load(open(AQ + 'substitutos.json', encoding='utf-8')) if os.path.exists(AQ + 'substitutos.json') else {}
def substituto(dono, lista, sai, todas):
    """um nome para o lugar vago: primeiro o escolhido à mão; senão, quem mais aparece junto dos que ficaram (e quem já indica o dono da página)"""
    g = P[sai][1]; usados = {x for l in todas for x in l} | {dono}
    pode = lambda k: k in P and k not in usados and k not in tira and ('aventureiros-e-exploradores/' if P[k][0] == 'a' else 'explorers/') + k in PAGS  # só página que está no ar
    for k in MAO.get(dono, []):
        if pode(k): return k, 'à mão'
    n = collections.Counter()
    for d, ls in S.items():
        for l in ls:
            junto = len(set(l) & set(lista)) + 2 * (dono in l)
            if junto:
                for k in l: n[k] += junto
        if any(dono in l for l in ls): n[d] += 3
    c = [k for k, _ in sorted(n.items(), key=lambda x: (-x[1], x[0])) if pode(k) and P[k][1] == g]
    return (c[0], 'automático') if c else (None, 'sem')
if tira or VOLTOU:
    for d, ls in S.items():
        if d in tira: continue
        for i, l in enumerate(ls):
            for s in [x for x in l if x in tira]:
                l2 = [x for x in l if x != s]; n, como = substituto(d, [x for x in l2 if x not in tira], s, ls)
                l[l.index(s):l.index(s) + 1] = [n] if n else []; TROCAS.append((d, i, s, n, como))
    for s in tira: P.pop(s, None); S.pop(s, None)
    MOTIVO = '; '.join(x for x in ('perfis fora do ar até ficarem completos: ' + ', '.join(sorted(tira)) if tira else '', 'voltaram: ' + ', '.join(VOLTOU) if VOLTOU else '') if x)
    nd = f"wassugestoes{num(fd)[-1] + 1:02d}.json"; js = open(fj, encoding='utf-8').read(); nj = seg(fj)
    grava('sugestoes/' + nd, compacto(D), os.path.basename(fd), nj, '; '.join(x for x in ('saem dos cartões: ' + ', '.join(sorted(tira)) if tira else '', 'voltam: ' + ', '.join(VOLTOU) if VOLTOU else '') if x))
    js = um(js, "sugestoes/" + os.path.basename(fd) + "';", "sugestoes/" + nd + "';")
    grava('sugestoes/' + nj, f"/* WAS {nj[:-3].replace('-', ' ')} ({hoje}): = {fj.split('-')[-1][:-3]}, com os dados em {nd[:-5]} ({MOTIVO}). Gerador e guia: ferramentas/perfis-lancamento-2026-12-26/ESCONDER.md. Desfazer: {fj.split('-')[-1][:-3]}. */\n" + js, os.path.basename(fj), 'script registrado wascontinue, modelos Aventureiros e Grandes exploradores', 'chama os dados novos')

# 2) Exploradores que passaram por aqui (guias de destino)
fd2 = ultimo('destinos/wasdestav-dados-*.json'); fj2 = ultimo('destinos/wasdestav-*.js'); D2 = json.load(open(fd2, encoding='utf-8')); js = open(fj2, encoding='utf-8').read(); GUIAS = {}
m = re.search(r'M=(\{.*?\});', js); M = json.loads(m[1]); M2 = {}; VOLTA_G = {}
for s in VOLTAM:
    o = com('destinos/wasdestav-1*.js', lambda t: (lambda d: d if any(s in l for l in d.values()) else None)(json.loads(re.search(r'M=(\{.*?\});', t)[1])))
    q = com('destinos/wasdestav-dados-*.json', lambda t: json.loads(t)['P'].get(s))
    if q: D2['P'].setdefault(s, q)
    for g, l in (o or {}).items():
        if s in l and s not in M.get(g, []): a = M.get(g, []); M[g] = [x for x in l if x in a or x == s] + [x for x in a if x not in l]; VOLTA_G[g] = M[g]
for g, l in M.items():
    r = [x for x in l if x not in fora]
    if r != l: GUIAS[g] = (l, r)
    if r: M2[g] = r
if GUIAS or VOLTA_G or fora_p(D2['P']):
    for s in fora: D2['P'].pop(s, None)
    nd = f'wasdestav-dados-{num(fd2)[-1] + 1}.json'; nj = seg(fj2)
    grava('destinos/' + nd, compacto(D2), os.path.basename(fd2), nj, 'saem ou voltam cartões dos guias')
    js = um(um(js, m[0], 'M=' + compacto(M2) + ';'), 'destinos/' + os.path.basename(fd2) + "'", 'destinos/' + nd + "'")
    grava('destinos/' + nj, f"/* WAS wasdestav {nj.split('-')[-1][:-3]} ({hoje}): = {fj2.split('-')[-1][:-3]} com {nd[:-5]} (perfis fora do ar até ficarem completos: {', '.join(sorted(fora)) or 'nenhum'}). Gerador e guia: ferramentas/perfis-lancamento-2026-12-26/ESCONDER.md. Desfazer: {fj2.split('-')[-1][:-3]}. */\n" + js, os.path.basename(fj2), 'script registrado wasdestav, modelo Destinos', '; '.join(x for x in ('tira de: ' + ', '.join(GUIAS) if GUIAS else '', 'repõe em: ' + ', '.join(VOLTA_G) if VOLTA_G else '') if x) or 'dados novos')

# 3) porteiro
BLOCO = '''// 26/12/2026, 22h21, pedido do Alberto: no lançamento só ficam os perfis completos. Estes ficam fora do ar (texto guardado no CMS): quem chega é desviado, e somem do mapa do site, do RSS e dos cartões e links das páginas.
// O perfil ficou completo? Apagar a linha dele e subir. Todos de volta: deixar a lista vazia, {}. Guia: ferramentas/perfis-lancamento-2026-12-26/ESCONDER.md
const PERFIS_FORA = new Map(Object.entries({
''' + ''.join(f"  '{k}': '{v}',\n" for k, v in FORA.items()) + '''}));
const perfilFora = h => { const m = /^(?:https?:\\/\\/(?:www\\.)?worldadventuresociety\\.org)?(\\/(?:en|es|fr))?\\/((?:aventureiros-e-exploradores|explorers)\\/[^\\/?#]+)\\/?(?:[?#]|$)/i.exec(h || ''), d = m && PERFIS_FORA.get(m[2].toLowerCase()); return d ? (m[1] || '') + d : null; };
const semPerfis = p => rede(() => { const d = perfilFora(p); return d ? vai(d, 302, { 'cache-control': 'no-store' }) : null; }, null);
const TIRA_PERFIL = { element(e) { const d = perfilFora(e.getAttribute('href')); if (!d) return; if (d.includes('/aventureiros-e-exploradores/')) e.setAttribute('href', d); else if (/card-link|btn/.test(e.getAttribute('class') || '')) e.remove(); else e.removeAndKeepContent(); } };
// fim de PERFIS_FORA
'''
if ja: NOVO = BASE.replace(ja[0], BLOCO)  # o porteiro no ar já tem a peça: só a lista muda
else:
    PASSOS = [("const FECHADAS = [\n", BLOCO + "const FECHADAS = [\n", 1),
              ("semFechadas(p) || semVelhos(p)", "semPerfis(p) || semFechadas(p) || semVelhos(p)", 2),
              ("export const escondida = p => ", "export const escondida = p => !!semPerfis(p) || ", 1),
              (".on('a[href*=\"/historias/\"]', TIRA_HIST)", ".on('a[href*=\"/historias/\"]', TIRA_HIST).on('a[href*=\"/aventureiros-e-exploradores/\"], a[href*=\"/explorers/\"]', TIRA_PERFIL)", 1)]
    # o comentário de FECHADAS fica junto da lista dele
    c = re.search(r"// 26/12/2026: páginas de modelo e de teste[^\n]*\nconst FECHADAS = \[\n", BASE)
    if c: PASSOS[0] = (c[0], BLOCO + c[0], 1)
    NOVO = BASE
    for a, b, n in PASSOS: NOVO = um(NOVO, a, b, n)
open(SAI + 'porteiro-novo.js', 'w', encoding='utf-8').write(NOVO)
t = '// Trecho para worker/porteiro.js. Copiar porteiro-novo.js por cima SÓ se worker/porteiro.js ainda for o de partida: sha256 ' + hashlib.sha256(BASE.encode()).hexdigest()[:16] + '…\n// Se mudou, rodar esconder.py de novo (ele parte do arquivo de agora).\n\n' + BLOCO
if not ja: t += '\n// E as trocas:\n' + ''.join(f"// {n}x  {a.strip()}\n//  ->  {b.strip()}\n" for a, b, n in PASSOS[1:]) + "// O bloco acima entra antes do comentário de FECHADAS.\n"
open(SAI + 'porteiro-trecho.js', 'w', encoding='utf-8').write(t)

# 4) busca
G = open(R + 'ferramentas/busca/gerar_indice.py', encoding='utf-8').read(); ex = re.search(r"EXCL = re\.compile\(r'\^/\((.*)\)\(/\|\$\)'\)", G)[1]
ex = re.sub(r'\|(?:aventureiros-e-exploradores|explorers)/\([^)]*\)', '', ex)
if AVS: ex += '|aventureiros-e-exploradores/(' + '|'.join(AVS) + ')'
if GES: ex += '|explorers/(' + '|'.join(GES) + ')'
LINHA = "EXCL = re.compile(r'^/(" + ex + ")(/|$)')"; re.compile('^/(' + ex + ')(/|$)')
open(SAI + 'busca-trecho.txt', 'w').write('Em ferramentas/busca/gerar_indice.py, trocar a linha EXCL (o comentário do fim fica) por:\n' + LINHA + '\n\nDepois: Actions > "Índice da busca" > Run workflow (forcar vazio). Os escondidos saem na mesma rodada.\n')

# 5) CMS: o que pôr em rascunho, e cartões em outros perfis (opcional)
ids = {s: next((k[0] for k in A if SLUG.get(k[0]) == s and COL.get(k[0]) == AV), None) for s in AVS} | {'explorers/' + s: next((k[0] for k in A if SLUG.get(k[0]) == s and COL.get(k[0]) == EXP), None) for s in GES}
json.dump([{'perfil': s, 'colecao': EXP if s.startswith('explorers/') else AV, 'id': i, 'linguas': comum.LOC, 'mudar': {'isDraft': True, **({} if s.startswith('explorers/') else {'fieldData': {'publicar': False}})}, 'desfazer': {'isDraft': False, **({} if s.startswith('explorers/') else {'fieldData': {'publicar': True}})}} for s, i in ids.items()], open(SAI + 'cms-rascunho.json', 'w'), ensure_ascii=False, indent=1)
esc = set(ids.values()); alvo = re.compile(r"<a\b[^>]*href=(['\"])(?:https://www\.worldadventuresociety\.org)?(?:/(?:en|es|fr))?/(" + ('|'.join(map(re.escape, FORA)) or '(?!)') + r")\1[^>]*>([\s\S]*?)</a>"); FILAS, OUTROS = {}, []
for (i, l), f in sorted(A.items(), key=str):
    if i in esc: continue
    for c, v in f.items():
        if not isinstance(v, str): continue
        ach = [x for x in alvo.finditer(v) if not FORA[x[2]].startswith('/aventureiros')]
        if c != 'corpo':
            if ach: OUTROS.append((SLUG.get(i, i), l, c))
            continue
        tr = []
        for x in ach:
            some = re.search(r'card-link|btn', x[0][:x[0].find('>')]); tr.append({'antes': x[0], 'depois': '' if some else x[3]})
            if v.count(x[0]) != 1: tr.pop(); print('cartão repetido, fora da fila opcional:', SLUG.get(i), l)  # o porteiro cuida
        if tr: FILAS.setdefault(COL[i], []).append({'id': i, 'cmsLocaleId': comum.LOC[l], 'slug': SLUG.get(i), 'lingua': l, 'fieldData': {}, 'trocas': tr})
NCOL = {AV: 'aventureiros', EXP: 'exploradores', comum.DEST: 'destinos', comum.HIS: 'historico', comum.GAL: 'galerias', comum.LIV: 'livros'}
for c, its in FILAS.items(): json.dump({'colecao': c, 'itens': its}, open(f'{SAI}fila-cartoes-{NCOL.get(c, c)}.json', 'w'), ensure_ascii=False, indent=1)

# 6) varredura de tudo o que ainda cita os escondidos
json.dump(VERS, open(SAI + 'versoes.json', 'w'), ensure_ascii=False, indent=1)
grupos = collections.defaultdict(list)
for p in glob.glob(R + 'v1/**/*.js', recursive=True) + glob.glob(R + 'v1/**/*.json', recursive=True):
    n = os.path.basename(p); grupos[os.path.dirname(p), re.sub(r'-?v?\d+(\.\d+)*(?=(-(?:pt|en|es|fr))?\.js(on)?$)', '', n)].append(p)
ATUAIS = [max(g, key=num) for g in grupos.values()]; feitos = {os.path.basename(v['sai']) for v in VERS}
CASA = {'mini': 'mapa do próprio perfil: não abre sem a página', 'lacos': 'laços do próprio perfil: não abrem sem a página (os laços só levam a /explorers/)', 'livros/perfil-para-ler': 'livros do próprio perfil: não abrem sem a página'}
nomes = {}
for s in AVS + ['explorers/' + s for s in GES]:
    i = ids[s]; n = next((A[i, l]['name'] for l in LS if (i, l) in A and A[i, l].get('name')), None) if i else None
    nomes[s] = [x for x in re.split(r' e (?=[A-Z])', n or '') if ' ' in x] or [s.split('/')[-1].replace('-', ' ').title()]
L = [f'# Onde aparecem: {quem}', f'Gerado em {hoje} por `esconder.py`, com as versões mais altas de `v1/` e as cópias do CMS que há no repositório. "À mão" = o programa não muda; olhar.', '']
for s in AVS + ['explorers/' + s for s in GES]:
    b = s.split('/')[-1]; url = s if '/' in s else 'aventureiros-e-exploradores/' + s; L += [f'## {s}', '| Lugar | O que há | O que fazer |', '|---|---|---|']
    for p in sorted(ATUAIS):
        rel = os.path.relpath(p, R + 'v1'); x = open(p, encoding='utf-8', errors='replace').read()
        ln = len(re.findall(re.escape(url) + r'(?![a-z0-9-])', x)); ch = 0 if '/' in s else len(re.findall('["\']' + re.escape(b) + '["\']', x)); nm = sum(x.count(n) for n in nomes[s])
        if not (ln or ch or nm): continue
        pasta = next((v for k, v in CASA.items() if rel.startswith(k)), None)
        if rel.startswith('busca/'): o = 'busca-trecho.txt; o índice se refaz sozinho'
        elif os.path.basename(p) in feitos: o = '**feito** em v1-novos/'
        elif pasta and not ln: o = 'nada: ' + pasta + ('. O nome em texto de outro mapa fica' if rel.startswith('mini') else '')
        elif ln or ch: o = '**à mão**: ver se é link ou cartão (o clique já é desviado pelo porteiro)'
        else: o = 'só o nome num texto: fica'
        L.append(f'| `v1/{rel}` | {ln} links, {ch} chaves, {nm} vezes o nome | {o} |')
    tx = collections.defaultdict(set)
    for (i, l), f in A.items():
        if i in esc: continue
        for c, v in f.items():
            v = v if isinstance(v, str) else ''
            if re.search(re.escape(url) + r'(?![a-z0-9-])', v): tx[COL.get(i, '?'), SLUG.get(i, i)].add('link em ' + c)
            elif any(n in v for n in nomes[s]): tx[COL.get(i, '?'), SLUG.get(i, i)].add('nome em ' + c)
    for (c, sl), w in sorted(tx.items(), key=str): L.append(f'| CMS {NCOL.get(c, c)}: {sl} | {", ".join(sorted(w))} | {"cartão ou link sai no porteiro (fila opcional)" if any(y.startswith("link") for y in w) else "só o nome: fica"} |')
    for x in sorted(p for p in PAGS if p != url and p.split('/')[-1] == b or p.startswith('galerias/' + b)): L.append(f'| Página /{x} | mesma pessoa | **decidir**: não some com o perfil |')
    L.append('')
if TROCAS:
    L += ['## Quem entrou no lugar em "Continue a aventura"', '| Página | Saiu | Entrou | Escolha |', '|---|---|---|---|'] + [f'| {d}{" (bloco das mulheres)" if i else ""} | {a} | {n or "ninguém: fica com um cartão a menos"} | {c} |' for d, i, a, n, c in TROCAS] + ['']
if GUIAS: L += ['## Guias de destino ("Exploradores que passaram por aqui")', '| Guia | Ficam |', '|---|---|'] + [f'| {g} | {", ".join(r) or "ninguém da WAS (some só o bloco que o script montava)"} |' for g, (l, r) in GUIAS.items()] + ['']
open(SAI + 'LUGARES.md', 'w', encoding='utf-8').write('\n'.join(L))
print('escondidos:', FORA, '| voltam:', VOLTAM); print('v1:', [v['novo'] for v in VERS]); print('trocas em Continue:', len(TROCAS), '| guias:', len(GUIAS), '| filas opcionais:', {NCOL.get(k, k): len(v) for k, v in FILAS.items()}, '| links fora do corpo:', OUTROS); print('sem id no CMS (procurar):', [s for s, i in ids.items() if not i])
