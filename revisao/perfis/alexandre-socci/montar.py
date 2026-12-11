import json, re, sys
sys.path.insert(0, '/home/claude/socci')
from textos import T

T['es']['was_p'] = T['es']['was_p'].replace('<em>El salto</em>', '<em>El Salto</em>')
for lg in ('en', 'es'):
    for k, v in list(T[lg].items()):
        if isinstance(v, str): T[lg][k] = v.replace('Kīlauea', 'Kilauea')
        elif isinstance(v, list):
            T[lg][k] = [tuple(x.replace('Kīlauea', 'Kilauea') for x in it) if isinstance(it, tuple) else it.replace('Kīlauea', 'Kilauea') for it in v]

def bloco(c, sid):
    """início e fim (exclusivo) do <div class='dw-...' id='sid'> de nível superior"""
    m = re.search(r"<div class='(dw-section|dw-alt)' id='%s'>" % re.escape(sid), c)
    if not m: raise SystemExit('sem bloco ' + sid)
    i = m.start(); d = 0; p = i
    for t in re.finditer(r'<div\b|</div>', c[i:]):
        d += 1 if t.group() != '</div>' else -1
        if d == 0: return i, i + t.end()
    raise SystemExit('bloco aberto ' + sid)

def troca_p(sec, novos, filtro=None):
    """troca os <p class='dw-p'> (todos, ou os que passam no filtro) pela lista nova, na ordem"""
    ps = list(re.finditer(r"<p class='dw-p'>.*?</p>", sec, flags=re.S))
    if filtro: ps = [p for p in ps if filtro(p.group())]
    if len(ps) < len(novos): raise SystemExit('poucos parágrafos')
    out = sec; desl = 0
    for k, p in enumerate(ps):
        novo = ("<p class='dw-p'>" + novos[k] + "</p>") if k < len(novos) else ''
        out = out[:p.start() + desl] + novo + out[p.end() + desl:]
        desl += len(novo) - (p.end() - p.start())
    return out

def facts(lst):
    return "<div class='dw-facts'>" + ''.join("<div class='dw-fact-l'>%s</div><div class='dw-fact-v'>%s</div>" % (a, b) for a, b in lst) + "</div>"

