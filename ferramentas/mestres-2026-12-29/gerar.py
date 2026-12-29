"""Gera a página Mestres nas 4 línguas em v1-novos/mestres/, mais seo.json, FONTES.md, lista-commons.txt e consultas-commons.txt. Só lê o resto do repositório.
Uso: python3 -B gerar.py. Texto das pessoas em partes/p0*.py; o da página em textos.py; fotos em retratos.py. Não editar os arquivos gerados.
Link para página que não está em v1/busca/indice.json não sai: fica à espera e entra sozinho quando o índice for refeito."""
import html, json, os, re, sys, unicodedata
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..'); sys.path[:0] = [D, D + '/partes', R + '/ferramentas/fotos-leves']
import base, impacto as IM, textos as X, retratos as F
from commons import chave
from urllib.parse import urlsplit, quote
for i in range(1, 8): __import__('p0%d' % i)
V = '1.2.1'; LS = ['pt', 'en', 'es', 'fr']; e = lambda s: html.escape(s, quote=True); T = X.T
WK = 'https://was-mapa-dados.albertoandrich.workers.dev/'; SITE = 'https://www.worldadventuresociety.org'; CAM = '/world/masters'
S = D + '/v1-novos/mestres'; os.makedirs(S, exist_ok=True); erros = []; espera = set()
IDX = {i['p']: i['l'] for i in json.load(open(R + '/v1/busca/indice.json', encoding='utf8'))['itens']}
# 1.1.0 (29/12/2026, 9h57, decisão do Alberto): quem já morreu fica em "Grandes mestres da história", por época; os vivos, em "Mestres contemporâneos".
for m in base.LISTA:
    if m['datas'][2] in ('vivo', 'viva'): m['epoca'] = 'hoje'
