"""Ajustes dos 10 perfis (1/1/2027), feitos só na memória. Se a frase antiga já não existir (o texto mudou na conferência), o script avisa e segue com o texto novo; o link de Maria Graham é obrigatório e para tudo se não couber."""
LG = ('pt', 'en', 'es', 'fr')
def L(pt, en, es, fr): return dict(pt=pt, en=en, es=es, fr=fr)
REC = L(' Recorte da WAS.', ' Cropped by WAS.', ' Recorte de la WAS.', ' Recadrage de la WAS.')
DESF = L(' Recorte da WAS, com as laterais desfocadas.', ' Cropped by WAS, with blurred sides.', ' Recorte de la WAS, con los lados desenfocados.', ' Recadrage de la WAS, avec les côtés floutés.')
FT = ('foto', 'foto2'); AVISOS = []
NOME_CMS = {'pytheas': L('Píteas', 'Pytheas', 'Piteas', 'Pythéas')}  # o nome muda de língua; os outros 9, não
# Outros nomes, para o ligador. Fora de propósito: "Graham", "Stanhope", "Saint-Hilaire" (há Geoffroy Saint-Hilaire), "Burckhardt" (há Jacob Burckhardt), "Eanes" (há o cronista Zurara e um presidente), "Leichhardt" (rio, rodovia e bairro) e "Lady Hester".
VARIANTES = {'gil-eanes': ['Gil Eannes'], 'rene-caillie': ['Caillié', 'René Caillé', 'René-Auguste Caillié'], 'ludwig-leichhardt': ['Friedrich Ludwig Leichhardt', 'Friedrich Wilhelm Ludwig Leichhardt'],
 'maria-graham': ['Maria Callcott', 'Lady Callcott', 'Maria Dundas Graham'], 'johann-baptist-von-spix': ['Johann Baptist Spix', 'Johann Baptist Ritter von Spix', 'Spix'],
 'auguste-de-saint-hilaire': ['Auguste de St. Hilaire', 'Auguste Saint-Hilaire', 'Augustin Saint-Hilaire'], 'johann-ludwig-burckhardt': ['John Lewis Burckhardt', 'Jean Louis Burckhardt', 'Jean-Louis Burckhardt'],
 'hester-stanhope': ['Lady Hester Stanhope', 'Lady Hester Lucy Stanhope'], 'alexine-tinne': ['Alexandrine Tinne', 'Alexandrine Tinné', 'Alexine Tinné'], 'pytheas': ['Pytheas', 'Píteas', 'Piteas', 'Pythéas', 'Píteas de Massália', 'Pytheas of Massalia', 'Pytheas of Marseille']}
CRONICA = '/mishaps/maria-graham-raised-beach'
ONDE = L('confirma o que ela contou.', 'confirms what she reported.', 'confirma lo que ella contó.', 'confirme ce qu’elle avait raconté.')
FRASE = L(f' [[A crônica da praia que subiu está aqui|{CRONICA}]].', f' [[The story of the beach that rose is here|{CRONICA}]].', f' [[La crónica de la playa que subió está aquí|{CRONICA}]].', f' [[La chronique de la plage qui s’éleva est ici|{CRONICA}]].')
# texto alternativo do cartão, quando o corte tira algo que o alt do corpo descreve
ALT_CARD = {'pytheas': L('Estátua de pedra de um homem de túnica e manto, num nicho entre colunas', 'Stone statue of a man in tunic and cloak, in a niche between columns', 'Estatua de piedra de un hombre con túnica y manto, en un nicho entre columnas', 'Statue de pierre d’un homme en tunique et manteau, dans une niche entre des colonnes')}
def recorte(P, i):
    "foto i do corpo (0 principal, 1 segunda) cortada: diz isso na legenda e no crédito (a CC BY e a CC BY-SA pedem que a mudança seja dita)"
    for l in LG:
        for o in (P[FT[i]]['cap'], P['creditos'][i]['txt']):
            if not o[l].endswith(REC[l]): o[l] = o[l].rstrip('. ') + '.' + REC[l]
def maria(P):
    if CRONICA in str(P['secoes']): return  # alguém já pôs no texto
    s = next(s for s in P['secoes'] if s['id'] == 'chile')['ps']
    for l in LG:
        k = [i for i, x in enumerate(s[l]) if x.endswith(ONDE[l])]
        assert len(k) == 1, ('maria-graham', l, 'mudou o fim do parágrafo do terremoto: rever ONDE em ajustes.py'); s[l][k[0]] += FRASE[l]
def caillie(P):
    "o corte até o peito tira a pena e os papéis: saem também do texto alternativo"
    for l, c in zip(LG, (', com uma pena na mão sobre papéis', ', holding a quill over papers', ', con una pluma en la mano sobre papeles', ', une plume à la main sur des papiers')):
        if P['foto']['alt'][l].endswith(c): P['foto']['alt'][l] = P['foto']['alt'][l][:-len(c)]
        else: AVISOS.append(f'rene-caillie alt {l}: mudou; conferir se ainda fala da pena, que o corte tira')
def aplica(n, P, quando):
    if n == 'maria-graham': maria(P)
    if n == 'rene-caillie': caillie(P)
    P['publicado_em'] = quando; return P
