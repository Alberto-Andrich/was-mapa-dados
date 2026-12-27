"""Gera eventos.json: nascimento e morte de Weyprecht, mais o link dele no fato da descoberta (n487, 30/8/1873). Mesmo formato do lote W78.
Uso, na raiz: python3 -B ferramentas/exploradores/weyprecht-2026-12-27/eventos.py"""
import json, os, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B)
import weyprecht, comum
LG = ('pt', 'en', 'es', 'fr'); lim = lambda s: re.sub(r'\[\[([^|\]]+)\|[^\]]+\]\]', r'\1', s)
def par(P, *ps):
    sec = {s['id']: s['ps'] for s in P['secoes']}; sec['legado'] = P['legado']
    return [[lim(sec[i][l][k]) for i, k in ps] for l in LG]
def lk(u, *n): return dict(u=u, n=list(n) if len(n) == 4 else list(n) * 4)
K = lk('/explorers/karl-weyprecht', 'Karl Weyprecht'); JP = lk('/explorers/julius-payer', 'Julius Payer')
FJ = lk('/destinations/franz-josef-land', 'Terra de Francisco José', 'Franz Josef Land', 'Tierra de Francisco José', 'Terre François-Joseph')
def ev(id_, d, k, th, imp, x, h, P, ps, l, foto, lugar, lon, lat, lug, seo_t, seo_d):
    f, _, _, alt = comum.FOT[foto]; a = 'Julius Payer' if foto == 'nie' else ''; c = 'Public domain'
    lx = [x[i] + '\n\n' + '\n\n'.join(t) for i, t in enumerate(par(P, *ps))]
    return dict(id=id_, d=d, k=k, th=th, imp=imp, x=x, h=h, lx=lx, l=l, img=f, a=a, c=c, alt=[alt[y] for y in LG], lug=[lon, lat, 'c'] if lug else None, lugar=dict(n=lugar, lon=lon, lat=lat), seo_t=seo_t, seo_d=seo_d)
E = [
 ev('lt-w41', '1838-09-08', 'nasc', 'polos', 1,
    ['Nasce Karl Weyprecht, em Darmstadt, na atual Alemanha (há fontes que dizem König). O oficial da marinha austríaca comandou o Tegetthoff e teve a ideia do primeiro Ano Polar Internacional.', 'Karl Weyprecht is born in Darmstadt, in present-day Germany (some sources say König). The Austrian naval officer commanded the Tegetthoff and had the idea for the first International Polar Year.', 'Nace Karl Weyprecht, en Darmstadt, en la actual Alemania (hay fuentes que dicen König). El oficial de la marina austriaca comandó el Tegetthoff e ideó el primer Año Polar Internacional.', 'Naissance de Karl Weyprecht, à Darmstadt, dans l’actuelle Allemagne (certaines sources disent König). L’officier de la marine autrichienne commanda le Tegetthoff et imagina la première Année polaire internationale.'],
    ['Nasce Karl Weyprecht', 'Karl Weyprecht is born', 'Nace Karl Weyprecht', 'Naissance de Karl Weyprecht'], weyprecht.P, [('mar', 0), ('mar', 1)], [K, JP], 'retrato', ['Darmstadt, Alemanha', 'Darmstadt, Germany', 'Darmstadt, Alemania', 'Darmstadt, Allemagne'], 8.65, 49.87, True,
    ['8 de setembro de 1838: nasce Karl Weyprecht | WAS', '8 September 1838: Karl Weyprecht is born | WAS', '8 de septiembre de 1838: nace Karl Weyprecht | WAS', '8 septembre 1838 : naissance de Karl Weyprecht | WAS'],
    ['Nasce o marinheiro que trocaria a corrida ao polo pela ciência feita em conjunto.', 'Birth of the sailor who would give up the race to the pole for shared science.', 'Nace el marino que cambiaría la carrera al polo por la ciencia compartida.', 'Naissance du marin qui préférerait la science partagée à la course au pôle.']),
 ev('lt-w42', '1881-03-29', 'morte', 'polos', 1,
    ['Morre Karl Weyprecht, aos 42 anos, em Michelstadt, na Alemanha, no ano anterior ao início do Ano Polar Internacional que ele propôs.', 'Karl Weyprecht dies aged 42 in Michelstadt, Germany, the year before the start of the International Polar Year he had proposed.', 'Muere Karl Weyprecht, a los 42 años, en Michelstadt, Alemania, el año anterior al inicio del Año Polar Internacional que él propuso.', 'Mort de Karl Weyprecht, à 42 ans, à Michelstadt, en Allemagne, l’année précédant le début de l’Année polaire internationale qu’il avait proposée.'],
    ['Morre Karl Weyprecht', 'Karl Weyprecht dies', 'Muere Karl Weyprecht', 'Mort de Karl Weyprecht'], weyprecht.P, [('polar', 0), ('polar', 1), ('polar', 2)], [K, JP], 'retrato', ['Michelstadt, Alemanha', 'Michelstadt, Germany', 'Michelstadt, Alemania', 'Michelstadt, Allemagne'], 9.0, 49.68, True,
    ['29 de março de 1881: morre Karl Weyprecht | WAS', '29 March 1881: Karl Weyprecht dies | WAS', '29 de marzo de 1881: muere Karl Weyprecht | WAS', '29 mars 1881 : mort de Karl Weyprecht | WAS'],
    ['O homem que imaginou o Ano Polar Internacional morre de tuberculose, sem ver a ideia virar realidade.', 'The man who imagined the International Polar Year dies of tuberculosis without seeing it happen.', 'El hombre que imaginó el Año Polar Internacional muere de tuberculosis sin verlo hecho realidad.', 'L’homme qui imagina l’Année polaire internationale meurt de la tuberculose sans la voir se réaliser.']),
]
LIG = [dict(lt='n487', nd='08-30 1873', tem='Weyprecht', l=K), dict(lt='n487', nd='08-30 1873', tem='Weyprecht', l=FJ)]
for e in E:
    assert all(len(t) <= 65 for t in e['seo_t']) and all(len(t) <= 160 for t in e['seo_d']), e['id']
    assert 2 <= len(e['l']) <= 3 and all(len(e[k]) == 4 for k in ('x', 'h', 'lx', 'alt', 'seo_t', 'seo_d')), e['id']
    assert not re.search("—|  |'", json.dumps([e['x'], e['h'], e['lx'], e['seo_t'], e['seo_d']], ensure_ascii=False)), e['id']
json.dump(dict(v=1, feito='2026-12-27', eventos=E, ligar=LIG), open(B + '/eventos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(E), 'fatos,', len(LIG), 'link em fato antigo')