EP = X.EPOCAS + [('hoje', X.CONTEMP)]; ORD = [k for k, _ in EP]; G = sorted(base.LISTA, key=lambda m: (ORD.index(m['epoca']), m['datas'][1])); N = len(G)
CURTO = {  # rótulo do link quando o título do índice não cabe num botão ou não mostra a ligação com o texto
 '/destinations/st-peters-dome-vatican': ['Cúpula de São Pedro, Vaticano', 'St Peter’s Dome, Vatican', 'Cúpula de San Pedro, Vaticano', 'Coupole de Saint-Pierre, Vatican'],
 '/world/great-explorers-space-and-stratosphere': ['Exploradores do espaço', 'Explorers of space', 'Exploradores del espacio', 'Explorateurs de l’espace'],
 '/destinations/abu-simbel': ['Abu Simbel, a partir de Assuã', 'Abu Simbel, from Aswan', 'Abu Simbel, desde Asuán', 'Abou Simbel, depuis Assouan'],
 '/destinations/colca-canyon': ['Cânion do Colca, a partir de Arequipa', 'Colca Canyon, from Arequipa', 'Cañón del Colca, desde Arequipa', 'Canyon de Colca, depuis Arequipa'],
 '/destinations/great-wall-of-china-beijing': ['Grande Muralha da China, perto de Pequim', 'Great Wall of China, near Beijing', 'Gran Muralla China, cerca de Pekín', 'Grande Muraille de Chine, près de Pékin'],
 '/destinations/skocjan-caves': ['Cavernas de Škocjan, perto de Trieste', 'Škocjan Caves, near Trieste', 'Cuevas de Škocjan, cerca de Trieste', 'Grottes de Škocjan, près de Trieste'],
 '/destinations/laguna-san-ignacio': ['Laguna San Ignacio, na Baixa Califórnia', 'San Ignacio Lagoon, Baja California', 'Laguna San Ignacio, en Baja California', 'Lagune San Ignacio, en Basse-Californie'],
 '/destinations/giants-causeway': ['Calçada dos Gigantes, Irlanda do Norte', 'Giant’s Causeway, Northern Ireland', 'Calzada de los Gigantes, Irlanda del Norte', 'Chaussée des Géants, Irlande du Nord'],
 '/destinations/route-66': ['Rota 66, que passa por Pasadena', 'Route 66, which runs through Pasadena', 'Ruta 66, que pasa por Pasadena', 'Route 66, qui passe par Pasadena'],
 '/destinations/varanasi': ['Varanasi, à beira do Ganges', 'Varanasi, on the Ganges', 'Benarés, a orillas del Ganges', 'Varanasi, au bord du Gange'],
 '/destinations/altai-mountains-belukha': ['Montes Altai, vizinhos de Tuva', 'Altai Mountains, next to Tuva', 'Montes Altái, vecinos de Tuvá', 'Monts Altaï, voisins de Touva'],
 '/destinations/bohemian-switzerland-national-park': ['Suíça Boêmia, ao norte de Praga', 'Bohemian Switzerland, north of Prague', 'Suiza Bohemia, al norte de Praga', 'Suisse bohémienne, au nord de Prague'],
 '/destinations/jotunheimen-national-park': ['Jotunheimen, nas montanhas da Noruega', 'Jotunheimen, in Norway’s mountains', 'Jotunheimen, en las montañas de Noruega', 'Jotunheimen, dans les montagnes de Norvège'],
 '/destinations/tiwanaku': ['Tiwanaku, perto de La Paz', 'Tiwanaku, near La Paz', 'Tiwanaku, cerca de La Paz', 'Tiwanaku, près de La Paz'],
 '/destinations/tijuca-national-park': ['Floresta da Tijuca, Rio de Janeiro', 'Tijuca Forest, Rio de Janeiro', 'Bosque de Tijuca, Río de Janeiro', 'Forêt de la Tijuca, Rio de Janeiro'],
 '/destinations/serra-dos-orgaos-national-park': ['Serra dos Órgãos, perto do Rio', 'Serra dos Órgãos, near Rio', 'Serra dos Órgãos, cerca de Río', 'Serra dos Órgãos, près de Rio'],
 '/destinations/everglades-national-park': ['Everglades, que Rachel Carson visitou', 'Everglades, which Rachel Carson visited', 'Everglades, que Rachel Carson visitó', 'Everglades, que Rachel Carson a visités'],
 '/destinations/fiordland-national-park': ['Fiordland e as montanhas Kepler', 'Fiordland and the Kepler Mountains', 'Fiordland y los montes Kepler', 'Le Fiordland et les monts Kepler'],
 '/destinations/mont-blanc-chamonix': ['Mont Blanc, nos Alpes franceses', 'Mont Blanc, in the French Alps', 'Mont Blanc, en los Alpes franceses', 'Le mont Blanc, dans les Alpes françaises'],
 '/destinations/xian-terracotta-army': ['Exército de Terracota e Xi’an, ao pé do monte Li', 'Terracotta Army and Xi’an, by Mount Li', 'Guerreros de Terracota y Xi’an, junto al monte Li', 'Armée de terre cuite et Xi’an, près du mont Li']}
def titulo(p, i):
    if p in CURTO: return CURTO[p][i]
    t = re.split(r' \| | · ', IDX[p][LS[i]][0])[0]
    if p.startswith('/destinations/') or (p.startswith('/explorers/') and re.search(r' ?:|,', t)):
        t = re.split(r' ?:' if p.startswith('/destinations/') else r' ?:|, ', t, maxsplit=1)[0]
        t = re.sub(r'( em| in| en)? 20\d\d$', '', t); t = re.sub(r' \([^)]*\)', '', t)
    return t.replace("'", '’').strip()
def ano(a, i, bc=True):
    return str(a) if a > 0 else f'{-a}' + (['&nbsp;a.C.', '&nbsp;BC', '&nbsp;a.C.', '&nbsp;av.&nbsp;J.-C.'][i] if bc else '')
def datas(d, i):
    ca, a, cb, b = d; c = lambda x: ('v.&nbsp;' if i == 3 else 'c.&nbsp;') if x else ''
    if cb in ('vivo', 'viva'):
        f = cb == 'viva'; return [f'nascid{"a" if f else "o"} em', 'born', f'nacid{"a" if f else "o"} en', f'né{"e" if f else ""} en'][i] + f' {a}'
    return f'{c(ca)}{ano(a, i, b > 0)}–{c(cb)}{ano(b, i)}'