def montar(c, X, lg):
    # início: lead, caixa de dados, navegação
    a, b = bloco(c, 'inicio'); s = c[a:b]
    s = re.sub(r"<p class='dw-lead'>.*?</p>", lambda m: "<p class='dw-lead'>" + X['lead'] + "</p>", s, count=1, flags=re.S)
    s = re.sub(r"<div class='dw-facts'>.*?</div></div>(?=</div><div class='dw-nav'>)", lambda m: facts(X['facts']), s, count=1, flags=re.S)
    if "<div class='dw-facts'>" + "<div class='dw-fact-l'>" + X['facts'][0][0] not in s: raise SystemExit('facts não trocados ' + lg)
    s = re.sub(r"<div class='dw-nav'>.*?</div>", lambda m: "<div class='dw-nav'>" + ''.join("<a href='#%s' class='dw-nav-a'>%s</a>" % n for n in X['nav']) + "</div>", s, count=1, flags=re.S)
    c = c[:a] + s + c[b:]
    # quem é
    a, b = bloco(c, 'quem-e'); s = c[a:b]
    s = re.sub(r"<h2 class='dw-h2'>.*?</h2>", "<h2 class='dw-h2'>" + X['quem_h2'] + "</h2>", s, count=1)
    s = troca_p(s, X['quem_ps'])
    # esportes (nova), logo depois de quem é
    esp = "<div class='dw-section' id='esportes'><div class='dw-wrap'><h2 class='dw-h2'>" + X['esp_h2'] + "</h2>" + ''.join("<p class='dw-p'>" + p + "</p>" for p in X['esp_ps']) + "</div></div>"
    c = c[:a] + s + esp + c[b:]
    # ártico: parágrafo da Rota Polar
    a, b = bloco(c, 'artico'); s = c[a:b]
    s = troca_p(s, [X['rota_p']], filtro=lambda t: 'Tuktoyaktuk' in t)
    c = c[:a] + s + c[b:]
    # oceanos
    a, b = bloco(c, 'lava-e-mar'); s = c[a:b]
    s = re.sub(r"<h2 class='dw-h2'>.*?</h2>", "<h2 class='dw-h2'>" + X['mar_h2'] + "</h2>", s, count=1)
    ps = list(re.finditer(r"<p class='dw-p'>.*?</p>", s, flags=re.S))
    if len(ps) != 2: raise SystemExit('oceanos ' + lg)
    s = s[:ps[0].start()] + ''.join("<p class='dw-p'>" + p + "</p>" for p in X['mar_ps']) + s[ps[1].end():]
    c = c[:a] + s + c[b:]
    # cavernas
    a, b = bloco(c, 'cavernas'); s = c[a:b]
    ps = list(re.finditer(r"<p class='dw-p'>.*?</p>", s, flags=re.S))
    if len(ps) != 3: raise SystemExit('cavernas ' + lg)
    novo = [X['mimoso_p'], X['brejoes_p']]
    for k in (1, 0):
        p = ps[k]; s = s[:p.start()] + "<p class='dw-p'>" + novo[k] + "</p>" + s[p.end():]
    ps = list(re.finditer(r"<p class='dw-p'>.*?</p>", s, flags=re.S))
    s = s[:ps[2].end()] + "<p class='dw-p'>" + X['beforeus_p'] + "</p>" + s[ps[2].end():]
    s = s.replace("<div class='dw-btns'>", "<div class='dw-btns'><a href='https://www.youtube.com/watch?v=Re3FPnPLvZ8' class='dw-btn' target=_blank rel=noopener>" + X['trailer'] + "</a>", 1)
    # cinema (nova), logo depois de cavernas
    cine = "<div class='dw-section' id='cinema'><div class='dw-wrap'><h2 class='dw-h2'>" + X['cine_h2'] + "</h2><p class='dw-p'>" + X['cine_p'] + "</p>" + facts(X['cine']).replace("class='dw-facts'", "class='dw-facts' style='max-width:none'") + "</div></div>"
    c = c[:a] + s + cine + c[b:]
    # na WAS
    a, b = bloco(c, 'na-was'); s = c[a:b]
    ps = list(re.finditer(r"<p class='dw-p'>.*?</p>", s, flags=re.S))
    s = s[:ps[0].start()] + "<p class='dw-p'>" + X['was_p'] + "</p>" + s[ps[0].end():]
    s = re.sub(r"(href='[^']*brejoes-connection' class='ds-card ds-card-link'>.*?<p class='dw-card-p'>).*?(</p>)", lambda m: m.group(1) + X['card_brejoes'] + m.group(2), s, count=1, flags=re.S)
    c = c[:a] + s + c[b:]
    # linha do tempo
    a, b = bloco(c, 'linha-do-tempo'); s = c[a:b]
    i = s.index("<div class='dw-tl'>"); d = 0
    for t in re.finditer(r'<div\b|</div>', s[i:]):
        d += 1 if t.group() != '</div>' else -1
        if d == 0: j = i + t.end(); break
    tl = "<div class='dw-tl'>" + ''.join("<div class='dw-tl-item'><div class='dw-tl-dot'></div><div class='dw-tl-y'>%s</div><div class='dw-tl-t'>%s</div></div>" % it for it in X['tl']) + "</div>"
    s = s[:i] + tl + s[j:]
    c = c[:a] + s + c[b:]
    # créditos: acrescenta o dossiê às fontes
    a, b = bloco(c, 'creditos'); s = c[a:b]
    ps = list(re.finditer(r"<p class='dw-small'>.*?</p>", s, flags=re.S))
    p = ps[-1]; t = p.group()
    t2 = re.sub(r"\.</p>$", "; " + X['fonte_extra'] + ".</p>", t) if lg != 'fr' else re.sub(r"\.</p>$", ", " + X['fonte_extra'] + ".</p>", t)
    if t2 == t: raise SystemExit('fontes ' + lg)
    s = s[:p.start()] + t2 + s[p.end():]
    c = c[:a] + s + c[b:]
    # alterna fundo dos blocos na ordem nova
    ordem = re.findall(r"<div class='(dw-section|dw-alt)' id='([^']+)'>", c)
    for k, (cl, sid) in enumerate(ordem):
        novo_cl = 'dw-section' if k % 2 == 0 else 'dw-alt'
        c = c.replace("<div class='%s' id='%s'>" % (cl, sid), "<div class='%s' id='%s'>" % (novo_cl, sid), 1)
    # JSON-LD
    m = re.search(r"<script type='application/ld\+json'>(.*?)</script>", c, flags=re.S)
    j = json.loads(m.group(1)); j['description'] = X['seo_d']; j['mainEntity']['jobTitle'] = X['job']
    ka = j['mainEntity'].get('knowsAbout', [])
    for k in ['Cave photography', 'Adventure racing', 'Documentary film']:
        if k not in ka: ka.append(k)
    j['mainEntity']['knowsAbout'] = ka
    c = c[:m.start(1)] + json.dumps(j, ensure_ascii=False) + c[m.end(1):]
    return c

if __name__ == '__main__':
    L = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
    items = json.load(open('/home/claude/socci/itens-antes.json'))
    saida = []
    for it in items:
        lg = L[it['cmsLocaleId']]; X = T[lg]
        c = montar(it['fieldData']['corpo'], X, lg)
        open('/home/claude/socci/corpo-novo-%s.html' % lg, 'w').write(c)
        saida.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'fieldData': {'corpo': c, 'resumo': X['resumo'], 'titulo-seo': X['seo_t'], 'descricao-seo': X['seo_d']}})
        print(lg, len(it['fieldData']['corpo']), '->', len(c), re.findall(r"<div class='(dw-section|dw-alt)' id='([^']+)'>", c))
    json.dump(saida, open('/home/claude/socci/atualizacao.json', 'w'), ensure_ascii=False)
