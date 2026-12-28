"""Faz v1-novos/menu/menu-3.76.js a partir de v1/menu/menu-3.75.js. Cada troca tem de achar o trecho uma vez só; se a 3.75 mudar, o programa para e diz onde.
Uso: python3 -B menu.py"""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../..')
s = open(R + '/v1/menu/menu-3.75.js', encoding='utf8').read()
def troca(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
s = "/* menu-3.76 (28/12/2026, pedidos do Alberto, 18h, 19h08 e 20h20): = 3.75 + Exploradores em três colunas: Exploradores da História (11 áreas e Heróis Invisíveis), Exploradores de hoje (/world/explorers-today, por área) e Da WAS (só os grupos com página pronta; hoje, Exploradores). Acervo: \"Filmes\" vira \"Filmes e vídeos\" e sai \"Vídeos\" em breve. Conhecimento, História natural: \"As grandes extinções\" (em breve). Só trocar com a página nova no ar. Gerador e guia: ferramentas/menu-exploradores-2026-12-28/LEIA.md. Desfazer: menu-3.75.js. */\n" + s
N = {
 'Exploradores de hoje': ['Today’s explorers', 'Exploradores de hoy', 'Explorateurs d’aujourd’hui'],
 'Da WAS': ['From the WAS', 'De la WAS', 'De la WAS'],
 'Ver todos os exploradores de hoje': ['See all of today’s explorers', 'Ver todos los exploradores de hoy', 'Les voir tous'],
 'Quem explora, filma e ensina com a gente': ['The people who explore, film and teach with us', 'Quienes exploran, filman y enseñan con nosotros', 'Ceux qui explorent, filment et enseignent avec nous'],
 'Filmes e vídeos': ['Films and videos', 'Películas y vídeos', 'Films et vidéos'],
 'As grandes extinções': ['The great extinctions', 'Las grandes extinciones', 'Les grandes extinctions'],
 'Explorador da História': ['Explorer in History', 'Explorador de la Historia', 'Explorateur de l’Histoire'],
}
dic = {l: {k: v[i] for k, v in N.items()} for i, l in enumerate(('en', 'es', 'fr'))}
troca("function t(s){return (DT[LG]&&DT[LG][s])||s}\n", "/* 3.76 */(function(){var A=" + json.dumps(dic, ensure_ascii=False) + ";for(var l in A)for(var k in A[l])DT[l][k]=A[l][k]})();\nfunction t(s){return (DT[LG]&&DT[LG][s])||s}\n")
troca("GE=M+'grandes-exploradores';", "GE=M+'grandes-exploradores',EH=M+'explorers-today';")
troca("['Espaço e estratosfera',M+'great-explorers-space-and-stratosphere']],v:['Ver todos os exploradores',GE]}", "['Espaço e estratosfera',M+'great-explorers-space-and-stratosphere'],['Heróis Invisíveis','/world/unsung-heroes']],v:['Ver todos os exploradores',GE]}")
AR = [('Oceanos e navegação', 'oceanos'), ('Polos', 'polos'), ('Montanhas', 'montanhas'), ('Espaço e estratosfera', 'espaco'), ('Aviação', 'aviacao'), ('Ciência', 'ciencia'), ('Cavernas e mundo subterrâneo', 'cavernas'), ('Selvas e florestas', 'selvas'), ('Sertão e povos indígenas', 'sertao')]
troca(" {h:'Mais exploradores',l:[['Exploradores da WAS',M+'exploradores-e-aventureiros'],['Heróis Invisíveis','/world/unsung-heroes']]}],",
      " {h:'Exploradores de hoje',l:[" + ','.join("['%s',EH+'#%s']" % a for a in AR) + "],v:['Ver todos os exploradores de hoje',EH]},\n"
      " /* Da WAS: grupo só entra com página pronta. Ordem do Alberto: Exploradores, Mestres, Referências, Especialistas, Documentaristas, Autores, Fotógrafos */\n"
      " {h:'Da WAS',l:[['Exploradores',M+'exploradores-e-aventureiros',0,'Quem explora, filma e ensina com a gente']]}],")
troca("card:['Grande explorador','Fernão Mendes Pinto'", "card:['Explorador da História','Fernão Mendes Pinto'")
troca("['Filmes','/content/filmoteca']", "['Filmes e vídeos','/content/filmoteca']")
troca("['Áudios','/content/audios'],['Vídeos','']]", "['Áudios','/content/audios']]")
troca("['A origem da vida',''],", "['A origem da vida',''],['As grandes extinções',''],")
# colunas 1 e 2 na altura toda; a 3 (Da WAS) ocupa o espaço de duas, com as duas sugestões embaixo, lado a lado e com a foto no formato de sempre
CSS = ("#wn-p-expl .wn-mi{grid-template-columns:repeat(4,minmax(0,1fr))!important;grid-template-rows:auto 1fr}"
       "#wn-p-expl .wn-col:not(.wn-sug){grid-row:1 / span 2}#wn-p-expl .wn-col:not(.wn-sug):nth-of-type(3){grid-column:3 / span 2;grid-row:1}"
       "#wn-p-expl.wn-mega .wn-sug{grid-column:3 / span 2;grid-row:2;grid-template-columns:repeat(2,minmax(0,1fr));align-self:start}#wn-p-expl .wn-mi>.wn-card{grid-row:2}"
       "#wn-p-expl .wn-col li a{padding-top:7px;padding-bottom:7px;justify-content:flex-start;flex-wrap:wrap;column-gap:10px}#wn-p-expl .wn-col li a small{flex-basis:100%;margin-top:2px}")
troca("'<style>#wn-p-conh .wn-mi{", "'<style>" + CSS + "#wn-p-conh .wn-mi{")
o = D + '/v1-novos/menu/menu-3.76.js'; os.makedirs(os.path.dirname(o), exist_ok=True); open(o, 'w', encoding='utf8').write(s); print('ok', len(s))
