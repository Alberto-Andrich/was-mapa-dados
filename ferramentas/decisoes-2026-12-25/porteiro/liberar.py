"""Põe a lista de guias relidos por uma pessoa no porteiro. Uso, na raiz do repo:
python3 -B ferramentas/decisoes-2026-12-25/porteiro/liberar.py <lista.txt> <porteiro.js>
lista.txt: um guia por linha (petra, ou /destinations/petra). Troca a lista inteira; confere cada nome no índice da busca. Não liga nada: ligar é trocar GUIAS."""
import json, re, sys
R = {x['p'][14:] for x in json.load(open('v1/busca/indice.json'))['itens'] if x['p'].startswith('/destinations/')}
l = sorted({re.sub(r'^(?:https?://[^/]+)?(?:/(?:en|es|fr))?/destinations/', '', x.strip()).strip('/') for x in open(sys.argv[1]) if x.strip() and x[0] != '#'})
ruins = [x for x in l if x not in R]
if ruins: raise SystemExit('NADA GRAVADO, não são guias do site: ' + ', '.join(ruins))
t = open(sys.argv[2], encoding='utf-8').read(); n, k = re.subn(r'(const LIBERADOS = new Set\(`\n)[^`]*(`)', lambda m: m[1] + ''.join(x + '\n' for x in l) + m[2], t)
if k != 1: raise SystemExit('NADA GRAVADO: lista não encontrada no porteiro')
open(sys.argv[2], 'w', encoding='utf-8').write(n); print(len(l), 'liberados de', len(R), '|', re.search(r"const GUIAS = '\w+'", n)[0])
