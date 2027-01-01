# Retratos da faixa "Grandes exploradores" da home (31/12/2026, pedido do Alberto às 21h44): cabeça inteira, um pequeno respiro em cima e o rosto
# enchendo um pouco mais o quadro. Gera v1/home/ge-cortes-<versão>.json = {slug: [x0, y0, largura]} em fração da foto (quadro 1:1).
# Uso: python3 ferramentas/cortes/exploradores-home.py 1.0.0 [pasta das folhas de conferência]
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rostos import RAIZ, rostos
ZOOM, ALVO = 1.35, .40   # REGRA (21h46): busto até a altura do peito, nunca só o rosto; sempre um respiro acima da cabeça
NAO = set(); MAO = {'alberto-santos-dumont': (.025, .1, .95)}   # NAO: fica como era; MAO: slug -> (x0, y0, largura)
chave = lambda u: re.sub(r'[^A-Za-z0-9_-]', '_', re.sub(r'\.[A-Za-z0-9]+$', '', urllib.parse.unquote(u.split('/')[-1])))
def quadro(r, bs):
    """r = largura/altura; devolve (x0, y0, lado em fração da largura)"""
    cheio = min(1, 1 / r)                       # maior quadrado, em fração da largura
    a, t, b, q = bs[0]; f = q - t
    T, Q = min(x[1] for x in bs), max(x[3] for x in bs); A, B = min(x[0] for x in bs), max(x[2] for x in bs)
    grupo = len(bs) > 1
    lado = cheio if grupo else max(cheio / ZOOM, min(cheio, f / r / ALVO))   # f/r = altura do rosto em fração da largura
    h = lado * r; alto = (T if grupo else t) - .28 * f
    y = alto - (.07 if f / h > .28 else .14) * h
    y = min(max(y, 0), 1 - h); x = (A + B) / 2 - lado / 2; x = min(max(x, 0), 1 - lado)
    return [round(v, 4) for v in (x, y, lado)]
if __name__ == '__main__':
    its = [e for e in json.load(open(os.path.join(RAIZ, 'v1/busca/indice.json')))['itens'] if e['p'].startswith('/explorers/') and e.get('i')]
    out, sem, falta, fotos = {}, [], [], {}
    for e in its:
        s = e['p'].split('/')[-1]; k = chave(e['i']); p = [x for x in ('v1/leves/%s-%d.webp' % (k, n) for n in (960, 480)) if os.path.exists(os.path.join(RAIZ, x))]
        if not p and '/v1/leves' in e['i']: p = [x for x in [e['i'].split('.workers.dev/')[-1]] if os.path.exists(os.path.join(RAIZ, x))]
        if not p: falta.append(s); continue
        p = os.path.join(RAIZ, p[0]); fotos[s] = p
        if s in MAO: out[s] = list(MAO[s]); continue
        a = rostos(p)
        if s in NAO or not a or not a[1]: sem.append(s); continue
        out[s] = quadro(*a)
    json.dump(out, open(os.path.join(RAIZ, 'v1/home/ge-cortes-%s.json' % sys.argv[1]), 'w'), separators=(',', ':'), sort_keys=True)
    print(len(its), 'exploradores;', len(out), 'recortados;', len(sem), 'sem rosto achado;', len(falta), 'sem foto local'); print('sem rosto:', ' '.join(sem)); print('falta:', ' '.join(falta))
    if len(sys.argv) > 2:
        from PIL import Image, ImageDraw
        os.makedirs(sys.argv[2], exist_ok=True)
        def folha(lista, nome, corta):
            C = 14; S = 105
            for n in range(0, len(lista), C * 9):
                F = Image.new('RGB', (C * S, 9 * (S + 12))); d = ImageDraw.Draw(F)
                for i, s in enumerate(lista[n:n + C * 9]):
                    im = Image.open(fotos[s]).convert('RGB'); w, h = im.size
                    x, y, l = corta(s, w, h); im = im.crop((int(x * w), int(y * h), int(x * w + l * w), int(y * h + l * w))).resize((S - 3, S - 3))
                    F.paste(im, (i % C * S, i // C * (S + 12))); d.text((i % C * S, i // C * (S + 12) + S - 2), s[:17], fill='white')
                F.save('%s/%s-%d.png' % (sys.argv[2], nome, n // (C * 9) + 1))
        folha(sorted(out), 'novo', lambda s, w, h: out[s])
        folha(sorted(sem), 'sem', lambda s, w, h: (max(0, (1 - h / w) / 2), 0, min(1, h / w)))
