"""Monta v1/acompanhe/acompanhe-VER.{js,css} e PASSOS.md a partir de ../html-acompanhe-*.html e ../seo.json.
  python3 -B monta.py 1.0.0     Versão que já está no ar: nunca regravar, usar número novo."""
import base64, hashlib, html, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); V = sys.argv[1]
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
LG = ('pt', 'en', 'es', 'fr'); LOC = {'en': '6b084c5316d65d07bf2c66d0', 'es': '6b084c5316d65d07bf2c66d1', 'fr': '6b0db0cbbd280a2da6c9d11a'}
SITE, MODELO, PASTA = '5c8fb586e1e6032286bcf1ef', '6b2c5f149e124f13db34d015', '64deae254b5dc28b318042de'
H1, LEAD, SMALL = '029b97b6-9ae0-93fe-d849-21645a9b14f9', 'f69bc8ee-e7c3-6134-c730-db563fa65c7b', 'f69bc8ee-e7c3-6134-c730-db563fa65c8a'
WRAP, EMBED = 'f69bc8ee-e7c3-6134-c730-db563fa65c8b', '8b36b7fb-3f8d-f71e-9257-6b5d158df820'
le = lambda p: open(p, encoding='utf-8').read()
def grava(p, t): os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(t)
fr = lambda l, t: re.sub(r' ([?!:;»])', '\u00a0\\1', t) if l == 'fr' else t
seo = json.loads(le(A + '/../seo.json'))['acompanhe']
F = {l: le(f'{A}/../html-acompanhe-{l}.html') for l in LG}

# ---- textos nativos (ordem = ordem na página) e dados do script
TX, DADOS = {}, {}
for l, t in F.items():
    q = lambda p: re.search(p, t, re.S).group(1)
    corpo = q(r'<div class="wet-t">(.*?)</div></div></section>')
    h2 = re.findall(r'<h2[^>]*>(.*?)</h2>', corpo); p = re.findall(r'<p class="dw-p">(.*?)</p>', corpo); li = re.findall(r'<li>(.*?)</li>', corpo)
    assert (len(h2), len(p), len(li)) == (3, 4, 3), l
    rot, url = q(r'id="wet-rss"[^>]*aria-label="([^"]+)"'), q(r'id="wet-rss"[^>]*value="([^"]+)"')
    TX[l] = [fr(l, html.unescape(x)) for x in [h2[0], p[0], rot + (' : ' if l == 'fr' else ': ') + url, h2[1], *li, p[1], h2[2], p[2], p[3]]]
    esq = q(r'<div class="wet-w">(<h2 class="wet-h".*?</ul>)<div class="wet-t">')
    cx = q(r'(<div class="wet-c">.*?</div>)'); at = lambda n: html.unescape(re.search(n + '="([^"]+)"', cx).group(1))
    cx2 = re.sub(r' (?:data-ok-t|data-erro-t|id)="[^"]*"', '', cx) + '<div class="wet-a" role="status"></div>'
    N = lambda x: x.replace('wet-', 'wna-')
    DADOS[l] = {'esquema': fr(l, '<div class="wna-w">' + N(esq) + '</div>'), 'caixa': N(cx2), 'ok': at('data-ok-t'), 'erro': at('data-erro-t')}

# ---- css: só as regras do esquema 2 e da caixa, com outro prefixo
css = re.sub(r'/\*.*?\*/', '', re.search(r'<style>(.*?)</style>', F['pt'], re.S).group(1))
def regras(s):
    o, i = [], 0
    while i < len(s):
        a = s.find('{', i)
        if a < 0: break
        n, j = 1, a + 1
        while n: n += {'{': 1, '}': -1}.get(s[j], 0); j += 1
        o.append((s[i:a].strip(), s[a + 1:j - 1])); i = j
    return o
FORA = re.compile(r'\.wet-(?:p|v|t|n)\b|mark')
def filtra(s):
    o = ''
    for sel, c in regras(s):
        if sel.startswith('@'):
            d = filtra(c); o += f'{sel}{{{d}}}\n' if d else ''
        elif not FORA.search(sel): o += f'{sel}{{{c}}}'
    return o
