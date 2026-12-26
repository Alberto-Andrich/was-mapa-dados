"""Monta a fila final das galerias a partir do backup que o gravar.py (modo teste) guarda. Não usa rede e não grava no site.
Uso: python3 monta.py <backup .json.gz> [saida.json]      (ver LEIA.md)
Por que assim: o repositório não tem o HTML das galerias, só o texto corrido da busca. A troca é feita sobre o HTML do CMS,
com contagem exata de cada trecho; se um só não bater, NADA é escrito. O valor antigo de cada campo vai em antes_sha256."""
import gzip, hashlib, html, json, os, re, sys
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from trocas import CAMPOS, COLADAS, IDS, LINGUAS, SO_CAMPO, TROCAS
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
SAIDA = os.path.join(RAIZ, 'ferramentas/cms/fila/galerias-revisao-2026-12-26.json')
COL = '64deae254b5dc28b318043cd'
ESP = r'(?:\s|&nbsp;|&#160;|\u200d|\u200b)'
def h(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def rx(t):
    """Texto simples -> regex que aceita quebra de linha, espaço duro e as formas de aspas e apóstrofo do HTML."""
    s = ''
    for p in re.split(r'(\s+)', t):
        if not p: continue
        if p.isspace(): s += ESP + '+'; continue
        for c in p: s += {'¦': ESP + '*', "'": r"(?:'|’|&#39;|&#x27;|&apos;)", '’': r"(?:'|’|&#39;|&#x27;|&apos;)", '"': r'(?:"|“|”|&quot;)'}.get(c, re.escape(c))
    return s
def sem_espaco(t): return re.sub(r'[\s\u200d\u200b]+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()
FRASE = re.compile(r'(?<=[a-zà-ú0-9])([.!?])(?=[A-ZÀ-Ú][a-zà-ú]|[A-ZÀ-Ú] )')
def corrige(slug, lg, campo, v):
    """HTML antigo -> (HTML novo, mudanças, erros)."""
    mud, err = [], []
    if lg == 'pt':
        for a, b in COLADAS.get(slug, []):
            padrao = re.compile('(' + rx(a) + ')(' + ESP + '*)(' + rx(b) + ')'); ach = padrao.findall(v)
            if not ach: err.append(f'colada não achada: {a}|{b}')
            for x in ach:
                if x[1] != ' ': mud.append(('colada' if not x[1] else 'quebra de linha', a + x[1] + b, a + ' ' + b))
            v = padrao.sub(r'\1 \3', v)
    partes = re.split(r'(<[^>]+>)', v)  # frase colada depois do ponto, nas 4 línguas: só dentro do mesmo trecho de texto, nunca entre parágrafos
    for i in range(0, len(partes), 2):
        for m in FRASE.finditer(partes[i]): mud.append(('frase colada', partes[i][max(0, m.start() - 12):m.end() + 12], 'espaço depois do ponto'))
        partes[i] = FRASE.sub(r'\1 ', partes[i])
    v = ''.join(partes)
    for t in SO_CAMPO.get((slug, lg, campo), []) + TROCAS.get((slug, lg), []):
        a, d, n = t[0], t[1], (t[2] if len(t) > 2 else 1)
        k = len(re.findall(rx(a), v))
        if k == n: v = re.sub(rx(a), lambda m: d, v); mud.append(('troca', a, d))
        elif k == 0 and len(re.findall(rx(d), v)) >= n: mud.append(('já estava certo', a, d))
        else: err.append(f'{k} vez(es) em vez de {n}: {a}')
    return v, mud, err
class Inteiro(HTMLParser):
    VAZIAS = {'br', 'img', 'hr', 'input', 'meta', 'link', 'source', 'wbr'}
    def __init__(s): super().__init__(); s.p, s.erro = [], []
    def handle_starttag(s, t, a):
        if t not in s.VAZIAS: s.p.append(t)
    def handle_endtag(s, t):
        if t in s.VAZIAS: return
        if not s.p or s.p.pop() != t: s.erro.append(t)
def html_ok(v): x = Inteiro(); x.feed(v); x.close(); return not x.p and not x.erro
def pars(v): return sum(bool(sem_espaco(x)) for x in re.findall(r'<p\b[^>]*>(.*?)</p>', v, re.S))
def monta(bk):
    atual, itens, erros, avisos, rel, cont = {}, [], [], [], [], {}
    for x in bk:
        fd = x.get('fieldData') or {}; lg = {v: k for k, v in LINGUAS.items()}.get(x.get('cmsLocaleId'))
        atual[(x['id'], lg)] = x
    id_de = dict(IDS)
    for (i, lg), x in atual.items():  # o slug em português decide; serve também para Santorini, que não tem id no repositório
        s = (x.get('fieldData') or {}).get('slug')
        if lg == 'pt' and s in id_de:
            if id_de[s] and id_de[s] != i: erros.append(f'id trocado: {s}')
            id_de[s] = i
    for slug, i in id_de.items():
        np = {}
        for lg, loc in LINGUAS.items():
            x = atual.get((i, lg))
            if not x or x.get('novo') or not x.get('fieldData'): erros.append(f'{slug} {lg}: item não lido'); continue
            if x.get('isDraft'): erros.append(f'{slug} {lg}: está em rascunho; o gravar.py o tiraria do rascunho'); continue
            fd = x['fieldData']
            if lg == 'pt' and fd.get('slug') != slug: erros.append(f'{slug}: o id é de {fd.get("slug")}'); continue
            novo, antes = {}, {}
            campos = [c for c in CAMPOS if isinstance(fd.get(c), str) and sem_espaco(fd[c])]
            if not campos: erros.append(f'{slug} {lg}: descrição vazia')
            for c in campos:
                v = fd[c]; n, mud, err = corrige(slug, lg, c, v)
                erros += [f'{slug} {lg} {c}: {e}' for e in err]
                np.setdefault(c, {})[lg] = pars(n)
                if html_ok(v) and not html_ok(n): erros.append(f'{slug} {lg} {c}: HTML quebrado')
                if re.findall(r'<[^>]+>', v) != re.findall(r'<[^>]+>', n): erros.append(f'{slug} {lg} {c}: etiqueta mudou')
                for m in mud: rel.append((slug, lg, c) + m)
                if n != v: novo[c], antes[c] = n, h(v)
            if novo: itens.append({'id': i, 'cmsLocaleId': loc, 'slug': slug, 'lingua': lg, 'antes_sha256': antes, 'fieldData': novo})
        for c, d in np.items():
            if len(set(d.values())) > 1 or len(d) < 4: avisos.append(f'{slug} {c}: parágrafos diferentes entre as línguas {d}')
    return itens, erros, avisos, rel
if __name__ == '__main__':
    itens, erros, avisos, rel = monta(json.load(gzip.open(sys.argv[1], 'rt', encoding='utf-8')))
    for r in rel: print(' | '.join(repr(x)[1:-1] for x in r))
    for a in avisos: print('AVISO', a)
    if erros: print('NADA FOI ESCRITO:'); [print(' ', e) for e in erros]; sys.exit(1)
    saida = sys.argv[2] if len(sys.argv) > 2 else SAIDA
    json.dump({'colecao': COL, 'aviso': 'SÓ COM SEGUNDA LEITURA. Rodar gravar.py em modo teste, depois ferramentas/uma-foto/confere_trava.py com esta fila e o backup novo; gravar só com PODE GRAVAR.', 'itens': itens}, open(saida, 'w'), ensure_ascii=False, indent=1)
    print('escrito', saida, len(itens), 'itens-língua')
