"""Confere a trava de uma fila de Destinos quando a cópia do teste esconde e-mails (falso aviso do confere_trava.py). Uso: python3 ferramentas/confere-trava-email.py fila.json copia.json.gz. Precisa da cópia particular dos destinos, fora do repositório."""
import json,gzip,hashlib,re,sys
q=json.load(open(sys.argv[1])); g=json.load(gzip.open(sys.argv[2]))
h=lambda v:hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
B={(x['id'],x['cmsLocaleId']):x['fieldData']['corpo'] for x in json.load(gzip.open('/home/claude/pacote-conta1/backup-particular/destinos-itens-4-linguas-2026-12-31.json.gz'))}
G={(x['id'],x['cmsLocaleId']):x['fieldData']['corpo'] for x in g}
ok=0
for i in q['itens']:
    k=(i['id'],i['cmsLocaleId']); o=B[k]; assert h(o)==i['antes_sha256']['corpo']
    c=G[k]; r=re.sub(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+','(e-mail fora da copia)',o)
    if c==o or c==r: ok+=1
    else: print('DIFERE',k)
print('PODE GRAVAR' if ok==len(q['itens']) else 'NAO', ok)
