"""Trava por SHA. Uso: python3 confere_trava.py BACKUP.json.gz [2b] (o que o gravar.py teste guardou em backup-webflow/cms-gravar/).
Compara o corpo do CMS com o SHA do texto em que o aviso foi escrito. Sai 1 (NAO GRAVE) se qualquer corpo mudou.
Mostra se a mudanca foi na seguranca ou so em outra parte: nesse caso uma pessoa olha a diferenca e roda base.py e monta.py de novo: a base passa a ser esse backup, com o SHA certo."""
import gzip,hashlib,json,os,sys
AQ=os.path.dirname(os.path.abspath(__file__)); h=lambda s:hashlib.sha256(s.encode()).hexdigest()
def confere(fila,bk):
  at={(x['id'],x['cmsLocaleId']):x for x in bk}; r=[]
  for i in fila['itens']:
    c=((at.get((i['id'],i['cmsLocaleId'])) or {}).get('fieldData') or {}).get('corpo')
    if c is None: r.append((i['slug'],i['lingua'],'nao lido')); continue
    if h(c)==i['corpo_antes_sha256']: continue
    r.append((i['slug'],i['lingua'],'mudou fora dos trechos trocados' if all(c.count(t['antes'])==1 for t in i['trocas']) else 'mudou na SEGURANCA ou nas fontes'))
  return r
if __name__=='__main__':
  n=sys.argv[2] if len(sys.argv)>2 else '2'; r=confere(json.load(open(AQ+f'/../../cms/fila/avisos-imp-{n}-2026-12-26.json')),json.load(gzip.open(sys.argv[1],'rt',encoding='utf-8')))
  if r: print('NAO GRAVE:'); [print(' ',*x) for x in r]; sys.exit(1)
  print('PODE GRAVAR')
