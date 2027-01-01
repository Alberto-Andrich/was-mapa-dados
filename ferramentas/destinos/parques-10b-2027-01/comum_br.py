"""Partes iguais dos guias de parques nacionais do Brasil (01/01/2027). Mesmo papel do comum29.py do modelo de 29/12."""
import re
LG = ('pt', 'en', 'es', 'fr')
AMSUL = 'f4da0caf1f775c104b6fbc06bc609dd1'
PREFIXO = True   # pedido de 01/01/2027: /en, /es e /fr nos links internos. O gerar.py de 29/12 usa links SEM prefixo nas 4 línguas: para ele, pôr False
def s4(pt, en, es, fr): return dict(zip(LG, (pt, en, es, fr)))
def f(u, org, pt, en, es, fr, dt=''):
    o = org if isinstance(org, tuple) else (org,) * 4; d = f' ({dt})' if dt else ''
    return (u, s4(f'{o[0]}: {pt}{d}', f'{o[1]}: {en}{d}', f'{o[2]}: {es}{d}', f'{o[3]} : {fr}{d}'))
ICM = ('ICMBio', 'ICMBio, the park agency', 'ICMBio, la agencia del parque', 'ICMBio, l’agence du parc')
CNUC = ('Cadastro Nacional de Unidades de Conservação', 'National Register of Protected Areas', 'Registro Nacional de Áreas Protegidas', 'Registre national des aires protégées')
US = ('Departamento de Estado dos EUA', 'U.S. Department of State', 'Departamento de Estado de EE. UU.', 'Département d’État des États-Unis')
SAUDE = f('https://www.gov.br/saude/pt-br/vacinacao/viajantes', ('Ministério da Saúde', 'Brazilian Ministry of Health', 'Ministerio de Salud de Brasil', 'Ministère de la Santé du Brésil'), 'vacinas para viajantes, lida em 01/01/2027', 'vaccines for travellers, read on 01/01/2027', 'vacunas para viajeros, leída el 01/01/2027', 'vaccins pour les voyageurs, lue le 01/01/2027')
EUA = f('https://travel.state.gov/en/international-travel/travel-advisories/brazil.html', US, 'aviso do Brasil, nível 2', 'Brazil advisory, level 2', 'aviso de Brasil, nivel 2', 'avis pour le Brésil, niveau 2', '31/08/2026')
UK = f('https://www.gov.uk/foreign-travel-advice/brazil/safety-and-security', ('Governo do Reino Unido', 'UK government', 'Gobierno del Reino Unido', 'Gouvernement du Royaume-Uni'), 'El Niño 2026-2027 no Brasil, lido em 01/01/2027', 'El Niño 2026-2027 in Brazil, read on 01/01/2027', 'El Niño 2026-2027 en Brasil, leído el 01/01/2027', 'El Niño 2026-2027 au Brésil, lu le 01/01/2027')
VISITAS = f('https://www.gov.br/icmbio/pt-br/centrais-de-conteudo/publicacoes/publicacoes-diversas/Uso-publico/ContribuiesdoTurismoemUnidadesdeConservaoparaaEconomiaBrasileira_compressed.pdf', ICM, 'visitas de 2025 em cada unidade', '2025 visits by protected area', 'visitas de 2025 en cada unidad', 'visites de 2025 par aire protégée', '2026')
def cnuc(n, pt, en, es, fr): return f(f'https://cnuc-backend.mma.gov.br/api/v1/report/uc/{n}', CNUC, pt, en, es, fr, '01/01/2027')
def fecha(D, SRC):
    """Põe as fontes em cada língua e, se PREFIXO, a língua nos links internos."""
    for lg in LG:
        D[lg]['src'] = [(u, t[lg]) for u, t in SRC]
        if PREFIXO and lg != 'pt':
            def p(x):
                if isinstance(x, str): return f'/{lg}{x}' if re.match(r'/[a-z]', x) else re.sub(r'href="/(?!en/|es/|fr/)', f'href="/{lg}/', x)
                return type(x)(p(i) for i in x) if isinstance(x, (list, tuple)) else x
            D[lg] = {k: (v if k == 'src' else p(v)) for k, v in D[lg].items()}; D['xl'] = dict(D['xl'], **{lg: p(D['xl'][lg])})
    return D
