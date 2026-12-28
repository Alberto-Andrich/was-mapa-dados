"""Copia saida/ para o lugar certo no repositório. Só arquivo NOVO: se já existir com outro conteúdo, para (menos as filas exploradores-23*, que podem ser refeitas). Fila ainda com marcador ID: não é copiada. Confere antes se o mini-mapa e a cat-N continuam sendo o número seguinte.
Na raiz: python3 -B ferramentas/exploradores-23-2026-12-28/instalar.py [ver|copiar] [fotos]     ("fotos": só os recortes de v1/leves-h)"""
import filecmp, os, re, shutil, sys
from comum import R, S
so = '/v1/leves-h' if 'fotos' in sys.argv else ''; L = []
for d, _, fs in os.walk(S + so):
    for f in fs: rel = os.path.relpath(os.path.join(d, f), S); L += [rel] if '/' in rel else []
L.sort()
for pasta, rx in (('v1/mini', r'mini-mapa-v(\d+)\.js'), ('v1/exploradores', r'cat-(\d+)')):
    nov = {int(m[1]) for x in os.listdir(f'{S}/{pasta}') if (m := re.fullmatch(rx, x))} if os.path.isdir(f'{S}/{pasta}') else set(); tem = {int(m[1]) for x in os.listdir(f'{R}/{pasta}') if (m := re.fullmatch(rx, x))}
    if not so and nov and max(nov) not in (max(tem), max(tem) + 1): raise SystemExit(f'{pasta}: entrou outro número antes ({max(tem)}). Rodar de novo gerar_mini.py e montar.py categorias')
ruim = [x for x in L if os.path.exists(f'{R}/{x}') and not filecmp.cmp(f'{S}/{x}', f'{R}/{x}', False) and not os.path.basename(x).startswith('exploradores-23')]
if ruim: raise SystemExit('já existe com outro conteúdo, nada copiado:\n' + '\n'.join(ruim))
mk = [x for x in L if x.startswith('ferramentas/') and '"ID:' in open(f'{S}/{x}', encoding='utf-8').read()]
if mk: print('FICAM DE FORA, ainda com marcador ID: (rodar "montar.py ids", que exige as fotos do lote):\n  ' + '\n  '.join(mk)); L = [x for x in L if x not in mk]
for x in L:
    print(x)
    if 'copiar' in sys.argv: os.makedirs(os.path.dirname(f'{R}/{x}'), exist_ok=True); shutil.copyfile(f'{S}/{x}', f'{R}/{x}')
print(len(L), 'arquivos', 'copiados' if 'copiar' in sys.argv else 'por copiar')
