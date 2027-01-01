"""Montagem dos 35 exploradores (1/1/2027, 16h), a partir do montar.py dos 29. Não usa rede, não mexe nos .py dos textos e só grava em saida/ (instalar.py copia para o lugar).
Aceita nasc e morte vazios: a ficha mostra o texto, e os dados para o Google ficam sem a data.
Na raiz, com P=ferramentas/exploradores-30b-2027-01-01. Sem letra, todos; para uma parte, as letras no fim (A, AB, ABC...):
  python3 -B $P/montar.py conferir      só confere os textos
  python3 -B $P/montar.py mudou [C]     frases do texto em português que mudaram desde que mapas, fatos e fichas foram escritos (lidos/): rever mapas.py, eventos.py e mapa_exploradores.py
  python3 -B $P/montar.py lidos [C]     depois de rever: guarda a versão atual em lidos/
  python3 -B $P/montar.py ids           confere e grava as filas, com id. Exige o OK da conferência, todas as fotos e todos os recortes vistos. Guarda os textos usados em perfis/
  python3 -B $P/montar.py lugares       depois do "teste" da leitura dos guias: soma os exploradores a quem já está em cada guia"""
import difflib, glob, gzip, html, json, os, re, shutil, sys
import comum, gerar, lote, recortes30 as recortes
from PIL import Image
from comum import B, CFG, G, LG, ORDEM, R, S, W, ajustes, grava
MODO = sys.argv[1] if len(sys.argv) > 1 else ''; NS = comum.nomes()
RESERVA = W + 'mini/reserva-1.0.0.svg'  # regra de 27/12: explorador nenhum com mapa desenhado; se o mapa da WAS não abrir, aparece um desenho neutro
RESERVA_ALT = ajustes.L('Desenho de um globo, no lugar do mapa interativo', 'Drawing of a globe, in place of the interactive map', 'Dibujo de un globo, en lugar del mapa interactivo', 'Dessin d’un globe, à la place de la carte interactive')
UMA_FOTO = ajustes.UMA_FOTO
FILA = 'ferramentas/cms/fila'; nome_fila = lambda: f"exploradores-30b-{''.join(comum.quais()).lower()}-1.json"; nome_ler = lambda: f"exploradores-30b-{''.join(comum.quais()).lower()}-lugares-ler.json"
def chaves2(cfg_, n, P): t = cfg_['chaves'][n]; return t['main'], t.get('sec', t['main'])  # três do lote D têm uma foto só
lote.chaves = chaves2
Ps = comum.carrega(NS); CH = {}; AVISOS = ajustes.AVISOS
for n, P in Ps.items(): CH[n], a = recortes.chaves(n, P); AVISOS += a; recortes.legendas(n, P)
guias = lambda n: {s: G[s] for s in CFG['lugares'].get(n, [])}
cfg = dict(lote='30b', data=CFG['data'], perfis=ORDEM, lugares={n: guias(n) for n in ORDEM if n in Ps}, livros={}, livros_ids={}, nome_cms=ajustes.NOME_CMS, variantes=ajustes.VARIANTES, chaves=CH)
def existe(k, w=1600): return comum.tem(k, w)
def foto(k, w=1600): return comum.acha(f'v1/leves-h/{k}-{w}.webp')

def confere(ns):
    er = [x for x in lote.confere(cfg, Ps) if 'não está em "Prontos e conferidos"' not in x and not (x.endswith('esperava 2 fotos com crédito') and x.split(':')[0] in UMA_FOTO) and not any(x.endswith(': ' + u) for u in comum.NO_AR)]  # a conferência está nos conf-<slug>.md
    for n in ns:
        P = Ps[n]
        if sum(1 for s in P['secoes'] if s.get('foto')) != len(P['creditos']) - 1: er.append(f'{n}: a segunda foto precisa de 1 seção')
        if not P['nasc'] and not all(P['fatos'][1][l].strip() for l in LG): er.append(f'{n}: sem data de nascimento e sem o texto na ficha')
        if not P['morte'] and not all(P['fatos'][2][l].strip() for l in LG): er.append(f'{n}: sem data de morte e sem o texto na ficha')
        for c in ('nasc', 'morte'):
            if P[c] and not re.fullmatch(r'\d{4}(-\d\d(-\d\d)?)?', P[c]): er.append(f'{n} {c}: data fora do formato: {P[c]}')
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
        for s, i in guias(n).items():
            if '/destinations/' + s not in str([s['ps'] for s in P['secoes']]) + str(P['lead']) + str(P['legado']): AVISOS.append(f'{n}: o guia {s} está na lista, mas o texto não tem link para ele')
    return er

