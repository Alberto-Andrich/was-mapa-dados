"""Aplica trocas_cms.py ao texto do CMS guardado pelo gravar.py em modo teste. Sem rede; não grava no site.
Uso: python3 monta_cms.py historico <backup.json.gz>   ou   python3 monta_cms.py autores <backup.json.gz>   [pasta de saída, só para teste]
Se um trecho não bater, NADA é escrito. Escreve: a fila principal (em ferramentas/cms/fila/), a PROPOSTA do Sete Cumes (só aqui,
nesta pasta) e LER-<parte>.md, com o texto das 4 línguas já corrigido, para a segunda leitura (inglês e espanhol de 6 itens nunca foram lidos)."""
import gzip, hashlib, html, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from trocas_cms import *
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
ESP = r'(?:\s|&nbsp;|&#160;|\u200d|\u200b)'
def h(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def rx(t):
    s = ''
    for p in re.split(r'(\s+)', t):
        if not p: continue
        if p.isspace(): s += ESP + '+'; continue
        for c in p: s += {"'": r"(?:'|’|&#39;|&#x27;)", '’': r"(?:'|’|&#39;|&#x27;)", '"': r'(?:"|“|”|&quot;)', '“': r'(?:"|“|&quot;)', '”': r'(?:"|”|&quot;)'}.get(c, re.escape(c))
    return s
def simples(t): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)).replace('\u200d', '')).strip()
FRASE = re.compile(r'(?:(?<=[a-zà-ú0-9)])|(?<=WAS))([.!?])(?=[A-ZÀ-Ú][a-zà-ú]|[A-ZÀ-Ú] )')
def descola(v):
    ps, n = re.split(r'(<[^>]+>)', v), 0
    for i in range(0, len(ps), 2): ps[i], k = FRASE.subn(r'\1 ', ps[i]); n += k
    return ''.join(ps), n
def troca(v, lista):
    mud, err = [], []
    for t in lista:
        a, d, n = t[0], t[1], (t[2] if len(t) > 2 else 1)
        k = len(re.findall(rx(a), v))
        if d and k and len(re.findall(rx(d), v)) == k and re.search(rx(a), d): mud.append(('já estava certo', a, d))  # o novo contém o antigo
        elif k == n: v = re.sub(rx(a), lambda m: d, v); mud.append(('troca', a, d))
        elif k == 0 and d and len(re.findall(rx(d), v)) >= n: mud.append(('já estava certo', a, d))
        else: err.append(f'{k} vez(es) em vez de {n}: {a}')
    return v, mud, err
def corrige(regras, fd, lg):
    """-> (campos novos, relatório, erros). Não mexe em fd."""
    novo, rel, err = {}, [], []
    for chave, lista in regras.items():
        for c in chave.split('|'):
            v = novo.get(c, fd.get(c))
            if not isinstance(v, str) or not v.strip(): err.append(f'{c}: vazio'); continue
            n, m, e = troca(v, lista); novo[c] = n; rel += [(c,) + x for x in m]; err += [f'{c}: {x}' for x in e]
    if lg == 'pt':
        for c in (P, H):
            v = novo.get(c, fd.get(c))
            if isinstance(v, str):
                n, k = descola(v)
                if k: novo[c] = n; rel.append((c, 'frase colada', f'{k} vez(es)', 'espaço depois do ponto'))
    return novo, rel, err
PORT = re.compile(r'\b(?:uma|não|também|são|pela|pelo|dos|da|foi)\b', re.I)
def portugues(t): return len(PORT.findall(simples(t))) > len(re.findall(r'\b(?:une|des|les|du|est|et|la)\b', simples(t), re.I))
def html_fr(principal):
    """O texto-html do francês, tirado do texto principal francês, sem fotos, legendas e crédito (h6), como nos itens já traduzidos."""
    t = re.sub(r'(?s)<figure.*?</figure>|<h6.*?</h6>', '', principal)
    return ' '.join(x for x in (simples(p) for p in re.findall(r'(?s)<p\b[^>]*>(.*?)</p>', t)) if x)
