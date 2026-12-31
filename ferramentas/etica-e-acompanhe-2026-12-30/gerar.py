"""Monta os embeds de "Ética e Transparência" (pt) e "Acompanhe a WAS" (pt, en, es, fr) e o PDF para o advogado (30/12/2026).
  python3 -B gerar.py            -> html-*.html
  python3 -B gerar.py pdf        -> também o PDF, em /home/claude/etica/
O texto vem dos .md desta pasta: mudar lá, nunca no html. Não grava no Webflow, não publica, não usa git."""
import html, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); LG = ('pt', 'en', 'es', 'fr')
FORA = '/home/claude/etica/'
E = lambda t: html.escape(t, quote=False)
def sv(d): return f'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{d}</svg>'
IC = {
 'fontes': sv('<path d="M24 13c-5-4-11-5-18-5v28c7 0 13 1 18 5 5-4 11-5 18-5V8c-7 0-13 1-18 5z"/><path d="M24 13v28"/>'),
 'ia': sv('<rect x="12" y="12" width="24" height="24" rx="3"/><path d="M19 5v7M29 5v7M19 36v7M29 36v7M5 19h7M5 29h7M36 19h7M36 29h7"/><path d="M19 28v-6M24 28v-8M29 28v-4"/>'),
 'confere': sv('<circle cx="21" cy="21" r="14"/><path d="M31 31l11 11M15 21l4.5 4.5L27 17"/>'),
 'publica': sv('<rect x="5" y="8" width="38" height="32" rx="3"/><path d="M5 17h38M11 12.5h.1M16 12.5h.1M12 24h14M12 31h10M31 24h6v8h-6z"/>'),
 'voce': sv('<path d="M6 8h36v24H24l-10 9v-9H6z"/><path d="M24 14v9M24 27.500v.1"/>'),
 'newsletter': sv('<rect x="5" y="10" width="38" height="28" rx="3"/><path d="M6 13l18 14 18-14"/>'),
 'instagram': sv('<rect x="7" y="7" width="34" height="34" rx="9"/><circle cx="24" cy="24" r="8"/><path d="M33.500 14.500h.1"/>'),
 'youtube': sv('<rect x="4" y="11" width="40" height="27" rx="7"/><path d="M20 18.500v12l10-6z"/>'),
 'rss': sv('<path d="M9 22a17 17 0 0 1 17 17M9 9a30 30 0 0 1 30 30"/><circle cx="11.500" cy="36.500" r="2.500"/>')}