DE = r"\bde (Eugenie|Anna|Otto|Aziz|Adelmar|Antonio|Ella|Hérodote|Afanassi|Orundellico|Egéria|Égérie|Inge|Erik|Ermanno|Al-Masudi|Ann|António|Antônio|Isaac|Akbar|Ivittuut|Ittoqqortoormiit|Oramel|Ellen|Edward|Umúsin|Amy|Amelia|Ada|Ang|Arthur|Edmund|Alan|Ann|Oxford|Altman|Alexandrie|Aksu|Agra|Auckland|Irkoutsk|Ivittuut|Essaouira|Orénoque)\b"
LENDA = {l: (f"<h3 class='dw-card-h'>{gerar.LB[l]['cc'][2]}</h3>", f"<h3 class='dw-card-h'>{t}</h3>") for l, t in ajustes.L('Lenda', 'Legend', 'Leyenda', 'Légende').items()}
LENDA_INTRO = ajustes.L(('e o que é especulação.', 'e o que é lenda.'), ('and what is speculation.', 'and what is legend.'), ('y lo que es especulación.', 'y lo que es leyenda.'), ('et ce qui relève de la spéculation.', 'et ce qui relève de la légende.'))
def campos(n, P, l):
    fd = lote.campos(cfg, n, P, l); c = fd['corpo']
    a = html.escape(P['mapa']['alt'][l], quote=True).replace('&#x27;', '&#39;')
    c, k = re.subn(r"<img src='[^']+/exploradores/mapas/[^']+\.svg' loading='lazy' alt='[^']*' class='dw-img'>", lambda _: f"<img src='{RESERVA}' width='1200' height='800' loading='lazy' alt='{html.escape(RESERVA_ALT[l], quote=True)}' data-mapa-alt='{a}' class='dw-img'>", c); assert k == 1, n
    for ch in lote.chaves(cfg, n, P)[:len(P['creditos'])]:  # foto menor que a coluna do corpo não é ampliada
        t = f"<img src='{W}leves-h/{ch}-1600.webp' "; assert c.count(t) == 1, (n, ch)
        if existe(ch):
            w = Image.open(foto(ch)).width
            if w < 1100: c = c.replace(t, t + f"style='max-width:{w}px' ")
    for cr in P['creditos']:  # foto que não está no Commons: o crédito leva à página de origem
        if cr['arquivo'] in ajustes.URL:
            c, k = re.subn(r"<a href='https://commons\.wikimedia\.org/wiki/File:" + re.escape(cr['arquivo']) + r"' class='dw-link'>[^<]*</a>", lambda _: '' if not ajustes.URL[cr['arquivo']] else f"<a href='{ajustes.URL[cr['arquivo']]}' class='dw-link'>{ajustes.VERF[l]}</a>", c); assert k == 1, (n, cr['arquivo'])
    if n in ajustes.LENDA:  # o terceiro cartão conta lendas desmentidas, e não especulação
        for x, y in (LENDA[l], LENDA_INTRO[l]): assert c.count(x) == 1, (n, l, x); c = c.replace(x, y)
    if l == 'fr': c = c.replace('de Hérodote', 'd’Hérodote')  # o gerador só faz a elisão antes de vogal
    if l == 'fr': assert not re.search(DE, c), (n, 'francês sem elisão', re.search('.{30}' + DE + '.{20}', c)[0])
    m = re.search(r"<script type='application/ld\+json'>(.*?)</script>", c); ld = json.loads(m[1]); nome = ajustes.NOME_CMS.get(n, {}).get(l)
    if nome and ld['about']['name'] != nome:  # nome na língua da página; o do texto fica como outro nome
        ld['about']['alternateName'] = ld['about']['name']; ld['about']['name'] = nome; c = c.replace(m[0], "<script type='application/ld+json'>" + json.dumps(ld, ensure_ascii=False) + '</script>')
    for k, v in (('birthDate', P['nasc']), ('deathDate', P['morte'])): assert ld['about'].get(k, '') == v, (n, k)
    fd['corpo'] = c; fd['publicado-em'] = P['publicado_em']; fd['atualizado-em'] = P['publicado_em'] + '.000Z'; fd[lote.CAMPO_FOTO] = W + f"leves-h/{CH[n]['card']}-1600.webp"; return fd

