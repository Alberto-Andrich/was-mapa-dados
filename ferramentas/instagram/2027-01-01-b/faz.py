import base64,sys
from playwright.sync_api import sync_playwright
R='/home/claude/was-mapa-dados/'
b=lambda p,t:f'data:image/{t};base64,'+base64.b64encode(open(R+p,'rb').read()).decode()
MAPA=b('v1/home/mapa-capa-v3-2400.webp','webp'); LOGO=b('v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-1600.webp','webp')
CSS='''*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;background:#05080d;color:#fff;font-family:Montserrat,sans-serif;overflow:hidden;position:relative}
.logo{display:block;margin:0 auto}.b{height:8px;width:130px;background:#b90000;margin:0 auto}.c{text-align:center}.s{color:#c6ced8;font-weight:500}.u{color:#ffcf73;font-weight:800;font-size:50px;letter-spacing:-.5px}
.mapa{width:1080px;height:547px;background:url(%s) center/1080px 547px;border-top:6px solid #b90000;border-bottom:6px solid #b90000}
.cr{font-size:22px;color:#aab3bf;font-weight:500}'''%MAPA
N=[('500+','adventure destinations','destinos de aventura'),('500+','explorers and adventurers','exploradores e aventureiros'),('500+','books','livros'),('10,500+','protected areas','áreas protegidas'),('300+','routes and trails','rotas e caminhos'),('200+','countries and territories with emergency numbers','países e territórios com telefones de emergência'),('4','languages, with original content','idiomas, com conteúdo próprio')]
lista=lambda p,f1,f2,f3,g:''.join(f'<div style="display:grid;grid-template-columns:330px 1fr;align-items:center;gap:20px;padding:{p}px 0;border-bottom:{0 if i==6 else 2}px solid #26303c"><div style="font-size:{f1}px;font-weight:900;line-height:1;letter-spacing:-2px">{n}</div><div><div style="font-size:{f2}px;font-weight:700;line-height:1.2">{a}</div><div class="s" style="font-size:{f3}px;line-height:1.3">{c}</div></div></div>' for i,(n,a,c) in enumerate(N))
T={
'1':(1350,f'''<div style="height:40px"></div><img class="logo" src="{LOGO}" width="170"><div class="c" style="font-weight:900;font-size:176px;line-height:1.08;letter-spacing:-5px;margin-top:12px">It is live</div><div class="c s" style="font-size:44px;margin-top:2px">Está no ar</div>
<div class="mapa" style="margin-top:34px"></div>
<div class="c" style="font-weight:700;font-size:46px;line-height:1.25;margin-top:34px">The new WAS website is open to the world</div><div class="c s" style="font-size:32px;margin-top:8px">O novo portal da WAS abriu para o mundo</div><div class="c u" style="margin-top:26px">www.worldadventuresociety.org</div>'''),
'2':(1350,f'''<div style="position:absolute;inset:0;background:url({MAPA}) 42% 50%/auto 1350px;opacity:.16"></div><div style="position:relative;padding:64px 70px"><div style="display:flex;align-items:center;gap:22px"><img src="{LOGO}" width="92"><span style="font-weight:700;font-size:27px;letter-spacing:1px">WORLD ADVENTURE SOCIETY</span></div><div style="font-weight:900;font-size:86px;letter-spacing:-2px;line-height:1.05;margin-top:30px">What you will find</div><div class="s" style="font-size:36px;margin:10px 0 22px">O que há no portal</div><div class="b" style="margin:0 0 14px"></div>{lista(13,74,34,26,0)}<div class="u" style="margin-top:28px">www.worldadventuresociety.org</div></div>'''),
'story':(1920,f'''<div style="height:230px"></div><img class="logo" src="{LOGO}" width="170"><div class="c" style="font-weight:900;font-size:176px;line-height:1.08;letter-spacing:-5px;margin-top:10px">It is live</div><div class="c s" style="font-size:46px;margin-top:4px">Está no ar</div><div class="mapa" style="margin-top:46px"></div><div class="c" style="font-weight:700;font-size:50px;line-height:1.25;margin-top:50px">The new WAS website<br>is open to the world</div><div class="c s" style="font-size:34px;margin-top:14px">O novo portal da WAS abriu para o mundo</div><div class="c u" style="margin-top:44px">www.worldadventuresociety.org</div>''')}
with sync_playwright() as p:
    br=p.chromium.launch()
    for k,(h,c) in T.items():
        g=br.new_page(viewport={'width':1080,'height':h});g.set_content(f'<style>{CSS}body{{height:{h}px}}</style>{c}');g.wait_for_timeout(600);g.screenshot(path=f'WAS-it-is-live-{k}.jpg',type='jpeg',quality=93);print(k,g.evaluate('[document.body.scrollHeight,document.body.scrollWidth]'))
