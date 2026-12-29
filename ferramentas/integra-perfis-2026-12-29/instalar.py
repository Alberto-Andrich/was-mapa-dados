"""Copia saida/ para o lugar no repositório. Só arquivo NOVO: se já existir com outro conteúdo, para. Fora: saida/trocar (herois.py cuida) e a proposta do mapa.
Para também se outro mini-mapa ou outra cat-N tiver entrado antes. Na raiz: python3 -B ferramentas/integra-perfis-2026-12-29/instalar.py [ver|copiar]"""
import filecmp, os, re, shutil, sys
from comum import R, S
L = sorted(r for d, _, fs in os.walk(S) for f in fs if (r := os.path.relpath(os.path.join(d, f), S)).startswith(('v1/', 'ferramentas/')))
for pasta, rx, de in (('v1/mini', r'mini-mapa-v(\d+)\.js', 'gerar_mini.py'), ('v1/exploradores', r'cat-(\d+)', 'categorias.py')):
    n, t = (max(int(m[1]) for x in os.listdir(f'{b}/{pasta}') if (m := re.fullmatch(rx, x))) for b in (S, R))
    if n not in (t, t + 1): raise SystemExit(f'{pasta}: o maior número no repositório é {t}. Rodar de novo {de}')
ruim = [x for x in L if os.path.exists(f'{R}/{x}') and not filecmp.cmp(f'{S}/{x}', f'{R}/{x}', False)]
if ruim: raise SystemExit('já existe com outro conteúdo, nada copiado:\n' + '\n'.join(ruim))
for x in L:
    print(x)
    if 'copiar' in sys.argv: os.makedirs(os.path.dirname(f'{R}/{x}'), exist_ok=True); shutil.copyfile(f'{S}/{x}', f'{R}/{x}')
print(len(L), 'arquivos', 'copiados' if 'copiar' in sys.argv else 'por copiar')
