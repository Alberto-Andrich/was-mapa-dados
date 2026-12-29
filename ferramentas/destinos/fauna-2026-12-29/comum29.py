"""Partes iguais nos três guias de fauna de 29/12/2026."""
LG = ('pt', 'en', 'es', 'fr')
def s4(pt, en, es, fr): return dict(zip(LG, (pt, en, es, fr)))
def f(u, org, pt, en, es, fr, dt=''):
    """Fonte: endereço, instituição (texto ou 4 línguas), assunto em 4 línguas, data da página."""
    o = org if isinstance(org, tuple) else (org,) * 4; d = f' ({dt})' if dt else ''
    return (u, s4(f'{o[0]}: {pt}{d}', f'{o[1]}: {en}{d}', f'{o[2]}: {es}{d}', f'{o[3]} : {fr}{d}'))
UK = ('Governo do Reino Unido', 'UK Government', 'Gobierno del Reino Unido', 'Gouvernement du Royaume-Uni')
US = ('Departamento de Estado dos EUA', 'U.S. Department of State', 'Departamento de Estado de EE. UU.', 'Département d’État des États-Unis')
CDC = f('https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/yellow-fever-vaccine-and-malaria-prevention-information-by-country.html', 'CDC Yellow Book 2026', 'febre amarela e malária por país', 'yellow fever and malaria by country', 'fiebre amarilla y malaria por país', 'fièvre jaune et paludisme par pays')
