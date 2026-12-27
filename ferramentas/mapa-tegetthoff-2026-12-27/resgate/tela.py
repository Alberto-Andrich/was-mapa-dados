"""Capturas do mapa v112, do globo 1.8.8 e da linha 1.10.4 (pt, claro e escuro, 1440 e 390), com os arquivos do repo. Reaproveita a página de teste de ../mapa/teste_tela.py.
Uso: MAPLIBRE=<dist do maplibre-gl 5.24.0> python3 -B tela.py <pasta> [mapa|globo|linha]"""
import os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); f = AQ + '/../mapa/teste_tela.py'; s = open(f, encoding='utf8').read(); g_ = {'__file__': os.path.abspath(f), '__name__': 'x'}
exec(compile(s[:s.index('with sync_playwright()')], f, 'exec'), g_); abre, T, SO, sp = (g_[k] for k in ('abre', 'T', 'SO', 'sync_playwright')); JS = ('v112', '1.8.8', '1.10.4'); NOME = 'A descoberta da Terra de Francisco José'
def busca(g, q, n):
    g.evaluate("q=>{const i=document.querySelector('#busca');i.value=q;i.dispatchEvent(new Event('input'))}", q); g.wait_for_timeout(500)
    g.evaluate("n=>[...document.querySelectorAll('#resultados button')].find(b=>b.innerText.includes(n)).click()", n); g.wait_for_selector('.rt-par li', state='attached', timeout=20000); g.wait_for_timeout(7000)
with sp() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or '/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'])
    for tema in ('claro', 'escuro'):
        for w in (1440, 390):
            z = f'{tema}-{w}'
            if SO in ('', 'mapa'):
                c, g, er, falta = abre(b, 'pt', tema, w, 'mapa', '?semtutorial=1', JS); g.wait_for_selector('#cam-RM', state='attached', timeout=90000); g.wait_for_timeout(2500)
                busca(g, 'tegetthoff', NOME); g.screenshot(path=f'{T}/mapa-{z}-rota.png')
                g.evaluate("()=>document.querySelectorAll('.rt-par button')[3].click()"); g.wait_for_timeout(3500); g.screenshot(path=f'{T}/mapa-{z}-resgate.png')
                busca(g, 'vostok', 'Vostok e Mirny'); x = g.evaluate("()=>document.querySelectorAll('.rt-par li')[7].innerText"); assert 'À vista do continente' in x and '27 jan. 1820' in x, x
                g.evaluate("()=>document.querySelectorAll('.rt-par button')[7].click()"); g.wait_for_timeout(3500); g.screenshot(path=f'{T}/mapa-{z}-bellingshausen.png'); print('mapa', z, er, sorted(set(falta)), flush=True); assert not er; c.close()
            if SO in ('', 'globo'):
                for k, f in (('tegetthoff', 'x-payer-tegetthoff'), ('n53', 'n53')):
                    c, g, er, falta = abre(b, 'pt', tema, w, 'globo', f'?modo=tempo&fato={f}', JS); g.wait_for_selector('.wt-card', state='visible', timeout=120000); g.wait_for_timeout(4000)
                    g.evaluate("()=>{const b=[...document.querySelectorAll('button,a')].find(b=>/^Pular o tutorial/.test(b.textContent.trim()));b&&b.click()}"); g.wait_for_timeout(9000); x = g.evaluate("()=>document.querySelector('.wt-card').innerText"); assert (NOME if k != 'n53' else 'muito gelo perto da Antártida') in x, x
                    g.screenshot(path=f'{T}/globo-{z}-{k}.png'); print('globo', k, z, er, sorted(set(falta)), flush=True); assert not er; c.close()
            if SO in ('', 'linha'):
                for k, f in (('tegetthoff', 'x-payer-tegetthoff'), ('n53', 'n53')):
                    c, g, er, falta = abre(b, 'pt', tema, w, 'linha', f'#lt-{f}', JS); g.wait_for_selector('.wlt-card', timeout=60000); g.wait_for_timeout(4500); x = g.evaluate("()=>document.querySelector('.wlt-card').innerText"); assert (NOME if k != 'n53' else 'muito gelo perto da Antártida') in x, x
                    g.screenshot(path=f'{T}/linha-{z}-{k}.png'); print('linha', k, z, er, sorted(set(falta)), flush=True); assert not er; c.close()
    b.close()