POR_FILA = 48  # a gravação do CMS anda melhor com filas de até uns 50 itens
def filas(ns, ids=None):
    it = [{'id': ids[n] if ids else 'ID:' + n, 'cmsLocaleId': gerar.LOC[y], 'fieldData': campos(n, Ps[n], y)} for n in ns for y in LG]
    for f in glob.glob(f'{S}/{FILA}/{nome_fila()[:-6]}[0-9].json'): os.remove(f)
    for k in range(0, len(it), POR_FILA): grava(f'{FILA}/{nome_fila()[:-6]}{k // POR_FILA + 1}.json', {'colecao': lote.COL, 'itens': it[k:k + POR_FILA]})
def falta_foto(ns): return [f"{n} {pos} {k} ({recortes.nc(Ps[n], pos)})" for n in ns for pos, k in CH[n].items() if not existe(k) or (pos == 'card' and not existe(k, 800))]
def destinos(ns): return sorted({i for n in ns for i in guias(n).values()})
def lugares_ler(ns): grava(f'{FILA}/{nome_ler()}', {'colecao': lote.DEST, 'itens': [{'id': i, 'cmsLocaleId': c, 'fieldData': {}} for i in destinos(ns) for c in gerar.LOC.values()]})
def lugares(ns, ids):
    CAMPO = 'exploradores-que-passaram-por-aqui'; it = []; b = sorted(glob.glob(f'{R}/backup-webflow/cms-gravar/{nome_ler()[:-5]}-*.json.gz'), key=os.path.getmtime)
    if not b: raise SystemExit('rodar antes o workflow "CMS gravar" em modo teste com ' + nome_ler() + ' e trazer o backup')
    lidos = {(x['id'], x['cmsLocaleId']): x for x in json.load(gzip.open(b[-1], 'rt', encoding='utf-8'))}
    for i in destinos(ns):
        novos = [ids[n] for n in ns if i in guias(n).values()]
        for c in gerar.LOC.values():
            x = lidos.get((i, c))
            if not x or x.get('novo'): raise SystemExit(f'leitura incompleta: {i} {c}')
            if x.get('isDraft'): raise SystemExit(f'{i} {c} está em rascunho: gravar tiraria do rascunho; resolver à mão')
            it.append({'id': i, 'cmsLocaleId': c, 'fieldData': {CAMPO: list(dict.fromkeys((x['fieldData'].get(CAMPO) or []) + novos))}})
    grava(f'{FILA}/{nome_ler().replace("-ler", "")}', {'colecao': lote.DEST, 'itens': it})
def le_ids(ns):
    ids = comum.le_ids(); v = [ids.get(n, '') for n in ns]
    if len(set(v)) != len(v) or not all(re.fullmatch('[0-9a-f]{24}', x) for x in v): raise SystemExit('ids.json incompleto, repetido ou inválido')
    return ids
def texto():
    "o que o leitor vai ler, nas 4 línguas, já com os ajustes"
    t = lambda x, l: x[l] if isinstance(x, dict) else x; lim = lambda s: re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', r'[\1](\2)', s); os.makedirs(B + '/textos', exist_ok=True)
    for l in LG:
        o = []
        for n in NS:
            P = Ps[n]; o += [f"# {lote.nome(cfg, n, P, l)}", f"/explorers/{n}", '', f"**Título de busca:** {t(P['seo_t'], l)}", f"**Descrição:** {t(P['seo_d'], l)}", f"**Resumo:** {t(P['resumo'], l)}", '', lim(t(P['lead'], l)), '']
            for s in P['secoes']: o += [f"## {t(s['h2'], l)}", ''] + [lim(x) + '\n' for x in s['ps'][l]]
            for k, v in P['certezas'].items(): o += [f'**{gerar.LB[l]["cc"][("confirmado", "nao", "espec").index(k)]}**', ''] + ['- ' + lim(x) for x in v[l]] + ['']
            o += [f"## {t(P['mapa']['h2'], l)}", '', lim(t(P['mapa']['txt'], l)), '', f"## {gerar.LB[l]['tl']}", ''] + [f'- **{t(y, l)}**: {t(x, l)}' for y, x in P['tl']] + [''] + [lim(x) + '\n' for x in P['legado'][l]] + [lim(t(P['porque'], l)), '', '---', '']
        open(f'{B}/textos/{l}.md', 'w', encoding='utf-8').write('\n'.join(o))
