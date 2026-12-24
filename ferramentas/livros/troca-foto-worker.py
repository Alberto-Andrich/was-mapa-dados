"""Troca a foto dos livros do lançamento: sai o campo de imagem do Webflow, entra o endereço do Worker (24/12/2026).
Lê um JSON gerado por livros_lancamento_2026_12_24.py (criar-pt, criar-linguas ou fila) e escreve outro, pronto para enviar.
  python3 -B ferramentas/livros/troca-foto-worker.py /tmp/livros-criar-pt.json /tmp/livros-criar-pt-worker.json
Rodar só DEPOIS que o workflow baixou as fotos e com o repositório atualizado: a proporção é medida no arquivo real.
  --lista   só mostra as 20 fotos, com tamanho e enquadramento; não escreve nada.
Em cada livro:
  - tira foto-do-card-livre;
  - põe foto-de-compartilhamento-worker = .../v1/leves-h/<chave>-1600.webp?f=<proporção>;
  - põe creditos-do-mosaico = descrição da foto + crédito (é a legenda da página do livro).
Para com erro, sem escrever, se faltar foto, se a foto do JSON não for a da lista ou se o livro não estiver na lista."""
import importlib.util, json, math, os, re, sys, urllib.parse
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(AQUI))
_s = importlib.util.spec_from_file_location('commons', os.path.join(RAIZ, 'ferramentas/fotos-leves/commons.py'))
commons = importlib.util.module_from_spec(_s); _s.loader.exec_module(commons)
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'
CAMPO = 'foto-de-compartilhamento-worker'
LOC = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
ROT = {'pt': 'Imagem: ', 'en': 'Image: ', 'es': 'Imagen: ', 'fr': 'Image\u00a0: '}
# as mesmas proporções de v1/livros/livro-foto-1.0.0.css
PROP = {'9x16': 9/16, '2x3': 2/3, '3x4': 3/4, '4x5': 4/5, '1x1': 1, '5x4': 5/4, '4x3': 4/3, '3x2': 3/2, '16x9': 16/9, '2x1': 2, '12x5': 12/5, '3x1': 3}

def proporcao(w, h):
    r = w / h; k = min(PROP, key=lambda p: abs(math.log(r / PROP[p])))
    return k, round(100 * (1 - min(r / PROP[k], PROP[k] / r)), 1)  # nome e % da foto que fica fora do quadro

def lista(arq=os.path.join(AQUI, 'fotos-lancamento.txt')):
    out, slug = {}, None
    for l in open(arq, encoding='utf-8'):
        l = l.rstrip('\n')
        m = re.match(r'# livro: ([a-z0-9-]+) \|', l)
        if m: slug = m.group(1)
        elif l and not l.startswith('#'):
            if not slug: raise SystemExit('linha sem livro: ' + l)
            out[slug] = l.strip(); slug = None
    return out

def foto(nome, pasta):
    k = commons.chave(nome); p = os.path.join(pasta, k + '-1600.webp')
    if not os.path.exists(p) or not os.path.exists(os.path.join(pasta, k + '-800.webp')): return None
    with Image.open(p) as im: w, h = im.size
    f, corte = proporcao(w, h)
    return {'url': f'{W}{k}-1600.webp?f={f}', 'w': w, 'h': h, 'f': f, 'corte': corte}

def do_commons(u):
    """Nome do arquivo num endereço do upload.wikimedia.org; vazio em outro endereço."""
    p = urllib.parse.urlsplit(u or '')
    if p.hostname != 'upload.wikimedia.org': return ''
    s = p.path.split('/'); return urllib.parse.unquote(s[-2] if 'thumb' in s else s[-1])

def troca(d, pasta=os.path.join(RAIZ, 'v1/leves-h'), nomes=None):
    nomes = nomes or lista(); erros = []; n = 0
    itens = d['itens'] if 'itens' in d else d['request']['items']
    for it in itens:
        f = it['fieldData']; s = f['slug']; l = LOC.get(it.get('cmsLocaleId') or (it.get('cmsLocaleIds') or [''])[0])
        if s not in nomes: erros.append(f'{s}: não está em fotos-lancamento.txt'); continue
        if not l: erros.append(f'{s}: língua desconhecida'); continue
        im = f.get('foto-do-card-livre') or {}; c = do_commons(im.get('url'))
        if c and commons.norm(c) != commons.norm(nomes[s]): erros.append(f'{s}: o JSON usa "{c}" e a lista usa "{nomes[s]}"'); continue
        if not im.get('alt'): erros.append(f'{s} ({l}): sem descrição da foto'); continue
        ft = foto(nomes[s], pasta)
        if not ft: erros.append(f'{s}: falta a foto {commons.chave(nomes[s])}-1600/-800.webp em v1/leves-h'); continue
        f.pop('foto-do-card-livre'); f[CAMPO] = ft['url']
        f['creditos-do-mosaico'] = im['alt'].rstrip('. ') + '. ' + ROT[l] + f['credito-da-foto-do-card']; n += 1
    return erros, n

if __name__ == '__main__':
    if '--lista' in sys.argv:
        for s, nome in lista().items():
            x = foto(nome, os.path.join(RAIZ, 'v1/leves-h'))
            print(s, '|', f"{x['w']}x{x['h']} f={x['f']} fora do quadro {x['corte']}%" + (' PEQUENA' if x['w'] < 800 else '') if x else 'FALTA BAIXAR')
        sys.exit()
    ent, sai = sys.argv[1:3]
    d = json.load(open(ent, encoding='utf-8')); erros, n = troca(d)
    if erros: print('\n'.join(sorted(set(erros)))); sys.exit('Nada foi escrito.')
    json.dump(d, open(sai, 'w', encoding='utf-8'), ensure_ascii=False); print(n, 'itens;', sai)
