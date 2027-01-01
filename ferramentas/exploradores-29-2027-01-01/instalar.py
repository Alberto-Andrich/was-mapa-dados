"""Copia saida/ para o lugar no repositório. Só arquivo NOVO: se já existir com outro conteúdo, para. Fora: a proposta do mapa dos exploradores e o que ainda tiver marcador ID:. As filas exploradores-29jan-* podem ser refeitas.
Para também se outro mini-mapa ou outra cat-N tiver entrado antes. Na raiz: python3 -B ferramentas/exploradores-29-2027-01-01/instalar.py [ver|copiar] [fotos]      (fotos: só os recortes de v1/leves-h)"""
import filecmp, os, re, shutil, sys
from comum import R, S
so = 'v1/leves-h/' if 'fotos' in sys.argv else ''
L = sorted(r for d, _, fs in os.walk(S) for f in fs if (r := os.path.relpath(os.path.join(d, f), S)).startswith(so or ('v1/', 'ferramentas/')))
for pasta, rx, de in (('v1/mini', r'mini-mapa-v(\d+)\.js', 'gerar_mini.py'), ('v1/exploradores', r'cat-(\d+)', 'categorias.py')):
    if so: break
    if pasta == 'v1/mini' and not os.path.isdir(f'{S}/{pasta}'): print('sem mini-mapa em saida/: nada de v1/mini será copiado (usar mapas-29.json)'); continue
    if not os.path.isdir(f'{S}/{pasta}'): raise SystemExit(f'falta saida/{pasta}: rodar {de}')
    n, t = (max(int(m[1]) for x in os.listdir(f'{b}/{pasta}') if (m := re.fullmatch(rx, x))) for b in (S, R))
    if n not in (t, t + 1): raise SystemExit(f'{pasta}: o maior número no repositório é {t}. Rodar de novo {de}')
ruim = [x for x in L if os.path.exists(f'{R}/{x}') and not filecmp.cmp(f'{S}/{x}', f'{R}/{x}', False) and not os.path.basename(x).startswith('exploradores-29jan-')]
if ruim: raise SystemExit('já existe com outro conteúdo, nada copiado:\n' + '\n'.join(ruim))
mk = [x for x in L if x.startswith('ferramentas/') and '"ID:' in open(f'{S}/{x}', encoding='utf-8').read()]
if mk: print('FICAM DE FORA, ainda com marcador ID: (rodar montar.py ids e categorias.py):\n  ' + '\n  '.join(mk)); L = [x for x in L if x not in mk]
if mk and 'copiar' in sys.argv and not so: raise SystemExit('nada copiado')
for x in L:
    print(x)
    if 'copiar' in sys.argv: os.makedirs(os.path.dirname(f'{R}/{x}'), exist_ok=True); shutil.copyfile(f'{S}/{x}', f'{R}/{x}')
print(len(L), 'arquivos', 'copiados' if 'copiar' in sys.argv else 'por copiar')
