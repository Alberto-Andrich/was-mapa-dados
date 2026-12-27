"""Põe no menu a chamada do crédito de revisão. Parte sempre do menu mais novo de v1/menu e escreve o número seguinte em menu/ (aqui), sem tocar em v1/.
  python3 -B gera_menu.py      Só carrega o arquivo nas páginas que têm assinatura (.was-assin)."""
import base64, glob, hashlib, os, re
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(A, '..', '..', '..'))
n = max(int(re.search(r'menu-3\.(\d+)\.js$', f).group(1)) for f in glob.glob(R + '/v1/menu/menu-3.*.js') if re.search(r'menu-3\.(\d+)\.js$', f))
s = open(f'{R}/v1/menu/menu-3.{n}.js', encoding='utf-8').read(); assert 'revisado-1.0.0.js' not in s, 'o menu mais novo já tem a chamada'
antes = "function troca(){var p=document.querySelector('.was-assin');if(!p)return false;"
sri = 'sha384-' + base64.b64encode(hashlib.sha384(open(A + '/v1/revisao/revisado-1.0.0.js', 'rb').read()).digest()).decode()
depois = antes + f"if(!window.__wasRevC){{window.__wasRevC=1;var r=document.createElement('script');r.src='https://was-mapa-dados.albertoandrich.workers.dev/v1/revisao/revisado-1.0.0.js';r.integrity='{sri}';r.crossOrigin='anonymous';r.async=true;document.head.appendChild(r)}}"
assert s.count(antes) == 1; s = f'/* menu-3.{n+1} (27/12/2026): = 3.{n} + crédito "Revisado por" e "Humanizado por" (v1/revisao). Só isso. Desfazer: menu-3.{n}.js. */\n' + s.replace(antes, depois)
os.makedirs(A + '/menu', exist_ok=True); f = f'{A}/menu/menu-3.{n+1}.js'; open(f, 'w', encoding='utf-8').write(s)
print(f, 'sha384-' + base64.b64encode(hashlib.sha384(s.encode()).digest()).decode())
