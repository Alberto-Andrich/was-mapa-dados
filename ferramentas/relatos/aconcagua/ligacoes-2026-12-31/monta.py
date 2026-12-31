"""Monta as filas e os arquivos das ligações do relato do Aconcágua. Uso, na raiz do repositório: python3 -B ferramentas/relatos/aconcagua/ligacoes-2026-12-31/monta.py
Só escreve nesta pasta. Lê as cópias em backup-webflow/cms-gravar e as filas já gravadas."""
import gzip, hashlib, json, os
D = os.path.dirname(os.path.abspath(__file__)); C = 'backup-webflow/cms-gravar/'; Q = 'ferramentas/cms/fila/'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
PRE = {'pt': '', 'en': '/en', 'es': '/es', 'fr': '/fr'}
AL, CE, AC, GA = '64deae264b5dc28b318046fb', '64deae264b5dc28b31804700', '6b08534b6a462c6b86fb4629', '64deae264b5dc28b318046ce'
TIT = {'pt': 'Pendurado na porta, sobre o Aconcágua', 'en': 'Hanging out of the door, over Aconcagua', 'es': 'Colgado de la puerta, sobre el Aconcagua', 'fr': 'Suspendu à la porte, au-dessus de l’Aconcagua'}
def h(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def copia(f, i): return {x['cmsLocaleId']: x['fieldData'] for x in json.load(gzip.open(C + f, 'rt', encoding='utf-8')) if x['id'] == i}
def fila(f, i): return {x['cmsLocaleId']: x for x in json.load(open(Q + f, encoding='utf-8'))['itens'] if x['id'] == i}
def troca(t, pares):
    for p in pares:
        assert t.count(p['antes']) == 1, (t.count(p['antes']), p['antes'][:80]); t = t.replace(p['antes'], p['depois'])
    return t
def link(l, q): return f'<a href={q}{PRE[l]}/world/hanging-over-aconcagua{q} class={q}dw-link{q}>{TIT[l]}</a>'
def atual(cop, fil, i):  # última cópia + última fila gravada
    a, f = copia(cop, i), fila(fil, i); r = {}
    for l, k in LOC.items():
        assert h(a[k]['corpo']) == f[k]['antes_sha256']['corpo'], l
        r[l] = troca(a[k]['corpo'], f[k]['trocas'])
    return r
corpo = {'al': atual('perfis-indice-aventureiros-1-0122.json.gz', 'perfis-indice-aventureiros-1.json', AL),
         'ac': atual('aconcagua-piloto-guia-0111.json.gz', 'aconcagua-piloto-guia.json', AC),
         'ce': {l: fila('celso-cavallini-2.json', CE)[k]['fieldData']['corpo'] for l, k in LOC.items()}}
FIM_AL = {'pt': 'talvez Alberto seja o único fotógrafo com fotos assim.', 'en': 'Alberto may be the only photographer with photos like these.', 'es': 'quizá Alberto sea el único fotógrafo con fotos así.', 'fr': 'Alberto est donc peut-être le seul photographe à avoir de telles photos.'}
MAIS_AL = {'pt': ' Ele conta esse voo no relato ', 'en': ' He tells the story of that flight in ', 'es': ' Él mismo cuenta ese vuelo en el relato ', 'fr': ' Il raconte ce vol dans le récit '}
FIM_CE = {'pt': 'Foi um voo, não uma escalada.', 'en': 'It was a flight, not a climb.', 'es': 'Fue un vuelo, no una escalada.', 'fr': 'C’était un vol, pas une ascension.'}
MAIS_CE = {'pt': ' Alberto conta como foi no relato ', 'en': ' Alberto tells the story in ', 'es': ' Alberto cuenta cómo fue en el relato ', 'fr': ' Alberto le raconte dans le récit '}
IMG = '6b087089af8603712b0c92ea_5d4f37ac326ec1b41a44bfac_aa_20130325_094843__G0A7225'
CARD = {'pt': ('Relato · Março de 2013', 'Alberto Andrich conta o voo de 25 de março de 2013, de porta aberta, em torno da montanha.', 'Ler o relato ›', 'Crista coberta de neve vista de cima, com outras montanhas ao longe', 'Ver a galeria ›'),
        'en': ('First-hand account · March 2013', 'Alberto Andrich tells the story of the flight around the mountain on 25 March 2013, with the door open.', 'Read the account ›', 'Snow-covered ridge seen from above, with other mountains far away', 'See the gallery ›'),
        'es': ('Relato · Marzo de 2013', 'Alberto Andrich cuenta el vuelo del 25 de marzo de 2013, con la puerta abierta, alrededor de la montaña.', 'Leer el relato ›', 'Cresta cubierta de nieve vista desde arriba, con otras montañas a lo lejos', 'Ver la galería ›'),
        'fr': ('Récit vécu · Mars 2013', 'Alberto Andrich raconte le vol du 25 mars 2013, porte ouverte, autour de la montagne.', 'Lire le récit ›', 'Crête enneigée vue d’en haut, avec d’autres montagnes au loin', 'Voir la galerie ›')}
def cartao(l):
    m, p, v, alt, _ = CARD[l]
    return (f'<a href="{PRE[l]}/world/hanging-over-aconcagua" class="ds-card ds-card-link"><img src="https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/{IMG}-960.webp" data-orig="https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/{IMG}.jpeg" onerror="this.onerror=null;this.src=this.dataset.orig" alt="{alt}" class="ds-card-img" style="height:260px" loading="lazy">'
            f'<div class="ds-card-body"><div class="ds-meta">{m}</div><h3 class="dw-card-h">{TIT[l]}</h3><p class="dw-card-p">{p}</p><div class="ds-more">{v}</div></div></a>')
# a grade de dois cartões já é resolvida pelo CSS do modelo dos guias (.dw-cards com dois filhos: duas colunas; no celular, uma)
def pares(q, l):
    if q == 'al': return [{'antes': FIM_AL[l] + '</p>', 'depois': FIM_AL[l] + MAIS_AL[l] + link(l, "'") + '.</p>'}]
    if q == 'ce': return [{'antes': FIM_CE[l] + '</p>', 'depois': FIM_CE[l] + MAIS_CE[l] + link(l, "'") + '.</p>'}]
    fim = f'<div class="ds-more">{CARD[l][4]}</div></div></a>'
    return [{'antes': fim, 'depois': fim + cartao(l)}]
AVISO = 'PREPARADA em 31/12/2026, nada gravado. gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>; gravar só com PODE GRAVAR. '
def grava(nome, col, quem, aviso):
    ida, volta = [], []
    for q, i, slug in quem:
        for l, k in LOC.items():
            a = corpo[q][l]; assert 'hanging-over' not in a; ps = pares(q, l); d = troca(a, ps)
            inv = [{'antes': p['depois'], 'depois': p['antes']} for p in reversed(ps)]; assert troca(d, inv) == a
            b = {'id': i, 'cmsLocaleId': k, 'slug': slug, 'lingua': l}
            ida.append({**b, 'antes_sha256': {'corpo': h(a)}, 'fieldData': {}, 'trocas': ps})
            volta.append({**b, 'antes_sha256': {'corpo': h(d)}, 'fieldData': {}, 'trocas': inv})
    escreve(nome, col, ida, volta, aviso)
def escreve(nome, col, ida, volta, aviso):
    for n, it, av in ((nome, ida, AVISO + aviso), ('desfaz-' + nome, volta, 'DESFAZ ' + nome + '. Só depois de ela ter sido gravada.')):
        json.dump({'colecao': col, 'aviso': av, 'itens': it}, open(f'{D}/{n}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(n, len(it))
grava('aconcagua-ligacoes-perfis', '64deae254b5dc28b3180428d', [('al', AL, 'al-andrich'), ('ce', CE, 'celso-cavallini')], 'Perfis do Alberto e do Celso: uma frase com link para o relato.')
grava('aconcagua-ligacoes-guia', '6b0837c81c01a8c7356ac72e', [('ac', AC, 'aconcagua')], 'Guia do Aconcágua: cartão do relato ao lado do cartão da galeria.')
GF = {'pt': 'Leia o relato deste voo: ', 'en': 'Read the story of this flight: ', 'es': 'Lea el relato de este vuelo: ', 'fr': 'Lisez le récit de ce vol\u00a0: '}
FIM = '<p>\u200d</p>'; g = copia('aconcagua-piloto-galeria-0212.json.gz', GA); ida, volta = [], []
for l, k in LOC.items():
    a = g[k]['descricao-rte']; assert a.endswith(FIM) and a.count(FIM) == 1
    d = a[:-len(FIM)] + f'<p id="">&nbsp;</p><p id="">{GF[l]}<a href="{PRE[l]}/world/hanging-over-aconcagua">{TIT[l]}</a>.</p>' + FIM
    b = {'id': GA, 'cmsLocaleId': k, 'slug': 'monte-aconcagua-aereo', 'lingua': l}
    ida.append({**b, 'antes_sha256': {'descricao-rte': h(a)}, 'fieldData': {'descricao-rte': d}}); volta.append({**b, 'antes_sha256': {'descricao-rte': h(d)}, 'fieldData': {'descricao-rte': a}})
escreve('aconcagua-ligacoes-galeria', '64deae254b5dc28b318043cd', ida, volta, 'Galeria: uma linha com link no fim do texto (descricao-rte). O campo descricao-html não muda.')
# relato do Silvio: arquivos novos, para copiar para v1/series/relatos/
S = 'v1/series/relatos/'
for l in LOC:
    t = open(f'{S}buried-in-antarctic-ice-1.0.3-{l}.html', encoding='utf-8').read(); f = '</li></ul></div></section><script'; assert t.count(f) == 1
    n = t.replace(f, f'</li><li><a class="dw-link" href="{PRE[l]}/world/hanging-over-aconcagua">{TIT[l]}</a></li></ul></div></section><script')
    open(f'{D}/silvio/buried-in-antarctic-ice-1.0.4-{l}.html', 'w', encoding='utf-8').write(n)
j = open(S + 'relatos-1.0.4.js', encoding='utf-8').read(); v = "(m[2]==='hanging-over-aconcagua'?'-1.0.4-':'-1.0.3-')"; assert j.count(v) == 1
j = '/* Relatos 1.0.5 (31/12/2026): os dois relatos no texto 1.0.4; o do Silvio Martins ganhou, no Veja também, o link para o do Aconcágua. */\n' + j.split('\n', 1)[1].replace(v, "'-1.0.4-'")
open(D + '/silvio/relatos-1.0.5.js', 'w', encoding='utf-8').write(j); print('silvio ok')
