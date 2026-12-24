# Teaser 3.1.6 (24/12/2026, chat 74, aprovado pelo Alberto às 09h54): parte da 3.1.5. Uso, na raiz do repo: python3 ferramentas/teaser/versao_3_1_6.py
# Sai "589 fotos em galerias"; entram "243 países e territórios com telefones de emergência", "Novidades todos os dias" e "Novas galerias toda semana".
A,V='3.1.5','3.1.6'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
j=le(f'v1/teaser/teaser-{A}.js')
def troca(a,b):
    global j
    assert j.count(a)==1,(j.count(a),a[:80]); j=j.replace(a,b)
troca('v3.1.5 · 24/12/2026','v3.1.6 · 24/12/2026')
troca('Gerado por ferramentas/teaser/versao_3_1_5.py, a partir da 3.1.4.','Gerado por ferramentas/teaser/versao_3_1_6.py, a partir da 3.1.5.')
troca('[589,"",["fotos em galerias","photos in galleries","fotos en galerías","photos en galeries"],"fotos"]',
 '[243,"",["países e territórios com telefones de emergência","countries and territories with emergency numbers","países y territorios con teléfonos de emergencia","pays et territoires avec les numéros d’urgence"],""]')
troca('\nkmo:[','\nimo:["Novas galerias toda semana.","New galleries every week.","Nuevas galerías cada semana.","De nouvelles galeries chaque semaine."],\n'
 'knv:["Volte sempre","Come back often","Vuelve siempre","Revenez souvent"],\n'
 'hnv:["Novidades todos os dias","Something new every day","Novedades todos los días","Du nouveau tous les jours"],\n'
 'inv:["Um guia de destino, um explorador, uma galeria de fotos, um serviço ou um artigo: sempre há algo novo para descobrir.","A destination guide, an explorer, a photo gallery, a service or an article: there is always something new to discover.","Una guía de destino, un explorador, una galería de fotos, un servicio o un artículo: siempre hay algo nuevo por descubrir.","Un guide de destination, un explorateur, une galerie de photos, un service ou un article : il y a toujours du nouveau à découvrir."],\nkmo:[')
troca("""'+esc(x(T.hmo))+'</h2><div class="wt-mo""","""'+esc(x(T.hmo))+'</h2><p class="wt-lead2 wt-rv">'+esc(x(T.imo))+'</p><div class="wt-mo""")
troca("$('wt-nums').parentNode.insertBefore(s,$('wt-nums').nextSibling)","$('wt-nov').parentNode.insertBefore(s,$('wt-nov').nextSibling)")
grava(f'v1/teaser/teaser-{V}.js',j)
grava(f'v1/teaser/teaser-{V}.css',le(f'v1/teaser/teaser-{A}.css'))
grava(f'ferramentas/teaser/head-{V}.html',le(f'ferramentas/teaser/head-{A}.html').replace(A,V))
f=le(f'ferramentas/teaser/footer-{A}.html').replace(A,V)
n='<section class="wt-nums" id="wt-nums"><div class="wt-numsin" id="wt-numsin"></div></section>'
assert f.count(n)==1
grava(f'ferramentas/teaser/footer-{V}.html',f.replace(n,n+'\n<section class="wt-sec" id="wt-nov"><p class="wt-k2 wt-rv" data-t="knv"></p><h2 class="wt-h2 wt-rv" data-t="hnv">Novidades todos os dias</h2><p class="wt-lead2 wt-rv" data-t="inv"></p></section>'))
