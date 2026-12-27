"""As Aparências Enganam (escoltado-no-iemen): volta ao site (27/12/2026). Só lê o repositório; escreve nesta pasta e a fila do CMS. Não toca em worker/, v1/ nem no CMS.
Uso, na raiz:
  python3 -B ferramentas/arthur-iemen-2026-12-27/monta.py                       # crédito "acervo" na história do Iêmen
  ... monta.py --acervo trilhos | ambas                                         # se a francesa apertou o botão em "Nos Trilhos da Vida"
  ... monta.py --backup backup-webflow/cms-gravar/<cópia do teste>.json.gz      # só mostra o que o CMS tem hoje e o que não bate; não escreve nada"""
import base64, copy, difflib, gzip, hashlib, html, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..'); LG = ('pt', 'en', 'es', 'fr'); S = 'escoltado-no-iemen'; TR = 'nos-trilhos-da-vida'; N = '\u00a0'
FILA = 'arthur-iemen-2026-12-27'; COL = '64deae254b5dc28b318043ce'; SUB = 'leading-de-destaque-do-texto'
QUEM = sys.argv[sys.argv.index('--acervo') + 1] if '--acervo' in sys.argv else 'iemen'; ACERVO = {'iemen': [S], 'trilhos': [TR], 'ambas': [S, TR]}[QUEM]
TROCA = {
 'pt': ('haviam assassinado cinco turistas espanhóis dias antes da minha chegada', 'haviam assassinado oito turistas espanhóis meses antes da minha chegada'),
 'en': ('Five Spanish tourists had been murdered days before my arrival', 'Eight Spanish tourists had been murdered months before my arrival'),
 'es': ('habían asesinado a cinco turistas españoles días antes de mi llegada', 'habían asesinado a ocho turistas españoles meses antes de mi llegada'),
 'fr': ('on avait assassiné cinq touristes espagnols quelques jours avant mon arrivée', 'on avait assassiné huit touristes espagnols quelques mois avant mon arrivée')}
BR = 'https://www.gov.br/mre/pt-br/assuntos/portal-consular/alertas%20e%20noticias/alertas/alerta-consular-oriente-medio'
UK = 'https://www.gov.uk/foreign-travel-advice/yemen'; US = 'https://travel.state.gov/en/international-travel/travel-advisories/yemen.html'
def a(u, t): return f'<a href="{u}">{t}</a>'
NOTA = {
 'pt': f'<strong>Nota da WAS:</strong> este relato é de março de 2008. O atentado contra os turistas espanhóis foi em Marib, em 2 de julho de 2007; em 18 de janeiro de 2008, outro ataque matou duas turistas belgas em Hadramaut. Nos dois também morreram iemenitas. Hoje há conflito armado no Iêmen, e os governos do {a(BR, "Brasil")}, do {a(UK, "Reino Unido")} e dos {a(US, "Estados Unidos")} recomendam não viajar ao país (consulta em dezembro de 2026).',
 'en': f'<strong>WAS note:</strong> this account dates from March 2008. The attack on the Spanish tourists took place in Marib on July 2, 2007; on January 18, 2008, another attack killed two Belgian tourists in Hadramaut. Yemenis also died in both. Today there is armed conflict in Yemen, and the governments of {a(BR, "Brazil")}, the {a(UK, "United Kingdom")} and the {a(US, "United States")} advise against traveling to the country (checked in December 2026).',
 'es': f'<strong>Nota de la WAS:</strong> este relato es de marzo de 2008. El atentado contra los turistas españoles fue en Marib, el 2 de julio de 2007; el 18 de enero de 2008, otro ataque mató a dos turistas belgas en Hadramaut. En ambos murieron también yemeníes. Hoy hay conflicto armado en Yemen, y los gobiernos de {a(BR, "Brasil")}, el {a(UK, "Reino Unido")} y {a(US, "Estados Unidos")} recomiendan no viajar al país (consulta en diciembre de 2026).',
 'fr': f'<strong>Note de la WAS{N}:</strong> ce récit date de mars 2008. L’attentat contre les touristes espagnols a eu lieu à Marib, le 2 juillet 2007{N}; le 18 janvier 2008, une autre attaque a tué deux touristes belges dans l’Hadramaout. Des Yéménites sont également morts dans les deux. Aujourd’hui, le Yémen est en conflit armé, et les gouvernements du {a(BR, "Brésil")}, du {a(UK, "Royaume-Uni")} et des {a(US, "États-Unis")} recommandent de ne pas s’y rendre (consultation en décembre 2026).'}
