#!/usr/bin/env python3
"""Página "Filmes, séries e vídeos" 1.1.0, nas 4 línguas. Um comando só: python3 -B gera.py
Lê ../catalogo.json (sem alterar), ../imagens.json, dados/*.txt e os arquivos que já existem em v1/leves*; grava ../catalogo-2.json, corpo-1.1.0-XX.html, cabeca-XX.html e relatorio.txt.
A foto só entra se o arquivo leve já estiver no repositório e se "visto" for true. O resto fica com o cartão colorido."""
import collections, glob, gzip, html, json, os, re, sys
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, 'dados')]
import ajustes as A, textos as P
V = '1.1.0'; DATA = '2026-12-28'; LG = ['pt', 'en', 'es', 'fr']; T = P.T; e = lambda s: html.escape(str(s), quote=True)
SITE = 'https://www.worldadventuresociety.org'; CAM = '/content/film-library'; WK = 'https://was-mapa-dados.albertoandrich.workers.dev/'
rel, erro = [], []; diz = lambda *a: (print(*a), rel.append(' '.join(map(str, a))))
CH = {'espaço': 'espaco', 'história': 'historia', 'ciência': 'ciencia'}; TEMA = {x[0]: x for x in P.TEMAS}
def blocos(pad):
    for arq in sorted(glob.glob(os.path.join(D, 'dados', pad))):
        for b in re.split(r'^@', open(arq, encoding='utf8').read(), flags=re.M)[1:]: yield b.strip().split('\n')
def titulos(linha, orig=None):
    x = [y.strip() for y in linha[2:].split(' / ')]
    if orig is None: orig, x = x[0], x[1:]
    return orig, [orig if y == '~' else y for y in x]
def frases(ls): return {k: next(l[2:].strip() for l in ls if l.startswith(k + ' ')) for k in 'pesf' if any(l.startswith(k + ' ') for l in ls)}
hm = lambda m: f'{m} min' if m < 60 else f'{m // 60} h' + (f' {m % 60:02d} min' if m % 60 else '')
def minutos(s):
    r = [int(h or 0) * 60 + int(m or 0) for h, m in re.findall(r'(?:(\d+) h)?\s*(?:(\d+)(?= min| a \d+ min| e \d+ min))?', s) if h or m]
    return max(r) if r else None
OBRAS = []
# 1. catálogo da tarde
cat = json.load(open(os.path.join(D, '..', 'catalogo.json'), encoding='utf8'))['titulos']; TR = {b[0].strip(): b[1:] for b in blocos('existentes-*.txt')}
for t in cat:
    i = t['id']
    if t['conferir'] and i not in A.LIBERADOS: continue
    t = dict(t, **A.LIBERADOS.get(i, {}))
    if i not in TR: erro.append(f'sem tradução: {i}'); continue
    o = t['titulo_original']; ls = TR.pop(i); en_es_fr = titulos(ls[0], o)[1]; f = frases(ls)
    pt = t['titulos_oficiais'].get('pt') or t['titulo_pt_traducao_was']
    leg = A.LEGENDA.get(t['legendas']); u = t['onde_assistir']
    if t['legendas'] not in A.LEGENDA and t['legendas'] != 'não sei': erro.append(f'legenda sem código: {i}')
    OBRAS.append(dict(id=i, tipo=t['tipo'], orig=o, tit=[pt] + en_es_fr, fr=[t['frase'], f['e'], f['s'], f['f']], quem=t['quem_fez'] or '', ano=t['ano'] or '', dur=t['duracao'] or '', eps=t['episodios'], idioma=A.IDIOMA[t['idioma']].split(), leg=leg, idade=re.match(r'Livre|\d+', t['idade']).group(0).replace('Livre', 'L'), of=t['idade_origem'] == 'oficial',
        temas=[CH.get(x, x) for x in t['temas']], url=u, player=A.PLAYER.get(i) if t['pode_incorporar'] == 'sim' else None, libras=False, peso=(0, t['ordem_31_12']) if t['ordem_31_12'] else (1 if t['melhor_30'] else 3, 0)))
