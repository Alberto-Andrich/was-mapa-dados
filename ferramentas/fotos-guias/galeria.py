"""Põe a Galeria no corpo dos guias, nas 4 línguas, com as fotos aprovadas (24/12/2026). Roda no GitHub Actions (fotos-guias-gravar.yml), que tem o segredo WEBFLOW_TOKEN_CMS.
Uso: python3 galeria.py teste|gravar|desfazer 01        (GUIAS="petra venice" faz só esses; LIMITE=5 faz os 5 primeiros que faltam)
     python3 galeria.py teste 01 --local corpos.json saida.json   (sem rede: corpos.json = {slug: {pt, en, es, fr}})
Mesmo formato dos guias que já têm galeria: <section id="galeria"> logo antes de "Fontes e créditos", com ds-gal, ds-gal-fig, ds-gal-img e dw-cap.
Lê o corpo atual na hora, muda um guia por vez, confere e segue. O resto do corpo fica igual, letra por letra. As 4 línguas entram juntas, ou nenhuma.
Guia com galeria: a que este script pôs no mesmo lote (marca data-fg) é TROCADA pela nova, no mesmo lugar, sem precisar desfazer; se já for igual, é pulada. Galeria feita à mão, ou de outro lote, nunca é tocada.
Mosaico sempre completo (regra do Alberto): estilo(n) escolhe as colunas pelo número de fotos. 2 = 2; 3 = 3; 4 = 2 x 2; 5 = 3 + 2; celular = 1 coluna.
desfazer: tira só a seção que este script pôs (marca data-fg), sem voltar o resto do corpo a uma versão velha.
Backup: backup-webflow/fotos-guias/<modo>-lote-NN-<data-hora>.json.gz, no formato que ferramentas/cms/gravar.py grava de volta. Depois, publicar só o espelho."""
import sys; sys.dont_write_bytecode = True
import gzip, html, json, os, re, sys, time, urllib.error, urllib.request
import base as B
COL = '6b0837c81c01a8c7356ac72e'; LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
TOK = os.environ.get('WEBFLOW_TOKEN_CMS', ''); MAXIMO = 60000  # o maior corpo de hoje tem 57.745 letras
H = {'pt': 'Galeria', 'en': 'Gallery', 'es': 'Galería', 'fr': 'Galerie'}
NOTA = {'pt': 'As fotos foram reduzidas, e a miniatura pode estar cortada. Abra a foto para ver inteira. O original está no link do crédito.', 'en': 'The photos were resized, and the thumbnail may be cropped. Open a photo to see all of it. The original is at the link in the credit.',
        'es': 'Las fotos se redujeron, y la miniatura puede estar recortada. Abra la foto para verla entera. El original está en el enlace del crédito.', 'fr': 'Les photos ont été réduites, et la vignette peut être recadrée. Ouvrez la photo pour la voir en entier. L’original se trouve au lien du crédit.'}
CRED = re.compile(r'<section\b[^>]*\bid=(["\'])creditos\1[^>]*>'); TEM = re.compile(r'\bds-gal\b|\bid=["\']galeria["\']'); NOSSA = re.compile(r'<section id="galeria" class="[^"]*" data-fg="\d\d">.*?</section>', re.S)
e = lambda t: html.escape(t, quote=False); a = lambda t: html.escape(t, quote=True)

def figura(z, l):
    u = B.W + z['chave']; lic = e(z['lic'][l])
    if z['lic_url']: lic = f'<a href="{a(z["lic_url"])}" class="dw-link" target="_blank" rel="license noopener">{lic}</a>'
    # sizes de 1200 no computador: a foto ampliada usa a mesma cópia, então precisa ser a grande; no celular basta a de 800
    ss = f'srcset="{u}-800.webp {z["w800"]}w, {u}-1600.webp {z["w"]}w" sizes="(max-width: 767px) 100vw, 1200px" ' if z['w'] > z['w800'] else ''
    return (f'<figure class="ds-gal-fig"><img src="{u}-1600.webp" {ss}width="{z["w"]}" height="{z["h"]}" alt="{a(z["alt"][l])}" class="ds-gal-img" loading="lazy" decoding="async" style="object-position:{z["fx"]}% {z["fy"]}%">'
            f'<figcaption class="dw-cap">{e(z["alt"][l])}. {B.FOTO[l]}{e(z["autor"])}, {lic}, {B.VIA[l]} <a href="https://commons.wikimedia.org/wiki/{a(z["fp"])}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>')

