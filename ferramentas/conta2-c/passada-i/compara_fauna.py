"""Conta 2 I, 29/12/2026. Gera de novo, só na memória, os três guias de fauna e compara com o texto que está no CMS
(fila destinos-fauna-2026-12-29-1.json + trocas gravadas depois, na ordem de FILAS). Não escreve nada.
Uso, na raiz: python3 -B ferramentas/conta2-c/passada-i/compara_fauna.py [fila extra ...]"""
import json, os, re, sys, difflib
sys.dont_write_bytecode = True
R = os.getcwd(); P = R + '/ferramentas/destinos/fauna-2026-12-29'; sys.path.insert(0, P)
import gerar as g
FILAS = ['conta2h-29.json'] + sys.argv[1:]
J = lambda p: json.load(open(p, encoding='utf8'))
ids = J(P + '/ids.json'); build, DD = g.dados(); IC = g.icones(); inv = {v: k for k, v in g.LOC.items()}
cms = {(i['id'], i['cmsLocaleId']): dict(i['fieldData']) for i in J(g.F + '/destinos-fauna-2026-12-29-1.json')['itens']}
for f in FILAS:
    for i in J(g.F + '/' + f)['itens']:
        c = cms.get((i['id'], i['cmsLocaleId']))
        if c is None: continue
        c.update(i['fieldData'])
        for t in i.get('trocas', []):
            assert c['corpo'].count(t['antes']) == 1, (f, t['antes'][:60]); c['corpo'] = c['corpo'].replace(t['antes'], t['depois'])
# Depois do gerador, a Conta 1 rodou aplicar_capa_e_icones.py (foto do Alberto e ícones). O mesmo passo, aqui só na memória:
CT = {}; exec(open(P + '/aplicar_capa_e_icones.py', encoding='utf8').read().split("p=R+'ferramentas")[0], CT)
def capa(i, l, f):
    ini = '<div data-rt-embed-type="true">'; c = f['corpo']; assert c.startswith(ini)
    c = ini + '<style>.pg-avex-section img.ds-head-icon{content:url("%sicones-cabecalho/%s.svg")}</style>' % (CT['W'], CT['IC'][i]) + c[len(ini):]
    if CT['V'] in c:
        m = re.search(r'<figure class="ds-hero"><img [^>]*alt="([^"]*)"[^>]*><figcaption class="dw-cap">.*?</figcaption></figure>', c); b = m[0]
        n = b.replace(m[1], CT['ALT'][l]).replace('object-position:15% 70%', 'object-position:42% 32%')
        n = re.sub(r'(<figcaption class="dw-cap">).*?(</figcaption>)', lambda x: x[1] + CT['CAP'][l] + x[2], n)
        c = c.replace(b, n).replace(CT['V'], CT['N']); f['foto-de-compartilhamento-worker'] = CT['W'] + 'leves-h/' + CT['N'] + '-1600.webp'
    f['corpo'] = c
ruim = 0
for m, D in DD.items():
    for it in g.itens_de(build, D, IC):
        l = inv[it['cmsLocaleId']]; a = cms[ids[D['slug']], it['cmsLocaleId']]; capa(ids[D['slug']], l, it['fieldData'])
        for k, v in it['fieldData'].items():
            if k in ('publicado-em', 'atualizado-em') or a.get(k) == v: continue
            ruim += 1; print('DIFERENTE', D['slug'], l, k)
            if isinstance(v, str):
                sp = lambda s: re.findall(r'[^.<>]+[.<>]*', s)
                for x in list(difflib.unified_diff(sp(a[k]), sp(v), 'CMS', 'gerador', lineterm='', n=0))[2:]: print('   ', x[:330])
print('IGUAL nos 12 textos' if not ruim else f'{ruim} campos diferentes'); sys.exit(1 if ruim else 0)
