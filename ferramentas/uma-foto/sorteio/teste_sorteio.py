"""Teste local, sem rede, das entradas 1.1.0 e 1.1.1. Uso, na raiz: python3 -B ferramentas/uma-foto/sorteio/teste_sorteio.py [pasta das telas] [visitas]
Reaproveita as funções de ../teste_entrada.py. As fotos que só existem no CDN do Webflow viram um quadro 3:2 com moldura (a rede daqui não abre o CDN)."""
import json, os, re, sys, collections
AQ = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.abspath(AQ + '../../..') + '/'
T = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sorteio-telas'; NV = int(sys.argv[2]) if len(sys.argv) > 2 else 1100; SO = sys.argv[3] if len(sys.argv) > 3 else '1234567'  # partes a rodar
VS = sys.argv[4].split(',') if len(sys.argv) > 4 else ['1.1.0', '1.1.1']
s = open(R + 'ferramentas/uma-foto/teste_entrada.py').read().split('with sync_playwright() as p:')[0]
s = s.replace("AQUI = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(AQUI)) + '/'", '')
exec(compile(s, 'teste_entrada', 'exec'))
LISTA = {v: json.load(open(f))['itens'] for v, f in (('1.1.0', R + 'v1/uma-foto/entrada-1.0.2.json'), ('1.1.1', AQ + '../caiaque-vs-lava/entrada-1.0.3.json'))}
TOTAL = {'1.1.0': 10, '1.1.1': 11}; RUINS = []
def diz(c, *a): RUINS.extend([] if c else [a]); print('ok    ' if c else 'FALHOU', *a, flush=True)
def pagina(v, pre=''):
    return f'<!doctype html><html lang="pt-BR" data-wf-page="64deae254b5dc28b31804315"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{BASE}</style><script src="{W}v1/tema/tema-1.1.37.js"></script></head><body>{VELHA}<script defer src="{W}v1/uma-foto/entrada-{v}.js"></script></body></html>'
def ctx(b, v, w=1440, h=900, tema='escuro', antes='', fotos=True, dpr=1):
    c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dpr)
    c.add_init_script(f"try{{localStorage.setItem('wasTema','{tema}')}}catch(e){{}};window.__cls=0;new PerformanceObserver(l=>l.getEntries().forEach(e=>window.__cls+=e.value)).observe({{type:'layout-shift',buffered:true}});" + antes)
    c.pedidos = []; js = open(AQ + f'entrada-{v}.js').read()
    def rota(r):
        u = r.request.url.split('?')[0]; k = {'access-control-allow-origin': '*'}
        if u.startswith(S): return r.fulfill(body=pagina(v) if 'one-photo' in u or 'uma-foto-uma-historia' in u else '<!doctype html><p>história</p>', content_type='text/html; charset=utf-8', headers={'cache-control': 'no-store'})  # no-store: sem bfcache, o caso difícil do Voltar
        if f'uma-foto/entrada-{v}.js' in u: return r.fulfill(body=js, content_type='text/javascript', headers=k)
        if '/leves/' in u or 'uploads-ssl' in u: c.pedidos.append((u, r.request.headers.get('priority', '')))
        if not fotos and ('/leves/' in u or 'uploads-ssl' in u): return r.abort()
        if 'uploads-ssl' in u: return r.fulfill(body=Q, content_type='image/jpeg')
        p = R + u[len(W):]
        if u.startswith(W) and os.path.isfile(p): return r.fulfill(path=p, content_type=TIPO[p.split('.')[-1]], headers=k)
        r.abort()
    c.route('**/*', rota); g = c.new_page(); g.err = []; g.on('pageerror', lambda e: g.err.append(str(e))); g.on('console', lambda m: g.err.append(m.text) if 'uma-foto' in m.text else None); return c, g