CSS = '''<style>
.wet{--f:#000;--c:#14181d;--t:#fff;--s:#d3d6da;--l:#3a4049;--v:#ff6b61;--k:#ffb4ab;box-sizing:border-box;width:100%;margin:0;padding:44px 0 72px!important;background:var(--f)!important;color:var(--t);font:400 18px/1.6 Lato,"Open Sans",system-ui,sans-serif;text-align:left}
html[data-tema="claro"] .wet{--f:#f7f5f0;--c:#fff;--t:#1a1d21;--s:#3c444f;--l:#cfc9bc;--v:#b90000;--k:#7a0d0d}
.wet *,.wet *::before,.wet *::after{box-sizing:border-box}
.wet .wet-w{max-width:1200px;margin:0 auto;padding:0 32px}
.wet :is(h2,h3,p,ul,ol,li,dl,dt,dd,figure,figcaption){margin:0;padding:0;border:0;background:none;color:inherit;letter-spacing:0;text-transform:none;text-align:left}
.wet :is(ul,ol){list-style:none}
.wet .wet-t{max-width:760px;margin:0 auto}
.wet .wet-t .dw-h2{margin:44px 0 12px!important;font:700 26px/1.25 Montserrat,system-ui,sans-serif!important;color:var(--t)!important;text-wrap:balance;scroll-margin-top:110px}
.wet .wet-t .dw-p,.wet .wet-t li{margin:0 0 14px!important;font:400 18px/1.6 Lato,"Open Sans",system-ui,sans-serif!important;color:var(--t)!important;text-wrap:pretty}
.wet .wet-t li{position:relative;padding-left:26px!important}
.wet .wet-t ul li::before{content:"";position:absolute;left:4px;top:.62em;width:8px;height:8px;background:#b90000}
.wet .wet-t ol{counter-reset:p}.wet .wet-t ol li{counter-increment:p;padding-left:48px!important;min-height:34px;padding-top:2px!important}
.wet .wet-t ol li::before{content:counter(p);position:absolute;left:0;top:0;width:34px;height:34px;display:grid;place-items:center;background:#b90000;color:#fff;font:700 17px/1 Montserrat,system-ui,sans-serif}
.wet .wet-t .dw-link{color:var(--t)!important;text-decoration:underline!important;text-decoration-color:var(--v)!important;text-decoration-thickness:2px!important;text-underline-offset:4px;overflow-wrap:anywhere}
.wet mark{padding:1px 6px;background:#ffd58a;color:#1a1d21;font-weight:700}
.wet :is(a,button,input):focus-visible{outline:3px solid var(--k)!important;outline-offset:3px;border-radius:2px}
.wet .wet-h{margin:0 0 30px!important;font:700 30px/1.2 Montserrat,system-ui,sans-serif!important;color:var(--t)!important;text-wrap:balance}
.wet svg{display:block;width:100%;height:100%;max-width:none}
.wet .wet-i{display:grid;place-items:center;flex:none;width:60px;height:60px;padding:12px;background:#b90000;color:#fff}
.wet .wet-n{max-width:760px;margin:26px auto 0!important;padding:14px 0 14px 18px!important;border-left:4px solid var(--v)!important;font-size:17px!important;line-height:1.5!important;color:var(--s)!important}
/* esquema 1: cinco passos */
.wet .wet-p{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0 34px}
.wet .wet-p>li{position:relative;grid-row:1;padding:20px 18px 22px!important;background:var(--c);border:1px solid var(--l)}
.wet .wet-p>li:not(.wet-v):not(:nth-child(5))::after{content:"";position:absolute;left:calc(100% + 9px);top:42px;width:13px;height:13px;border:solid var(--v);border-width:3px 3px 0 0;transform:rotate(45deg)}
.wet .wet-p h3{margin:16px 0 6px!important;font:700 18px/1.25 Montserrat,system-ui,sans-serif!important;color:var(--t)!important}
.wet .wet-p p{font-size:16px!important;line-height:1.45!important;color:var(--s)!important}
.wet .wet-p>.wet-v{grid-row:2;grid-column:3/6;height:46px;margin:0 calc(10% - 7px)!important;padding:0!important;background:none;border:solid var(--v);border-width:0 3px 3px 3px;margin-top:8px!important}
.wet .wet-v::before{content:"";position:absolute;left:-9px;top:0;width:13px;height:13px;border:solid var(--v);border-width:3px 0 0 3px;transform:rotate(45deg)}
.wet .wet-v span{position:absolute;left:50%;bottom:-3px;transform:translate(-50%,50%);padding:0 12px;background:var(--f);font:600 15px/1.3 Montserrat,system-ui,sans-serif;color:var(--t);white-space:nowrap}
/* esquema 2: quatro caminhos */
.wet .wet-o{position:relative;display:grid;place-items:center;width:104px;height:56px;margin:0 auto;background:#b90000;color:#fff;font:800 22px/1 Montserrat,system-ui,sans-serif;letter-spacing:.06em}
.wet .wet-r{position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 24px;margin-top:28px!important;padding-top:34px!important}
.wet .wet-r::before{content:"";position:absolute;top:-28px;left:calc(50% - 1.5px);height:28px;width:3px;background:var(--v)}
.wet .wet-r::after{content:"";position:absolute;top:0;left:calc(12.5% - 9px);right:calc(12.5% - 9px);height:3px;background:var(--v)}
.wet .wet-r>li{position:relative;display:flex;flex-direction:column;padding:22px 20px 20px!important;background:var(--c);border:1px solid var(--l)}
.wet .wet-r>li::before{content:"";position:absolute;top:-34px;left:calc(50% - 1.5px);width:3px;height:28px;background:var(--v)}
.wet .wet-r>li::after{content:"";position:absolute;top:-19px;left:calc(50% - 6.5px);width:13px;height:13px;border:solid var(--v);border-width:0 3px 3px 0;transform:rotate(45deg)}
.wet .wet-q{display:flex;align-items:center;gap:14px}.wet .wet-q h3{font:700 20px/1.2 Montserrat,system-ui,sans-serif!important;color:var(--t)!important}
.wet .wet-r dl{margin:16px 0 18px!important}.wet .wet-r dt{margin-top:10px!important;font:700 13px/1.3 Montserrat,system-ui,sans-serif!important;color:var(--v)!important}.wet .wet-r dd{font-size:17px!important;line-height:1.4!important;color:var(--t)!important}
.wet .wet-b{display:flex;align-items:center;justify-content:center;min-height:46px;margin-top:auto;padding:8px 18px;border:2px solid #b90000!important;border-radius:3px;background:#b90000!important;color:#fff!important;font:700 16px/1.2 Montserrat,system-ui,sans-serif!important;text-align:center;text-decoration:none!important;cursor:pointer}
.wet .wet-c{display:flex;gap:10px;margin:20px 0 8px}
.wet .wet-c input{flex:1;min-width:0;height:50px;margin:0;padding:0 14px;border:1px solid var(--l);border-radius:3px;background:var(--c);color:var(--t);font:400 17px/1 Lato,system-ui,sans-serif;text-overflow:ellipsis}
.wet .wet-c .wet-b{margin:0;min-height:50px;white-space:nowrap}
.wet .wet-a{min-height:26px;font-size:16px!important;color:var(--s)!important}
@media (hover:hover){.wet .wet-b:hover{background:#8f0000!important;border-color:#8f0000!important}}
@media (max-width:991px){
.wet .wet-w{padding:0 24px}
.wet .wet-p{grid-template-columns:minmax(0,1fr) 34px;gap:26px 0}
.wet .wet-p>li{grid-column:1;grid-row:auto;display:grid;grid-template-columns:48px minmax(0,1fr);gap:0 16px;padding:16px!important}
.wet .wet-p>li:not(.wet-v) .wet-i{grid-row:1/3;width:48px;height:48px;padding:9px}
.wet .wet-p h3{margin:0 0 4px!important}
.wet .wet-p>li:not(.wet-v):not(:nth-child(5))::after{left:33px;top:calc(100% + 3px);transform:rotate(135deg)}
.wet .wet-p>.wet-v{display:block;grid-column:2;grid-row:3/6;height:auto;margin:40px 8px 40px 6px!important;border-width:3px 3px 3px 0}
.wet .wet-v::before{left:-1px;top:-8px;transform:rotate(-45deg)}
.wet .wet-v span{left:auto;right:-3px;bottom:50%;transform:translate(50%,50%) rotate(180deg);writing-mode:vertical-rl;padding:10px 0;font-size:14px}
.wet .wet-o{margin:0;width:92px;height:50px}
.wet .wet-r{grid-template-columns:minmax(0,1fr);gap:16px;margin-top:0!important;padding:18px 0 0 40px!important}
.wet .wet-r::after{display:none}
.wet .wet-r::before{display:none}
.wet .wet-q::before{content:"";position:absolute;left:-25px;top:-19px;width:3px;height:calc(100% + 21px);background:var(--v)}
.wet .wet-r>li:last-child .wet-q::before{height:66px}
.wet .wet-r>li{padding:16px!important}
.wet .wet-r>li::before{display:block;top:46px;left:-24px;width:18px;height:3px}
.wet .wet-r>li::after{display:block;top:41px;left:-20px;transform:rotate(-45deg)}
.wet .wet-r .wet-i{width:48px;height:48px;padding:10px}
.wet .wet-r dl{display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 14px;margin:14px 0 16px!important}.wet .wet-r dt{margin:0!important;line-height:1.75!important}}
@media (min-width:641px) and (max-width:991px){.wet .wet-p>li:not(.wet-v){min-height:116px}.wet .wet-p>.wet-v{margin:26px 8px 26px 6px!important}}
@media (max-width:640px){
.wet{padding:28px 0 56px!important;font-size:17px}.wet .wet-w{padding:0 18px}
.wet .wet-h{font-size:25px!important;margin-bottom:22px!important}.wet .wet-t .dw-h2{font-size:23px!important;margin-top:36px!important}
.wet .wet-c{flex-direction:column}.wet .wet-c input{flex:none;width:100%}}
</style>'''.replace('\n', '')