RESUMO = {
 'pt': 'Em março de 2008, soldados escoltaram Arthur Simões por uns 200 km no Iêmen. Bastou apontar a câmera para virem os sorrisos. Hoje há conflito armado no país, e os governos desaconselham a viagem.',
 'en': 'In March 2008, soldiers escorted Arthur Simões for about 200 km in Yemen. He only had to point the camera to get smiles. Today there is armed conflict there, and governments advise against travel.',
 'es': 'En marzo de 2008, unos soldados escoltaron a Arthur Simões unos 200 km en Yemen. Bastó con apuntar la cámara para que sonrieran. Hoy hay conflicto armado en el país y los gobiernos desaconsejan viajar.',
 'fr': f'En mars 2008, des soldats ont escorté Arthur Simões sur environ 200 km au Yémen. Il a suffi de pointer l’appareil pour les faire sourire. Aujourd’hui, le pays est en conflit armé et les gouvernements déconseillent le voyage.'}
# "acervo" na língua da página; no cartão e na ficha entra depois de "Foto: "
CR = {'pt': 'acervo Arthur Simões / WAS', 'en': 'Arthur Simões archive / WAS', 'es': 'archivo Arthur Simões / WAS', 'fr': 'archives Arthur Simões / WAS'}
FOTO = {'pt': 'Foto: ', 'en': 'Photo: ', 'es': 'Foto: ', 'fr': f'Photo{N}: '}; DIR = {'pt': 'Todos os direitos reservados.', 'en': 'All rights reserved.', 'es': 'Todos los derechos reservados.', 'fr': 'Tous droits réservés.'}
def sha(v): return hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def uma(t, x, y): assert t.count(x) == 1, (x[:80], t.count(x)); return t.replace(x, y)
def plano(x): return html.unescape(re.sub(r'<[^>]+>', '', x.replace('</p><p>', ' ')))
def le(p): return open(f'{R}/{p}', encoding='utf-8').read()
def grava(p, t):
    open(f'{A}/{p}', 'w', encoding='utf-8').write(t)
    if p.endswith('.js'): print(p, 'sha384-' + base64.b64encode(hashlib.sha384(t.encode()).digest()).decode())
def itens_de(p, s): return {x['lingua']: x for x in json.loads(le(p))['itens'] if x['slug'] == s}

base, alt = itens_de('ferramentas/uma-foto/historias-2026-12-25-b.json', S), {l: x['fieldData'] for l, x in itens_de('ferramentas/uma-foto/historias-2026-12-25-alt.json', S).items()}
desc = json.loads(le('ferramentas/seo-2026-12-26/descricoes/descricoes.json'))['/historias/' + S]
# valores antigos (em português nas 4 línguas), provados pelo SHA-256 da exportação de 25/12; "historia" só tem o SHA
pag = gzip.open(R + '/backup-webflow/oficial-antigo-2026-12-22/mundo-was_uma-foto-uma-historia.gz', 'rt', encoding='utf-8').read()
velho = html.unescape(re.search(r'href="/historias/escoltado-no-iemen"[\s\S]*?txtdiv-parag">([\s\S]*?)</div>', pag)[1])
P = base['pt']['fieldData']; ANT = {'name': P['name'], 'local-da-foto': 'Iêmen', 'copyright': P['copyright'], 'pessoa-s-que-aparece-m-na-foto': 'Soldados islâmicos do Iêmen', 'historia-html': velho, 'keywords': P['keywords'], SUB: None}
fila = []
for l in LG:
    x = copy.deepcopy(base[l]); f = x['fieldData']; somas = {**x['antes_sha256'], SUB: sha(None)}
    for c, v in ANT.items(): assert sha(v) == somas[c], c
    f['historia'] = uma(f['historia'], *TROCA[l]) + f'<p>{NOTA[l]}</p>'; f['historia-html'] = plano(f['historia']); f[SUB] = desc[l]
    if S in ACERVO: f['copyright'] = FOTO[l] + CR[l] + '. ' + DIR[l]
    assert f['historia'].count('<p>') == 7 and set(f) == set(somas) and not re.search('[—–]', json.dumps(f, ensure_ascii=False)) and 120 <= len(desc[l]) <= 155 and len(RESUMO[l]) <= 225, (l, len(RESUMO[l]))
    fila.append({'id': x['id'], 'cmsLocaleId': x['cmsLocaleId'], 'slug': S, 'lingua': l, 'antes_esperado': dict(ANT), 'antes_sha256': somas, 'fieldData': f})