def estilo(q):
    """CSS da seção para q fotos: grade de 6 colunas, com toda linha cheia. O CSS do site (classes do Designer) põe 3 colunas; os três ids e o !important passam na frente dele.
    Fotos em 3:2, cortadas pelo object-position de cada uma. Numa linha de 2 depois de uma de 3, a proporção mais larga deixa as duas linhas com quase a mesma altura.
    A última regra escurece a legenda no tema claro: a cor padrão dá 4,46 de contraste neste fundo, e o mínimo é 4,5"""
    g = '#galeria#galeria#galeria '; f = f'{g}.ds-gal-fig'; larga = ''
    if q == 1: vao, larga = 6, f'{g}.ds-gal-img{{aspect-ratio:2/1}}'
    elif q in (2, 4): vao = 3
    else:
        vao = 2; r = {0: 0, 2: 2, 1: 4}[q % 3]   # quantas do fim vão de 2 em 2
        if r: larga = f'{f}:nth-last-child(-n+{r}){{grid-column:span 3!important}}{f}:nth-last-child(-n+{r}) .ds-gal-img{{aspect-ratio:9/4}}'
    return (f'<style>{g}.ds-gal{{display:grid!important;grid-template-columns:minmax(0,1fr)!important;gap:24px 16px!important;align-items:start}}'
            f'{f}{{margin:0!important;width:auto!important;max-width:none!important;min-width:0}}'
            f'{g}.ds-gal-img{{display:block;width:100%!important;height:auto!important;max-height:none!important;aspect-ratio:3/2;object-fit:cover!important}}'
            f'@media(min-width:768px){{{g}.ds-gal{{grid-template-columns:repeat(6,minmax(0,1fr))!important}}{f}{{grid-column:span {vao}!important}}{larga}}}'
            f'html[data-tema=claro] {g}.dw-cap{{color:#545d68!important}}</style>')

def secao(fotos, l, cred, n):
    """cor de fundo contrária à de Fontes e créditos, como nos outros guias"""
    c = 'dw-section' if 'ds-sec-alt' in cred else 'ds-sec-alt'
    return (f'<section id="galeria" class="{c}" data-fg="{n}">{estilo(len(fotos))}<div class="dw-wrap"><h2 class="dw-h2">{H[l]}</h2><div class="ds-gal">'
            + ''.join(figura(z, l) for z in fotos) + f'</div><p class="dw-small">{NOTA[l]}</p></div></section>')

def poe(b, fotos, l, n):
    """(corpo novo, None) ou (None, motivo). A galeria deste script e deste lote sai, e a nova entra no mesmo lugar"""
    velho = b; v = NOSSA.findall(b)
    if len(v) == 1 and f' data-fg="{n}">' in v[0]: b = b.replace(v[0], '', 1)
    if TEM.search(b): return None, 'já tem galeria que não é deste lote'
    m = CRED.findall(b)
    if len(m) != 1: return None, f'{len(m)} seções de créditos'
    m = CRED.search(b); s = secao(fotos, l, m[0], n); novo = b[:m.start()] + s + b[m.start():]
    if novo.replace(s, '', 1) != b: return None, 'conferência do corpo falhou'
    if novo == velho: return None, 'já tem esta mesma galeria'
    if len(novo) > MAXIMO: return None, f'corpo ficaria com {len(novo)} letras'
    return novo, None

def tira(b, *_):
    m = NOSSA.findall(b)
    return (None, 'sem galeria deste script') if len(m) != 1 else (b.replace(m[0], '', 1), None)

def api(metodo, caminho, corpo=None):
    for t in range(6):
        q = urllib.request.Request('https://api.webflow.com/v2' + caminho, method=metodo, data=json.dumps(corpo).encode() if corpo is not None else None,
                                   headers={'Authorization': 'Bearer ' + TOK, 'accept': 'application/json', 'content-type': 'application/json'})
        try:
            with urllib.request.urlopen(q, timeout=120) as r: d = json.loads(r.read() or b'{}'); time.sleep(1.05); return d
        except urllib.error.HTTPError as x:
            if x.code == 404 and metodo == 'GET': time.sleep(1.05); return None
            if x.code == 429 or x.code >= 500: time.sleep(10 * (t + 1)); continue
            raise RuntimeError(f'{metodo} {caminho}: HTTP {x.code} {x.read()[:400]}')
        except (urllib.error.URLError, TimeoutError, ConnectionError): time.sleep(10 * (t + 1))
    raise RuntimeError('muitas tentativas: ' + caminho)