def vai(g, pre=''): g.goto(S + pre + '/world/one-photo-one-story')
ORD = "()=>[...document.querySelectorAll('.uf-h2 a')].map(a=>a.pathname.split('/').pop())"; LD = "()=>JSON.parse(document.querySelector('#uf-ld').textContent).mainEntity.itemListElement.map(x=>x.url.split('/').pop())"
# força um destaque: diz que todos os outros já apareceram
def forca(v, s): return "localStorage.setItem('wasUfVistas'," + json.dumps(json.dumps([x['s'] for x in LISTA[v] if x['s'] != s])) + ");"
ENQ = '''()=>{const c=document.querySelector('.uf-c'),f=c.querySelector('.uf-f').getBoundingClientRect(),i=c.querySelector('img'),b=c.querySelector('.uf-b').getBoundingClientRect(),C=c.getBoundingClientRect(),nr=i.naturalWidth/i.naturalHeight,cr=f.width/f.height,cont=getComputedStyle(i).objectFit=='contain';
const G=c.parentElement.getBoundingClientRect(),p=parseFloat(getComputedStyle(c.parentElement).paddingLeft);
return{corte:cont?0:+(1-Math.min(nr/cr,cr/nr)).toFixed(3),prop:+cr.toFixed(3),linha:Math.abs(C.width-(G.width-2*p))<1.5,foto:Math.round(f.width),vazio:Math.round(C.height-f.height),deitado:b.left>f.left+10,ok:i.complete&&i.naturalWidth>0}}'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for v in VS:
        n = TOTAL[v]; fixa = [x['s'] for x in LISTA[v]]
        print('=====', v); esp = NV / n
        # 1. cada foto no destaque: 4 larguras, 2 temas, 4 línguas
        if '1' in SO:
            pior = collections.defaultdict(list); falhas0 = len(RUINS); feitos = 0
            for w in (390, 768, 1040, 1440):
                for tema in ('escuro', 'claro'):
                    for x in fixa:
                        c, g = ctx(b, v, w, tema=tema, antes=forca(v, x))
                        for pre in ('', '/en', '/es', '/fr'):
                            vai(g, pre); g.wait_for_function("(()=>{const i=document.querySelector('.uf-c img');return i&&i.complete})()"); m = g.evaluate(MEDE); m.pop('jsonHtml'); e = g.evaluate(ENQ); o = g.evaluate(ORD); feitos += 1
                            ok = o[0] == x and sorted(o) == sorted(fixa) and g.evaluate(LD) == fixa and m['n'] == n and not m['vao'] and m['min'] >= 4.5 and not m['corta'] and m['lateral'] <= 0 and not m['velho'] and m['h1'] == 1 and m['lazy'] == 'e' + 'l' * (n - 1) and m['cls'] < .02 and m['alt'] and m['tema'] == tema and not g.err and e['linha'] and e['ok'] and abs(e['prop'] - 1.5) < .01 and (e['corte'] < .02 or x == 'porta-aberta-nas-alturas' and e['corte'] < .16)
                            if not ok: diz(False, 'destaque', x, w, tema, pre, m, e, g.err)
                            pior['AA'].append(m['min']); pior['cls'].append(m['cls']); pior['corte ' + x].append(e['corte']); pior[f'vazio {w}'].append(e['vazio'])
                            if pre == '' and (x in ('pedalando-na-agua', 'onca-pintada', 'porta-aberta-nas-alturas', 'uma-manha-especial', 'caiaque-vs-lava')): g.screenshot(path=f'{T}/{v}-{w}-{tema}-{x}.jpg', type='jpeg', quality=75)
                        if x == fixa[2]: tela(g, f'{v}-{w}-{tema}-inteira')
                        c.close()
            diz(len(RUINS) == falhas0, feitos, 'destaques conferidos: contraste mínimo', min(pior['AA']), '| cls máximo', max(pior['cls']), '| corte', {k[6:]: max(a) for k, a in pior.items() if k.startswith('corte') and max(a) > .001}, '| sobra vertical', {k: max(a) for k, a in pior.items() if k.startswith('vazio')})
        # 2. grade nas bordas das faixas
        if '2' in SO:
            for w in (320, 599, 600, 767, 991, 992, 1359, 1360, 1920, 2560):
                for pre in ('', '/en', '/es', '/fr'):
                    c, g = ctx(b, v, w, fotos=False); vai(g, pre); m = g.evaluate(MEDE); m.pop('jsonHtml')
                    if m['vao'] or m['corta'] or m['lateral'] > 0 or m['n'] != n: diz(False, 'grade', w, pre, m)
                    c.close()
        # 3. visitas de verdade, uma página aberta por visita, a mesma pessoa
        if '3' in SO:
            c, g = ctx(b, v, fotos=False); seq = []; pos = collections.Counter()
            for _ in range(NV): vai(g); o = g.evaluate(ORD); seq.append(o[0]); pos.update((s, i) for i, s in enumerate(o)); assert sorted(o) == sorted(fixa)
            k = collections.Counter(seq); print('   mesma pessoa,', NV, 'visitas:', dict(k))
            diz(max(k.values()) - min(k.values()) <= 1, 'equilíbrio: diferença entre a mais e a menos vista', max(k.values()) - min(k.values())); diz(all(a != d for a, d in zip(seq, seq[1:])), 'nunca repete em visitas seguidas'); diz(all(len(set(seq[i:i + n])) == n for i in range(0, NV - n + 1, n)), 'passa por todas antes de repetir')
            esp = NV / n; qui = sum((pos[(s, i)] - esp) ** 2 / esp for s in fixa for i in range(1, n)); diz(qui < (n * (n - 1)) * 1.45, 'posições 2 em diante: qui-quadrado', round(qui), 'para', n * (n - 1), 'casas'); c.close()
        # 4. pessoas novas (armazenamento limpo a cada visita) e navegador sem armazenamento
        if '4' in SO:
            SEM = "for(const k of ['localStorage','sessionStorage'])Object.defineProperty(window,k,{get(){throw new Error('bloqueado')}});"
            for rot, antes in (('pessoas novas', "localStorage.removeItem('wasUfVistas');"), ('sem armazenamento', SEM)):
                c, g = ctx(b, v, antes=antes, fotos=False); k = collections.Counter()
                for _ in range(NV): vai(g); k[g.evaluate(ORD)[0]] += 1
                q = sum((k[s] - esp) ** 2 / esp for s in fixa); print('  ', rot, dict(k)); diz(len(k) == n and q < 29.6 and not g.err, rot, 'qui-quadrado', round(q, 1), '(limite 29,6)', g.err[:2]); c.close()
        # 5. Voltar mantém a ordem e o lugar; recarregar e visita nova sorteiam; armazenamento estragado não derruba
        if '5' in SO:
            c, g = ctx(b, v, 390); vai(g); g.wait_for_timeout(300); o1 = g.evaluate(ORD); g.evaluate("scrollTo(0,1800)"); g.wait_for_timeout(300); y = g.evaluate('scrollY'); g.goto(S + '/historias/x'); g.go_back(); g.wait_for_timeout(600)
            diz(g.evaluate(ORD) == o1 and g.evaluate("performance.getEntriesByType('navigation')[0].type") == 'back_forward', 'Voltar mantém a ordem (sem bfcache); rolagem', y, '->', g.evaluate('scrollY')); diz(abs(g.evaluate('scrollY') - y) < 5, 'Voltar mantém o lugar');
            g.reload(); o2 = g.evaluate(ORD); diz(o2[0] != o1[0], 'recarregar traz outro destaque')
            g.evaluate("localStorage.setItem('wasUfVistas','{lixo');sessionStorage.setItem('wasUfOrdem','[1,2]')"); g.goto(S + '/x'); g.go_back(); diz(len(g.evaluate(ORD)) == n and not g.err, 'armazenamento estragado'); c.close()
        # 6. downloads: uma vez cada foto; só o destaque com pressa; e a ordem do teclado
        if '6' in SO:
            for w, dpr in ((390, 3), (1440, 1), (1440, 2)):
                c, g = ctx(b, v, w, dpr=dpr); vai(g); g.wait_for_timeout(500); ini = len(c.pedidos); d = g.evaluate("(()=>{const i=[...document.querySelectorAll('.uf-f img')];return [i[0].currentSrc,i.filter(x=>x.fetchPriority=='high').length]})()")
                g.evaluate("(async()=>{for(let y=0;y<document.body.scrollHeight;y+=300){scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}})()"); g.wait_for_timeout(500)
                base = [re.sub(r'-(480|960|1600)\.webp$', '', u) for u, _ in c.pedidos]; diz(len(base) == len(set(base)) == n and c.pedidos[0][0] == d[0] and d[1] == 1, f'downloads {w}@{dpr}x: {len(base)} fotos, {len(set(base))} diferentes; antes de rolar {ini}; a primeira é a do destaque'); c.close()
            c, g = ctx(b, v); vai(g); tab = []
            for _ in range(n): g.keyboard.press('Tab'); tab.append(g.evaluate("document.activeElement.pathname?.split('/').pop()"))
            vis = g.evaluate("()=>[...document.querySelectorAll('.uf-c')].map(e=>{const r=e.getBoundingClientRect();return[Math.round(r.top),Math.round(r.left),e.querySelector('a').pathname.split('/').pop()]}).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(x=>x[2])"); diz(tab == vis == g.evaluate(ORD), 'teclado = tela = leitor de tela'); c.close()
        # 7. primeira pintura: nenhum quadro mostra outra ordem depois de montada
        if '7' in SO:
            c, g = ctx(b, v, antes="window.__o=[];new MutationObserver(()=>{const o=[...document.querySelectorAll('.uf-h2 a')].map(a=>a.pathname).join();if(o&&__o.at(-1)!==o)__o.push(o)}).observe(document,{childList:true,subtree:true});"); vai(g); g.wait_for_timeout(900); diz(g.evaluate('__o.length') == 1 and g.evaluate('__cls') < .02, 'a ordem é montada uma vez só; cls', g.evaluate('__cls')); c.close()
            c, g = ctx(b, v, antes="const ce=Document.prototype.createElement;Document.prototype.createElement=function(t){if(t==='ul')throw new Error('teste');return ce.apply(this,arguments)};"); vai(g); g.wait_for_timeout(300); m = g.evaluate(MEDE); diz(not m['montou'] and m['velho'] and not m['ld'], 'se algo falhar, a página antiga continua'); c.close()
    b.close()
print('TUDO CERTO' if not RUINS else f'{len(RUINS)} FALHAS'); sys.exit(bool(RUINS))
