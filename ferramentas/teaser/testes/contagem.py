import sys,json,re
from playwright.sync_api import sync_playwright
V=sys.argv[1]; R='/home/claude/was-mapa-dados/'
h=json.loads(re.search(r'export default (.*);',open(R+'worker/teaser-html.js').read(),re.S)[1])
with sync_playwright() as p:
    b=p.chromium.launch()
    for l in h:
        for w in(390,1440):
            pg=b.new_page(viewport={'width':w,'height':900}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
            def f(r):
                u=r.request.url
                if u=='http://t.test/': return r.fulfill(body=h[l],content_type='text/html')
                m=re.search(r'/(v1/teaser/teaser-[\d.]+\.(js|css))',u)
                if m: return r.fulfill(path=R+m[1],content_type='text/javascript' if m[2]=='js' else 'text/css')
                r.abort()
            pg.route('**/*',f); pg.goto('http://t.test/'); pg.wait_for_timeout(1500)
            print(l,w,pg.eval_on_selector_all('[data-c]','e=>e.map(x=>x.textContent).join(" ")'),'NaN' in pg.inner_text('body'),er[:2])
            if l=='pt': pg.screenshot(path=f'/home/claude/w74/teaser-{w}.png')
