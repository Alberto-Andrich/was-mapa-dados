#!/usr/bin/env python3
"""Gera os 3 CSS e a página de prévia. Uso, na raiz do repo: python3 -B ferramentas/decisoes-2026-12-26/icones/gerar.py
Mudar um guia de ícone: mover o nome de lista aqui e rodar de novo."""
import html, json, os, re
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(A, '../../..')
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/'
EXPL, DEST = ('6b0837c0a87db1ef502abea0', 'explorers'), ('6b0837c91c01a8c7356ac753', 'destinations')  # data-wf-page dos modelos
MURALHA = '''alhambra-granada bay-of-kotor brimstone-hill-fortress cartagena-de-indias citadelle-laferriere colonia-del-sacramento dubrovnik fez-medina great-wall-of-china-beijing
great-zimbabwe hadrians-wall istanbul kuelap-chachapoyas marrakech-high-atlas old-havana transylvania xian-terracotta-army zona-colonial-santo-domingo'''.split()
TEMPLO = '''abu-simbel acropolis-of-athens angkor ayutthaya-and-sukhothai colosseum-ancient-rome delphi-and-olympia ephesus kathmandu-valley kyoto-nara lhasa-potala-palace luang-prabang
luxor-valley-of-the-kings palmyra petra pompeii varanasi'''.split()
PIRAMIDE = 'chichen-itza-and-yucatan-cenotes copan monte-alban-oaxaca palenque pyramids-of-giza saqqara teotihuacan tikal'.split()  # só sugestão, fora do CSS
DUVIDA = '''asmara borobudur-merapi choquequirao cusco-sacred-valley gobekli-tepe hegra-alula inle-lake jesuit-missions-of-the-guarani knossos-minoan-crete lalibela macau machu-picchu meteora nan-madol
ouro-preto-estrada-real paraty-gold-trail potosi-cerro-rico samarkand-bukhara-khiva sao-luis-maranhao skellig-michael tiwanaku venice'''.split()
nomes = {x['p'].split('/')[-1]: x['l']['pt'][2].split(' — ')[0] for x in json.load(open(R + '/v1/busca/indice.json'))['itens'] if x['p'].startswith('/destinations/')}
todos = MURALHA + TEMPLO + PIRAMIDE + DUVIDA; assert len(todos) == len(set(todos)) and all(s in nomes for s in todos), [s for s in todos if s not in nomes]

# classes do bloco do título que desenham o quadrado (dossies/ICONES-CABECALHO-2026-12-24.md). O ícone de hoje só some dentro delas: se o modelo usar outra, nada muda e o quadrado não fica vazio.
BLOCO = ':is(.pg-avex-head-div,.pg-historico-header-div,.cpg-historico-title-div,.pg-expedicoes-head,.head-default.pgs-sobre)'
def regra(modelo, slugs, arq):
    pag, pasta = modelo; q = ',\n '.join(f'[data-wf-item-slug="{s}"],:has(link[rel="canonical"][href$="/{pasta}/{s}"])' for s in slugs); h = f'html[data-wf-page="{pag}"]:is({q})'
    return f'{h} {BLOCO} .ds-head-icon{{display:none}}\n{h} {BLOCO}::before{{background:#b90000 url("{W}{arq}") 50% 50%/62.5% 62.5% no-repeat}}\n'
CAB = '''/* WAS ícones por página %s (26/12/2026). %s
   Troca o ícone do quadrado vermelho só nas páginas da lista, pelo nome no endereço, igual nas 4 línguas. No celular (até 767 px) o quadrado é uma barra sem ícone.
   Gerado por ferramentas/decisoes-2026-12-26/icones/gerar.py. Desfazer: tirar o <link> do head do site. */
@media (min-width:768px){
'''
g = regra(EXPL, ['niede-guidon'], 'explorar-ciencia-1.svg')
open(A + '/icones-itens-1.0.0.css', 'w').write(CAB % ('1.0.0', 'Niède Guidon com o ícone de exploração e ciência (sim do Alberto, 26/12).') + g + '}\n')
open(A + '/icones-itens-1.1.0.css', 'w').write(CAB % ('1.1.0', '= 1.0.0 + muralha e templo em %d guias. SÓ DEPOIS de o Alberto aprovar os desenhos.' % len(MURALHA + TEMPLO)) + g + regra(DEST, MURALHA, 'cidade-muralha-1.svg') + regra(DEST, TEMPLO, 'templo-1.svg') + '}\n')

