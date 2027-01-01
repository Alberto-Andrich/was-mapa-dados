"""Peças comuns do lote dos 23 (1/1/2027). Nenhum .py de texto é mudado: são relidos a cada comando, e os ajustes (ajustes.py) entram só na memória.
Onde estão os textos: pasta com lote2/ e lote3/ dentro, na variável WAS_TEXTOS; senão /home/claude/exploradores-2027; senão perfis/ (a cópia que "montar.py ids" guarda nesta pasta).
Conferência: lote2/conf-<slug>.md e lote3/<slug>-conf.md. Tudo o que se gera vai para saida/, com o mesmo caminho do repositório. Quem copia para o lugar é instalar.py.
Lotes: A (os 10 do lote2) e B (os 13 do lote3). Sem letra, os dois."""
import copy, importlib.util, json, os, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(B, '..', '..')); FER = R + '/ferramentas'; S = B + '/saida'; PASTA = os.path.basename(B)
sys.path[:0] = [B, FER + '/exploradores', FER + '/fotos-leves']
PERFIS = B + '/perfis'; TXT = next((p for p in (os.environ.get('WAS_TEXTOS'), '/home/claude/exploradores-2027', PERFIS) if p and os.path.isdir(p)), '')
import ajustes, commons, lote
LG = ajustes.LG; W = lote.W; FILA = 'exploradores-23jan-'  # começo do nome das filas (já existe um "lote dos 23" de 28/12)
def J(p): return json.load(open(p, encoding='utf-8'))
CFG = J(B + '/lote.json'); DATA = CFG['data']; LOTES = CFG['lotes']; ORDEM = [n for l in LOTES for n in LOTES[l]]
DE = {n: ('lote2', 'conf-{}.md') if l == 'A' else ('lote3', '{}-conf.md') for l in LOTES for n in LOTES[l]}
def quais():
    "letras pedidas na linha de comando (A, B ou AB); sem letra, todas"
    q = next((a for a in sys.argv[1:] if a and set(a) <= set(LOTES)), ''.join(LOTES)); return [l for l in LOTES if l in q]
def nomes(q=None): return [n for l in (q or quais()) for n in LOTES[l]]
def arq_texto(n):
    "caminho do texto: na pasta do lote; se não estiver lá, na cópia guardada em perfis/"
    c = [f'{TXT}/{DE[n][0]}/{n}.py', f'{TXT}/{n}.py', f'{PERFIS}/{n}.py']; p = next((x for x in c if os.path.exists(x)), None)
    if not p: raise SystemExit(f'não achei o texto de {n}; procurei em: ' + ', '.join(c))
    return p
def arq_conf(n): return os.path.join(os.path.dirname(arq_texto(n)), DE[n][1].format(n))
def arq_fontes(n): return os.path.join(os.path.dirname(arq_texto(n)), f'{n}-fontes.md')
# fotos: as geradas aqui, as do repositório e, no ensaio fora dele, as do repositório de verdade (só leitura)
FOTOS = list(dict.fromkeys(p for p in (S, R, '/home/claude/was-mapa-dados') if p))
def acha(rel): return next((p for p in (f'{b}/{rel}' for b in (FOTOS if rel.startswith('v1/leves-h/') else FOTOS[:2])) if os.path.exists(p)), f'{R}/{rel}')
def tem(k, w=1600): return os.path.exists(acha(f'v1/leves-h/{k}-{w}.webp'))
def modulo(nome, p): s = importlib.util.spec_from_file_location(nome, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
G = {v: k for k, v in J(FER + '/guias/ids.json').items()}  # guia de destino: endereço -> id
def carrega(ns=ORDEM):
    out = {}
    for n in ns:
        P = copy.deepcopy(modulo('p23_' + n.replace('-', '_'), arq_texto(n)).P); assert P['slug'] == n, n
        P['paises'] = ' '.join(re.findall(r'[a-z]{2}', P['paises']))  # o site separa por espaço
        out[n] = ajustes.aplica(n, P, f"{DATA}T{CFG['hora']:02d}:{ORDEM.index(n):02d}:00")
    return out
def linha_ok(n):
    "a linha do OK: 'OK PARA PUBLICAR' sozinho, ou seguido de ', com ...' ou de um parêntese (a ressalva é mostrada). Qualquer outra coisa não vale"
    p = arq_conf(n)
    if not os.path.exists(p): return ''
    ls = [l.strip().strip('*# ').rstrip('.') for l in open(p, encoding='utf-8') if l.strip()]; return next((l for l in reversed(ls) if re.fullmatch(r'OK PARA PUBLICAR(, com .+| \(.+\))?', l)), '')
def liberado(n): return bool(linha_ok(n))
def avisos_ok(ns):
    o = []
    for n in ns:
        l = linha_ok(n)
        if not l: continue
        if l != 'OK PARA PUBLICAR': o.append(f'{n}: o OK tem ressalva: "{l}"')
        if os.path.getmtime(arq_texto(n)) > os.path.getmtime(arq_conf(n)) + 120: o.append(f'{n}: o texto foi mexido depois do OK; ver se a conferência vale para a versão atual')
    return o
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
