# Tira a reportagem Huni Kuin do teaser, do menu e da lista de reportagens (pedido do Alberto, 25/12/2026). Gera SÓ arquivos novos.
# Uso, na raiz do repositório: python3 -B ferramentas/huni-kuin-fora/gerar.py [pasta de saída; sem ela, grava no repositório]
import os, re, sys
S = sys.argv[1] if len(sys.argv) > 1 else '.'
le = lambda p: open(p, encoding='utf-8').read()
def grava(p, s):
    p = os.path.join(S, p)
    if os.path.exists(p): sys.exit('já existe, não sobrescrevo: ' + p)
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s); print('novo', p)
def corta(s, a, b='', n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
VOLTA = 'Reportagem Huni Kuin fora do ar por enquanto (pedido do Alberto, 25/12/2026). Guia: ferramentas/huni-kuin-fora/CORTAR.md.'

# teaser
A, V = '3.1.17', '3.1.18'
s = le(f'v1/teaser/teaser-{A}.js')
linhas = [l for l in s.split('\n') if 'hk-abertura-rio' in l]; assert len(linhas) == 1 and linhas[0].endswith('],')
s = corta(s, linhas[0] + '\n')
s = corta(s, f'v{A} · 24/12/2026', f'v{V} · 25/12/2026')
s = corta(s, '\n   Gerado por', f'\n   {V} = {A} sem o cartão de uma reportagem. {VOLTA} Desfazer: teaser-{A}.js.\n   Gerado por')
grava(f'v1/teaser/teaser-{V}.js', s); grava(f'v1/teaser/teaser-{V}.css', le(f'v1/teaser/teaser-{A}.css'))
for x in ('head', 'footer'): grava(f'ferramentas/teaser/{x}-{V}.html', le(f'ferramentas/teaser/{x}-{A}.html').replace(A, V))

# menu
s = le('v1/menu/menu-3.55.js')
s = corta(s, "['Huni Kuin: a gente verdadeira',M+'huni-kuin'],")
s, n = re.subn(r'"Huni Kuin: a gente verdadeira": "[^"]*", ', '', s); assert n == 3, n
grava('v1/menu/menu-3.56.js', f'/* menu-3.56 (25/12/2026, chat 76): = 3.55 sem uma reportagem em Histórias > Gente, história e ciência. {VOLTA} Desfazer: menu-3.55.js. */\n' + s)

# lista de reportagens da home (fora de uso desde 21/12; fica pronta para o caso de voltar)
s = le('v1/home/wasreportagenshome-1.1.9.js')
i = s.index("   {s:'huni-kuin'"); j = s.index("   {s:'pantanal'", i); s = s[:i] + s[j:]
s, n = re.subn(r'"huni-kuin": \[[^\]]*\], ', '', s); assert n == 1, n
s, n = re.subn(r'"huni-kuin": "[^"]*", ', '', s); assert n == 1, n
grava('v1/home/wasreportagenshome-1.1.10.js', f'/* WAS 25/12/2026 v1.1.10: = 1.1.9 sem uma reportagem. {VOLTA} Desfazer: 1.1.9. */\n' + s)