def le(i): return {l: api('GET', f'/collections/{COL}/items/{i}?cmsLocaleId={c}') for l, c in LOC.items()}

def main():
    modo, n = (sys.argv + ['', ''])[1], B.lote((sys.argv + ['', '', ''])[2])
    if modo not in ('teste', 'gravar', 'desfazer'): raise SystemExit('modo: teste, gravar ou desfazer')
    local = sys.argv[4:6] if '--local' in sys.argv else None
    if local and modo == 'gravar': raise SystemExit('--local só com teste ou desfazer')
    if not local and not TOK: raise SystemExit('falta o segredo WEBFLOW_TOKEN_CMS')
    p = os.path.join(B.D, 'escolhidas', f'mapa-lote-{n}.json')
    if not os.path.exists(p): raise SystemExit(f'falta aprovar: olhar conferencia/lote-{n} e rodar aprovar.py {n}')
    A = B.J(p); so = set(os.environ.get('GUIAS', '').split()); lim = int(os.environ.get('LIMITE') or 0) or 10 ** 6
    if so - set(A): raise SystemExit('não estão no lote aprovado: ' + ' '.join(so - set(A)))
    ids = {s: i for i, s in B.J(os.path.join(B.RAIZ, 'ferramentas', 'guias', 'ids.json')).items()}; C = B.J(local[0]) if local else None
    bk = os.path.join(B.RAIZ, 'backup-webflow', 'fotos-guias', f'{modo}-lote-{n}-{time.strftime("%Y-%m-%d-%H%M%S")}.json.gz'); antes = []; saida = {}; feitos = 0; ruins = 0
    for s, fotos in A.items():
        if so and s not in so: continue
        if feitos >= lim: break
        try:
            if local: it = {l: {'fieldData': {'slug': s, 'corpo': b}} for l, b in C.get(s, {}).items()}
            elif s not in ids: print('PULEI', s, 'sem id em ferramentas/guias/ids.json'); ruins += 1; continue
            else: it = le(ids[s])
            motivo = None; novo = {}
            for l in B.LG:
                x = it.get(l); b = ((x or {}).get('fieldData') or {}).get('corpo')
                if not b: motivo = f'{l}: sem corpo'
                elif x['fieldData'].get('slug') not in (s, None): motivo = f"{l}: o id é de outro guia ({x['fieldData'].get('slug')})"
                elif x.get('isDraft') or x.get('isArchived'): motivo = f'{l}: rascunho ou arquivado'
                else: novo[l], motivo = poe(b, fotos, l, n) if modo != 'desfazer' else tira(b)
                if motivo: motivo = motivo if motivo.startswith(l + ':') else f'{l}: {motivo}'; break
            if motivo: print('PULEI', s, motivo, flush=True); ruins += 'já tem' not in motivo and 'sem galeria' not in motivo; continue
            if local: saida[s] = novo
            else:
                antes += [{'id': ids[s], 'cmsLocaleId': LOC[l], 'fieldData': {'corpo': it[l]['fieldData']['corpo']}} for l in B.LG]
                os.makedirs(os.path.dirname(bk), exist_ok=True)
                with gzip.open(bk + '.novo', 'wt', encoding='utf-8') as g: json.dump({'colecao': COL, 'itens': antes}, g, ensure_ascii=False)
                os.replace(bk + '.novo', bk)  # o backup existe antes de qualquer mudança
                if modo != 'teste':
                    api('PATCH', f'/collections/{COL}/items', {'items': [{'id': ids[s], 'cmsLocaleId': LOC[l], 'isDraft': False, 'fieldData': {'corpo': novo[l]}} for l in B.LG]})
                    dif = [l for l, x in le(ids[s]).items() if ((x or {}).get('fieldData') or {}).get('corpo') != novo[l]]
                    if dif: raise RuntimeError(f'{s}: gravado, mas o corpo voltou diferente em {dif}. PAREI para alguém olhar')
            feitos += 1; print('ok', s, len(fotos), 'fotos', 'TROCADA' if modo != 'desfazer' and any(TEM.search(it[l]['fieldData']['corpo']) for l in B.LG) else '', {l: len(novo[l]) for l in B.LG}, flush=True)
        except RuntimeError as x: print('PAREI:', x, flush=True); ruins += 1; break
    if local: json.dump(saida, open(local[1], 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'fim {modo}: {feitos} guias, {ruins} com problema', flush=True); return 1 if ruins else 0
if __name__ == '__main__': sys.exit(main())