# 1.2.0 (26/12, sim do Alberto à muralha e ao templo; templo de telhado oriental para a Ásia). Os 7 abaixo saem do templo grego; os outros 9 ficam com ele.
ORIENTAL = 'angkor ayutthaya-and-sukhothai kathmandu-valley kyoto-nara lhasa-potala-palace luang-prabang varanasi'.split()
GREGO = [s for s in TEMPLO if s not in ORIENTAL]; assert set(ORIENTAL) <= set(TEMPLO) and len(GREGO) == 9
open(A + '/icones-itens-1.2.0.css', 'w').write(CAB % ('1.2.0', 'Niède Guidon com o ícone de ciência; muralha em %d guias, templo em %d e templo oriental em %d (aprovado pelo Alberto, 26/12).' % (len(MURALHA), len(GREGO), len(ORIENTAL))) + g + regra(DEST, MURALHA, 'cidade-muralha-1.svg') + regra(DEST, GREGO, 'templo-1.svg') + regra(DEST, ORIENTAL, 'templo-oriental-1.svg') + '}\n')

svg = lambda f: open(f).read().strip().replace('width="64" height="64" ', 'aria-hidden="true" ')
novo = lambda n: svg(f'{A}/{n}.svg'); velho = lambda n: svg(f'{R}/v1/icones-cabecalho/{n}.svg')
M, T = novo('cidade-muralha-1'), novo('templo-1'); e = html.escape
cab = lambda s, t, k, p='': f'<div class="cab {p}"><span class="q">{s}</span><div><b>{t}</b><i>{k}</i></div></div>'
lista = lambda s, tit, xs, n='': f'<section class="l"><h3>{("<span class=q>" + s + "</span>") if s else ""}{tit} ({len(xs)})</h3>{n}<ul>' + ''.join(f'<li>{e(nomes[x])}</li>' for x in sorted(xs, key=lambda x: nomes[x])) + '</ul></section>'
def tema(c, t): return f'''<div class="{c}"><div class="w"><h2>Tema {t}</h2>
<p>Computador (96 px)</p><div class="g">{cab(M, "Dubrovnik", "Muralha, novo")}{cab(T, "Éfeso", "Templo, novo")}{cab(velho("explorar-ciencia-1"), "Niède Guidon", "Ciência, já existe")}</div>
<p>Tablet (66 px)</p><div class="g">{cab(M, "Dubrovnik", "Muralha", "p")}{cab(T, "Éfeso", "Templo", "p")}{cab(velho("explorar-ciencia-1"), "Niède Guidon", "Ciência", "p")}</div>
<p>Ao lado dos que já existem</p><div class="f">{"".join("<span class=q>" + s + "</span>" for s in [M, T] + [velho(x) for x in ("piramide-1", "expedicoes-1", "explorar-montanhas-1", "explorar-cavernas-1", "expedicoes-historicas-1", "tribunal-1")])}</div></div></div>'''
open(A + '/previa.html', 'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Prévia: ícones de muralha e templo</title><style>
*{{box-sizing:border-box}}body{{margin:0;font:16px/1.5 system-ui,sans-serif;background:#fff;color:#1d1d1d}}.w{{max-width:1080px;margin:auto;padding:28px 20px}}.claro{{background:#f5f1ea;color:#1d1d1d}}.escuro{{background:#141414;color:#f2f2f2}}
h1,h2,h3{{line-height:1.25;margin:0 0 10px}}p{{margin:16px 0 8px}}.g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}}.cab{{display:flex;align-items:center;gap:16px}}.cab b{{display:block;font-size:22px;line-height:1.2}}.cab i{{font-style:normal;opacity:.85}}
.q{{flex:none;display:inline-flex;align-items:center;justify-content:center;width:96px;height:96px;background:#b90000}}.q svg{{width:62.5%;height:62.5%}}.p .q,.f .q{{width:66px;height:66px}}.f{{display:flex;flex-wrap:wrap;gap:10px}}.l h3{{display:flex;align-items:center;gap:12px;margin-top:28px}}.l .q{{width:44px;height:44px}}.l ul{{columns:3 220px;margin:0;padding-left:20px}}</style></head><body>
<div class="w"><h1>Dois ícones novos: muralha e templo</h1><p>Para aprovar: os dois desenhos e as duas listas. Nada está no ar. No celular o quadrado vermelho é uma barra fina, sem ícone.</p></div>
{tema("claro", "claro")}{tema("escuro", "escuro")}
<div class="w">{lista(M, "Muralha: cidades muradas, fortalezas e centros históricos", MURALHA)}{lista(T, "Templo: cidades antigas, santuários e templos", TEMPLO)}
{lista(velho("piramide-1"), "Sugestão: a pirâmide, que já existe", PIRAMIDE, "<p>Combina mais com estes do que o templo. Só entra se você quiser.</p>")}
{lista("", "Sem ícone certo: continuam como estão", DUVIDA, "<p>Nem a muralha nem o templo dizem bem o que é o lugar, ou há dúvida. Diga se quer algum numa das listas.</p>")}</div></body></html>
''')
print('muralha', len(MURALHA), 'templo', len(TEMPLO), 'pirâmide (sugestão)', len(PIRAMIDE), 'dúvida', len(DUVIDA))