def guarda_perfis(ns):
    D = B + '/perfis'
    os.makedirs(D, exist_ok=True); [shutil.copy2(p, f'{D}/{os.path.basename(p)}') for n in ns for p in (comum.arq_texto(n), comum.arq_fontes(n), comum.arq_conf(n)) if os.path.exists(p) and os.path.dirname(os.path.realpath(p)) != os.path.realpath(D)]; print('textos usados guardados em perfis/')

def frases(n):
    P = comum.modulo('l30_' + n.replace('-', '_'), comum.arq_texto(n)).P; o = []
    for k in ('lead', 'secoes', 'tl', 'fatos', 'legado', 'certezas', 'mapa'):
        for _, x in lote.textos(P[k]): o += [x['pt']] if isinstance(x['pt'], str) else [str(y) for y in x['pt']]
    return [f for t in o for f in re.split(r'(?<=[.?!”]) ', t) if f]
def mudou(ns, guardar=False, calado=False):
    o = {}; os.makedirs(B + '/lidos', exist_ok=True)
    for n in ns:
        p = f'{B}/lidos/{n}.txt'; novo = frases(n)
        if guardar: open(p, 'w', encoding='utf-8').write('\n'.join(novo)); continue
        velho = open(p, encoding='utf-8').read().split('\n') if os.path.exists(p) else []
        d = [x for x in difflib.ndiff(velho, novo) if x[0] in '+-']
        if d: o[n] = [x for x in d if x[0] == '+'] or d
        if d and not calado: print('##', n); print('\n'.join(d))
    if not calado: print('guardado em lidos/' if guardar else 'nada mudou' if not o else '')
    return o
if __name__ == '__main__':
    if MODO not in ('conferir', 'mudou', 'lidos', 'filas', 'ids', 'lugares'): raise SystemExit(__doc__)
    if MODO in ('mudou', 'lidos'): mudou(NS, MODO == 'lidos'); raise SystemExit
    AVISOS += [f'{n}: {len(d)} frase(s) mudaram desde que o mapa e os fatos foram escritos; ver "montar.py mudou"' for n, d in mudou(NS, calado=True).items()]
    er = confere(NS); print('\n'.join('AVISO ' + a for a in dict.fromkeys(AVISOS)) or 'sem avisos')
    if er: print('\n'.join('ERRO ' + x for x in er)); raise SystemExit('nada gravado')
    sem = [n for n in NS if not comum.liberado(n)]; f = falta_foto(NS); v = recortes.nao_vistos(NS, Ps)
    print('\n'.join('AVISO ' + a for a in comum.avisos_ok(NS)))
    print(len(NS), 'perfis, sem erro | sem OK PARA PUBLICAR:', sem or 'nenhum', '| fotos ou recortes que faltam:', len(f), '| recortes por olhar:', len(v)); print('\n'.join('FALTA ' + x for x in f)) if f else None
    if MODO == 'filas':
        if os.path.exists(B + '/ids.json'): raise SystemExit('ids.json já existe: usar "ids" (sem isso os marcadores voltariam às filas)')
        T9 = comum.carrega(); json.dump([{'name': lote.nome(cfg, n, T9[n], 'pt'), 'slug': n} for n in ORDEM], open(B + '/criar-lote.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); filas(NS); lugares_ler(NS); texto()
    elif MODO == 'ids':
        ids = le_ids(NS)
        if sem or f or v: raise SystemExit('nada gravado. ' + ' | '.join(x for x in ('sem OK: ' + ', '.join(sem) if sem else '', f'faltam {len(f)} fotos' if f else '', 'por olhar: ' + ', '.join(v) if v else '') if x))
        filas(NS, ids); lugares_ler(NS); texto(); guarda_perfis(NS)
    elif MODO == 'lugares': lugares(NS, le_ids(NS))
