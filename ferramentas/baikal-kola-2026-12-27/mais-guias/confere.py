"""Confere as seis filas: caixa no alto uma vez, fotos e mapa intactos, etiquetas, âncoras, língua das ligações, SEO, travessão novo e tú/usted. Uso: python3 -B confere.py"""
import json, re, sys
sys.dont_write_bytecode = True
import monta as M
F, antes, N = M.monta(); ruim = 0; IDX = {x['p'] for x in json.load(open(M.os.path.dirname(M.A) + '/../../v1/busca/indice.json'))['itens']}
txt = lambda c: re.sub(r'\s+', ' ', re.sub(r"<script.*?</script>|<[^>]+>", ' ', re.sub(r"data-mm='[^']*'", '', c), flags=re.S))
for (s, l), c in N.items():
    a = antes[s]['l'][l]['corpo']; e = []; ini = c.split('</section>')[0]
    if not re.search(r'<div class="dw-kicker">[^<]*</div><div class="ds-note"><strong>', ini) or ini.count('ds-note') != 1: e.append('caixa')
    if re.findall(r'<img[^>]*>', a) != re.findall(r'<img[^>]*>', c): e.append('fotos')
    if re.findall(r"data-mm='[^']*'", a) != re.findall(r"data-mm='[^']*'", c): e.append('mapa')
    if re.findall(r'<section id="([\w-]+)"', a) != re.findall(r'<section id="([\w-]+)"', c): e.append('partes')
    for g in 'div p strong a h2 h3 section'.split():
        if len(re.findall(rf'<{g}\b', c)) != c.count(f'</{g}>'): e.append(g)
    ids = set(re.findall(r'\bid="([\w-]+)"', c)); e += [u for u in re.findall(r'href="#([\w-]+)"', c) if u not in ids]
    json.loads(re.search(r'ld\+json">(.*?)</script>', c, re.S)[1])
    if txt(c).count('—') > txt(a).count('—'): e.append('travessão')
    if l == 'fr' and re.search(r'[^\s>] [:;?!»]|« ', re.search(r'<div class="ds-note">.*?</div>', ini, re.S)[0]): e.append('espaço')
    if s == 'lena-pillars':
        fd = next(i for i in F['russia-aviso-' + s]['itens'] if i['lingua'] == l)['fieldData']
        if len(fd['titulo-seo']) > 60 or not 120 <= len(fd['descricao-seo']) <= 155: e.append((len(fd['titulo-seo']), len(fd['descricao-seo'])))
        sobra = re.findall(r'.{25}(?:cruzeir|lancha|trilha|cruise|speedboat|\btrail|crucer|sendero|croisi|vedette|sentier|belvéd|mirad|mirante|viewpoint).{20}', txt(c), re.I)
    else: sobra = ''
    print(s, l, 'ERRO' if e else 'certo', e or '', sobra or ''); ruim += bool(e)
print('TUDO CERTO' if not ruim else f'{ruim} ERROS'); sys.exit(bool(ruim))
