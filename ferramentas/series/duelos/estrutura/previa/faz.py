"""Junta a página de teste num arquivo só (estilo, tema e fotos dentro), para abrir em qualquer navegador. O mapa vem da internet, do Worker.
Uso, na raiz, depois de teste/gera.sh: python3 -B ferramentas/series/duelos/estrutura/previa/faz.py"""
import base64,mimetypes,os,re,sys
A=os.path.dirname(os.path.abspath(__file__)); E=os.path.dirname(A); sys.path.insert(0,E); sys.argv=['x',E+'/teste/saida','/tmp']
import olha
b64=lambda p:f'data:{mimetypes.guess_type(p)[0]};base64,'+base64.b64encode(open(p,'rb').read()).decode()
ARQ=[('previa-duelo-pt.html','teste-haeckel-maclay','pt'),('previa-duelo-fr.html','teste-haeckel-maclay','fr'),('previa-entrada-pt.html','entrada','pt')]
for nome,s,l in ARQ:
    h=olha.pagina(l,'claro',open(f'{olha.PG}/{s}-{olha.VER}-{l}.html',encoding='utf8').read(),script=False)
    h=re.sub(r"<script>try\{localStorage.*?</script>",'',h)   # aqui quem escolhe o tema é o botão de sol e lua
    h=re.sub(r'@font-face\{[^}]*lato-(\d+)[^}]*\}',lambda m:m[0].replace(f'https://teste.local/lato-{m[1]}.woff2',b64(f'{olha.LATO}/lato-latin-{m[1]}-normal.woff2')),h)
    h=h.replace(f'<script src="{olha.W}tema/tema-1.1.45.js"></script>','<script>'+open(olha.R+'/v1/tema/tema-1.1.45.js',encoding='utf8').read().replace('</script','<\\/script')+'</script>')
    h=h.replace(f'<link rel="stylesheet" href="{olha.W}series/duelos/duelos-{olha.VER}.css">','<style>'+open(f'{olha.PG}/duelos-{olha.VER}.css',encoding='utf8').read()+'</style>')
    h=re.sub(r' srcset="[^"]*"','',h)
    h=re.sub(r'(<img[^>]* src=")(https://(?:was-mapa-dados\.albertoandrich\.workers\.dev|teste\.local)/([^"]+))"',lambda m:m[1]+b64(E+'/'+m[3] if 'teste.local' in m[2] else olha.arq(m[3]))+'"',h)
    h=re.sub(r'href="/[^"]*"','href="#"',h).replace('</body>',(f'<script src="{olha.W}mini/mini-mapa-reportagens-v8.js" defer></script>' if 'ds-fig-map' in h else '')+'<p style="position:fixed;left:0;bottom:0;margin:0;padding:6px 12px;background:#ffcf6b;color:#1a1d21;font:700 13px/1.4 Arial;z-index:99">PRÉVIA, com texto de teste. Não é o site.</p></body>')
    open(f'{A}/{nome}','w',encoding='utf8').write(h); print(nome,len(h)//1024,'KB')