c = filtra(css).replace('.wet-', '.wna-').replace('.wet', ':is(.wna,.wna-x)')
CAB = f'''/* acompanhe {V} (30/12/2026): estilo da página /about/follow-the-was (só ela carrega este arquivo). Fonte: ferramentas/etica-e-acompanhe-2026-12-30/criar/. Nunca editar no ar: fazer versão nova. */
/* ícone do quadrado vermelho: esconde o herdado da cópia e põe o próprio (mesmo jeito de icones-cabecalho-trocas). No celular o quadrado é uma barra sem ícone. */
.pg-avex-head-div .ds-head-icon{{display:none}}
@media (min-width:768px){{html[data-wf-page] .pg-avex-head-div::before{{background:#b90000 url("{W}icones-cabecalho/acompanhe-1.svg") 50% 50%/62.5% 62.5% no-repeat}}}}
/* texto da página: classes dw-* do site, sem mudar; só os três passos e as âncoras */
#inicio [id]{{scroll-margin-top:110px}}
#was-acompanhe-texto .dw-h2:not(:first-child){{margin-top:50px}}
#was-rss-endereco .dw-p{{overflow-wrap:anywhere}}
#was-passos{{counter-reset:p}}#was-passos .dw-p{{counter-increment:p;position:relative;box-sizing:border-box;min-height:34px;padding-left:48px}}
#was-passos .dw-p::before{{content:counter(p);position:absolute;left:0;top:-2px;width:34px;height:34px;display:grid;place-items:center;background:#b90000;color:#fff;font:700 17px/1 Montserrat,system-ui,sans-serif}}
/* esquema e caixa de copiar */
'''
FIM = '\n.wna.wna{padding:0 0 60px!important;background:none!important}.wna-x.wna-x{max-width:820px;margin:0 auto 10px;padding:0!important;background:none!important}.wna-x .wna-c{margin:0 0 8px}.wna-x .wna-c input:focus-visible{outline-offset:1px}@media (max-width:640px){.wna.wna{padding-bottom:44px!important}}@media print{.wna-x button{display:none!important}}\n'
CSS = CAB + c + FIM
JS = le(A + '/acompanhe.src.js').replace('acompanhe 1.0.0', f'acompanhe {V}').replace('acompanhe-1.0.0', f'acompanhe-{V}').replace('/*DADOS*/0', json.dumps(DADOS, ensure_ascii=False, separators=(',', ':')))
SVG = '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="15" cy="49" r="3.500" fill="#fff"/><path d="M11 28a25 25 0 0 1 25 25M11 11a42 42 0 0 1 42 42"/></svg>\n'
grava(f'{R}/v1/acompanhe/acompanhe-{V}.css', CSS); grava(f'{R}/v1/acompanhe/acompanhe-{V}.js', JS); grava(f'{R}/v1/icones-cabecalho/acompanhe-1.svg', SVG)
sri = lambda t: 'sha384-' + base64.b64encode(hashlib.sha384(t.encode()).digest()).decode()
HEAD = f'<!-- 30/12: estilo e ícone da página (acompanhe {V}). Desfazer: apagar este comentário e a linha seguinte. -->\n<link rel="stylesheet" href="{W}acompanhe/acompanhe-{V}.css" integrity="{sri(CSS)}" crossorigin="anonymous">'
FOOT = f'<!-- 30/12: esquema dos 4 caminhos e botão de copiar (acompanhe {V}). Desfazer: apagar este comentário e a linha seguinte. -->\n<script src="{W}acompanhe/acompanhe-{V}.js" integrity="{sri(JS)}" crossorigin="anonymous" defer></script>'

# ---- elementos nativos
def el(t, estilo, texto=None, id=None, filhos=None, nivel=None, papel=None):
    e = {'type': t}
    if estilo: e['set_style'] = {'style_names': [estilo]}
    if texto: e['set_text'] = {'text': texto}
    if nivel: e['set_heading_level'] = {'heading_level': nivel}
    at = [{'name': n, 'value': v} for n, v in (('id', id), ('role', papel)) if v]
    if at: e['set_attributes'] = {'attributes': at}
    if filhos: e['children'] = filhos
    return e