def iniciais(n):
    p = [x for x in re.split(r'[\s-]+', n) if x[0].isupper() and x.lower() not in ('al',)]; return (p[0][0] + (p[-1][0] if len(p) > 1 else '')).upper()
def retrato(m, i):
    s = m['slug']; cl = 'mt-c' + str([k for k, _ in X.CAMPOS].index(m['campos'][0]) + 1)
    if s in F.PRONTOS:
        f, (cx, cy, l), leg = F.PRONTOS[s]; k = chave(f); a = f'{R}/v1/leves-h/{k}-800.webp'
        if os.path.exists(a):
            from PIL import Image
            w, h = Image.open(a).size
            if cx - l / 2 < -.001 or cx + l / 2 > 1.001 or cy - l / 2 < -.001 or cy + l / 2 > h / w + .001: erros.append('recorte sai da foto: ' + s)
            alt = ['Retrato de ', 'Portrait of ', 'Retrato de ', 'Portrait de '][i] + m['nomes'][i]
            if i == 3: alt = alt.replace(' de E', ' d’E').replace(' de A', ' d’A').replace(' de I', ' d’I')
            return f'<div class="mt-rt"><img src="{WK}v1/leves-h/{k}-800.webp" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy" decoding="async" style="width:{100 / l:.1f}%;left:{-(cx - l / 2) / l * 100:.1f}%;top:{-(cy - l / 2) / l * 100:.1f}%"></div>', leg[i]
        erros.append('sem foto: ' + a)
    elif s not in F.A_PEDIR and s not in F.SEM: erros.append('retrato sem situação: ' + s)
    return f'<div class="mt-rt mt-in {cl}" aria-hidden="true"><span>{iniciais(m["nomes"][i])}</span></div>', None
