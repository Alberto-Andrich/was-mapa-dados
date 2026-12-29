"""M() guarda cada mestre em LISTA. Os textos ficam em p01.py a p07.py."""
LISTA = []
def M(slug, nomes, datas, pais, campos, epoca, links, foto, pt, en, es, fr, fontes):
    n = [nomes] * 4 if isinstance(nomes, str) else nomes
    LISTA.append(dict(slug=slug, nomes=n, datas=datas, pais=pais, campos=campos.split(), epoca=epoca, links=links, foto=foto, txt=[pt, en, es, fr], fontes=fontes))
