"""Confere os doze perfis desta pasta sem gravar nada e sem rede. Na raiz: python3 -B ferramentas/pessoas-das-reportagens-2026-12-29/conferir.py [nome ...]
Mesmas regras de lote.confere e de exploradores-16/montar.py, mais: título até 60 letras, descrição de 120 a 155, anos do texto iguais nas 4 línguas."""
import copy, importlib.util, json, os, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(B, '../..'))
sys.path[:0] = [B, R + '/ferramentas/exploradores', R + '/ferramentas/fotos-leves', R + '/ferramentas/exploradores-16-2026-12-27']
import gerar, lote
LG = lote.LG; ORDEM = ['kimeu', 'maryleakey', 'morize', 'price', 'walcott', 'brown', 'janssen', 'clack', 'sullivan', 'lambton', 'angrita', 'yeda']
def carrega(nomes=ORDEM):
    out = {}
    for n in nomes:
        p = f'{B}/{n}.py'
        if not os.path.exists(p): continue
        s = importlib.util.spec_from_file_location('dd_' + n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); out[n] = m.P
    return out
def confere(Ps):
    er = []; busca = {x['p'] for x in lote.le(R + '/v1/busca/indice.json')['itens']} | {'/explorers/' + P['slug'] for P in Ps.values()}
    for n, P in Ps.items():
        e = lambda t: er.append(f'{n}: {t}')
        if lote.CATS.get(P['cat_id']) != P['categorias'].split(',')[0].strip(): e('categoria principal')
        for c in P['categorias'].split(','):
            if c.strip() not in lote.CATS.values(): e('categoria desconhecida ' + c)
        if P['pais_principal'] not in re.findall(r'[a-z]{2}', P['paises']): e('país principal')
        if len(P['creditos']) != 2: e('esperava 2 fotos')
        if sum(1 for s in P['secoes'] if s.get('foto')) != 1 or sum(1 for s in P['secoes'] if s.get('stats')) != 1: e('1 seção com foto e 1 com números')
        for cam, o in lote.textos(P):
            pt = [o['pt']] if isinstance(o['pt'], str) else o['pt']
            for l in LG:
                xs = [o[l]] if isinstance(o[l], str) else o[l]
                if not isinstance(xs, (list, tuple)) or len(xs) != len(pt): e(f'{cam} {l}: tamanho'); continue
                if '.mapa.spec' in cam: continue
                for i, x in enumerate(xs):
                    if not isinstance(x, str) or not x.strip(): e(f'{cam} {l}: vazio'); continue
                    if re.search("—|  |<|'| – ", x): e(f'{cam} {l}: travessão, espaço duplo, etiqueta ou apóstrofo reto: {x[:70]}')
                    if l == 'fr' and re.search(r'[^\s\u00a0][;:?!»](?!\d)|«[^\s\u00a0]', re.sub(r'\[\[|\]\]|https?://\S+', '', x)): e(f'{cam} fr: espaço antes de sinal: {x[:70]}')
                    if l == 'es' and x.count('?') != x.count('¿'): e(f'{cam} es: interrogação')
                    for u in re.findall(r'\|([^\]]+)\]\]', x):
                        if u not in busca: e(f'link sem página {u}')
                    if sorted(re.findall(r'\|([^\]]+)\]\]', x)) != sorted(re.findall(r'\|([^\]]+)\]\]', pt[i])): e(f'{cam}.{i} {l}: links diferentes')
                    an = lambda s: sorted(set(re.findall(r'(?<!\d)1[5-9]\d\d(?!\d|[.,]\d)|(?<!\d)20[0-2]\d(?!\d|[.,]\d)', s)))
                    if an(x) != an(pt[i]): e(f'{cam}.{i} {l}: anos {an(x)} x pt {an(pt[i])}')
        for _, u in P['botoes']:
            if u not in busca: e('botão ' + u)
        for l in LG:
            if len(P['seo_t'][l]) > 60: e(f"seo_t {l}: {len(P['seo_t'][l])}")
            if not 120 <= len(P['seo_d'][l]) <= 155: e(f"seo_d {l}: {len(P['seo_d'][l])}")
            fd = gerar.field_data(copy.deepcopy(P), l, 'https://x/a.webp', 'https://x/b.webp', 'https://x/m.svg', None)
            m = re.search(r"<script type='application/ld\+json'>(.*?)</script>", fd['corpo']); json.loads(m[1])
    return er
if __name__ == '__main__':
    Ps = carrega(sys.argv[1:] or ORDEM); er = confere(Ps)
    for n, P in Ps.items():
        print(n, P['slug'], {l: sum(len(re.sub(r'\|[^\]]*\]\]', '', ' '.join(s['ps'][l])).split()) for s in P['secoes']) for l in LG}, 'título', [len(P['seo_t'][l]) for l in LG], 'descrição', [len(P['seo_d'][l]) for l in LG])
    print('\n'.join(er) or 'sem erros')