for i in TR: erro.append(f'tradução sem título: {i}')
# 2. pesquisa da noite: grava catalogo-2.json no mesmo formato
NOVOS = []
for b in blocos('novos-*.txt'):
    c = b[0].split(';'); i, tipo, ano, dur, ep, idi, idade, tms, url = [x.strip() for x in c[:9]]; m = {k: (v or True) for k, _, v in (x.partition('=') for x in ';'.join(c[9:]).split(','))} if 'conferir=' not in ';'.join(c[9:]) else {'conferir': ';'.join(c[9:]).split('conferir=')[1]}
    orig, tit = titulos(next(l for l in b if l.startswith('T '))); f = frases(b[1:]); quem = b[1].lstrip('=')
    if len(tit) != 4 or len(f) != 4: erro.append(f'{i}: título ou frase faltando'); continue
    a = [int(x) for x in dur.split('-')] if dur else []; cada = len(a) == 2
    ds = '' if not a else (f'{hm(a[0])} cada' if cada and a[0] == a[1] else f'{a[0]} a {a[1]} min cada' if cada and a[1] < 60 else f'{hm(a[0])} a {hm(a[1])} cada' if cada else hm(a[0]))
    pl = m.get('emb'); conf = m.get('conferir')
    if not conf: OBRAS.append(dict(id=i, tipo=tipo, orig=orig, tit=tit, fr=[f[k] for k in 'pesf'], quem=quem, ano=ano, dur=ds, eps=int(ep) if ep else None, idioma=[idi], leg=None, idade=idade, of='of' in m, temas=[CH.get(x, x) for x in tms.split(',')], url=url, player=(pl, A.CREDITO_NOVOS[i]) if pl else None, libras=m.get('nota') == 'libras', peso=(2 if 'topo' in m else 3, 1)))
    IL = {'?': 'não informado', 'sf': 'sem falas, com música', 'mudo': 'mudo'}
    NOVOS.append(dict(id=i, tipo=tipo, titulo_original=orig, titulos_oficiais={k: (orig if tit[n] == orig else None) for n, k in enumerate(LG)}, titulo_pt_traducao_was=tit[0], titulo_en=tit[1], titulo_es=tit[2], titulo_fr=tit[3], ano=ano or None, ano_nota=None, quem_fez=quem, direitos='de quem fez ou da instituição que exibe; ver a página' if not pl else A.CREDITO_NOVOS[i], onde_assistir=url, pode_incorporar='sim' if pl else 'não sei',
        incorporar_nota=('Endereço do player ou do arquivo lido na página oficial: ' + pl) if pl else 'Regra de incorporação não lida. Usar só o link.', idioma=IL.get(idi) or P.NOMES[idi][0], legendas='não sei', duracao=ds or None, episodios=int(ep) if ep else None, abre_em='sem bloqueio visto na página; testar no Brasil' if not conf else 'não sei', temas=tms.split(','), idade={'L': 'Livre'}.get(idade, idade + ' anos'), idade_origem='oficial' if 'of' in m else 'sugestão', frase=f['p'], frase_en=f['e'], frase_es=f['s'], frase_fr=f['f'], melhor_30=False, ordem_31_12=None,
        como_foi_conferido='página oficial aberta' if 'abriu' in m else 'resultado de busca restrito ao site oficial', conferir=bool(conf), conferir_o_que=[conf] if conf else [], fontes={'endereco': url, 'titulo': url, 'frase': url, 'idade': url if 'of' in m else 'sugestão desta pesquisa'}))
