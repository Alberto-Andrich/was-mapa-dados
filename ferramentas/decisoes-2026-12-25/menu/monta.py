"""Gera menu-3.59.js a partir de v1/menu/menu-3.58.js: sai "Monte seu roteiro" (/world/itineraries) e, no espelho, some o ícone do Facebook antigo. Uso: python3 -B ferramentas/decisoes-2026-12-25/menu/monta.py"""
import os
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); t = open(R + '/v1/menu/menu-3.58.js', encoding='utf-8').read()
def uma(a, d):
    global t; assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, d)
uma(",['Monte seu roteiro',M+'roteiros']]", ']')
t = """/* menu-3.59 (25/12/2026, chat 79, decisões do Alberto 19h37): = 3.58 sem "Monte seu roteiro" (/world/itineraries, escondida) em Destinos > Explore, e sem o ícone do Facebook antigo no rodapé (última linha deste arquivo; no domínio oficial quem tira é o porteiro). Página nova do Facebook: apagar a última linha. Guia: ferramentas/decisoes-2026-12-25/LEIA.md. Desfazer: menu-3.58.js. */
""" + t.rstrip('\n') + """
(function(){var s=document.createElement('style');s.id='was-sem-facebook-antigo';s.textContent='a[class*="icon"][href*="facebook.com/worldadventuresociety" i]{display:none!important}';document.head.appendChild(s)})();
"""
open(A + '/menu-3.59.js', 'w', encoding='utf-8').write(t); print(len(t))