def dominio(u): return re.sub(r'^www\.', '', urlsplit(u).netloc.lower())
seo = {}; NC = {k: n for k, n in X.CAMPOS}
if len({m['slug'] for m in G}) != N: erros.append('endereço repetido')
for i, L in enumerate(LS):
    pre = '' if i == 0 else '/' + L; url = SITE + pre + CAM; t = lambda k: T[k][i].replace('{n}', str(N)); lng = 'pt-BR' if i == 0 else L
    bot = lambda g, v, n, on=False: f'<button type="button" data-g="{g}" data-v="{v}" aria-pressed="{"true" if on else "false"}">{e(n)}</button>'
    h = [f'<div class="mt"><p class="mt-ab">{e(t("abertura"))}</p>',
         f'<div class="mt-df"><h2>{e(t("dif_t"))}</h2><dl><div><dt>{e(t("mestre"))}</dt><dd>{e(t("dif_m"))}</dd></div><div><dt>{e(t("explorador"))}</dt><dd>{e(t("dif_e"))}</dd></div></dl><p>{e(t("dif_d"))}</p></div>',
         f'<div class="mt-fl" role="search"><div class="mt-bu"><label for="mt-q">{e(t("busca"))}</label><input id="mt-q" type="search" autocomplete="off" enterkeyhint="search"></div>',
         f'<fieldset class="mt-gr"><legend>{e(t("campo"))}</legend>' + bot('campo', '', t('todos'), True) + ''.join(bot('campo', k, n[i]) for k, n in X.CAMPOS) + '</fieldset>',
         f'<fieldset class="mt-gr"><legend>{e(t("epoca"))}</legend>' + bot('epoca', '', t('todas'), True) + ''.join(bot('epoca', k, n[i]) for k, n in EP[:-1] + [('hoje', X.CONTEMP_CURTO)]) + '</fieldset>',
         f'<div class="mt-re"><p class="mt-ct" aria-live="polite" data-um="{e(T["um"][i])}" data-v="{e(T["varios"][i])}" data-z="{e(T["zero"][i])}">{e(t("varios"))}</p><button type="button" class="mt-lp" hidden>{e(t("limpar"))}</button></div></div>']
    ld = []; pos = 0
    for k, n in EP:
        viv = k == 'hoje'; he, hn = ('h2', 'h3') if viv else ('h3', 'h4')
        if k == EP[0][0]: h.append(f'<div class="mt-gp"><h2 id="mt-historia">{e(X.HISTORIA[i])}</h2>')
        if viv: h.append('</div><div class="mt-gp">')
        h.append(f'<section class="mt-ep" data-e="{k}" aria-labelledby="mt-{k}"><{he} id="mt-{k}">{e(n[i])}</{he}><ul class="mt-gd">')
        for m in [m for m in G if m['epoca'] == k]:
            pos += 1; nome = m['nomes'][i]; txt = m['txt'][i]; pic, leg = retrato(m, i); li = []
            for p in m['links']:
                if p not in IDX: espera.add((m['slug'], p)); continue
                li.append(f'<li><a href="{pre}{p}"><span>{e(X.TIPOS[p.split("/")[1]][i])}</span>{e(titulo(p, i))}</a></li>')
            if not li: erros.append('sem link vivo: ' + m['slug'])
            if len(m['fontes']) < 2: erros.append('menos de 2 fontes: ' + m['slug'])
            pal = len(re.findall(r"[\w’'-]+", txt))
            if not 60 <= pal <= 95: erros.append(f'{pal} palavras: {m["slug"]} {L}')
            if re.search('—| – |PENDENTE|  ', txt): erros.append(f'travessão, espaço ou pendência: {m["slug"]} {L}')
            fs = ''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(dominio(u))}</a></li>' for _, u in m['fontes'])
            cr = f'<p class="mt-cr">{e(t("retrato"))} {e(leg)}</p>' if leg else ''
            h.append(f'<li class="mt-c" id="{m["slug"]}" data-c="{" ".join(m["campos"])}"><div class="mt-cb">{pic}<div><{hn}>{e(nome)}</{hn}><p class="mt-dt">{datas(m["datas"], i)}<br>{e(X.PAISES[m["pais"]][i])}</p></div></div><p class="mt-cp">{e(" · ".join(NC[c][i] for c in m["campos"]))}</p><p class="mt-tx">{e(txt)}</p><p class="mt-im"><b>{e(IM.ROT[i])}</b>{e(IM.I[m["slug"]][i])}</p><div class="mt-pe"><p class="mt-sg">{e(t("siga"))}</p><ul class="mt-lk">{"".join(li)}</ul><details><summary>{e(t("fontes"))}</summary><ul>{fs}</ul>{cr}</details></div></li>')
            d = m['datas']; pes = {'@type': 'Person', '@id': f'{url}#{m["slug"]}', 'name': nome, 'description': re.split(r'(?<=[.!?]) ', txt)[0], 'knowsAbout': [NC[c][i] for c in m['campos']]}
            if not d[0] and d[1] >= 1000: pes['birthDate'] = str(d[1])
            if not d[2] and d[3] >= 1000: pes['deathDate'] = str(d[3])
            perfil = [p for p in m['links'] if p.startswith('/explorers/') and p in IDX and p.split('/')[-1] in ('eratosthenes', 'ptolemy', 'al-biruni') and m['slug'] in ('eratostenes', 'ptolomeu', 'al-biruni')]
            if perfil: pes['url'] = SITE + pre + perfil[0]
            ld.append({'@type': 'ListItem', 'position': pos, 'item': pes})
        h.append('</ul></section>' + ('</div>' if viv else ''))
    # O grupo "Mestres da WAS", se o dono quiser nesta página, entra AQUI, depois das épocas e antes do fim, em seção própria e fora do filtro. Ver LEIA.md.
    for p, _ in T['fim']:
        if p not in IDX: erros.append('fim: página fora do índice ' + p)
    h.append(f'<div class="mt-fm"><h2>{e(t("fim_t"))}</h2><ul>' + ''.join(f'<li><a href="{pre}{p}">{e(n[i])}</a></li>' for p, n in T['fim']) + f'</ul><p class="mt-cf">{e(t("conf"))}</p></div></div>')
    dados = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': url, 'url': url, 'name': t('h1'), 'headline': t('titulo').split(' | ')[0], 'description': t('desc'), 'inLanguage': lng, 'datePublished': '2026-12-29', 'dateModified': '2026-12-29', 'isPartOf': {'@type': 'WebSite', 'name': 'World Adventure Society', 'url': SITE}, 'publisher': {'@type': 'Organization', 'name': 'World Adventure Society', 'url': SITE}, 'mainEntity': {'@type': 'ItemList', 'numberOfItems': N, 'itemListElement': ld}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'World Adventure Society', 'item': SITE + (pre or '/')}, {'@type': 'ListItem', 'position': 2, 'name': t('h1'), 'item': url}]}]}
    corpo = f'<section id="was-mestres" lang="{lng}"><script type="application/ld+json">{json.dumps(dados, ensure_ascii=False, separators=(",", ":")).replace("</", "<" + chr(92) + "/")}</script>\n' + '\n'.join(h) + '\n</section>\n'
    open(f'{S}/corpo-{V}-{L}.html', 'w', encoding='utf8').write(corpo)
    if '—' in corpo: erros.append('travessão em ' + L)
    if corpo.count('class="mt-c"') != N: erros.append('cartões em ' + L)
    if len(t('titulo')) > 60 or len(t('desc')) > 155: erros.append(f'título ou descrição longos em {L}: {len(t("titulo"))}, {len(t("desc"))}')
    seo[L] = {'endereco': pre + CAM, 'h1': t('h1'), 'titulo': t('titulo'), 'descricao': t('desc'), 'og_image': WK + 'v1/leves-h/' + chave(F.PRONTOS['galileu'][0]) + '-1600.webp'}
    print(L, len(corpo.encode()) // 1024, 'KB', len(t('titulo')), len(t('desc')))
css = open(D + '/modelo.css', encoding='utf8').read().replace('CLARO', 'html[data-tema="claro"]:not(#e1):not(#e2):not(#e3):not(#e4):not(#e5):not(#e6)')
open(f'{S}/mestres-{V}.css', 'w', encoding='utf8').write(css); open(f'{S}/mestres-{V}.js', 'w', encoding='utf8').write(open(D + '/modelo.js', encoding='utf8').read())
json.dump(seo, open(D + '/seo.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
mul = {'hipatia', 'caroline-herschel', 'wang-zhenyi', 'henrietta-leavitt', 'cecilia-payne', 'margaret-burbidge', 'vera-rubin', 'beatrice-tinsley', 'jocelyn-bell-burnell', 'marie-curie', 'chien-shiung-wu', 'rosalind-franklin', 'lynn-margulis', 'johanna-dobereiner', 'katherine-johnson', 'gladys-west', 'rachel-carson', 'inge-lehmann'}
fo = ['# Fontes da página Mestres', 'Buscas de 29/12/2026. Lidas na resposta da busca, sem abrir a página inteira. Uma linha por fato. Gerado por `gerar.py`; corrigir em `partes/`.', f'{N} pessoas, {len(mul & {m["slug"] for m in G})} mulheres, {sum(len(m["fontes"]) for m in G)} fontes.', '']
for m in G: fo += [f'## {m["nomes"][0]}'] + [f'- {a}: {u}' for a, u in m['fontes']] + ['']
open(D + '/FONTES.md', 'w', encoding='utf8').write('\n'.join(fo))
open(D + '/lista-commons.txt', 'w', encoding='utf8').write('\n'.join(f for f, _ in F.A_PEDIR.values()) + '\n')
open(D + '/consultas-commons.txt', 'w', encoding='utf8').write('\n'.join(['File:' + f for f, _ in F.A_PEDIR.values()] + ['Category:Margaret Burbidge', 'Category:César Lattes', 'Category:Marcelo Gleiser', 'Category:Inge Lehmann']) + '\n')
print('Links à espera de página no índice:', *sorted(p + ' (' + s + ')' for s, p in espera), sep='\n  ')
print('Tudo certo:' if not erros else 'ERROS:', N, 'pessoas', *erros, sep='\n' if erros else ' '); sys.exit(bool(erros))
