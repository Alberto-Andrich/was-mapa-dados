"""Lê um guia da base.json em texto simples. Uso: python3 -B ler.py pt SLUG [SLUG...]   (LING=en etc.; com html: mostra o HTML da abertura e da seção de avisos)"""
import html, json, re, sys
b = json.load(open(__file__.replace('ler.py', 'base.json')))
def limpa(c):
    c = re.sub(r'<(script|style|svg)\b.*?</\1>', '', c, flags=re.S); c = re.sub(r'<h2[^>]*>', '\n## ', c); c = re.sub(r'<h3[^>]*>', '\n# ', c)
    c = re.sub(r'<li[^>]*>', '\n- ', c); c = re.sub(r'<a [^>]*href="(http[^"]+)"[^>]*>', '', c); c = re.sub(r'</?(p|div|section|tr|figure)[^>]*>', '\n', c)
    return re.sub(r'\n\s*\n+', '\n', html.unescape(re.sub(r'<[^>]+>', ' ', c)).replace('\xa0', ' ')).strip()
if __name__ == '__main__':
    for g in sys.argv[2:]: print('\n=======', g, b[g]['l']['pt']['fonte']); print(limpa(b[g]['l'][sys.argv[1]]['corpo']))
