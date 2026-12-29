#!/usr/bin/env python3
"""Liga, nos blocos e no texto das reportagens, quem ganhou página no site desde a última montagem.
Antes: rodar o "Índice da busca", para o endereço novo entrar em v1/busca/indice.json. Na raiz do repositório:
  python3 -B ferramentas/reportagens/regra-de-ouro/ligar.py          só mostra quem falta e quem já dá para ligar
  python3 -B ferramentas/reportagens/regra-de-ouro/ligar.py --liga   monta de novo as reportagens que mudam
Se a versão atual já está em v1/reportagens/, sobe o último número em montar.py e olha.py (arquivo publicado não se reescreve). Depois é copiar publicar/ para v1/ e trocar a versão em worker/corpos.js e no head e footer da página, como diz o LEIA.md de cada uma. Não publica nada."""
import glob,importlib.util,json,os,re,subprocess,sys
B=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(B+'/../../..')
IDX={i['p'] for i in json.load(open(R+'/v1/busca/indice.json'))['itens']}; liga='--liga' in sys.argv
for d in sorted(glob.glob(B+'/../*/montagem/ouro_dados.py')):
    A=os.path.dirname(os.path.abspath(d)); s=importlib.util.spec_from_file_location('d',d); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
    m=open(A+'/montar.py',encoding='utf8').read(); ver=re.search(r"VER='([\d.]+)'",m)[1]; pasta=re.search(r"PASTA='([^']+)'",m)[1]
    c=f'{A}/../publicar/corpo-{ver}-pt.html'; h=open(c,encoding='utf8').read() if os.path.exists(c) else ''
    al=['/explorers/'+p for p,_ in D.PESSOAS]+[u for u,_ in D.LINKS]; al=list(dict.fromkeys(al))
    pode=[u for u in al if u in IDX and f'href="{u}"' not in h]; falta=[u for u in al if u not in IDX]
    print(f"{os.path.basename(os.path.dirname(A))} {ver}: {len(D.PESSOAS)} pessoas, {len(D.LUGARES)} lugares | dá para ligar: {', '.join(pode) or 'ninguém'} | sem página: {', '.join(falta) or 'ninguém'}")
    if liga and pode:
        if os.path.exists(f'{R}/{pasta}/corpo-{ver}-pt.html'):
            a,b,e=ver.split('.'); nova=f'{a}.{b}.{int(e)+1}'
            for f in ('montar.py','olha.py'):
                t=open(f'{A}/{f}',encoding='utf8').read(); assert t.count(f"VER='{ver}'")==1; open(f'{A}/{f}','w',encoding='utf8').write(t.replace(f"VER='{ver}'",f"VER='{nova}'"))
            print('  versão nova:',nova)
        subprocess.run([sys.executable,'-B',A+'/montar.py'],check=True)