def tags(v): return re.findall(r'<[^>]+>', v)
def monta(parte, bk):
    lgs = {v: k for k, v in LINGUAS.items()}; slugs = list(HIST) if parte == 'historico' else list(AUTORES)
    id_de = dict(HIST) if parte == 'historico' else {}
    atual = {(x['id'], lgs.get(x['cmsLocaleId'])): x for x in bk}
    erros, eprop, itens, prop, rel, ler = [], [], [], [], [], []
    for (i, lg), x in atual.items():
        s = (x.get('fieldData') or {}).get('slug')
        if lg == 'pt' and s in slugs:
            if id_de.get(s, i) != i: erros.append(f'id trocado: {s}')
            id_de[s] = i
    for s in slugs:
        for lg, loc in LINGUAS.items():
            x = atual.get((id_de.get(s), lg)); q = f'{s[:45]} {lg}'; falta = eprop if s == SET else erros
            if not x or x.get('novo') or not x.get('fieldData'): falta.append(f'{q}: item não lido'); continue
            if x.get('isDraft'): falta.append(f'{q}: rascunho; o gravar.py o tiraria do rascunho'); continue
            fd = x['fieldData']
            if lg == 'pt' and fd.get('slug') != s: falta.append(f'{q}: o id é de {fd.get("slug")}'); continue
            eh_prop = parte == 'historico' and s == SET
            regras = dict(PROPOSTA[lg] if eh_prop else TROCAS.get((s, lg), {}))
            novo, r, e = corrige(regras, fd, lg)
            if lg == 'fr' and parte == 'historico' and portugues(fd.get(H) or ''):
                if not simples(fd.get(P) or ''): e.append('sem texto principal em francês')
                else: novo[H] = html_fr(novo.get(P, fd[P])); r.append((H, 'estava em português', '', 'texto francês da própria página'))
            alvo = eprop if eh_prop else erros; alvo += [f'{q}: {k}' for k in e]
            for c, n in novo.items():
                if c == P and tags(fd[c]) != tags(n): alvo.append(f'{q} {c}: etiqueta mudou')
            rel += [(('PROPOSTA ' if eh_prop else '') + s, lg) + k for k in r]
            mudou = {c: n for c, n in novo.items() if n != fd.get(c)}
            if mudou: (prop if eh_prop else itens).append({'id': x['id'], 'cmsLocaleId': loc, 'slug': s, 'lingua': lg, 'antes_sha256': {c: h(fd.get(c) or None) for c in mudou}, 'fieldData': mudou})
            f = {**fd, **novo}
            ler.append(f'## {s} · {lg}{" · PROPOSTA" if eh_prop else ""}\n\n' + '\n\n'.join(f'**{c}**: {simples(f[c])}' for c in ('name', 'nome-curto-bem-curto', 'subtitulo', 'sobre-o-autor', P, H) if isinstance(f.get(c), str) and f[c].strip()))
    if eprop: prop = []  # a proposta não trava a fila principal, e não sai pela metade
    return itens, prop, erros, rel, ler, eprop
if __name__ == '__main__':
    parte = sys.argv[1]; assert parte in ('historico', 'autores')
    itens, prop, erros, rel, ler, eprop = monta(parte, json.load(gzip.open(sys.argv[2], 'rt', encoding='utf-8')))
    for r in rel: print(' | '.join(str(x) for x in r))
    if erros: print('NADA FOI ESCRITO:'); [print('  ', e) for e in erros]; sys.exit(1)
    if eprop: print('PROPOSTA não montada (a fila principal segue):'); [print('  ', e) for e in eprop]
    fora = sys.argv[3] if len(sys.argv) > 3 else None; col = COL_HIST if parte == 'historico' else COL_AUT
    def grava(pasta, nome, aviso, its):
        json.dump({'colecao': col, 'aviso': aviso, 'itens': its}, open(os.path.join(fora or pasta, nome), 'w'), ensure_ascii=False, indent=1); print('escrito', nome, len(its), 'itens-língua')
    grava(os.path.join(RAIZ, 'ferramentas/cms/fila'), f'{parte}-a-revisao-2026-12-26.json', 'SÓ COM SEGUNDA LEITURA. gravar.py em teste, depois ferramentas/uma-foto/confere_trava.py; gravar só com PODE GRAVAR.', itens)
    if prop: grava(AQUI, 'PROPOSTA-sete-cumes.json', 'PROPOSTA: só depois do sim do Alberto. Copiar para ferramentas/cms/fila/, gravar.py em teste, confere_trava.py, gravar.', prop)
    open(os.path.join(fora or AQUI, f'LER-{parte}.md'), 'w').write(f'# {parte}: textos como ficam (para a segunda leitura)\n\n' + '\n\n'.join(ler) + '\n')