if TR in ACERVO:
    for l, x in itens_de('ferramentas/cms/fila/historias-liberadas-2026-12-25.json', TR).items():
        v = x['fieldData']['copyright']; fila.append({'id': x['id'], 'cmsLocaleId': x['cmsLocaleId'], 'slug': TR, 'lingua': l, 'antes_esperado': {'copyright': v}, 'antes_sha256': {'copyright': sha(v)}, 'fieldData': {'copyright': FOTO[l] + CR[l] + '. ' + DIR[l]}})

if '--backup' in sys.argv:
    bk = {(x['id'], x['cmsLocaleId']): x for x in json.load(gzip.open(sys.argv[sys.argv.index('--backup') + 1], 'rt', encoding='utf-8'))}
    for it in fila:
        b = bk.get((it['id'], it['cmsLocaleId'])); g = (b or {}).get('fieldData')
        if g is None: print(it['slug'], it['lingua'], 'NÃO LIDO'); continue
        print(it['slug'], it['lingua'], '| rascunho:', b.get('isDraft'), '| ano-da-foto:', g.get('ano-da-foto'), '| autor:', g.get('autor-da-historia'), '| subtítulo:', g.get('subtitulo'), '| observações:', g.get('observacoes'))
        for c, h in it['antes_sha256'].items():
            if sha(g.get(c)) != h: print('   NÃO BATE:', c, '| hoje:', repr(g.get(c))[:300])
    sys.exit()

aviso = 'SÓ COM O ACEITE DO ALBERTO. gravar.py em modo teste; ferramentas/uma-foto/confere_trava.py <esta fila> <cópia do teste>; gravar só com PODE GRAVAR. O gravar.py tira do rascunho nas 4 línguas. O valor antigo de ' + SUB + ' (vazio) é suposto: a trava recusa se não for. Guia: ferramentas/arthur-iemen-2026-12-27/LEIA.md'
open(f'{R}/ferramentas/cms/fila/{FILA}.json', 'w', encoding='utf-8').write(json.dumps({'colecao': COL, 'aviso': aviso, 'itens': fila}, ensure_ascii=False, indent=1))

# ---------- cartão, lista e página da história ----------
def dict_cr(o, s):
    if s in ACERVO:
        for l in LG: o[l]['c'] = CR[l]
