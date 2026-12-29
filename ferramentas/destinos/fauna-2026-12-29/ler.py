"""Gera textos/<slug>.<língua>.md a partir dos JSON, para ler e conferir. Não é o que se grava."""
import html, json, os, re
A = os.path.dirname(os.path.abspath(__file__)); os.makedirs(A + '/textos', exist_ok=True)
LOC = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
for s in ('porto-jofre-jaguars', 'gombe-chimpanzees', 'andasibe-indri-lemurs'):
    for i in json.load(open(f'{A}/{s}.json', encoding='utf8'))['itens']:
        f = i['fieldData']; c = re.sub(r'<(script|style)\b.*?</\1>', '', f['corpo'], flags=re.S)
        c = re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f'[{re.sub("<[^>]+>", " ", m[2]).strip()}]({m[1]})', c, flags=re.S)
        for a, b in ((r'<img[^>]*?alt="([^"]*)"[^>]*>', r'\n(foto: \1)\n'), (r'<h2[^>]*>', '\n\n## '), (r'<h3[^>]*>', '\n\n### '), (r'<li[^>]*>', '\n- '), (r'</?strong>', '**'), (r'</?(p|div|section|figure|figcaption|ul|h2|h3)\b[^>]*>', '\n'), (r'<[^>]+>', '')): c = re.sub(a, b, c)
        c = html.unescape(re.sub(r'\n[ \n]*\n', '\n\n', c)).strip()
        open(f"{A}/textos/{s}.{LOC[i['cmsLocaleId']]}.md", 'w', encoding='utf8').write(f"# {f['name']}\n\nSEO: {f['titulo-seo']}\nDescrição: {f['descricao-seo']}\nResumo: {f['resumo']}\n\n{c}\n")
