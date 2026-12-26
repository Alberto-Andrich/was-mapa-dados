"""wasmosaico 1.0.6 (créditos nas 4 línguas) e capa-foco 1.0.3 (Petra). Grava só dentro desta pasta."""
import os
AQ = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(AQ))
le = lambda p: open(os.path.join(R, p), encoding='utf8').read()
def grava(p, s):
    p = os.path.join(AQ, p); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf8').write(s)
def troca(s, a, b):
    assert s.count(a) == 1, (a, s.count(a)); return s.replace(a, b)

s = le('v1/site/wasmosaico-1.0.5.js')
s = troca(s, "    var href = P + '/conteudo/galerias-de-fotos';\n", """    var href = P + '/content/photo-galleries';
    /* 1.0.6: créditos na língua da página */
    var CR = { en: ['Public domain', 'All rights reserved', ' and '], es: ['Dominio público', 'Todos los derechos reservados', ' y '], fr: ['domaine public', 'tous droits réservés', ' et '] }[L];
    function cred(c) { return CR ? c.replace(/Domínio público/g, CR[0]).replace(/Todos os direitos reservados/g, CR[1]).replace(/(Roy Rudnick) e (Michelle Weiss)/g, '$1' + CR[2] + '$2') : c; }
    var RT = T[1] + (L === 'fr' ? '\\u00a0: ' : ': ');
    /* 1.0.6: rede de segurança do "Ver todas as galerias" que estava sem destino em inglês e espanhol */
    [].forEach.call(document.querySelectorAll('a.ge-todos[href="#"]'), function (g) { if (/galer|galler/i.test(g.textContent)) g.setAttribute('href', href); });
""")
s = troca(s, "c.textContent = T[1] + ': ' + x[2]; l.appendChild(c); l.title = T[1] + ': ' + x[2]; }", "c.textContent = RT + cred(x[2]); l.appendChild(c); l.title = RT + cred(x[2]); }")
s = '/* WAS wasmosaico 1.0.6 (26/12/2026) = 1.0.5 + créditos na língua da página ("Domínio público", "Todos os direitos reservados" e "Roy Rudnick e Michelle Weiss" saíam em português em /en, /es e /fr); as fotos vão direto para /content/photo-galleries (antes, endereço antigo com redirecionamento); o botão "Ver todas as galerias" com href="#" ganha o mesmo destino. As fotos são as mesmas. Desfazer: voltar para wasmosaico-1.0.5.js. Nunca editar: fazer versão nova. */\n' + s
grava('v1/site/wasmosaico-1.0.6.js', s)

s = le('v1/capas/capa-foco-1.0.2.js')
s = troca(s, "'tortuguero-national-park':'50% 55%'};", "'tortuguero-national-park':'50% 55%','petra':'50% 100%'};")
s = '/* WAS capa-foco 1.0.3 (26/12/2026) = 1.0.2 + Petra: no computador o recorte largo escondia a metade de baixo do Mosteiro, com a porta; agora mostra a foto a partir de baixo. Desfazer: voltar para capa-foco-1.0.2.js. Nunca editar: fazer versão nova. */\n' + s
grava('v1/capas/capa-foco-1.0.3.js', s)
