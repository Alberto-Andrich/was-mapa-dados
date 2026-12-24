#!/usr/bin/env python3
"""Burocracia 1.0.22 (24/12/2026) = 1.0.21 + territórios. Uso: python3 versao_1_0_22.py <N do bloco> <versão nova> [versão de origem]
Gera v1/burocracia/burocracia-<versão>.js. Só troca trechos conhecidos: se um não bater, para com erro."""
import sys, os, re
N, V = sys.argv[1], sys.argv[2]; A = '1.0.21'
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/v1/burocracia/'
s = open(R + f'burocracia-{A}.js', encoding='utf-8').read()
def t(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
s = f'''/* burocracia-{V} (24/12/2026, pedido do Alberto: passar de 200 e completar os territórios): = 1.0.21 + territorios-{N}.json (fichas da WAS, 4 línguas, fonte e data em cada campo), territorios-{N}.geojson e minimapas-territorios-{N}.json, em arquivos à parte (as rotinas que reescrevem v2/ não tocam neles); a contagem sai dos dados, nunca escrita à mão; "países" vira "países e territórios"; campo sem fonte aberta diz "confirme no consulado". Se o arquivo de territórios falhar, a página abre com os 199 de antes. Gerado por ferramentas/burocracia/versao_1_0_22.py. Desfazer: voltar o rodapé para burocracia-{A}.js. */ ''' + s
# textos
t("pilot:['199 países e territórios, para o passaporte de qualquer país.','199 countries and territories, for a passport from any country.','199 países y territorios, para el pasaporte de cualquier país.','199 pays et territoires, pour un passeport de n’importe quel pays.']",
  "pilot:['%n países e territórios, para o passaporte de qualquer país.','%n countries and territories, for a passport from any country.','%n países y territorios, para el pasaporte de cualquier país.','%n pays et territoires, pour un passeport de n’importe quel pays.'],\n"
  "terr:['Território','Territory','Territorio','Territoire'],tnota:['Antes de tudo','First of all','Antes de nada','Avant tout'],lic:['Licenças especiais','Special permits','Permisos especiales','Autorisations spéciales'],mais:['Para ficar mais e chegar de barco','Longer stays and arriving by boat','Para quedarte más y llegar en barco','Prolonger le séjour et arriver en bateau'],\n"
  "ncf:['Não confirmado em fonte oficial aberta. Confirme no consulado antes de viajar.','Not confirmed in an open official source. Confirm with the consulate before you travel.','No confirmado en una fuente oficial abierta. Confírmalo en el consulado antes de viajar.','Non confirmé dans une source officielle ouverte. Vérifiez auprès du consulat avant de partir.'],\n"
  "tcr:['Territórios: pesquisa da WAS em fontes oficiais, com endereço e data em cada campo.','Territories: WAS research in official sources, with link and date for each item.','Territorios: investigación de la WAS en fuentes oficiales, con enlace y fecha en cada dato.','Territoires : recherche de la WAS dans des sources officielles, avec lien et date pour chaque information.']")
t("T(X.pilot)+'</p>", "T(X.pilot).replace('%n',Object.keys(D.p).length)+'</p>")
t("busca:['Busque um país','Search a country','Busca un país','Cherchez un pays']", "busca:['Busque um país ou território','Search a country or territory','Busca un país o territorio','Cherchez un pays ou un territoire']")
t("nada:['Nenhum país com esse nome na lista.','No country with that name in the list.','Ningún país con ese nombre en la lista.','Aucun pays de ce nom dans la liste.']", "nada:['Nenhum país ou território com esse nome na lista.','No country or territory with that name in the list.','Ningún país o territorio con ese nombre en la lista.','Aucun pays ou territoire de ce nom dans la liste.']")
t("pnn:['%n países','%n countries','%n países','%n pays']", "pnn:['%n países e territórios','%n countries and territories','%n países y territorios','%n pays et territoires']")
t("paises:['Fichas por país','Country pages','Fichas por país','Fiches par pays']", "paises:['Fichas por país e território','Country and territory pages','Fichas por país y territorio','Fiches par pays et territoire']")
t("todas:['← Todos os países','← All countries','← Todos los países','← Tous les pays']", "todas:['← Todos os países e territórios','← All countries and territories','← Todos los países y territorios','← Tous les pays et territoires']")
t("'embassy-visa':['vr',", "'visa-before':['vr',['Visto pedido antes da viagem','Visa requested before travel','Visado solicitado antes del viaje','Visa demandé avant le voyage']],\n'mrv':['vr',['Visto dos EUA, do Reino Unido ou do Canadá','US, UK or Canadian visa','Visado de EE. UU., Reino Unido o Canadá','Visa américain, britannique ou canadien']],\n'embassy-visa':['vr',")
t("'other':['Regra própria", "'6-months-beyond-departure':['Válido por pelo menos 6 meses depois da data de saída.','Valid for at least 6 months after departure.','Válido al menos 6 meses después de la salida.','Valide au moins 6 mois après la sortie.'],\n'other':['Regra própria")
# rótulo da livre circulação nórdica, texto em 4 línguas, campo não confirmado
t("function selo(r){var q=REQ[r]||REQ.unconfirmed,", "var ROT={nordico:['Livre circulação (países nórdicos)','Freedom of movement (Nordic countries)','Libre circulación (países nórdicos)','Libre circulation (pays nordiques)']};\nfunction TX(v){return Array.isArray(v)?v[L]:v;}\nfunction ncf(o){return o&&o.nc?'<p>'+T(X.ncf)+'</p>':'';}\nfunction selo(r,rot){var q=REQ[r]||REQ.unconfirmed;if(rot&&ROT[rot])q=[q[0],ROT[rot]];var ")
t("function orig(t){return t?", "function orig(t){return Array.isArray(t)?'<p>'+esc(T(t))+'</p>':t?")
t("return selo(x.r)+(x.dias", "return selo(x.r,x.rot)+(x.dias")
t("'</p>':selo(x.r)+(x.dias", "'</p>':selo(x.r,x.rot)+(x.dias", 2)
# cartões e fichas
t("esc(nomeP(k))+'</span>'+linha(k)", "esc(nomeP(k))+'</span>'+(D.p[k].terr?'<span class=\"bu-m bu-te\">'+T(X.terr)+'</span>':'')+linha(k)")
t("'.bu-k{display:none!important}'", "'.bu-k{display:none!important}.bu-c .bu-te{font-size:13px;margin:-4px 0 0;font-weight:600}'+A+'.bu-te{color:#aab4c2!important}'+C+'.bu-te{color:#4a5360!important}'")
t("function ficha(el,k){jget(", "function ficha(el,k){if(D.p[k].terr){var c=D.p[k];Object.keys(c.pp).forEach(function(q){var x=c.pp[q];if(x.pronto)return;x.pronto=1;x.tipos=(x.tipos||[]).map(function(i){return c.vt[i];}).filter(Boolean);if(!x.fonte)x.fonte=c.fd;});ficha0(el,k);return;}jget(")
t("'<li lang=\"en\">'+esc(t.n)", "'<li'+(Array.isArray(t.n)?'':' lang=\"en\"')+'>'+esc(TX(t.n))")
t("h+=orig(x.nota)+fonte(x.fonte)+'</div>';", "h+=orig(x.nota)+(c.terr&&(x.r||'unconfirmed')==='unconfirmed'?ncf({nc:1}):'')+fonte(x.fonte||c.fd)+'</div>';")
t("'</h3><p>'+esc(T(REG[pv.regra]||REG.other))+'</p>'", "'</h3>'+(pv.nc?ncf(pv):pv.regra==='other'&&Array.isArray(pv.t)?'':'<p>'+esc(T(REG[pv.regra]||REG.other))+'</p>')")
t("'<p>'+T(X.novac)+'</p>')", "c.vacnc?ncf({nc:1}):'<p>'+T(X.novac)+'</p>'+(c.terr&&c.vacf?fonte(c.vacf):''))")
t("function obr(o,sim){if(!o)return '';", "function obr(o,sim){if(!o)return '';if(o.nc)return ncf(o);")
t("(f.url?'<a href=\"'+esc(f.url)+'\" target=\"_blank\" rel=\"noopener\">'+esc(f.n)+'</a>':esc(f.n))+'</span>", "(f.url?'<a href=\"'+esc(f.url)+'\" target=\"_blank\" rel=\"noopener\">'+esc(TX(f.n))+'</a>':esc(TX(f.n)))+'</span>")
t("'<li><span lang=\"en\">'+(f.url", "'<li><span'+(Array.isArray(f.n)?'':' lang=\"en\"')+'>'+(f.url")
t("'<p>'+T(X.noforms)+'</p>')", "c.formsnc?ncf({nc:1}):'<p>'+T(X.noforms)+'</p>')")
t("var m=c.multa;if(m&&(m.f||m.t))", "var m=c.multa;if(m&&m.nc)h+='<div class=\"bu-b\"><h3>'+T(X.multa)+'</h3>'+ncf(m)+'</div>';if(m&&(m.f||m.t))")
t("+pbar()+\n'<div class=\"bu-cp\">", "+terrBox(c)+pbar()+\n'<div class=\"bu-cp\">")
t("function ficha0(el,k){", "function terrBox(c){if(!c.terr)return '';var l=c.lic;return '<div class=\"bu-b\"><h3>'+T(X.tnota)+'</h3><p>'+esc(T(c.nota))+'</p>'+fonte(c.fd)+'</div>'+(l?'<div class=\"bu-b\"><h3>'+T(X[l.h||'lic'])+'</h3><p>'+esc(T(l.t))+'</p>'+fonte(l.fonte)+fonte(l.fonte2)+'</div>':'');}\nfunction ficha0(el,k){")
# Carnê ATA: situação vem da ficha do território
t("var st=ATA[k]||'n',t=T(ATAT[st]);", "var tr=D&&D.p[k]&&D.p[k].terr,st=(tr&&D.p[k].ata)||ATA[k]||'n',t=T(tr&&ATATT[st]||ATAT[st]);")
t(" function ataLinha(k)", " var ATATT={s:['✓ Este território aceita o Carnê ATA.','✓ This territory accepts the ATA Carnet.','✓ Este territorio acepta el Cuaderno ATA.','✓ Ce territoire accepte le carnet ATA.'],n:['✗ Este território não está nas listas de quem aceita o Carnê ATA. O caminho é a admissão temporária feita direto na alfândega; confirme antes de viajar.','✗ This territory is not on the lists of places that accept the ATA Carnet. Use temporary admission directly with local customs; confirm before you travel.','✗ Este territorio no figura en las listas de quienes aceptan el Cuaderno ATA. La vía es la admisión temporal directa en la aduana; confírmalo antes de viajar.','✗ Ce territoire ne figure pas sur les listes de ceux qui acceptent le carnet ATA. Passez par l’admission temporaire directement auprès de la douane ; vérifiez avant de partir.'],q:['⚠ Não está nas listas do Carnê ATA da ICC e do governo britânico. Confirme na alfândega antes de viajar.','⚠ Not on the ICC or UK government ATA Carnet lists. Confirm with customs before you travel.','⚠ No figura en las listas del Cuaderno ATA de la ICC ni del gobierno británico. Confírmalo en la aduana antes de viajar.','⚠ Absent des listes du carnet ATA de l’ICC et du gouvernement britannique. Vérifiez auprès de la douane avant de partir.']};ATAT.q=ATATT.q; function ataLinha(k)")
t("T(X.mud)+' '+T(X.mapaf)", "T(X.mud)+' '+T(X.tcr)+' '+T(X.mapaf)")
t("T(X.atual)+' '+dt(c.atual)", "T(c.terr?X.atwas:X.atual)+' '+dt(c.atual)")
t("cred:['Dados: '", "atwas:['Ficha do território escrita pela WAS em','Territory record written by WAS on','Ficha del territorio escrita por la WAS el','Fiche du territoire rédigée par la WAS le'],\ncred:['Dados: '")
# dados: junta os territórios ao índice, ao passaporte escolhido, ao mapa e aos mini mapas
t("Promise.all([jget(BASE+'v2/indice.json').then(function(I){", f"var TE=jget(BASE+'territorios-{N}.json').catch(function(){{return {{p:{{}}}};}});\nPromise.all([Promise.all([jget(BASE+'v2/indice.json'),TE]).then(function(rr){{var I=rr[0],Z=rr[1].p||{{}};")
t("Object.keys(I.p).forEach(function(k){I.p[k].pp={};});PASSC[PS]=P;", "Object.keys(I.p).forEach(function(k){I.p[k].pp={};});Object.keys(Z).forEach(function(k){if(I.p[k])return;var c=Z[k];c.pp={};c.g.forEach(function(g){g[1].split(' ').forEach(function(q){c.pp[q]=Object.assign({},g[0]);});});I.p[k]=c;});PASSC[PS]=P;")
t("jget(BASE+'minimapas-v2.json').then(function(o){SIL=o;cards();})", f"Promise.all([jget(BASE+'minimapas-v2.json'),jget(BASE+'minimapas-territorios-{N}.json').catch(function(){{return {{}};}})]).then(function(o){{SIL=Object.assign({{}},o[1],o[0]);cards();}})")
t("Promise.all([o.pronto,jget(BASE+'paises-v2.geojson')]).then(function(r){GEO=r[1];", f"Promise.all([o.pronto,jget(BASE+'paises-v2.geojson'),jget(BASE+'territorios-{N}.geojson').catch(function(){{return {{features:[]}};}})]).then(function(r){{GEO=r[1];GEO.features=GEO.features.concat(r[2].features.filter(function(f){{return D.p[f.properties.iso]&&D.p[f.properties.iso].terr;}}));")
t("NM[k]=(r[1].p[k]&&r[1].p[k].n)||null;", "NM[k]=D.p[k].n||(r[1].p[k]&&r[1].p[k].n)||null;")
# ponto no mapa para os territórios pequenos (sem ele, somem no globo)
t("eqSobe(map);buClaro(map);\nmap.on('click','bu-fill',function(e){", "map.addSource('bu-p',{type:'geojson',data:pontos()});map.addLayer({id:'bu-pt',type:'circle',source:'bu-p',maxzoom:7,paint:{'circle-color':['get','c'],'circle-radius':5,'circle-stroke-color':'#ffffff','circle-stroke-width':1.2}},ant&&ant.id);eqSobe(map);buClaro(map);\n['bu-fill','bu-pt'].forEach(function(cam){map.on('click',cam,function(e){if(e.bup)return;e.bup=1;")
t("scrollIntoView({block:'nearest',behavior:'smooth'});});\nmap.on('mouseenter','bu-fill',function(){map.getCanvas().style.cursor='pointer';});map.on('mouseleave','bu-fill',function(){map.getCanvas().style.cursor='';});};",
  "scrollIntoView({block:'nearest',behavior:'smooth'});});\nmap.on('mouseenter',cam,function(){map.getCanvas().style.cursor='pointer';});map.on('mouseleave',cam,function(){map.getCanvas().style.cursor='';});});};")
t("function pinta(){if(MP&&MP.getSource('bu')&&GEO)MP.getSource('bu').setData(cores());", "function pinta(){if(MP&&MP.getSource('bu')&&GEO){MP.getSource('bu').setData(cores());if(MP.getSource('bu-p'))MP.getSource('bu-p').setData(pontos());}")
t("var BU_CL=[[", "function pontos(){var G=window.__paisesGeo||{};return {type:'FeatureCollection',features:Object.keys(D.p).filter(function(k){return D.p[k].terr&&k!=='gl'&&k!=='aq'&&(G[k]||D.p[k].pt);}).map(function(k){var x=D.p[k].pp[PS]||{};return {type:'Feature',properties:{iso:k,c:CAT[cat(x.r)][0]},geometry:{type:'Point',coordinates:D.p[k].pt||G[k]}};})};}\nvar BU_CL=[[")
t("if(L[i].id==='bu-line')ib=i;", "if(L[i].id==='bu-pt')ib=i;")
t("map.moveLayer('bu-line',sym||undefined);", "map.moveLayer('bu-line',sym||undefined);map.moveLayer('bu-pt',sym||undefined);")
o = R + f'burocracia-{V}.js'; assert not os.path.exists(o) or '--refaz' in sys.argv, 'já existe'
open(o, 'w', encoding='utf-8').write(s); print(o, len(s.encode()))