def fr(t, l): return re.sub(r' ([:;?!»])', '\u00a0\\1', t) if l == 'fr' else t
def inl(t, l, pre):
    t = E(fr(t, l)); t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'\[(A CONFIRMAR[^\]]*)\]', r'<mark>[\1]</mark>', t)
    def lk(m):
        u = m[2]; ext = u.startswith('http')
        return f'<a class="dw-link" href="{pre + u if u.startswith("/") else u}"' + (' target="_blank" rel="noopener"' if ext else '') + f'>{m[1]}</a>'
    return re.sub(r'\[([^\]<]+)\]\(([^)]+)\)', lk, t)
def ler(nome):
    t = open(f'{A}/{nome}.md').read(); assert '—' not in t and '–' not in t, nome
    h1 = re.match(r'# (.+)', t)[1]; ps = re.split(r'(?m)^## ', t)[1:]
    return h1, [(p.split('\n', 1)[0].strip(), [b.strip() for b in p.split('\n', 1)[1].strip().split('\n\n')]) for p in ps]
def passos(bl, tit, l, pre):
    it = re.findall(r'(?m)^\d\. \*\*(.+?)\.\*\* (.+)$', bl[0]); assert len(it) == 5
    v = next(b[7:] for b in bl if b.startswith('Volta: ')); n = next(b[6:] for b in bl if b.startswith('Nota: '))
    o = ''.join(f'<li><span class="wet-i">{IC[k]}</span><h3>{i}. {E(a)}</h3><p>{E(b)}</p></li>' for i, (k, (a, b)) in enumerate(zip(('fontes', 'ia', 'confere', 'publica', 'voce'), it), 1))
    return f'<h2 class="wet-h" id="esquema">{E(tit)}</h2><ol class="wet-p">{o}<li class="wet-v"><span>{E(v)}</span></li></ol><p class="wet-n">{E(n)}</p>'
