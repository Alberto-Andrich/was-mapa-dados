"""Levantamento (só leitura): dos 59 avisos fora da Segurança e dos 28 guias "não vá" de ferramentas/releitura-guias/faltas.txt, quais continuam pendentes.
Usa os textos mais novos do repo (corpos.py). Escreve avisos-dados.json, de onde sai a tabela AVISOS-PENDENTES.md. Uso: python3 -B avisos_hoje.py"""
import collections, html, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.abspath(A + '../..') + '/'
sys.dont_write_bytecode = True; sys.path.insert(0, R + 'ferramentas/releitura-guias'); os.chdir(R)
import io; so, sys.stdout = sys.stdout, io.StringIO()
import corpos; src = open('ferramentas/releitura-guias/auditoria.py').read(); ns = {'re': re, 'html': html}
exec(src[src.index('def txt(h)'):src.index('# siglas em')], ns); sys.stdout = so
secs, RX = ns['secs'], ns['R']; C = corpos.carrega()
# o que cada linha da lista pede, em códigos da auditoria (AL altitude, AV avalanche e fendas, FR frio, ...). Feito à mão a partir de faltas.txt.
COD = {'rwenzori-mountains': 'AL FR AV', 'mount-rinjani': 'QU GA', 'qadisha-valley': 'QU', 'antigua-guatemala-and-lake-atitlan': 'ER', 'mount-sinai-saint-catherine': 'AL CA', 'wadi-rum-protected-area': 'QU', 'barranca-del-cobre': 'CA', 'karakul-lake-tajikistan': 'FR',
 'aoraki-mount-cook': 'QU', 'arches-canyonlands-moab': 'QU', 'forbidden-island-saipan': 'QU CA', 'taroko-gorge': 'RA', 'hekla': 'QU RA', 'khao-sok-national-park': 'EN', 'klondike-chilkoot-trail': 'AV', 'la-soufriere-guadeloupe': 'FR', 'merzouga-erg-chebbi': 'EN VE', 'grand-teton-national-park': 'QU AV',
 'gunung-mulu-national-park': 'QU', 'jasper-national-park': 'FR', 'kakadu-national-park': 'EN', 'los-glaciares-national-park': 'AV', 'triglav-national-park': 'AV', 'jotunheimen-national-park': 'QU FR', 'ordesa-y-monte-perdido-national-park': 'AV GE', 'toubkal-national-park': 'QU GE', 'yosemite-national-park': 'RA',
 'pico-da-neblina-national-park': 'FR', 'saba': 'MA', 'salar-de-uyuni': 'FR', 'skellig-michael': 'MA', 'mount-teide': 'GA', 'tongariro-alpine-crossing': 'AV', 'arenal-monteverde': 'ER', 'juan-fernandez-islands': 'MA', 'bounty-bay-pitcairn': 'MA', 'caminito-del-rey': 'CA', 'kong-lor-cave': 'EN', 'cradle-mountain-tasmania': 'QU',
 'grace-bay': 'MA ME', 'kuelap-chachapoyas': 'EN RA', 'la-coupee-sark': 'MA', 'lake-district-national-park': 'QU', 'belem-lisbon-and-sagres': 'MA', 'mesa-verde-national-park': 'AL CA', 'chimgan-mountains': 'FR QU', 'monument-valley': 'EN', 'paro-taktsang-tigers-nest': 'AL', 'new-caledonia': 'ME', 'arikok': 'MA QU',
 'retezat-national-park': 'AV QU', 'swiss-national-park': 'QU', 'chapada-dos-guimaraes-national-park': 'QU', 'serra-da-canastra-national-park': 'EN', 'serra-do-cipo-national-park': 'EN', 'jericoacoara-national-park': 'VE', 'pico-basile': 'FR', 'mlilwane-wildlife-sanctuary': 'ML', 'mount-vesuvius': 'GA',
 'mount-elbrus': 'AL AV FR', 'mount-nyiragongo': 'MI ML', 'virunga-national-park': 'DO ML ER GA', 'erta-ale': 'MI', 'burkina-faso': 'ML', 'chad': 'ML CA', 'citadelle-laferriere': 'ML DO', 'yemen': 'ML', 'inle-lake': 'ML', 'libya': 'CA', 'mali': 'ML CA', 'mount-paektu': 'FR', 'altai-mountains-belukha': 'AV FR', 'niger': 'ML',
 'band-e-amir-national-park': 'MI FR', 'carpathian-national-nature-park': 'MI', 'putorana-plateau': 'AN FR', 'central-african-republic': 'ML', 'socotra': 'MA', 'somalia': 'MI ML', 'sudan': 'ML', 'south-sudan': 'ML', 'cameroon': 'ML', 'lalibela': 'MI', 'simien-mountains': 'MI QU', 'nigeria': 'ML', 'western-sahara': 'CA', 'kola-superdeep-borehole': 'IS'}
out = []
for l in open('ferramentas/releitura-guias/faltas.txt'):
    p = l.strip().split('|')
    if len(p) != 3 or p[1] not in ('LUGAR', 'NAOIR'): continue
    s = p[0]; ss = secs(C[s]['html']); cod = COD.pop(s).split(); seg = [t for t, _ in ss if re.search('(?i)seguran|antes de ir|aviso', t)]
    d = {'slug': s, 'tipo': p[1], 'falta': p[2], 'fonte': C[s]['fonte'][-1], 'secoes': [t for t, _ in ss][1:], 'seg': seg, 'risco': {}}
    for c in cod:
        ach = [(t, [x.strip() for x in re.split(r'(?<=[.!?])\s|\n', b) if RX[c].search(x)][:3]) for t, b in ss]
        d['risco'][c] = {t: v for t, v in ach if v and not re.search('(?i)fontes|crédit', t)}
    out.append(d)
assert not COD, COD
json.dump(out, open(A + 'avisos-dados.json', 'w'), ensure_ascii=False, indent=1); c = collections.Counter(x['tipo'] for x in out); print(c, sum(not x['seg'] for x in out), 'sem seção Segurança')
