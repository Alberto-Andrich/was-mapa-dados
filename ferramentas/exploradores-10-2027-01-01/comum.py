"""Peças comuns do lote dos 10 (1/1/2027). Nenhum .py de texto é mudado: são relidos a cada comando, e os ajustes (ajustes.py) entram só na memória.
Onde estão os textos: variável WAS_TEXTOS; senão /home/claude/exploradores-2027; senão perfis/ (a cópia que "montar.py ids" guarda nesta pasta).
Tudo o que se gera vai para saida/, com o mesmo caminho do repositório. Quem copia para o lugar é instalar.py.
Lotes: A (Gil Eanes, Caillié, Leichhardt, Maria Graham, Spix) e B (Saint-Hilaire, Burckhardt, Hester, Tinne, Píteas). Sem letra, os dois."""
import copy, importlib.util, json, os, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(B, '..', '..')); FER = R + '/ferramentas'; S = B + '/saida'; PASTA = os.path.basename(B)
sys.path[:0] = [B, FER + '/exploradores', FER + '/fotos-leves']
TXT = next(p for p in (os.environ.get('WAS_TEXTOS'), '/home/claude/exploradores-2027', B + '/perfis') if p and os.path.isdir(p))
import ajustes, commons, lote
LG = ajustes.LG; W = lote.W
def J(p): return json.load(open(p, encoding='utf-8'))
CFG = J(B + '/lote.json'); DATA = CFG['data']; LOTES = CFG['lotes']; ORDEM = [n for l in LOTES for n in LOTES[l]]
def quais():
    "letras pedidas na linha de comando (A, B ou AB); sem letra, todas"
    q = next((a for a in sys.argv[1:] if a and set(a) <= set(LOTES)), ''.join(LOTES)); return [l for l in LOTES if l in q]
def nomes(q=None): return [n for l in (q or quais()) for n in LOTES[l]]
def acha(rel): return next((p for p in (f'{S}/{rel}', f'{R}/{rel}') if os.path.exists(p)), f'{R}/{rel}')
def tem(k, w=1600): return os.path.exists(acha(f'v1/leves-h/{k}-{w}.webp'))
def modulo(nome, p): s = importlib.util.spec_from_file_location(nome, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
G = {v: k for k, v in J(FER + '/guias/ids.json').items()}  # guia de destino: endereço -> id
def carrega(ns=ORDEM):
    out = {}
    for n in ns:
        P = copy.deepcopy(modulo('p10_' + n.replace('-', '_'), f'{TXT}/{n}.py').P); assert P['slug'] == n, n
        P['paises'] = ' '.join(re.findall(r'[a-z]{2}', P['paises']))  # o site separa por espaço
        out[n] = ajustes.aplica(n, P, f"{DATA}T{CFG['hora']:02d}:{ORDEM.index(n):02d}:00")
    return out
def liberado(n):
    "só sobe quem tem OK PARA PUBLICAR no conf-<slug>.md"
    p = f'{TXT}/conf-{n}.md'; return os.path.exists(p) and any(l.strip().strip('*# ').rstrip('.') == 'OK PARA PUBLICAR' for l in open(p, encoding='utf-8'))
def le_ids():
    p = B + '/ids.json'; ids = J(p) if os.path.exists(p) else {}; return {k: (v['id'] if isinstance(v, dict) else v) for k, v in ids.items()}
def grava(rel, d): p = f'{S}/{rel}'; os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('gravado saida/' + rel)
def corrido(P):
    "todo o texto do perfil em português, para as provas de números"
    o = []
    for cam, x in lote.textos(P): o += [x['pt']] if isinstance(x['pt'], str) else [y for y in x['pt'] if isinstance(y, str)]
    o += [str(x[2]) for x in P['mapa']['spec']['pts']['pt']]  # nomes e anos dos pontos do mapa do próprio texto
    return ' '.join(o + [str(a) for a, _ in P['tl'] if isinstance(a, str)])
def faltam_no_perfil(P, t):
    "números do texto t que não aparecem no perfil (séculos e traços de anos incluídos)"
    n = lambda s: set(re.findall(r'\d+', re.sub(r'(?<=\d)[.\u00a0](?=\d{3}(?!\d))', '', s))); tudo = n(corrido(P)); return sorted(n(t) - tudo)