def caminhos(bl, tit, l, pre):
    r = [E(x.strip()) for x in bl[0].split(':', 1)[1].split('|')]
    li = [[c.strip() for c in x.strip('|').split('|')] for x in bl[1].split('\n')[2:]]; assert len(li) == 4
    o = ''
    for n, a, b, c, bt, u in li:
        ext = ' target="_blank" rel="noopener"' if u.startswith('http') else ''
        o += f'<li><div class="wet-q"><span class="wet-i">{IC[n.lower()]}</span><h3>{n}</h3></div><dl>' + ''.join(f'<dt>{x}</dt><dd>{E(y)}</dd>' for x, y in zip(r, (a, b, c))) + f'</dl><a class="wet-b" href="{pre + u if u[0] == "/" else u}"{ext} aria-label="{E(bt)}: {n}">{E(bt)}</a></li>'
    return f'<h2 class="wet-h" id="esquema">{E(tit)}</h2><div class="wet-o" aria-hidden="true">WAS</div><ul class="wet-r">{o}</ul>'
JS = '<script>(function(){var b=document.getElementById("wet-copiar"),i=document.getElementById("wet-rss"),a=document.getElementById("wet-aviso");if(!b||b.dataset.ok)return;b.dataset.ok=1;function fim(ok){a.textContent=b.getAttribute(ok?"data-ok-t":"data-erro-t")}function velho(){i.focus();i.select();var ok=false;try{ok=document.execCommand("copy")}catch(e){}fim(ok)}b.addEventListener("click",function(){a.textContent="";if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(i.value).then(function(){fim(true)},velho);else velho()});i.addEventListener("focus",function(){i.select()})})()</script>'
def bloco(b, l, pre):
    if b.startswith('Copiar: '):
        u, lab, bt, ok, er = [x.strip() for x in b[8:].split('|')]; q = html.escape
        return f'<div class="wet-c"><input id="wet-rss" type="text" readonly value="{u}" aria-label="{q(lab)}"><button type="button" class="wet-b" id="wet-copiar" data-ok-t="{q(ok)}" data-erro-t="{q(er)}">{E(bt)}</button></div><p class="wet-a" id="wet-aviso" role="status"></p>'
    if re.match(r'\d\. ', b): return '<ol>' + ''.join(f'<li>{inl(x[3:], l, pre)}</li>' for x in b.split('\n')) + '</ol>'
    if b.startswith('- '): return '<ul>' + ''.join(f'<li>{inl(x[2:], l, pre)}</li>' for x in b.split('\n')) + '</ul>'
    return f'<p class="dw-p">{inl(b, l, pre)}</p>'
def embed(nome, l, dia):
    pre = '' if l == 'pt' else '/' + l; h1, S = ler(f'{nome}-{l.upper()}'); d = S[0]; assert d[0].startswith('Diagrama: ')
    c = dia(d[1], fr(d[0][10:], l), l, pre); t = ''
    for i, (tt, bl) in enumerate(S[1:], 1):
        idd = f'secao-{i}' if nome == 'ETICA' else ('rss', 'passos', 'para-quem')[i - 1]
        t += f'<h2 class="dw-h2" id="{idd}">{inl(tt, l, pre)}</h2>' + ''.join(bloco(b, l, pre) for b in bl)
    js = JS if nome == 'ACOMPANHE' else ''
    o = f'<!-- WAS {nome.lower()} {l} (30/12/2026). Gerado por ferramentas/etica-e-acompanhe-2026-12-30/gerar.py: nao editar a mao. -->\n{CSS}\n<section class="wet dw-section" id="was-{nome.lower()}" lang="{"pt-BR" if l == "pt" else l}"><div class="wet-w">{c}<div class="wet-t">{t}</div></div></section>{js}\n'
    assert len(o) < 50000 and 'data-was-rss' not in o, (nome, l, len(o)); return h1, o

