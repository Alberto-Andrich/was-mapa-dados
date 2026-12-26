"""Respostas do Alberto de 26/12/2026, 17h54: filas públicas (itens 3, 4 e 5). Uso: python3 -B monta.py [/tmp/fila-privada-2026-12-26.json]
Com a fila privada, a soma do corpo do Waldemar já conta com ela gravada (ordem: privada antes)."""
import sys
from comum import *
P = {(i['slug'], i['lingua']): i['trocas'] for i in json.load(open(sys.argv[1]))['itens']} if len(sys.argv) > 1 else {}
N = '\u00a0'
T = {
'al-andrich': {
 'pt': [('registrar a travessia da Passagem Noroeste num catamarã', 'registrar a viagem pela Passagem Noroeste num catamarã'), ('acompanhou por terra a travessia de Beto Pandiani', 'acompanhou por terra a viagem de Beto Pandiani'), ('a travessia da Passagem Noroeste de Beto Pandiani e Igor Bely', 'a viagem de Beto Pandiani e Igor Bely pela Passagem Noroeste')],
 'en': [('record a crossing of the Northwest Passage in', 'record a journey through the Northwest Passage in'), ('followed overland Beto Pandiani and Igor Bely’s crossing of the Northwest Passage', 'followed overland Beto Pandiani and Igor Bely’s journey through the Northwest Passage'), ('Polar Route, Beto Pandiani and Igor Bely’s crossing of the Northwest Passage', 'Polar Route, Beto Pandiani and Igor Bely’s journey through the Northwest Passage')],
 'es': [('registrar la travesía del Paso del Noroeste en un catamarán', 'registrar el viaje por el Paso del Noroeste en un catamarán'), ('siguió por tierra la travesía de Beto Pandiani', 'siguió por tierra el viaje de Beto Pandiani'), ('la travesía del Paso del Noroeste de Beto Pandiani e Igor Bely', 'el viaje de Beto Pandiani e Igor Bely por el Paso del Noroeste')],
 'fr': [('filmer la traversée du passage du Nord-Ouest à bord', 'filmer le voyage dans le passage du Nord-Ouest à bord'), ('par voie terrestre la traversée de Beto Pandiani', 'par voie terrestre le voyage de Beto Pandiani'), ('la traversée du passage du Nord-Ouest de Beto Pandiani et Igor Bely', 'le voyage de Beto Pandiani et Igor Bely par le passage du Nord-Ouest')]},
'alexandre-socci': {
 'pt': [('a travessia da Passagem Noroeste de Beto Pandiani e Igor Bely', 'a viagem de Beto Pandiani e Igor Bely pela Passagem Noroeste')],
 'en': [('Igor Bely’s crossing of the Northwest Passage', 'Igor Bely’s journey through the Northwest Passage')],
 'es': [('la travesía del Paso del Noroeste de Beto Pandiani e Igor Bely', 'el viaje de Beto Pandiani e Igor Bely por el Paso del Noroeste')],
 'fr': [('la traversée du passage du Nord-Ouest par Beto Pandiani et Igor Bely', 'le voyage de Beto Pandiani et Igor Bely par le passage du Nord-Ouest')]},
'waldemar-niclevicz': {
 'pt': [('Ele voltou ao topo em 2005.', 'Ele voltou ao topo em 2005. Antes de Waldemar e Mozart, em 7 de outubro de 1992, Michel Vincent chegou ao cume; ele consta no Himalayan Database como francês.'), ('ONU News (janeiro de 2022);', 'ONU News (janeiro de 2022); Himalayan Database (Everest, outono de 1992);')],
 'en': [('He returned to the top in 2005.', 'He returned to the top in 2005. Before Waldemar and Mozart, on 7 October 1992, Michel Vincent reached the summit; the Himalayan Database lists him as French.'), ('UN News (January 2022);', 'UN News (January 2022); Himalayan Database (Everest, autumn 1992);')],
 'es': [('Volvió a la cumbre en 2005.', 'Volvió a la cumbre en 2005. Antes que Waldemar y Mozart, el 7 de octubre de 1992, Michel Vincent llegó a la cima; figura en la Himalayan Database como francés.'), ('Noticias ONU (enero de 2022);', 'Noticias ONU (enero de 2022); Himalayan Database (Everest, otoño de 1992);')],
 'fr': [('Il y est retourné en 2005.', f'Il y est retourné en 2005. Avant Waldemar et Mozart, le 7 octobre 1992, Michel Vincent a atteint le sommet{N}; il figure dans la Himalayan Database comme français.'), ('ONU News (janvier 2022) ;', f'ONU News (janvier 2022){N}; Himalayan Database (Everest, automne 1992){N};')]}}
