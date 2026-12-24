"""Depois de olhar as folhas de conferencia/lote-NN: junta as aprovadas num arquivo só, que é o que a galeria e o mapa leem (24/12/2026). Roda no computador, sem rede.
Uso: python3 aprovar.py 01
Antes: escrever em fora.txt as reprovadas ("petra 22   # tremida").
Grava escolhidas/mapa-lote-NN.json: chave, alt, crédito e página nas 4 línguas, foco e medidas. gerar_guias.py (mapa) já lê este formato."""
import sys; sys.dont_write_bytecode = True
import json, os, re, sys
import base as B
def main(n):
    P = B.J(os.path.join(B.D, 'prontas', f'lote-{n}.json')); F = B.fora(); O = {}; todos = {}; erro = []
    for s, z in B.escolhidas(n):
        todos.setdefault(s, 0); k = B.chave(z['t']); r = P.get(k) or {}
        if (s, z['n']) in F: print('fora:', s, z['n']); continue
        if r.get('problema') or not all(os.path.exists(B.arq(k, w)) for w in B.LARG): print('PULEI', s, z['n'], r.get('problema') or 'sem as cópias leves'); continue
        a = B.autor(z)
        if B.autor_ruim(a): erro.append(f"{s} {z['n']}: autor precisa de linha em autores.json: {a}"); continue
        if not all((z['alt'].get(l) or '').strip() for l in B.LG): erro.append(f"{s} {z['n']}: falta alt em alguma língua"); continue
        t = [B.medida(B.arq(k, w)) for w in B.LARG]; lic = {l: B.licenca(z, l) for l in B.LG}
        O.setdefault(s, []).append({'chave': k, 't': z['t'], 'n': z['n'], 'fp': B.pagina(z['t']), 'fx': round(z['foco'][0] * 100), 'fy': round(z['foco'][1] * 100), 'w': t[1][0], 'h': t[1][1], 'w800': t[0][0],
            'autor': a, 'lic': {l: lic[l][0] for l in B.LG}, 'lic_url': lic['pt'][1], 'alt': {l: z['alt'][l].strip().rstrip('.') for l in B.LG}, 'cred': {l: f'{B.FOTO[l]}{a}, {lic[l][0]}' for l in B.LG}}); todos[s] += 1
    if erro: raise SystemExit('NADA GRAVADO:\n' + '\n'.join(erro))
    p = os.path.join(B.D, 'escolhidas', f'mapa-lote-{n}.json'); json.dump(O, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for s, q in todos.items():
        if q < 2: print(f'ABAIXO DE 3 FOTOS: {s} tem {q} nova(s) mais a atual')
    print(f'{sum(todos.values())} fotos aprovadas em {len(O)} guias ->', p)
if __name__ == '__main__': main(B.lote(sys.argv[1] if len(sys.argv) > 1 else ''))
