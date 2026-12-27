"""Gera QUADRO.md: guia, situação, fila. Uso: python3 -B quadro.py"""
import json, os, re, sys
sys.dont_write_bytecode = True
from base import A, R, guias
from monta import filas
F = filas(); onde = {g: n for n, t in F.items() for g in t}; nota = json.load(open(A + '/notas.json'))
o = ['# Quadro dos avisos no lugar certo (26/12/2026)', '', 'Gerado por `quadro.py`. **Nada foi gravado no site.** Filas: `ferramentas/cms/fila/avisos-lugar-certo-NN.json`. Todas esperam a segunda leitura.', '', '**Base:** cópia mais nova do repositório de cada guia, com a fila ou a galeria gravada depois dela. Não vi o CMS de hoje: o teste do `gravar.py` é que diz.', '', '**Para gravar:** segunda leitura; `gravar.py` em teste; se a trava recusar, `python3 -B base.py <cópia do teste>`, `python3 -B monta.py` e `python3 -B testes.py`; `confere_trava.py`; gravar só com PODE GRAVAR. Fontes em `FONTES.md`.', '', '| Guia | Situação | Fila | O que entrou |', '|---|---|---|---|']
def campos(t): return ', '.join(x for x, k in (('caixa na abertura', 'nota'), ('parágrafo em Situação atual', 'par'), ('item em Segurança', 'seg'), ('correção', 'troca')) if t.get(k))
for g in guias():
    n = onde.get(g); s = nota.get(g, '')
    o.append(f"| `{g}` | {'pronto, falta segunda leitura' if n else 'pendente'}{'. ' + s if s else ''} | {n or 'sem fila'} | {campos(F[n][g]) if n else ''} |")
o += ['', f'{len(onde)} guias em fila, {len(guias()) - len(onde)} fora.']
open(A + '/QUADRO.md', 'w').write('\n'.join(o) + '\n'); print(o[-1])