o = {'s': S, 'pronta': True, 'c': 'Arthur Simões / WAS', 'f': alt['pt']['thumb-principal']['url'], 'g': alt['pt']['foto-para-tela-cheia']['url']}
for l in LG: o[l] = {'t': base[l]['fieldData']['name'], 'r': RESUMO[l], 'a': alt[l]['thumb-principal']['alt'], 'h': ('' if l == 'pt' else '/' + l) + '/historias/' + S}
js = le('v1/uma-foto/entrada-1.1.7.js'); ini = js.index('ITENS = [') + len('ITENS = '); fim = js.index('\n  ];', ini) + 4
lista = json.loads(js[ini:fim]); assert len(lista) == 11 and S not in [x['s'] for x in lista]
lista.insert([x['s'] for x in lista].index('sol-sob-a-agua'), o)  # entre Alberto Andrich e Alexandre Socci: o mesmo autor não fica em cartões seguidos
for x in lista: dict_cr(x, x['s'])
assert len(lista) == 12 and all(p['c'] != q['c'] for p, q in zip(lista, lista[1:]))
js = js[:ini] + '[\n' + ',\n'.join('    ' + json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in lista) + '\n  ]' + js[fim:]
js = uma(js, "T.c + x.c", "T.c + (d.c || x.c)")
grava('entrada-1.1.8.js', '/* uma-foto/entrada 1.1.8 (27/12/2026) = 1.1.7 + As Aparências Enganam (12 histórias) e crédito "acervo Arthur Simões" quando outra pessoa apertou o botão. Gerador e guia: ferramentas/arthur-iemen-2026-12-27/. Desfazer: 1.1.7. */\n' + js)
e = json.loads(le('v1/uma-foto/entrada-1.0.3.json')); e['itens'].insert([x['s'] for x in e['itens']].index('sol-sob-a-agua'), o); e['v'] = '1.0.4'; assert len(e['itens']) == 12
for x in e['itens']: dict_cr(x, x['s'])
grava('entrada-1.0.4.json', json.dumps(e, ensure_ascii=False, separators=(',', ':')))
h = uma(le('v1/uma-foto/historia-1.0.6.js'), "W + 'uma-foto/entrada-1.0.3.json'", "W + 'uma-foto/entrada-1.0.4.json'")
h = uma(h, 'v1.0.6, 26/12/2026.\n', 'v1.0.7, 27/12/2026.\n   1.0.7 = lê a lista de 12 histórias (entrada-1.0.4.json) e, onde outra pessoa apertou o botão, a ficha diz "Foto: acervo", não "Fotógrafo". Desfazer: 1.0.6.\n')
h = uma(h, "  function anda() {\n    var sec = document.querySelector('.cpg-umafoto-section'); if (!sec) return;\n", '''  /* histórias em que a foto é do acervo do autor, mas outra pessoa apertou o botão */
  var ACERVO = @A@, CR = @C@[L];
  function acervo(sec) {
    if (ACERVO.indexOf((location.pathname.match(/historias\\/([a-z0-9-]+)/) || [])[1]) < 0) return;
    var f = [].slice.call(sec.querySelectorAll('.cpg-umafoto-ficha-pergunta,.cpg-umafoto-ficha-resposta'));
    for (var i = 0; i < f.length - 1; i++) {
      if (f[i].textContent.trim() !== 'Fotógrafo' || !f[i + 1].classList.contains('cpg-umafoto-ficha-resposta')) continue;
      var r = f[i + 1].querySelector('a') || f[i + 1]; f[i].textContent = ['Foto', 'Photo', 'Foto', 'Photo'][L]; r.textContent = CR; return;
    }
  }
  function anda() {
    var sec = document.querySelector('.cpg-umafoto-section'); if (!sec) return;
    acervo(sec);
'''.replace('@A@', json.dumps(ACERVO)).replace('@C@', json.dumps([CR[l] for l in LG], ensure_ascii=False)))
grava('historia-1.0.7.js', h)

# ---------- porteiro e busca: só o diff ----------
def diff(p, *t): v = le(p); n = uma(v, *t); return ''.join(difflib.unified_diff(v.splitlines(1), n.splitlines(1), 'a/' + p, 'b/' + p, n=0))
grava('porteiro.diff', diff('worker/porteiro.js', "RETIDAS = 'um-amigo-na-fronteira|escoltado-no-iemen'", "RETIDAS = 'um-amigo-na-fronteira'"))
grava('busca.diff', diff('ferramentas/busca/gerar_indice.py', 'historias/(um-amigo-na-fronteira|escoltado-no-iemen)|', 'historias/um-amigo-na-fronteira|'))

# ---------- textos para ler ----------
def md(t): return re.sub(r'<a href="([^"]+)">([^<]+)</a>', r'[\2](\1)', re.sub(r'</?strong>', '**', t.replace('</p><p>', '\n\n').replace('<p>', '').replace('</p>', '')))
t = '# As Aparências Enganam: antes e depois, 4 línguas (27/12/2026)\n\nGerado por `monta.py`. "Antes" é o texto revisado em 25/12, que não chegou a ser gravado; o CMS ainda tem o texto antigo, em português nas 4 línguas.\n\n| | Antes | Depois |\n|---|---|---|\n'
t += ''.join(f'| {l} | {TROCA[l][0]} | **{TROCA[l][1]}** |\n' for l in LG) + '\n| | Crédito antes | Crédito depois |\n|---|---|---|\n' + ''.join(f"| {l} | {base[l]['fieldData']['copyright']} | {fila[i]['fieldData']['copyright']} |\n" for i, l in enumerate(LG))
t += '\n## Nota no fim (nova)\n' + ''.join(f'- **{l}:** {md(NOTA[l])}\n' for l in LG) + '\n## Cartão da série\n' + ''.join(f'- **{l}:** {RESUMO[l]}\n' for l in LG) + '\n## Descrição para o Google (já revista em 26/12)\n' + ''.join(f'- **{l}** ({len(desc[l])}): {desc[l]}\n' for l in LG)
for i, l in enumerate(LG): t += f"\n---\n## Texto inteiro, {l}: {fila[i]['fieldData']['name']}\n\n" + md(fila[i]['fieldData']['historia']) + '\n'
grava('TEXTOS.md', t); print('fila', len(fila), 'itens; acervo em', ACERVO)
