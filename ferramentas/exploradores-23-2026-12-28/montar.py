"""Montagem dos 23 exploradores (28/12/2026), a partir do montar.py dos lotes de 16 e de 13. Não usa rede, não mexe nos .py de origem e só grava em saida/ (instalar.py copia para o lugar).
Rodar na raiz, com P=ferramentas/exploradores-23-2026-12-28. LOTES = N, A, C, D ou juntas (NACD); sem letra, todos:
  python3 -B $P/montar.py conferir [LOTES]     só confere
  python3 -B $P/montar.py filas [LOTES]        confere e grava: criar-lote-X.json, filas com marcador (ID:slug), leitura dos guias, fotos-23.txt e textos/
  python3 -B $P/montar.py fotos [LOTES]        diz que fotos faltam
  python3 -B $P/montar.py ids [LOTES]          depois de preencher ids.json: as mesmas filas, com id (exige todas as fotos)
  python3 -B $P/montar.py lugares [LOTES]      depois do "teste" da leitura: soma os exploradores aos guias
  python3 -B $P/montar.py categorias [LOTES]   base nova, cat-N nova e os 2 scripts de categoria em versão nova; inclui o cartão de Amir Mehdi"""
import base64, copy, glob, gzip, hashlib, html, json, os, re, shutil, sys, urllib.parse
import comum, gerar, lote, recortes23 as recortes
from PIL import Image
from comum import B, CFG, LG, ORDEM, R, S, ajustes
MODO = sys.argv[1] if len(sys.argv) > 1 else ''; Q = comum.quais(); NS = comum.nomes(Q)
RESERVA = lote.W + 'mini/reserva-1.0.0.svg'  # regra de 27/12, 12h49: explorador nenhum com mapa desenhado; se o mapa da WAS não abrir, aparece um desenho neutro
RESERVA_ALT = ajustes.L('Desenho de um globo, no lugar do mapa interativo', 'Drawing of a globe, in place of the interactive map', 'Dibujo de un globo, en lugar del mapa interactivo', 'Dessin d’un globe, à la place de la carte interactive')
Ps = comum.carrega(); CH = {}; AVISOS = []
for n, P in Ps.items(): CH[n], a = recortes.chaves(n, P); AVISOS += a
cfg = dict(lote='23', data=CFG['data'], perfis=ORDEM, lugares=CFG['lugares'], livros={}, livros_ids={}, nome_cms=ajustes.NOME_CMS, variantes=ajustes.VARIANTES, chaves=CH)
FILA = 'ferramentas/cms/fila'
nome_fila = lambda l: f'exploradores-23{l.lower()}-1.json'; nome_ler = lambda l: f'exploradores-23{l.lower()}-lugares-ler.json'
def grava(rel, d): os.makedirs(os.path.dirname(f'{S}/{rel}'), exist_ok=True); json.dump(d, open(f'{S}/{rel}', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('gravado saida/' + rel)
def foto(k, w=1600): return comum.acha(f'v1/leves-h/{k}-{w}.webp')
def existe(k, w=1600): return os.path.exists(foto(k, w))
def cap_card(n, P):
    "legenda do cartão = a do corpo + como a foto foi cortada para o 3:2"
    c = {l: P['foto']['cap'][l] for l in LG}
    if CH[n]['card'] == CH[n]['main']: return c
    tipo = recortes.C[n]['card'][1]; fim = ajustes.DESF if tipo == 'fundo' and CH[n]['card'] not in recortes.CLARO else ajustes.REC
    return {l: (c[l][:-len(ajustes.REC[l])] if c[l].endswith(ajustes.REC[l]) else c[l]) + fim[l] for l in LG}

def confere(ns):
    er = [x for x in lote.confere(cfg, Ps) if 'não está em "Prontos e conferidos"' not in x and x.split(':')[0] in ns]  # a conferência destes 23 está nas LEITURA.md
    for n in ns:
        P = Ps[n]
        if not comum.liberado(n, P): er.append(f'{n}: sem PODE na LEITURA.md')
        if sum(1 for s in P['secoes'] if s.get('foto')) != 1: er.append(f'{n}: a segunda foto precisa de 1 seção')
        for cam, o in lote.textos(P):
            if '.mapa.spec' in cam: continue
            for l in LG:
                for x in ([o[l]] if isinstance(o[l], str) else o[l]):
                    if not isinstance(x, str): continue
                    if re.search("—|  |<|'", x): er.append(f'{n} {cam} {l}: travessão, espaço duplo, etiqueta ou apóstrofo reto: {x[:60]}')
                    if re.search(r'creditos|foto', cam) and re.search('a conferir|be checked|por comprobar|à vérifier', x): er.append(f'{n} {cam} {l}: ainda diz "a conferir": {x[:80]}')
                a, b = (sorted(re.findall(r'\|([^\]]+)\]\]', ' '.join([o[y]] if isinstance(o[y], str) else o[y]))) for y in ('pt', l))
                if a != b: er.append(f'{n} {cam} {l}: links diferentes do português')
        for l in LG:
            if len(P['seo_t'][l]) > 60: er.append(f"{n} seo_t {l}: {len(P['seo_t'][l])} letras")
            if not 120 <= len(P['seo_d'][l]) <= 160: er.append(f"{n} seo_d {l}: {len(P['seo_d'][l])} letras")
    return [x for x in er if not x.endswith(': vazio') or '.fatos.2' not in x]  # vivos: a linha "Morte" fica vazia de propósito

def campos(n, P, l):
    fd = lote.campos(cfg, n, P, l); c = fd['corpo']
    a = html.escape(P['mapa']['alt'][l], quote=True).replace('&#x27;', '&#39;')
    c, k = re.subn(r"<img src='[^']+/exploradores/mapas/[^']+\.svg' loading='lazy' alt='[^']*' class='dw-img'>", lambda _: f"<img src='{RESERVA}' width='1200' height='800' loading='lazy' alt='{html.escape(RESERVA_ALT[l], quote=True)}' data-mapa-alt='{a}' class='dw-img'>", c); assert k == 1, n
    for ch in lote.chaves(cfg, n, P):  # foto menor que a coluna do corpo não é ampliada
        t = f"<img src='{lote.W}leves-h/{ch}-1600.webp' "; assert c.count(t) == 1, (n, ch)
        if existe(ch):
            w = Image.open(foto(ch)).width
            if w < 1100: c = c.replace(t, t + f"style='max-width:{w}px' ")
    if l == 'fr': assert not re.search(r"\bde (Ernst|Alexandre|Hermenegildo|Ivens|Agassiz|Uhle|Alexander|Anna|Elisha|Isaac)\b", c), (n, re.search(r".{30}\bde (Ernst|Alexandre|Hermenegildo|Ivens|Agassiz|Uhle|Alexander|Anna|Elisha|Isaac)\b.{20}", c)[0])
    m = re.search(r"<script type='application/ld\+json'>(.*?)</script>", c); json.loads(m[1])
    fd['corpo'] = c; fd['publicado-em'] = P['publicado_em']; fd[lote.CAMPO_FOTO] = lote.W + f"leves-h/{CH[n]['card']}-1600.webp"; return fd

def filas(q, ids=None):
    for l in q: grava(f'{FILA}/{nome_fila(l)}', {'colecao': lote.COL, 'itens': [{'id': ids[Ps[n]['slug']]['id'] if ids else 'ID:' + Ps[n]['slug'], 'cmsLocaleId': gerar.LOC[y], 'fieldData': campos(n, Ps[n], y)} for n in CFG['lotes'][l] for y in LG]})
def falta_foto(ns): return [f"{Ps[n]['slug']} {pos} {k} ({Ps[n]['creditos'][1 if pos == 'sec' else 0]['arquivo']})" for n in ns for pos, k in CH[n].items() if not existe(k) or (pos == 'card' and not existe(k, 800))]
def le_ids(ns):
    ids = lote.le(B + '/ids.json'); v = [(ids.get(Ps[n]['slug']) or {}).get('id', '') for n in ns]
    if len(set(v)) != len(v) or not all(re.fullmatch('[0-9a-f]{24}', x) for x in v): raise SystemExit('ids.json incompleto, repetido ou inválido')
    return ids

def destinos(l): return sorted({i for n in CFG['lotes'][l] for i in CFG['lugares'].get(n, {}).values()})
def lugares_ler(l): grava(f'{FILA}/{nome_ler(l)}', {'colecao': lote.DEST, 'itens': [{'id': i, 'cmsLocaleId': c, 'fieldData': {}} for i in destinos(l) for c in gerar.LOC.values()]})
def lugares(q, ids):
    "um guia pode estar em mais de um lote: soma sobre a leitura mais nova e, se rodar com vários lotes, grava uma fila só"
    CAMPO = 'exploradores-que-passaram-por-aqui'; lidos = {}; it = []; ns = comum.nomes(q)
    for l in q:
        b = sorted(glob.glob(f'{R}/backup-webflow/cms-gravar/{nome_ler(l)[:-5]}-*.json.gz'), key=os.path.getmtime)
        if not b: raise SystemExit('rodar antes o workflow "CMS gravar" em modo teste com ' + nome_ler(l) + ' e trazer o backup')
        lidos |= {(x['id'], x['cmsLocaleId']): x for x in json.load(gzip.open(b[-1], 'rt', encoding='utf-8'))}
    for i in sorted({i for l in q for i in destinos(l)}):
        novos = [ids[Ps[n]['slug']]['id'] for n in ns if i in CFG['lugares'].get(n, {}).values()]
        for c in gerar.LOC.values():
            x = lidos.get((i, c))
            if not x or x.get('novo'): raise SystemExit(f'leitura incompleta: {i} {c}')
            if x.get('isDraft'): raise SystemExit(f'{i} {c} está em rascunho: gravar tiraria do rascunho; resolver à mão')
            it.append({'id': i, 'cmsLocaleId': c, 'fieldData': {CAMPO: list(dict.fromkeys((x['fieldData'].get(CAMPO) or []) + novos))}})
    grava(f"{FILA}/exploradores-23{''.join(q).lower()}-lugares.json", {'colecao': lote.DEST, 'itens': it})

def mehdi(X):
    "cartão de Amir Mehdi: a foto do piolet, como já está no CMS desde 28/12 (ferramentas/cms/fila/amir-mehdi-foto-1.json)"
    F = lote.le(R + '/ferramentas/cms/fila/amir-mehdi-foto-1.json')['itens']; k = 'amir-mehdi-piolet-recorte'; assert existe(k, 800); v = next(v for v in X.values() if v['s'] == 'amir-mehdi'); L_ = {c: l for l, c in gerar.LOC.items()}
    for i in F:
        l = L_[i['cmsLocaleId']]; assert k in i['fieldData'][lote.CAMPO_FOTO]
        m = re.search(r"<figure class='dw-fig-sm'><img [^>]*?alt='([^']*)'[^>]*><figcaption[^>]*>(.*?)</figcaption>", i['fieldData']['corpo']); v['L'][l]['a'] = html.unescape(m[1]); v['L'][l]['cr'] = html.unescape(re.sub('<[^>]+>', '', m[2])) + ajustes.REC[l]
    print('Amir Mehdi:', os.path.basename(v['f']), '->', k + '-800.webp'); v['f'] = lote.W + f'leves-h/{k}-800.webp'
def categorias(q):
    "parte da base mais nova (a que tem mais registros) e dos scripts de maior versão que estão em v1; grava só em saida/"
    CAT = R + '/ferramentas/exploradores/categorias'; V = R + '/v1/exploradores'; BASE = f"base-{CFG['data']}-vintetres-{''.join(q).lower()}.json"; ns = comum.nomes(q)
    base0 = max((p for p in glob.glob(CAT + '/base-*.json') if os.path.basename(p) != BASE), key=lambda p: (len(lote.le(p)), os.path.getmtime(p))); X = lote.le(base0); print('base de partida', os.path.basename(base0), len(X))
    ids = lote.le(B + '/ids.json') if os.path.exists(B + '/ids.json') else {}; pid = lambda s: (ids.get(s) or {}).get('id') or 'ID:' + s
    novos = {pid(Ps[n]['slug']): {'s': Ps[n]['slug'], 'f': lote.W + f"leves-h/{CH[n]['card']}-800.webp", 'c': [x.strip() for x in Ps[n]['categorias'].split(',')],
             'L': {l: {'n': lote.nome(cfg, n, Ps[n], l), 'k': Ps[n]['kicker'][l], 'r': Ps[n]['resumo'][l], 'a': Ps[n]['foto']['alt'][l], 'o': Ps[n]['ordem'][l], 'cr': cap_card(n, Ps[n])[l]} for l in LG}} for n in ns}
    if {v['s'] for v in X.values()} & {v['s'] for v in novos.values()} or set(X) & set(novos): raise SystemExit('id ou endereço já está na base')
    X.update(novos); mehdi(X); grava('ferramentas/exploradores/categorias/' + BASE, X)
    N = max(int(m[1]) for d in os.listdir(V) if (m := re.fullmatch(r'cat-(\d+)', d))); D = f'{S}/v1/exploradores'; shutil.rmtree(D, ignore_errors=True); os.makedirs(f'{D}/cat-{N + 1}')
    src = open(CAT + '/gerar_cat.py', encoding='utf-8').read(); assert src.count("out='v1/exploradores/cat'") == 1
    os.chdir(S); a = sys.argv; sys.argv = ['gerar_cat.py', S + '/ferramentas/exploradores/categorias/' + BASE]; exec(src.replace("out='v1/exploradores/cat'", f"out='v1/exploradores/cat-{N + 1}'"), {'__name__': 'gerar_cat'}); sys.argv = a; os.chdir(R)
    antigas = {f for f in os.listdir(f'{V}/cat-{N}')}; assert antigas <= set(os.listdir(f'{D}/cat-{N + 1}')), 'sumiu uma categoria'
    for f in antigas:
        x, y = ({i['s'] for i in lote.le(f'{p}/{f}')['itens']} for p in (f'{V}/cat-{N}', f'{D}/cat-{N + 1}')); assert x <= y, (f, 'sumiu gente', x - y)
    for nm in ('categorias-exploradores', 'catgaleria'):
        v = max(int(m[1]) for d in os.listdir(V) if (m := re.fullmatch(nm + r'-1\.0\.(\d+)\.js', d))); s = open(f'{V}/{nm}-1.0.{v}.js', encoding='utf-8').read(); assert s.count(f'cat-{N}/') == 1, (nm, v, 'não lê a cat mais nova')
        s = s.split('\n', 1)[1].replace(f'cat-{N}/', f'cat-{N + 1}/'); p = f'{D}/{nm}-1.0.{v + 1}.js'
        open(p, 'w', encoding='utf-8').write(f'/* {nm} 1.0.{v + 1} ({CFG["data"]}): = 1.0.{v}, lendo v1/exploradores/cat-{N + 1} ({len(ns)} perfis novos e foto nova de Amir Mehdi). Desfazer: voltar para 1.0.{v}. */\n' + s)
        print(os.path.basename(p), 'sha384-' + base64.b64encode(hashlib.sha384(open(p, 'rb').read()).digest()).decode())

def lista_fotos():
    L = ['# Fotos dos 23 perfis: perfil, posição | chave usada | medida | crédito | página | texto alternativo. Todas vistas em 28/12/2026.']
    for n, P in Ps.items():
        for pos, k in CH[n].items():
            i = 1 if pos == 'sec' else 0; c = P['creditos'][i]; u = 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(c['arquivo'].replace(' ', '_'), safe='()_-.'); md = '%d x %d' % Image.open(foto(k)).size if existe(k) else 'FALTA'
            L.append(f"{P['slug']}, {dict(main='principal', sec='segunda', card='cartão 3:2')[pos]} | {k} | {md} | {(c['txt']['pt'] if pos != 'card' else cap_card(n, P)['pt'])} | {u} | {P[ajustes.FT[i]]['alt']['pt']}")
    open(B + '/fotos-23.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('fotos-23.txt', len(L) - 1)
def texto():
    t = lambda x, l: x[l] if isinstance(x, dict) else x; lim = lambda s: re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', r'[\1](\2)', s); os.makedirs(B + '/textos', exist_ok=True)
    for l in LG:
        o = []
        for n in ORDEM:
            P = Ps[n]; o += [f"# {lote.nome(cfg, n, P, l)}", f"/explorers/{P['slug']}", '', f"**Título de busca:** {t(P['seo_t'], l)}", f"**Descrição:** {t(P['seo_d'], l)}", f"**Resumo:** {t(P['resumo'], l)}", '', lim(t(P['lead'], l)), '']
            for s in P['secoes']: o += [f"## {t(s['h2'], l)}", ''] + [lim(x) + '\n' for x in s['ps'][l]]
            for k, v in P['certezas'].items(): o += [f'**{gerar.LB[l]["cc"][("confirmado", "nao", "espec").index(k)]}**', ''] + ['- ' + lim(x) for x in v[l]] + ['']
            o += [f"## {t(P['mapa']['h2'], l)}", '', lim(t(P['mapa']['txt'], l)), '', f"## {gerar.LB[l]['tl']}", ''] + [f'- **{t(y, l)}**: {t(x, l)}' for y, x in P['tl']] + [''] + [lim(x) + '\n' for x in P['legado'][l]] + [lim(t(P['porque'], l)), '', '---', '']
        open(f'{B}/textos/{l}.md', 'w', encoding='utf-8').write('\n'.join(o))

if __name__ == '__main__':
    if MODO not in ('conferir', 'filas', 'fotos', 'ids', 'lugares', 'categorias'): raise SystemExit(__doc__)
    if AVISOS: print('\n'.join('AVISO ' + a for a in AVISOS))
    er = confere(NS)
    if er: print('\n'.join('ERRO ' + x for x in er)); raise SystemExit('nada gravado')
    f = falta_foto(NS); print('lotes', ''.join(Q), '|', len(NS), 'perfis conferidos, sem erro | fotos que faltam:', len(f)); print('\n'.join('FALTA ' + x for x in f)) if f else None
    if MODO == 'filas':
        if os.path.exists(B + '/ids.json'): raise SystemExit('ids.json já existe: usar "ids" (sem isso os marcadores voltariam às filas)')
        for l in Q: grava_ = [{'name': lote.nome(cfg, n, Ps[n], 'pt'), 'slug': Ps[n]['slug']} for n in CFG['lotes'][l]]; json.dump(grava_, open(f'{B}/criar-lote-{l}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); lugares_ler(l)
        filas(Q); lista_fotos(); texto()
    elif MODO == 'ids' and f: raise SystemExit('faltam fotos: nada gravado')
    elif MODO == 'ids': filas(Q, le_ids(NS)); lista_fotos(); texto()
    elif MODO == 'categorias': categorias(Q)
    elif MODO == 'lugares': lugares(Q, le_ids(NS))
