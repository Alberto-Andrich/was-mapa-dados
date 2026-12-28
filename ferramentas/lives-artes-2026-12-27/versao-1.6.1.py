"""28/12/2026: 1.6.1 = 1.6.0 com o nome "Rota Polar" igual nas 4 línguas, como no resto do portal."""
import os
V = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../v1/lives') + '/'
R = [('the Polar Route', 'Rota Polar'), ('la Ruta Polar', 'la Rota Polar'), ('Ruta Polar', 'Rota Polar'), ('la Route polaire', 'Rota Polar')]
n = 0
for f in ['lives-%s.json', 'lives-%s.js'] + [f'pagina-%s-{l}.js' for l in ('pt', 'en', 'es', 'fr')]:
    t = open(V + f % '1.6.0', encoding='utf8').read().replace('1.6.0', '1.6.1')
    for a, b in R: n += t.count(a); t = t.replace(a, b)
    open(V + f % '1.6.1', 'w', encoding='utf8').write(t)
print('trocas', n)
