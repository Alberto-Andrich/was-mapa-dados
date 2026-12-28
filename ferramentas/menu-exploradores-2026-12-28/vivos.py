"""Quem em /explorers/ está vivo, com fonte e data. Gera vivos.json e VIVOS.md. Fonte = o que foi aberto em 28/12/2026; data = até quando a fonte mostra a pessoa viva."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); W = 'https://en.wikipedia.org/wiki/'
# slug, nome, nascimento, data da prova mais nova, o que ela diz, endereço, força (forte: ato ou notícia de 2026; ficha: verbete atual sem morte)
NA = [
('alan-eustace','Alan Eustace',1956,'28/12/2026','Verbete dá 70 anos, sem data de morte (aniversário em 19/12)',W+'Alan_Eustace','ficha'),
('aleixo-belov','Aleixo Belov',1943,'18/11/2026','Lançou livro em Salvador, com foto e fala','https://atarde.com.br/esportes/fico-zangado-pelo-planeta-ser-tao-pequeno-a-nova-viagem-de-belov-1409975','forte'),
('alexey-molchanov','Alexey Molchanov',1987,'07/09/2026','Verbete dá 39 anos, sem data de morte; recorde em setembro de 2025',W+'Alexey_Molchanov','ficha'),
('amyr-klink','Amyr Klink',1955,'14/12/2026','Verbete dá 71 anos, sem data de morte; palestra na Avenue Connection 2026 (https://euqueroinvestir.com/economia/amyr-klink-avenue-connection-2026)',W+'Amyr_Klink','forte'),
('anna-curtenius-roosevelt','Anna Curtenius Roosevelt',1946,'23/11/2026','Verbete a dá como professora em Chicago em 2026',W+'Anna_Curtenius_Roosevelt','ficha'),
('bertrand-piccard','Bertrand Piccard',1958,'10/09/2026','Entrevista ao Avvenire sobre o avião a hidrogênio','https://www.avvenire.it/economia/economia-civile/il-mio-aereo-a-idrogeno-fara-il-giro-del-mondo_112765','forte'),
('bill-stone','Bill Stone',1952,'27/04/2026','Relatório da expedição Cheve 2026 traz foto feita por ele em fevereiro','https://usdct.org/sistemacheve_2026_results.php','forte'),
('borge-ousland','Børge Ousland',1962,'23/11/2026','Verbete sem data de morte; travessia da ilha Ellesmere em 2025 (https://explorersweb.com/top-expeditions-of-2025-4-first-unsupported-crossing-of-ellesmere-island/)',W+'B%C3%B8rge_Ousland','ficha'),
('brian-jones','Brian Jones',1947,'04/09/2026','Verbete sem data de morte; o Guinness escreveu sobre o filme dos dois balonistas em 20/05/2026 sem falar em morte (https://www.guinnessworldrecords.com/news/2026/5/men-who-beat-billionaire-richard-branson-in-race-around-the-world-celebrated-in-new-doc)',W+'Brian_Jones_(aeronaut)','ficha'),
('buzz-aldrin','Buzz Aldrin',1930,'14/12/2026','Verbete dá 96 anos; em abril de 2026 viu pela TV a partida da Artemis II (https://www.aol.com/news/buzz-aldrin-2nd-person-walk-173042086.html)',W+'Buzz_Aldrin','forte'),
('chris-bonington','Chris Bonington',1934,'30/11/2026','Verbete dá 92 anos, sem data de morte',W+'Chris_Bonington','ficha'),
('daniel-janzen','Daniel Janzen',1939,'14/12/2026','Verbete dá 87 anos; assinou estudo em junho de 2026 (https://news.mongabay.com/2026/08/daniel-janzen-and-the-long-work-of-bringing-back-a-forest/)',W+'Daniel_H._Janzen','forte'),
('felicity-aston','Felicity Aston',1977,'30/11/2026','Verbete diz, no presente, que vive na Islândia',W+'Felicity_Aston','ficha'),
('francois-gabart','François Gabart',1983,'14/12/2026','Verbete dá 43 anos, sem data de morte',W+'Fran%C3%A7ois_Gabart','ficha'),
('kristin-harila','Kristin Harila',1986,'07/12/2026','Verbete dá 40 anos; escalou no Everest em maio de 2026',W+'Kristin_Harila','forte'),
('lynne-cox','Lynne Cox',1957,'13/12/2026','Não está na lista de mortos de 2026 da natação em águas abertas; verbete de 12/10/2026 dá 69 anos ('+W+'Lynne_Cox)','https://www.swimmingworldmagazine.com/news/remembering-those-lost-by-the-marathon-swimming-community-in-2026/','ficha'),
('marcos-pontes','Marcos Pontes',1963,'16/11/2026','Verbete dá 63 anos, senador em exercício',W+'Marcos_Pontes','ficha'),
('maya-gabeira','Maya Gabeira',1987,'14/12/2026','Verbete dá 39 anos; em 2025 anunciou que deixava as competições de ondas gigantes',W+'Maya_Gabeira','ficha'),
('oleg-kononenko','Oleg Kononenko',1964,'16/11/2026','Verbete o dá como cosmonauta ativo, com voo previsto para 2027',W+'Oleg_Kononenko','forte'),
('peter-habeler','Peter Habeler',1942,'11/11/2026','Revista outdoor sobre o prêmio Piolets d’Or pela carreira, dado a ele em 2026','https://www.outdoor-magazin.com/outdoor-szene/piolets-d-or-lifetime-award-2026-fuer-peter-habeler/','forte'),
('reinhold-messner','Reinhold Messner',1944,'16/10/2026','Reportagem dos 40 anos das 14 montanhas; em setembro visitou o Nanga Parbat (https://asianews.network/pakistans-gilgit-baltistan-peaks-more-valuable-than-oil-reservoirs/)','https://www.bergsteigen.com/news/neuigkeiten/vor-40-jahren-reinhold-messner-bestieg-alle-14-achttausender/','forte'),
('sydney-possuelo','Sydney Possuelo',1940,'04/09/2026','Verbete sem data de morte. É a prova mais fraca da lista: o último ato dele que achei é de 10/01/2025, na Funai (https://apublica.org/2025/01/40-anos-apos-o-contato-os-arara-enfrentam-invasoes-e-problemas-de-saude-e-educacao/)',W+'Sydney_Possuelo','ficha'),
('sylvia-earle','Sylvia Earle',1935,'15/07/2026','Conversa pública marcada para esse dia; entrevista à Forbes Brasil em agosto de 2026 (https://forbes.com.br/forbes-mulher/2026/08/conheca-sylvia-earle-a-cientista-de-90-anos-que-dedica-a-vida-a-salvar-o-oceano/)','https://news.mongabay.com/2026/07/listen-to-whales-to-improve-connection-care-ocean-health-commentary/','forte'),
('valentina-tereshkova','Valentina Tereshkova',1937,'16/12/2026','Governo russo prepara o aniversário de 90 anos, em março de 2027','https://xn--90aivcdt6dxbc.xn--p1ai/articles/news/nedelya-kosmosa-v-2027-godu-nachnetsya-s-meropriyatiya-k-90-letiyu-valentiny-tereshkovoy/','forte'),
('victor-vescovo','Victor Vescovo',1966,'21/12/2026','Verbete dá 60 anos, sem data de morte',W+'Victor_Vescovo','ficha'),
]
DUV = [
('ahmed-gabr','Ahmed Gabr','O repositório o dá como vivo. Não achei nada de 2026 com data clara, nem morte. Também não há foto dele: a do perfil é de outro mergulhador.'),
('oleg-and-sophie-belly','Oleg e Sophie Bely','Não achei notícia recente de nenhum dos dois. O repositório não diz se estão vivos. A família pode responder.'),
]
json.dump({'conferido': '2026-12-28', 'na_pagina': [dict(zip(('slug','nome','nascimento','vivo_ate','prova','fonte','forca'), x)) for x in NA], 'duvida': [dict(zip(('slug','nome','motivo'), x)) for x in DUV]}, open(D+'/vivos.json','w',encoding='utf8'), ensure_ascii=False, indent=1)
m = ['# Quem está vivo em /explorers/ (28/12/2026)', '', f'Dos 354 perfis, **{len(NA)} vão para a página**, 2 perfis ficam como dúvida e Flávio Leão, que também está vivo, fica na coluna da WAS. Os outros 326 morreram, segundo as fichas do repositório (`ferramentas/mapa-exploradores/fichas/fichas.json`, campo `vivo`). Só conferi na web os vivos, os dois em dúvida e Nirmal Purja.', '',
 'Nirmal Purja **não entra**: morreu em 30/07/2026, numa avalanche no Broad Peak (' + W + 'Nirmal_Purja). A ficha dele já diz isso.', '', 'A data é a da prova mais nova que achei. "Ficha" quer dizer: verbete atual da Wikipédia, na cópia daquele dia, sem data de morte. Li também cerca de 60% da lista de mortos de dezembro de 2026 da Wikipédia: nenhum destes nomes aparece no que li.', '', '| Pessoa | Nasceu | Provado vivo até | Prova | Força |', '|---|---|---|---|---|']
m += [f'| {n} | {a} | {d} | [{p.split(" (http")[0].split(" ("+W)[0]}]({u})' + ''.join(f' · [outra]({x.rstrip(")")})' for x in __import__("re").findall(r'\((https?://\S+)\)?', p)) + f' | {f} |' for _, n, a, d, p, u, f in NA]
m += ['', '## Dúvidas (fora da página até alguém confirmar)', ''] + [f'- **{n}** (`/explorers/{s}`): {t}' for s, n, t in DUV]
m += ['', '## Quando alguém morrer', '1. Tirar a linha de `vivos.py` e de `pagina/textos.py`.', '2. Rodar `python3 -B vivos.py` e `python3 -B pagina/gerar.py`, com versão nova.', '3. Mudar o campo `vivo` em `fichas.json` e o texto do perfil. O endereço do perfil não muda.', '', 'Vale repetir a conferência a cada três meses: há gente com mais de 85 anos na lista.']
open(D+'/VIVOS.md','w',encoding='utf8').write('\n'.join(m)+'\n'); print(len(NA), len(DUV))
