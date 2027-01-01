"""Partes iguais dos guias de parques nacionais dos EUA (01/01/2027). Copiado do papel de ../br/comum_br.py."""
import re
LG = ('pt', 'en', 'es', 'fr')
AMNORTE = '238e0940e5cb58e657aef7cd81ef2c80'
PREFIXO = True   # /en, /es e /fr nos links internos. O gerar.py de 29/12 usa links SEM prefixo nas 4 línguas: para ele, pôr False
def s4(pt, en, es, fr): return dict(zip(LG, (pt, en, es, fr)))
def f(u, org, pt, en, es, fr, dt=''):
    o = org if isinstance(org, tuple) else (org,) * 4; d = f' ({dt})' if dt else ''
    return (u, s4(f'{o[0]}: {pt}{d}', f'{o[1]}: {en}{d}', f'{o[2]}: {es}{d}', f'{o[3]} : {fr}{d}'))
NPS = ('Serviço Nacional de Parques dos EUA (NPS)', 'U.S. National Park Service (NPS)', 'Servicio de Parques Nacionales de EE. UU. (NPS)', 'Service des parcs nationaux des États-Unis (NPS)')
def nps(u, pt, en, es, fr, dt=''): return f('https://www.nps.gov/' + u, NPS, pt, en, es, fr, dt)
VISITAS = f('https://en.wikipedia.org/wiki/List_of_national_parks_of_the_United_States', ('Wikipédia', 'Wikipedia', 'Wikipedia', 'Wikipédia'), 'visitas de 2025 em cada parque, com dados do NPS', '2025 visits by park, from NPS data', 'visitas de 2025 en cada parque, con datos del NPS', 'visites de 2025 par parc, données du NPS')
def nb(x):
    """Espaço inseparável do francês antes de : ; ? ! % e dentro das aspas."""
    if isinstance(x, str): return re.sub(r'(?<=«) ', '\u00a0', re.sub(r' (?=[:;?!»%])', '\u00a0', x))
    return type(x)(nb(i) for i in x) if isinstance(x, (list, tuple)) else x
def fecha(D, SRC):
    """Põe as fontes em cada língua, o espaço do francês e, se PREFIXO, a língua nos links internos."""
    for lg in LG:
        D[lg]['src'] = [(u, t[lg]) for u, t in SRC]
        if lg == 'fr': D[lg] = {k: nb(v) for k, v in D[lg].items()}
        if PREFIXO and lg != 'pt':
            def p(x):
                if isinstance(x, str): return f'/{lg}{x}' if re.match(r'/[a-z]', x) else re.sub(r'href="/(?!en/|es/|fr/)', f'href="/{lg}/', x)
                return type(x)(p(i) for i in x) if isinstance(x, (list, tuple)) else x
            D[lg] = {k: (v if k == 'src' else p(v)) for k, v in D[lg].items()}; D['xl'] = dict(D['xl'], **{lg: p(D['xl'][lg])})
    return D
