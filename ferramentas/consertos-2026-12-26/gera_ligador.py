"""site-registrados 1.0.2 = 1.0.1 + guarda de homônimos no ligador (xclinks2). Grava só dentro desta pasta."""
import os
AQ = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(AQ))
s = open(os.path.join(R, 'v1/site/site-registrados-1.0.1.js'), encoding='utf8').read()
def troca(s, a, b):
    assert s.count(a) == 1, (a, s.count(a)); return s.replace(a, b)
HOM = r'''/* 1.0.2: homônimos. hom() diz "não ligar" quando o nome é de outra coisa: b = texto antes, a = depois, p = parágrafo inteiro, e = página atual. */
var HM={
'Perito Moreno':function(b,a,p,e){return e=='/destinations/cueva-de-las-manos'||/(cidade|ciudad|localidade|localidad|munic[ií]pio|town|city|ville|village|pueblo)\s+(de|of)\s+$/i.test(b)||/(Parque Nacional|Parc national|National Park)\s+$/i.test(b)||/^\s+National Park/.test(a)||/Francisco|Pascasio/.test(p)},
'San Salvador':function(b,a,p,e){return e=='/destinations/santa-ana-volcano'||/^\s+de Jujuy/.test(a)||/El Salvador|Santa Ana|Jujuy|Cabrilh?l?o|Ruta de las Flores|alca[il]?[dl]e|1\s?h\s?30/i.test(p)},
'Salvador':function(b,a){return /(^|[^\p{L}])(El|[Ll]e|[Dd]u|[Aa]u|San|S[aã]o|Saint|Jos[eé]|Llu[ií]s|Lu[ií]s)\s+$/u.test(b)||/^\s+\p{Lu}/u.test(a)||/^,\s+(Honduras|Guatemala|Nicaragua|Nicar[aá]gua)/.test(a)},
'Kingston':function(b,a,p){return !/Norfolk/.test(p)},
'Palenque':function(b,a,p,e){return e=='/destinations/cartagena-de-indias'||/San Basilio de\s+$/.test(b)||/Cartagena|Ros[aá]rio/.test(p)},
'Potosí':function(b){return /San Luis\s+$/.test(b)},
'Le Cap':function(b,a){return /^(-|\s+(Horn|Vert|Nord)(?!\p{L}))/u.test(a)},
'Churchill':function(b,a){return /(Winston|Randolph|Lord|Lady|Beaumont)\s+$/.test(b)||/^\s+\p{Lu}/u.test(a)},
'Fez':function(b){return L=='pt'&&/(^|[.!?:;…"”»–—)])\s*$/.test(b)},
'The Baths':function(b,a){return /^\s+of\s/.test(a)},
'Killarney':function(b,a){return /^\s+fern/.test(a)},
'Ilha Grande':function(b,a,p,e){return e=='/destinations/sao-luis-maranhao'||/Upaon/.test(p)},
'Saba':function(b,a,p,e){return e=='/destinations/yemen'||/Marib/.test(p)||/(kingdom of|reino de|royaume de|queen of|rainha de|reina de|reine de)\s+$/i.test(b)}
},VU=function(b,a,p){return /Haw[aá]|Hava|Santa Ana|El Salvador/.test(p)},L=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt';
['Volcanoes National Park','Parque Nacional dos Vulcões','Parque Nacional de los Volcanes','Parque Nacional Volcanes','Parc national des Volcans'].forEach(function(n){HM[n]=VU});
function hom(n,t,i,el,me){var h=Object.prototype.hasOwnProperty.call(HM,n)&&HM[n];if(!h)return false;var r=document.createRange();r.setStart(el,0);r.setEnd(t,i);var b=r.toString(),p=el.textContent;return h(b,p.slice(b.length+n.length),p,me)}
'''
s = troca(s, "/* ---- xclinks2-1.0.1.js ---- */\ntry{\n(function(){function go(){var X=window.xcL;",
          "/* ---- xclinks2-1.0.2.js (= 1.0.1 + homônimos) ---- */\ntry{\n(function(){\n" + HOM + "function go(){var X=window.xcL;")
s = troca(s, "ga.test(s.slice(m.index+m[1].length)))continue;\nu[key]=1", "ga.test(s.slice(m.index+m[1].length))||hom(m[1],t,m.index,el,me))continue;\nu[key]=1")
s = troca(s, 'WAS xclinks2-1.0.1.js",e', 'WAS xclinks2-1.0.2.js",e')
s = '/* WAS site-registrados 1.0.2 (26/12/2026) = 1.0.1 + o criador de links (xclinks2) não liga mais nomes iguais de lugares diferentes: a cidade de Perito Moreno ia para a geleira, San Salvador (capital de El Salvador) para a ilha das Bahamas, "El Salvador" para Salvador da Bahia, Kingston (Jamaica) para a Ilha Norfolk, San Basilio de Palenque para Palenque (México), San Luis Potosí para Potosí (Bolívia), "Le Cap-Haïtien" para a Cidade do Cabo, o verbo "Fez" para a medina de Fez. Só muda esse bloco. Desfazer: voltar para site-registrados-1.0.1.js. Nunca editar: fazer versão nova. */\n' + s
os.makedirs(os.path.join(AQ, 'v1/site'), exist_ok=True)
open(os.path.join(AQ, 'v1/site/site-registrados-1.0.2.js'), 'w', encoding='utf8').write(s)
