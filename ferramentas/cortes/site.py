# Site todo: gera v1/cards/rostos-<versão>.json, lido por v1/cards/rostos-1.0.0.js. Só entram fotos com rosto que algum quadro do site
# (1:1 até 2,4:1) cortaria. Capas de livro ficam de fora. Leva ~6 minutos. Uso: python3 ferramentas/cortes/site.py 1.0.1
# Valor: [largura/altura x100, rosto principal x0,y0,x1,y1, e (se houver mais gente) a caixa que pega todos], em % da foto.
# Chave: foto do Webflow = 8 primeiros + 6 últimos do id; v1/leves-h = "h" + código do fim do nome; recordes = "r:"; filmes = "f:"; series = "s:".
import json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rostos import RAIZ, rostos, corte, cv2
CX = (1, 1.333, 1.5, 1.6, 1.778, 1.95, 2.4)
# conferido nas fotos em 25/12/2026: pedra, coral e mapa que o detector tomou por rosto, e capas de livro fora da estante
NAO = ['mapa-c2-e25', 'lugar-srl-g1', 'ojos-del-salado-termas', 'raja-ampat-15-mini', 'frasassi-passarela', 'pinzon-estatua-palos', 'ltimo-lugar-da-terra', 'marcha-para-o-oeste',
 'rondon-uma-biografia', 'across-arctic-america', 'o-mar-e-minha-terra', 'faz-bom-marinheiro', 'duas-viagens-ao-brasil', 'onde-terminam-as-estradas', 'when-china-ruled', 'travels-in-west-africa',
 'arctic-adventure-freuchen', 'joseph-banks-a-life', 'undaunted-courage', 'capa-last-flight']
# rostos que o detector não acha (gravura, estátua, máscara de mergulho), marcados à mão na foto
MAO = {'6b1eeb2ef5ae49fdc4e2e94d': (.06, .27, .62, .9), '6b0855e64fe2db674f2f05a6': (.36, .19, .63, .5), '6b1ee8704d8162bf8033ec7a': (.48, .03, .59, .14), '6b0c6bde14f37875ea4eaaf5': (.29, .14, .68, .62),
 '6b08a7c062955729fdfea6ef': (.11, .1, .9, .72), '6b0855e89d23747cb9eb2e89': (.37, .1, .5, .25), '6b1eeb521f29302286e6e734': (.43, .2, .6, .36), '6b0855e55f93b80c34cea60f': (.24, .2, .86, .82),
 '6b09a9d8aa59617e92236939': (.28, .12, .72, .62), '6b0855d428773d41084b6cd3': (.34, .17, .57, .42), '6b254f27a6545eb19c4d44ec': (.32, .11, .51, .38), '6b15a6cfa8f082243e7de552': (.41, .12, .73, .54),
 '6b0855e08d8d265734a02ba8': (.42, .14, .78, .72), '6b0c6bde14f37875ea4eaafd': (.38, .18, .61, .4), '6b08561527c6d7df40224ba2': (.36, .29, .65, .58), '5cd4bbef6c861f94bacefe94': (.52, .1, .78, .42),
 '5cfd9b44982a7429d5f27f83': (.42, .04, .62, .3), '5d065b45851892f519fd4c0c': (.4, .3, .7, .75)}

def menores(pasta):
    m = {}
    for f in sorted(os.listdir(os.path.join(RAIZ, pasta))):
        x = re.match(r'(.+?)-(480|800|960|1280|1600)\.webp$', f)
        if x and (x[1] not in m or int(x[2]) < m[x[1]][0]): m[x[1]] = (int(x[2]), f)
    return {k: os.path.join(RAIZ, pasta, v[1]) for k, v in m.items()}

def listas():
    ind = json.load(open(os.path.join(RAIZ, 'v1/busca/indice.json')))['itens']
    livro = {e['i'].split('/')[-1][:24] for e in ind if e.get('i') and e['p'].startswith('/indicacoes-de-literatura')}
    for k, p in menores('v1/leves').items():
        if re.match(r'[0-9a-f]{24}(?![0-9a-f])', k) and k[:24] not in livro: yield k[:8] + k[18:24], k, p
    for k, p in menores('v1/leves-h').items():
        m = re.search(r'-([0-9a-f]{5,8})$', k)
        yield ('h' + m[1] if m else 'n:' + k), k, p
    for letra, pasta in (('r', 'v1/recordes/img'), ('f', 'v1/filmes/capas'), ('s', 'v1/series/cards')):
        for k, p in menores(pasta).items(): yield letra + ':' + k, k, p

def linha(r, bs):
    c = lambda b: [round(100 * v) for v in b]; a = [round(100 * r)] + c(bs[0])
    g = c((min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)))
    return a + g if g != a[1:] else a

if __name__ == '__main__':
    destino = os.path.join(RAIZ, 'v1/cards/rostos-%s.json' % sys.argv[1])
    if os.path.exists(destino): sys.exit('já existe: ' + destino)
    cv2.setNumThreads(1); out, n = {}, collections.Counter(); nao = set()
    for ch, k, p in listas():
        x = [t for t in NAO if t in k]
        if x: nao.update(x); continue
        a = rostos(p); n['fotos'] += 1
        if not a: continue
        r, bs = a
        if k[:24] in MAO: bs = [MAO[k[:24]]]; n['mao'] += 1
        if not bs: continue
        n['com rosto'] += 1
        if any(corte(r, bs, c) > .05 for c in CX) or corte(r, bs, 1, 0) > .05 or corte(r, bs, 1, 15) > .05:
            if ch in out: n['chave repetida'] += 1; continue
            out[ch] = linha(r, bs)
    json.dump(out, open(destino, 'w'), separators=(',', ':'))
    print(dict(n), 'no arquivo:', len(out), os.path.getsize(destino), 'bytes; NAO sem uso:', set(NAO) - nao)