json.dump({'gerado_em': DATA, 'total': len(NOVOS), 'como_ler': {'conferir': 'como no catalogo.json; os marcados não entram na página', 'aviso': 'Nenhum vídeo foi tocado nesta pesquisa. Tocar cada um a partir do Brasil.', 'gerador': 'este arquivo sai de pagina/dados/novos-*.txt; corrigir lá e rodar pagina/gera.py'}, 'liberados_do_catalogo_1': {k: dict(v, motivo='a página do episódio traz o vídeo' if not v else 'endereço próprio do filme achado') for k, v in A.LIBERADOS.items()}, 'titulos': NOVOS}, open(os.path.join(D, '..', 'catalogo-2.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
# 3. conferências e campos de filtro
ids, urls = set(), {}
for o in OBRAS:
    if o['id'] in ids: erro.append(f'repetido: {o["id"]}')
    if o['url'] in urls: erro.append(f'mesmo endereço: {o["id"]} e {urls[o["url"]]}')
    ids.add(o['id']); urls[o['url']] = o['id']
    for x in o['temas']:
        if x not in TEMA: erro.append(f'tema {x} em {o["id"]}')
    o['fonte'] = next((n for d, n in A.FONTE if d in o['url'].split('/')[2]), None)
    if not o['fonte'] or not o['url'].startswith('https://'): erro.append(f'fonte sem nome: {o["url"]}')
    o['marca'] = any(x in o['url'] for x in A.MARCAS); o['cadastro'] = any(x in o['url'] for x in A.CADASTRO)
    mi = minutos(o['dur']); o['min'] = mi; o['fd'] = '' if mi is None else 'curto' if mi <= 15 else 'medio' if mi <= 60 else 'longo'
    li = set()
    for x in o['idioma']: li |= {'en': {'en'}, 'pt': {'pt'}, 'pt-PT': {'pt'}, 'es': {'es'}, 'fr': {'fr'}, 'dub-es': {'es'}, 'faixa-pt': {'pt'}, 'varias': {'pt', 'en', 'es', 'fr'}, 'mais6': {'pt'}, 'mais1': {'pt'}, 'sf': {'sf'}, 'mudo': {'sf'}}.get(x, set())
    if o['leg'] and o['leg'][0] in ('n-pt-es-fr', 'pt+'): li.add('legpt')
    o['fi'] = ' '.join(sorted(li))
OBRAS.sort(key=lambda o: ([x[0] for x in P.TIPOS].index(o['tipo']), o['peso'], o['tit'][0])); N = len(OBRAS)
fontes = sorted({o['fonte'] for o in OBRAS}, key=str.lower); FK = {n: re.sub('[^a-z0-9]+', '-', n.lower().replace('ú', 'u').replace('ê', 'e').replace('ñ', 'n')).strip('-') for n in fontes}
picks = sorted((o for o in OBRAS if o['peso'][0] == 0), key=lambda o: o['peso'][1])
# 4. ícones (nossos, traço simples)
IC = {'montanha': 'M3 40 19 13l9 15 5-8 12 20zM15 20l4 4 4-4', 'mar': 'M3 18c5-6 9-6 14 0s9 6 14 0 9-6 14 0M3 29c5-6 9-6 14 0s9 6 14 0 9-6 14 0M3 40c5-6 9-6 14 0s9 6 14 0 9-6 14 0', 'rios': 'M29 4c-14 8 6 12-7 20S8 36 14 45M39 4c-13 8 6 12-6 20s-13 12-7 21', 'polos': 'M24 4v40M7 14l34 20M41 14 7 34M24 12l-5-5M24 12l5-5M24 36l-5 5M24 36l5 5', 'cavernas': 'M4 44V26C4 13 13 5 24 5s20 8 20 21v18M13 13l3 11 4-14M26 9l3 13 5-10M17 44l3-9 4 9M29 44l3-6 3 6', 'espaco': 'M24 13a11 11 0 1 0 0 22 11 11 0 0 0 0-22M14 30C4 36 2 40 5 42c5 3 20-5 30-15S47 8 43 6c-3-2-8 0-15 5', 'voo': 'M4 27l40-19-11 33-10-12zM23 29 44 8M23 29v12l5-6', 'bichos': 'M24 24c-8 0-13 7-13 12 0 7 8 6 13 6s13 1 13-6c0-5-5-12-13-12M9 18a4 5 0 1 0 .1 0M19 7a4 5 0 1 0 .1 0M30 7a4 5 0 1 0 .1 0M39 18a4 5 0 1 0 .1 0', 'povos': 'M16 8a6 6 0 1 0 .1 0M33 11a5 5 0 1 0 .1 0M4 42c0-12 5-17 12-17s12 5 12 17M31 25c8-1 13 5 13 15', 'historia': 'M10 6h28M10 42h28M13 6c0 12 9 12 9 18s-9 6-9 18M35 6c0 12-9 12-9 18s9 6 9 18M18 38h12', 'ciencia': 'M19 5h10M21 5v14L8 39c-2 3 0 5 3 5h26c3 0 5-2 3-5L27 19V5M14 31h20'}
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + ''.join(f'<symbol id="fv-{k}" viewBox="0 0 48 48"><path d="{v}" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></symbol>' for k, v in IC.items()) + '</svg>'
def troca(s, i):
    if i:
        for x in P.TROCA: s = s.replace(x[0], x[i])
        s = re.sub(r'(?<![\w])com (?=[A-Z])', ['', 'with ', 'con ', 'avec '][i], s); s = re.sub(r' e (?=[A-ZÉ])', ['', ' and ', ' y ', ' et '][i], s); s = re.sub(r'(?<=\d) a (?=\d)', ['', ' to ', ' a ', ' à '][i], s); s = re.sub(r'(?<=min) a (?=\d)', ['', ' to ', ' a ', ' à '][i], s); s = re.sub(r'(?<=\d) e (?=\d)', ['', ' and ', ' y ', ' et '][i], s)
        if i == 3: s = s.replace('de environ', 'd’environ')
        if i == 2: s = re.sub(r' y (?=I[^aeou])', ' e ', s)
    return s
fino = lambda s, L: re.sub(r' ([:;?!»])', '\u202f\\1', s).replace('« ', '«\u202f') if L == 'fr' else s
# 4b. imagens: ../imagens.json + o que já existe em v1/
R = os.path.abspath(os.path.join(D, '../../..')); IMG = json.load(open(os.path.join(D, '..', 'imagens.json'), encoding='utf8'))['imagens']; FOTO, SEMVER, SEMARQ = {}, [], []
for i, m in IMG.items():
    tem_w = [w for w in (480, 800, 960) if os.path.exists(f'{R}/{m["imagem"]}-{w}.webp')]
    if i not in ids: erro.append(f'imagem de título que não existe: {i}'); continue
    if m['tipo'] not in 'AB' or not m['credito'] or not m['licenca'] or not m['pagina'].startswith('https://commons.wikimedia.org/wiki/File:') or any(not m['alt'].get(L) for L in LG): erro.append(f'imagem incompleta: {i}')
    if not tem_w or tem_w == [480]: SEMARQ.append(i)
    elif not m['visto']: SEMVER.append(i)
    else: FOTO[i] = dict(m, w=[800] if 800 in tem_w else tem_w)
for k in ('pagina', 'imagem'):
    for v, n in collections.Counter(m[k] for m in IMG.values()).items():
        if n > 1: erro.append(f'imagem repetida: {v}')
def cred(m, i):
    s = m['credito']
    for x in P.CRED: s = s.replace(x[0], x[i])
    return s, (P.DOMINIO[i] if m['licenca'] == 'Domínio público' else m['licenca'])
MARC = {'en': 'en', 'pt': 'pt-BR', 'pt-PT': 'pt-PT', 'es': 'es', 'fr': 'fr'}
# 5. páginas
for i, L in enumerate(LG):
    pre = '' if i == 0 else '/' + L; url = SITE + pre + CAM; dp = ' :' if L == 'fr' else ':'
    t = lambda k, **x: (lambda s: [s := s.replace('{' + a + '}', str(b)) for a, b in dict(dict(n=N), **x).items()][-1])(T[k][i])
    js = {k: T[k][i] for k in ('um', 'varios', 'nenhuma', 'filtrar', 'aqui', 'fechar', 'naotoca', 'credito')}
    conta = {x[0]: sum(o['tipo'] == x[0] for o in OBRAS) for x in P.TIPOS}
    lista = [{'@type': 'ListItem', 'position': n + 1, 'item': {k: v for k, v in {'@type': {'serie': 'TVSeries', 'filme': 'Movie', 'video': 'CreativeWork'}[o['tipo']], 'name': o['tit'][i], 'alternateName': o['orig'] if o['orig'] != o['tit'][i] else None, 'description': o['fr'][i], 'url': url + '#' + o['id'], 'sameAs': o['url'], 'isAccessibleForFree': True}.items() if v}} for n, o in enumerate(picks + [o for o in OBRAS if o['peso'][0] in (1, 2)])]
    dados = {'@context': 'https://schema.org', '@graph': [{'@type': 'CollectionPage', '@id': url, 'url': url, 'name': t('h1'), 'description': t('desc'), 'inLanguage': 'pt-BR' if i == 0 else L, 'dateModified': DATA, 'isPartOf': {'@type': 'WebSite', 'name': 'World Adventure Society', 'url': SITE}, 'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(lista), 'itemListElement': lista}},
      {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'World Adventure Society', 'item': SITE + (pre or '/')}, {'@type': 'ListItem', 'position': 2, 'name': t('h1'), 'item': url}]}]}
    h = ['<div id="was-filmes"><script type="application/ld+json">' + json.dumps(dados, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>' + SPRITE,
      f'<div class="fv" data-v="{V}" data-t="{e(json.dumps(js, ensure_ascii=False))}">', f'<div class="fv-ab"><p>{e(t("abertura"))}</p><p class="fv-avs">{e(t("aviso"))}</p></div>',
      f'<nav class="fv-ix" aria-label="{e(t("indice"))}"><ul>' + ''.join(f'<li data-s="{x[0]}"><a href="#tipo-{x[0]}">{e(x[1][i])} <b>{conta[x[0]]}</b></a></li>' for x in P.TIPOS) + f'<li><a href="#colecao-historica">{e(t("filmoteca"))}</a></li></ul></nav>',
      f'<section class="fv-pc" aria-labelledby="fv-pc-t"><h2 id="fv-pc-t">{e(t("comecar"))}</h2><ol>' + ''.join(f'<li><a href="#{o["id"]}"><b>{e(fino(o["tit"][i], L))}</b><span>{e(t(o["tipo"]))}{" · " + e(troca(o["dur"], i)) if o["dur"] else ""}</span></a></li>' for o in picks) + '</ol></section>',
      f'<div class="fv-fl"><div class="fv-bu"><label for="fv-q">{e(t("busca"))}</label><input id="fv-q" type="search" autocomplete="off" enterkeyhint="search" maxlength="60" placeholder="{e(t("exemplo"))}"><button type="button" class="fv-ab-f" aria-expanded="false" aria-controls="fv-pn">{e(t("filtrar"))}</button></div><div class="fv-pn" id="fv-pn">']
    tem = lambda k, v: any(v in str(o[k]).split() if isinstance(o[k], str) else v in o[k] for o in OBRAS)
    for k, rot, tds, itens, campo in (('t', 'ft', 'todos', P.TIPOS, 'tipo'), ('m', 'fm', 'todos', P.TEMAS, 'temas'), ('i', 'fi', 'todos', P.LINGUAS, 'fi')):
        h.append(f'<fieldset class="fv-gr"><legend>{e(t(rot))}</legend><button type="button" data-k="{k}" data-v="" aria-pressed="true">{e(t(tds))}</button>' + ''.join(f'<button type="button" data-k="{k}" data-v="{x[0]}" aria-pressed="false">{e(x[1][i])}</button>' for x in itens if tem(campo, x[0])) + '</fieldset>')
    ia = lambda v: t('livre') if v == 'L' else t('anos', n=v)
    h.append(f'<details class="fv-mf"><summary>{e(t("maisf"))}</summary><div class="fv-sl">')
    for k, rot, tds, op in (('d', 'fd', 'todas', [(x[0], x[1][i]) for x in P.DURACOES]), ('a', 'fa', 'todas', [(v, ia(v)) for v in P.IDADES if tem('idade', v)]), ('o', 'fo', 'todos', [(x[0], x[1][i]) for x in P.ONDE]), ('f', 'ff', 'todas', [(FK[n], n) for n in fontes])):
        h.append(f'<label>{e(t(rot))}<select data-k="{k}"><option value="">{e(t(tds))}</option>' + ''.join(f'<option value="{a}">{e(b)}</option>' for a, b in op) + '</select></label>')
    h.append(f'</div></details><button type="button" class="fv-ok">{e(t("ver"))}</button></div><p class="fv-ct"><span aria-live="polite">{e(t("varios"))}</span><button type="button" hidden>{e(t("limpa"))}</button></p></div>')
    for tp, nome, sub in P.TIPOS:
        h.append(f'<section class="fv-ep" id="tipo-{tp}"><h2>{e(nome[i])}</h2><p>{e(sub[i])}</p><div class="fv-gd">')
        for o in (x for x in OBRAS if x['tipo'] == tp):
            tm = TEMA[o['temas'][0]]; ti = fino(o['tit'][i], L); lo = MARC.get(o['idioma'][0], '')
            c = [f'<article class="fv-c" id="{o["id"]}" data-t="{tp}" data-m="{" ".join(o["temas"])}" data-i="{o["fi"]}" data-d="{o["fd"]}" data-a="{o["idade"]}" data-o="{"aqui" if o["player"] else "fora"}" data-f="{FK[o["fonte"]]}">']
            eps = '' if not o['eps'] else t('ep1') if o['eps'] == 1 else t('eps', n=o['eps'])
            fo = FOTO.get(o['id']); temas = " · ".join(e(TEMA[x][1][i]) for x in o["temas"])
            im = ''
            if fo:
                b = WK + fo['imagem']; w = fo['w']; ss = '' if len(w) == 1 else f' srcset="{", ".join(f"{b}-{x}.webp {x}w" for x in w)}" sizes="(max-width:767px) calc(100vw - 42px),420px"'
                im = f'<img class="fv-ft{" fv-in" if fo["ajuste"] == "inteira" else ""}" src="{b}-{w[-1]}.webp"{ss} alt="{e(fo["alt"][L])}" width="800" height="450" loading="lazy" decoding="async"' + (f' style="object-position:{fo["posicao"]}"' if fo['posicao'] != '50% 50%' else '') + '>'
            c.append(f'<div class="fv-im{" fv-cf" if fo else ""}" style="--c:{tm[2]}"><svg aria-hidden="true"><use href="#fv-{tm[0]}"/></svg>{im}<span class="fv-tp">{e(t(tp))}</span>' + (f'<span class="fv-mc">{e(t("marca"))}</span>' if o['marca'] else '') + ('' if fo else f'<span class="fv-tm">{temas}</span>') + '</div>')
            if fo:
                qm, li = cred(fo, i); c.append('<p class="fv-cr">' + (f'<span class="fv-il">{e(t("ilustra"))}</span> ' if fo['tipo'] == 'B' else '') + f'{e(t("imagem"))}{dp} {e(qm)}, <a href="{e(fo["pagina"])}" target="_blank" rel="noopener">{e(li)}<span class="fv-so"> ({e(t("abaNova"))})</span></a></p>')
            c.append('<div class="fv-tx">' + (f'<p class="fv-te">{temas}</p>' if fo else '') + f'<h3>{e(ti)}</h3>' + (f'<p class="fv-og">{e(t("orig"))}{dp} <i{f" lang={chr(34)}{lo}{chr(34)}" if lo else ""}>{e(o["orig"])}</i></p>' if o['orig'] != o['tit'][i] else '') + f'<p class="fv-le">{e(fino(o["fr"][i], L))}</p><dl>')
            nl = [t('semfala') if x in ('sf', 'mudo') else t('naoinf') if x == '?' else P.NOMES[x][i] for x in o['idioma']]
            linhas = [('quem', troca(o['quem'], i)), ('ano', troca(o['ano'], i)), ('dur', ' · '.join(x for x in (eps, troca(o['dur'], i)) if x)), ('lingua', ', '.join(nl)), ('leg', P.LEGENDAS[o['leg'][0]][i].replace('{n}', str(o['leg'][1])) if o['leg'] else ''), ('idade', ia(o['idade']) + ('' if o['of'] else f' ({t("sug")})')), ('onde', o['fonte'])]
            c.append(''.join(f'<div><dt>{e(t(k))}</dt><dd>{e(fino(v, L))}</dd></div>' for k, v in linhas if v) + '</dl>')
            av = [t(k) for k in ('cadastro', 'libras') if o[k]]
            if av: c.append(f'<p class="fv-no">{e(" ".join(av))}</p>')
            c.append('<div class="fv-bt">' + (f'<button type="button" class="fv-aq" data-src="{e(o["player"][0])}" data-cr="{e(o["player"][1])}">{e(t("aqui"))}<span class="fv-so">{dp} {e(ti)}</span></button>' if o['player'] else '') + f'<a class="fv-as" href="{e(o["url"])}" target="_blank" rel="noopener">{e(t("assistir", f=o["fonte"]))}<span class="fv-so">{dp} {e(ti)} ({e(t("abaNova"))})</span></a></div></div></article>')
            h.append(''.join(c))
        h.append('</div></section>')
    h.append(f'<div class="fv-fm"><h2>{e(t("fim_t"))}</h2>' + ''.join(f'<p>{e(fino(x, L))}</p>' for x in T['fim'][i]) + f'<p class="fv-lk"><a href="{pre}/contato/reportar-erro">{e(fino(t("erro"), L))}</a></p><p class="fv-lk"><a href="{pre}/lives">{e(fino(t("lives"), L))}</a></p></div>')
    h.append(f'<section class="fv-ch" id="colecao-historica"><h2>{e(t("filmoteca"))}</h2><p>{e(t("filmoteca_x"))}</p></section></div><div id="was-filmoteca-lugar"></div></div>')
    corpo = '\n'.join(h) + '\n'; og = WK + 'v1/filmes/capas/the-great-white-silence-1280.webp'
    cab = f'<title>{e(t("titulo"))}</title>\n<meta name="description" content="{e(t("desc"))}">\n<meta property="og:title" content="{e(t("titulo"))}">\n<meta property="og:description" content="{e(t("desc"))}">\n<meta property="og:image" content="{og}">\n'
    open(os.path.join(D, f'corpo-{V}-{L}.html'), 'w', encoding='utf8').write(corpo); open(os.path.join(D, f'cabeca-{L}.html'), 'w', encoding='utf8').write(cab)
    b = corpo.encode(); diz(f'{L}: {len(b) // 1024} KB, {len(gzip.compress(b, 9)) / 1024:.1f} KB em gzip; título {len(t("titulo"))}, descrição {len(t("desc"))}')
    if len(t('titulo')) > 60 or len(t('desc')) > 155: erro.append(f'título ou descrição longos em {L}')
    if re.search('[—–]', corpo + cab): erro.append(f'travessão em {L}: ' + re.search('.{30}[—–].{20}', corpo + cab).group(0))
    if '{' in re.sub(r'<script.*?</script>|data-t="[^"]*"', '', corpo, flags=re.S): erro.append('chave sobrando em ' + L)
    if i:
        for w in re.findall(r'<dd>([^<]*\b(?:narração|direção|' + ('zzz' if L == 'es' else 'cerca') + r'|não|cada volume|com [A-Z])[^<]*)</dd>', corpo): erro.append(f'{L}: português em {w}')
cn = collections.Counter
diz(f'{N} títulos na página:', dict(cn(o['tipo'] for o in OBRAS)), '· com áudio em português:', sum('pt' in o['fi'].split() for o in OBRAS), '· tocam aqui:', sum(bool(o['player']) for o in OBRAS), '· filme de marca:', sum(o['marca'] for o in OBRAS))
diz(f'imagens: {len(FOTO)} na página (A {sum(m["tipo"] == "A" for m in FOTO.values())}, B {sum(m["tipo"] == "B" for m in FOTO.values())}); escolhidas à espera do arquivo leve: {len(SEMARQ)}; chegaram e falta olhar: {SEMVER or 0}; sem imagem livre escolhida: {N - len(IMG)}')
diz('por tema:', dict(cn(x for o in OBRAS for x in o['temas']))); diz('por fonte:', dict(cn(o['fonte'] for o in OBRAS).most_common()))
diz(f'catalogo-2: {len(NOVOS)} novos, {sum(x["conferir"] for x in NOVOS)} por conferir, fora da página'); diz(f'PROBLEMAS: {len(erro)}' + ''.join('\n  ' + x for x in erro))
open(os.path.join(D, 'relatorio.txt'), 'w', encoding='utf8').write('\n'.join(rel) + '\n'); sys.exit(1 if erro else 0)