P = TX['pt']; h = lambda t, i: el('Heading', 'dw-h2', t, i, nivel=2); p = lambda t, r=None: el('Paragraph', 'dw-p', t, papel=r); b = lambda i, f, r=None: el('DivBlock', None, id=i, filhos=f, papel=r)
ARV = b('was-acompanhe-texto', [h(P[0], 'rss'), p(P[1]), b('was-rss-endereco', [p(P[2])]), h(P[3], 'passos'), b('was-passos', [p(x, 'listitem') for x in P[4:7]], 'list'), p(P[7]), h(P[8], 'para-quem'), p(P[9]), p(P[10])])
json.dump({'textos': TX, 'h1': {l: seo[l]['h1'] for l in LG}, 'locales': LOC, 'h1_id': H1}, open(A + '/textos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

N = 'ID_DA_PAGINA_NOVA'; ref = lambda e: {'component': N, 'element': e}
so = lambda l: {'title': seo[l]['titulo'], 'description': seo[l]['descricao']}
og = {'titleCopied': True, 'descriptionCopied': True}
J = lambda x: '```json\n' + json.dumps(x, ensure_ascii=False, indent=1) + '\n```'
C = {
 'criar': [{'label': 'criar', 'create_page': {'site_id': SITE, 'title': seo['pt']['h1'], 'slug': seo['slug'], 'parentFolderId': PASTA, 'draft': True, 'duplicateOf': MODELO, 'seo': so('pt'), 'openGraph': og}}],
 'conf': [{'label': 'meta', 'get_page_metadata': {'page_id': N}}],
 'seo': [{'label': 'seo-linguas', 'bulk_update_pages': {'site_id': SITE, 'pages': [{'id': N, 'localeId': LOC[l], 'title': seo[l]['h1'], 'seo': so(l), 'openGraph': og} for l in LG[1:]]}}],
 'arv': [{'label': 'arvore', 'get_all_elements': {'depth': -1}}],
 'troca': [{'label': 'h1-pt', 'set_text': {'id': ref(H1), 'text': seo['pt']['h1']}}] + [{'label': 'tira-' + n, 'remove_element': {'id': ref(e)}} for n, e in (('abertura', LEAD), ('nota', SMALL), ('plano', EMBED))],
 'corpo': [{'build_label': 'texto-rss', 'parent_element_id': ref(WRAP), 'creation_position': 'append', 'return_element_info': True, 'element_schema': ARV}],
 'le': [{'label': 'pt', 'get_page_content': {'page_id': N}}],
 'cod': [{'label': 'head', 'set_page_freeform_code': {'page_id': N, 'location': 'head', 'content': HEAD}}, {'label': 'footer', 'set_page_freeform_code': {'page_id': N, 'location': 'footer', 'content': FOOT}}],
 'conf4': [{'label': l, 'get_page_content': {'page_id': N, **({'localeId': LOC[l]} if l != 'pt' else {})}} for l in LG],
 'confcod': [{'label': 'cod', 'get_page_freeform_code': {'page_id': N}}],
 'sai': [{'label': 'tirar-do-rascunho', 'update_page_settings': {'page_id': N, 'draft': False}}],
 'pub': [{'label': 'so-espelho', 'publish_site': {'site_id': SITE, 'customDomains': [], 'publishToWebflowSubdomain': True}}],
 'volta': [{'label': 'rascunho', 'update_page_settings': {'page_id': N, 'draft': True}}]}
K = {k: J(v) for k, v in C.items()}
grava(A + '/PASSOS.md', le(A + '/passos.modelo.md').format(V=V, MODELO=MODELO, PASTA=PASTA, SITE=SITE, sricss=sri(CSS), srijs=sri(JS), kbjs=len(JS.encode()), kbcss=len(CSS.encode()), **K))
print(len(JS.encode()), len(CSS.encode())); sys.exit(os.system(f'node --check {R}/v1/acompanhe/acompanhe-{V}.js'))