A = atual(); itens = []; antigos = []
VELHO = {'pt': ('registrar uma travessia da Passagem Noroeste', 'registrar uma viagem pela Passagem Noroeste'), 'en': ('record a crossing of the Northwest Passage', 'record a journey through the Northwest Passage'), 'es': ('registrar una travesía del Paso del Noroeste', 'registrar un viaje por el Paso del Noroeste'), 'fr': ('filmer une traversée du passage du Nord-Ouest', 'filmer un voyage dans le passage du Nord-Ouest')}
for s, ls in T.items():
    for l, pares in ls.items():
        id_, fd = A[s, l]; c = fd['corpo']
        for t in P.get((s, l), []): assert c.count(t['antes']) == 1; c = c.replace(t['antes'], t['depois'])
        novo, tr = aplica(c, pares, (s, l))
        assert not re.search(r'travessia da Passagem|crossing of the Northwest|travesía del Paso|traversée du passage', novo), (s, l)
        itens.append(item(id_, s, l, c, tr))
        if s == 'al-andrich':  # campos antigos, que o site não mostra
            fdn = {}
            for k in ('texto-de-apresentacao', 'texto-de-apresentacao-rtf'):
                v = fd[k]; assert '(e-mail fora da copia)' not in v; a = acha(v, VELHO[l][0], (s, l, k)); fdn[k] = v.replace(a, VELHO[l][1])
            antigos.append({'id': id_, 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'antes_sha256': {k: h(fd[k]) for k in fdn}, 'fieldData': fdn})
F = R + 'ferramentas/cms/fila/respostas-1754-'
TRAVA = 'gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <backup do teste>; gravar só com PODE GRAVAR.'
def salva(nome, col, aviso, its): json.dump({'colecao': col, 'aviso': aviso, 'itens': its}, open(f'{F}{nome}.json', 'w'), ensure_ascii=False, indent=1); print(nome, len(its), 'itens', sum(len(i.get('trocas', [])) for i in its), 'trocas')
salva('aventureiros', AV, 'SÓ COM SEGUNDA LEITURA e DEPOIS da fila privada (a soma do corpo do Waldemar conta com ela). ' + TRAVA, itens)
salva('aventureiros-campos-antigos', AV, 'OPCIONAL: campos antigos que o site não mostra. ' + TRAVA, antigos)
LIVROS = '64deae254b5dc28b318043cb'; REDIGIDO = '(fora da copia: dado pessoal, o repositorio e publico)'; livros = []
for x in json.load(gzip.open(R + 'backup-webflow/cms-gravar/lote-15-livros-2026-12-26-2010.json.gz', 'rt', encoding='utf-8')):
    fd = x['fieldData']
    if fd.get('slug') not in ('mundo-por-terra', 'o-mundo-ao-lado'): continue
    assert fd['telefone-para-informacoes'] == REDIGIDO and fd['email-para-informacoes'] == REDIGIDO  # os dois campos têm valor
    livros.append({'id': x['id'], 'cmsLocaleId': x['cmsLocaleId'], 'slug': fd['slug'], 'lingua': LING[x['cmsLocaleId']], 'antes_sha256': {'telefone-para-informacoes': h(REDIGIDO)}, 'fieldData': {'telefone-para-informacoes': None}})
assert len(livros) == 8
salva('livros', LIVROS, 'Esvazia só o telefone; o e-mail fica. A trava só confirma que o campo tem valor (a cópia não guarda o número). ' + TRAVA, livros)
