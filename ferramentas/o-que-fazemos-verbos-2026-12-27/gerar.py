#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera html-pt.html, html-en.html, html-es.html, html-fr.html (um embed por língua) e
html-4-linguas.html (um embed só; o CSS mostra a língua da página).
Uso: python3 -B gerar.py    Liga e desliga programas em programas-ligados.json."""
import json, os, re, sys
from html import escape
import textos as T

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, '..', '..')
CSS = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/site/o-que-fazemos-1.0.0.css'
LIGADOS = json.load(open(os.path.join(AQUI, 'programas-ligados.json'), encoding='utf-8'))
falta = set(T.PROGRAMAS) - set(LIGADOS)
if falta: sys.exit('programas-ligados.json: falta ' + ', '.join(sorted(falta)))
VERSAO = '1.1.2'
MOLDE = """/* WAS o-que-fazemos %V% (31/12/2026, com WAS Bases ligado): a página /about/what-we-do em cinco verbos, 4 línguas. O texto mora aqui, e não no Webflow. Nomes dos programas separados (WAS Lives, WAS Culture, WAS Conservation) e o programa de segurança com o nome WAS Sentinel.
   Usa a mesma folha o-que-fazemos-1.0.0.css. Gerado por ferramentas/o-que-fazemos-verbos-2026-12-27/gerar.py. Nunca editar: versão nova. Desfazer: voltar a linha do rodapé da página para a 1.1.1. */