def pdf():
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle as PS
    from reportlab.lib.colors import HexColor as H
    from reportlab.pdfbase import pdfmetrics; from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import SimpleDocTemplate, Paragraph as P, Spacer, PageBreak
    import glob
    for n, k in (('L', 'Regular'), ('LB', 'Bold')): pdfmetrics.registerFont(TTFont(n, glob.glob(f'/usr/share/fonts/**/Carlito-{k}.ttf', recursive=True)[0]))
    pdfmetrics.registerFontFamily('L', normal='L', bold='LB', italic='L', boldItalic='LB')
    b = PS('b', fontName='L', fontSize=12, leading=16.5, spaceAfter=7, textColor=H('#1a1d21')); li = PS('li', parent=b, leftIndent=20, bulletIndent=4, spaceAfter=5)
    h1 = PS('h1', parent=b, fontName='LB', fontSize=21, leading=26, spaceAfter=4); h2 = PS('h2', parent=b, fontName='LB', fontSize=14, leading=18, spaceBefore=11, spaceAfter=5, keepWithNext=1, textColor=H('#b90000')); sm = PS('s', parent=b, fontSize=11, leading=15, textColor=H('#4a5361'))
    def t(x):
        x = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', E(x)); x = re.sub(r'\[(A CONFIRMAR[^\]]*)\]', r'<font backColor="#ffe08a"><b>[\1]</b></font>', x)
        return re.sub(r'\[([^\]<]+)\]\(([^)]+)\)', lambda m: m[1] if m[2].startswith('mailto') else f'{m[1]} (worldadventuresociety.org{m[2]})', x)
    T, S = ler('ETICA-PT'); o = [P(T, h1), P('World Adventure Society. Texto para leitura do Dr. Eduardo Nery. Rascunho de 30 de dezembro de 2026, ainda não publicado. Os trechos em amarelo faltam confirmar. Os pontos para a sua avaliação estão no fim.', sm), Spacer(1, 4)]
    for tt, bl in S:
        dg = tt.startswith('Diagrama: '); o.append(P(E(tt[10:] if dg else tt), h2))
        if dg: o.append(P('Na página, esta parte aparece como desenho, antes do texto.', sm))
        for x in bl:
            if x.startswith('Volta: '): continue
            if re.match(r'\d\. |- ', x):
                for y in x.split('\n'):
                    m = re.match(r'(\d\.|-) (.+)', y); o.append(P(t(m[2]), li, bulletText='•' if m[1] == '-' else m[1]))
            else: o.append(P(t(x[6:] if x.startswith('Nota: ') else x), b))
    o += [PageBreak(), P('Pontos para o Dr. Eduardo', h1), P('Esta folha não faz parte da página.', sm), Spacer(1, 6)]
    pt = open(FORA + 'pontos-para-o-dr-eduardo.md').read().strip().split('\n'); assert len(pt) <= 10
    for y in pt: m = re.match(r'(\d+\.) (.+)', y); o.append(P(t(m[2]), PS('n', parent=li, leftIndent=26, spaceAfter=9), bulletText=m[1]))
    def pe(c, d): c.saveState(); c.setFont('L', 9); c.setFillColor(H('#4a5361')); c.drawString(62, 34, 'WAS · Ética e Transparência · rascunho'); c.drawRightString(A4[0] - 62, 34, str(d.page)); c.restoreState()
    SimpleDocTemplate(FORA + 'Etica e Transparencia - texto para o Dr Eduardo.pdf', pagesize=A4, leftMargin=62, rightMargin=62, topMargin=54, bottomMargin=60, title='Ética e Transparência: texto para o Dr. Eduardo', author='World Adventure Society', lang='pt-BR').build(o, onFirstPage=pe, onLaterPages=pe)

if __name__ == '__main__':
    for n, l, d in [('ETICA', 'pt', passos)] + [('ACOMPANHE', l, caminhos) for l in LG]:
        h, o = embed(n, l, d); open(f'{A}/html-{n.lower()}-{l}.html', 'w').write(o); print(n, l, h, len(o))
    n = open(A + '/ETICA-PT.md').read().count('[A CONFIRMAR'); print('ATENÇÃO:', n, 'marca(s) [A CONFIRMAR] na Ética: não publicar assim') if n else None
    if 'pdf' in sys.argv: pdf(); print('pdf ok')