(function(){if(document.getElementById('was-verbos'))return;var H=%H%,
l=(location.pathname.match(/^\\/(en|es|fr)(?=\\/|$)/)||[0,'pt'])[1],m=document.querySelector('.sobre-bottom-menu-div');if(!m)return;
m.insertAdjacentHTML('beforebegin',H[l]);var s=m.closest('.pgs-sobre');if(s)s.classList.add('wv-pronto');
if(location.hash.length>1){var a=document.getElementById(location.hash.slice(1));if(a)a.scrollIntoView()}})();
"""
def icone(k): return '<i class="wv-i-%s" aria-hidden="true"></i>' % k

def tx(s, l):
    s = escape(s, quote=False)
    if l == 'fr':  # espaço que não quebra antes da pontuação dupla e dentro das aspas
        s = re.sub(r' ([:;!?»])', '\u00a0\\1', s).replace('« ', '«\u00a0')
    return s

def url(p, l):
    if l == 'pt': return p
    return '/' + l + (p[1:] if p.startswith('/#') else p)

def lig(links, i, l):
    return '<ul class="wv-l">' + ''.join('<li><a href="%s">%s</a></li>' % (url(p, l), tx(n[i], l)) for p, n in links) + '</ul>'

def programa(k, i, l):
    p = T.PROGRAMAS[k]; g = p.get('glosa', [None] * 4)[i]
    nome = tx(p['nome'][i], l)
    if p.get('marca_pt') and l != 'pt': nome = '<span lang="pt-BR">%s</span>' % nome
    o = ['<article class="wv-p" data-programa="%s">' % k, '<div class="wv-t"><h3>%s%s</h3>' % (nome, ' <small>(%s)</small>' % tx(g, l) if g else '')]
    if p.get('construcao'): o.append('<span class="wv-e">%s</span>' % T.ETIQUETA[i])
    o.append('</div>')
    o.append('<p class="wv-f">%s</p><p class="wv-g">%s</p>' % (tx(p['frase'][i], l), tx(p['fato'][i], l)))
    if 'aviso' in p: o.append('<p class="wv-a">%s<span>%s</span></p>' % (icone('aviso'), tx(p['aviso'][i], l)))
    if 'mais' in p:
        o.append('<details><summary>%s</summary><dl>' % tx(p['mais']['titulo'][i], l))
        for t, d in p['mais']['itens']:
            o.append(('<dt>%s</dt>' % tx(t[i], l) if t else '') + '<dd>%s</dd>' % tx(d[i], l))
        o.append('</dl></details>')
    o.append(lig(p['links'], i, l) + '</article>')
    return ''.join(o)

def corpo(l, junto=False):
    i = T.LINGUAS.index(l); suf = '-' + l if junto else ''
    o = ['<div class="wv%s"%s>' % (' wv-4 wv-' + l if junto else '', ' lang="%s"' % T.LANG[l] if junto else '')]
    o.append('<p class="wv-abre">%s</p>' % tx(T.ABERTURA[i], l))
    o.append('<nav aria-label="%s"><ul class="wv-ind">' % tx(T.INDICE[i], l) + ''.join(
        '<li><a href="#%s">%s%s</a></li>' % (v + suf, icone(v), tx(n[i], l)) for v, n, _, _ in T.VERBOS) + '</ul></nav>')
    tem = False
    for v, n, d, ps in T.VERBOS:
        on = [k for k in ps if LIGADOS[k]]
        tem = tem or any(T.PROGRAMAS[k].get('construcao') for k in on)
        dentro = ''.join('\n' + programa(k, i, l) for k in on) or '\n' + lig(T.RESERVA[v], i, l)
        o.append('\n<section class="wv-b" id="%s" aria-labelledby="%s-t"><div><div class="wv-q"><span>%s</span><h2 id="%s-t">%s</h2></div><p class="wv-d">%s</p></div><div>%s\n</div></section>' % (
            v + suf, v + suf, icone(v), v + suf, tx(n[i], l), tx(d[i], l), dentro))
    if tem: o.append('\n<p class="wv-n">%s</p>' % tx(T.NOTA[i], l))
    return ''.join(o) + '\n</div>'

def embed(miolo, qual):
    return ('<!-- WAS O que fazemos, cinco verbos, %s (27/12/2026). Gerado por ferramentas/o-que-fazemos-verbos-2026-12-27/gerar.py: nao editar a mao. -->\n'
            '<link rel="stylesheet" href="%s">\n<section id="was-verbos">\n%s\n</section>\n') % (qual, CSS, miolo)

if __name__ == '__main__':
    sai = {'html-%s.html' % l: embed(corpo(l), l) for l in T.LINGUAS}
    sai['html-4-linguas.html'] = embed('\n'.join(corpo(l, True) for l in T.LINGUAS), '4 linguas')
    # conferências: endereços no índice da busca, travessão, tamanho do embed (o Webflow aceita 50.000 caracteres)
    ind = {x['p'] for x in json.load(open(os.path.join(RAIZ, 'v1/busca/indice.json'), encoding='utf-8'))['itens']}
    erros = [p for P in list(T.PROGRAMAS.values()) for p, _ in P['links'] if not p.startswith('/#') and p not in ind]
    erros += [p for r in T.RESERVA.values() for p, _ in r if p not in ind]
    for f, s in sai.items():
        if '—' in s or '–' in s: erros.append(f + ': travessão')
        if len(s) > 50000: erros.append(f + ': passou de 50.000 caracteres')
    for l, (t, d) in T.SEO.items():
        if len(t) > 65 or len(d) > 160: erros.append('SEO %s: %d/%d' % (l, len(t), len(d)))
    if erros: sys.exit('ERRO: ' + '; '.join(erros))
    for f, s in sai.items():
        open(os.path.join(AQUI, f), 'w', encoding='utf-8').write(s); print(f, len(s), 'caracteres')
    # o arquivo que a página usa: versão nova a cada mudança, nunca reescrever uma que já está no ar
    H = {l: re.sub(r'^<!--.*?-->\n<link[^>]*>\n', '', sai['html-%s.html' % l]).strip() for l in T.LINGUAS}
    js = MOLDE.replace('%V%', VERSAO).replace('%H%', json.dumps(H, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
    f = os.path.join(RAIZ, 'v1/site/o-que-fazemos-%s.js' % VERSAO)
    open(f, 'w', encoding='utf-8').write(js); print(os.path.basename(f), len(js.encode()), 'bytes')
    print('desligados:', ', '.join(k for k in T.PROGRAMAS if not LIGADOS[k]) or 'nenhum')
    for l, (t, d) in T.SEO.items(): print('SEO', l, len(t), len(d))
